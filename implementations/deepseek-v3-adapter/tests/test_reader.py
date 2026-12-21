from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import struct
import unittest
import warnings
import zipfile

from deepseek_v3_adapter import (
    ArchiveValidationError,
    inspect_archive,
    read_archive,
    read_member_bytes,
    reconstruct_structure,
)
from tests.helpers import TemporaryArchive, make_zip, message, session


class ArchiveReaderTests(unittest.TestCase):
    def test_preserves_source_order_unknown_fragments_and_incomplete_records(self):
        records = [
            message(10, None, "USER", fragments=[{"type": "REQUEST", "content": "root", "future_payload": {"keep": True}}], future_message_field=["untouched", 7]),
            message(30, 10, "ASSISTANT", fragments=[{"type": "FUTURE_FRAGMENT", "payload": {"x": [1, 2]}}]),
            message(20, 10, "USER", status="INCOMPLETE", fragments=[{"type": "REQUEST", "content": "alternate"}]),
            message(40, 30, "USER", fragments=[
                {"type": "TOOL_SEARCH", "queries": ["q"], "results": [{"rank": 1}], "status": "done"},
                {"type": "RESPONSE", "content": "answer"},
                {"type": "READ_LINK", "results": [{"url": "https://example.invalid"}]},
            ]),
        ]
        with TemporaryArchive() as temp:
            make_zip(temp.path, [session(messages=records, current=40)])
            snapshot = inspect_archive(temp.path)
        graph = snapshot.graphs[0]
        self.assertEqual(graph.source_order_ids, (10, 30, 20, 40))
        self.assertEqual(graph.active_path, (10, 30, 40))
        self.assertEqual(graph.off_active_path, (20,))
        self.assertEqual(graph.branch_parent_ids, (10,))
        self.assertEqual(graph.children_by_parent[10], (30, 20))
        self.assertEqual(snapshot.sessions[0]["messages"][0]["future_message_field"], ["untouched", 7])
        self.assertEqual(snapshot.sessions[0]["messages"][0]["fragments"][0]["future_payload"], {"keep": True})
        self.assertEqual(snapshot.sessions[0]["messages"][1]["fragments"][0]["type"], "FUTURE_FRAGMENT")
        self.assertEqual(snapshot.unknown_fragment_types, ("FUTURE_FRAGMENT",))
        self.assertEqual(snapshot.incomplete_message_count, 1)
        self.assertEqual(snapshot.fragment_counts["READ_LINK"], 1)
        self.assertEqual(
            [fragment["type"] for fragment in snapshot.sessions[0]["messages"][3]["fragments"]],
            ["TOOL_SEARCH", "RESPONSE", "READ_LINK"],
        )

    def test_raw_member_bytes_are_retrievable_and_archive_mutation_is_detected(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path)
            source = read_archive(temp.path)
            raw = read_member_bytes(source, "chat_sessions/session-1.json")
            self.assertEqual(json.loads(raw), source.sessions[0])
            temp.path.write_bytes(temp.path.read_bytes() + b"changed")
            with self.assertRaisesRegex(ArchiveValidationError, "identity changed"):
                read_member_bytes(source, "chat_sessions/session-1.json")

    def test_source_read_and_graph_reconstruction_are_separate_operations(self):
        records = [message(1, None), message(2, 999)]
        with TemporaryArchive() as temp:
            make_zip(temp.path, [session(messages=records, current=2)])
            source = read_archive(temp.path)
            self.assertEqual(source.sessions[0]["messages"][1]["parent_id"], 999)
            with self.assertRaisesRegex(ArchiveValidationError, "references missing parent 999"):
                reconstruct_structure(source)

    def test_current_pointer_missing_is_error_not_fallback(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path, [session(current=999)])
            with self.assertRaisesRegex(ArchiveValidationError, "current_message_id 999"):
                inspect_archive(temp.path)

    def test_current_pointer_must_identify_leaf(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path, [session(current=2)])
            with self.assertRaisesRegex(ArchiveValidationError, "is not a leaf"):
                inspect_archive(temp.path)

    def test_session_records_follow_index_order_not_filename_sort(self):
        first = session(session_id="z-session", current=3)
        second = session(session_id="a-session", current=3)
        index = [
            {"id": "a-session", "message_count": 3},
            {"id": "z-session", "message_count": 3},
        ]
        with TemporaryArchive() as temp:
            make_zip(temp.path, [first, second], index_override=index)
            snapshot = inspect_archive(temp.path)
        self.assertEqual([item["id"] for item in snapshot.sessions], ["a-session", "z-session"])
        self.assertEqual([item["id"] for item in snapshot.session_index], ["a-session", "z-session"])

    def test_unindexed_session_file_is_rejected(self):
        first = session(session_id="session-1")
        second = session(session_id="session-2")
        with TemporaryArchive() as temp:
            make_zip(temp.path, [first, second], index_override=[{"id": "session-1", "message_count": 3}])
            with self.assertRaisesRegex(ArchiveValidationError, r"unindexed files=\['session-2'\]"):
                inspect_archive(temp.path)

    def test_unknown_manifest_version_is_rejected(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path, version=4)
            with self.assertRaisesRegex(ArchiveValidationError, "supports v3 only"):
                inspect_archive(temp.path)

    def test_index_count_mismatch_is_rejected(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path, index_override=[{"id": "session-1", "message_count": 99}])
            with self.assertRaisesRegex(ArchiveValidationError, "message_count 99"):
                inspect_archive(temp.path)

    def test_duplicate_message_ids_are_rejected(self):
        messages = [message(1, None), message(1, None)]
        with TemporaryArchive() as temp:
            make_zip(temp.path, [session(messages=messages, current=1)])
            with self.assertRaisesRegex(ArchiveValidationError, "duplicate message id 1"):
                inspect_archive(temp.path)

    def test_missing_parent_is_rejected(self):
        messages = [message(1, None), message(2, 999)]
        with TemporaryArchive() as temp:
            make_zip(temp.path, [session(messages=messages, current=2)])
            with self.assertRaisesRegex(ArchiveValidationError, "references missing parent 999"):
                inspect_archive(temp.path)

    def test_cycle_is_rejected(self):
        messages = [message(1, 2), message(2, 1)]
        with TemporaryArchive() as temp:
            make_zip(temp.path, [session(messages=messages, current=1)])
            with self.assertRaisesRegex(ArchiveValidationError, "parent cycle"):
                inspect_archive(temp.path)

    def test_duplicate_zip_member_is_rejected(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore", UserWarning)
                with zipfile.ZipFile(temp.path, "a") as archive:
                    archive.writestr("manifest.json", json.dumps({"export_format_version": 3}))
            with self.assertRaisesRegex(ArchiveValidationError, "duplicate ZIP member"):
                inspect_archive(temp.path)

    def test_corrupt_member_crc_is_rejected(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path)
            with zipfile.ZipFile(temp.path, "r") as archive:
                central_start = archive.start_dir
            raw = bytearray(temp.path.read_bytes())
            name_offset = raw.find(b"user.json", central_start)
            self.assertGreaterEqual(name_offset, central_start + 46)
            central_header = name_offset - 46
            raw[central_header + 16] ^= 0x01
            temp.path.write_bytes(raw)
            with self.assertRaisesRegex(ArchiveValidationError, "integrity/read check"):
                inspect_archive(temp.path)

    def test_unsafe_member_path_is_rejected(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path, extra_members={"../escape.txt": b"no"})
            with self.assertRaisesRegex(ArchiveValidationError, "unsafe ZIP member paths"):
                inspect_archive(temp.path)

    def test_extra_payload_member_is_inventoried_not_discarded(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path, extra_members={"attachments/example.bin": b"payload"})
            snapshot = inspect_archive(temp.path)
        self.assertIn("attachments/example.bin", snapshot.non_session_members)
        self.assertEqual(next(m for m in snapshot.members if m.name == "attachments/example.bin").size, 7)

    def test_nested_chat_sessions_member_is_inventoried_as_extra(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path, extra_members={"chat_sessions/attachments/payload.bin": b"payload"})
            snapshot = inspect_archive(temp.path)
        self.assertIn("chat_sessions/attachments/payload.bin", snapshot.non_session_members)

    def test_repeated_inspection_is_deterministic_and_read_only(self):
        with TemporaryArchive() as temp:
            make_zip(temp.path)
            before = hashlib.sha256(temp.path.read_bytes()).hexdigest()
            first = inspect_archive(temp.path)
            second = inspect_archive(temp.path)
            after = hashlib.sha256(temp.path.read_bytes()).hexdigest()
        self.assertEqual(before, after)
        self.assertEqual(first.archive_sha256, second.archive_sha256)
        self.assertEqual(first.graphs, second.graphs)
        self.assertEqual(first.fragment_counts, second.fragment_counts)


class RealExportAcceptanceTests(unittest.TestCase):
    """Run with DEEPSEEK_V3_FIXTURE=/path/to/deepseek_data-2026-11-25.zip."""

    @unittest.skipUnless(os.environ.get("DEEPSEEK_V3_FIXTURE"), "real export fixture path not supplied")
    def test_2026_11_25_archive_acceptance_corpus(self):
        path = Path(os.environ["DEEPSEEK_V3_FIXTURE"])
        snapshot = inspect_archive(path)
        self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), snapshot.archive_sha256)
        expected_path = Path(__file__).parent / "fixtures" / "deepseek-v3-2026-11-25.expected.json"
        expected = json.loads(expected_path.read_text(encoding="utf-8"))
        self.assertEqual(snapshot.archive_sha256, expected["archive_sha256"])
        self.assertEqual(snapshot.archive_size, expected["archive_size"])
        self.assertEqual(snapshot.format_version, expected["format_version"])
        self.assertEqual(len(snapshot.members), expected["member_count"])
        self.assertEqual(len(snapshot.sessions), expected["session_count"])
        self.assertEqual(snapshot.message_count, expected["message_count"])
        self.assertEqual(sum(len(g.active_path) for g in snapshot.graphs), expected["active_path_message_count"])
        self.assertEqual(sum(len(g.off_active_path) for g in snapshot.graphs), expected["off_active_path_message_count"])
        self.assertEqual(sum(len(g.branch_parent_ids) for g in snapshot.graphs), expected["branch_point_count"])
        self.assertEqual(snapshot.incomplete_message_count, expected["incomplete_message_count"])
        self.assertEqual(dict(snapshot.fragment_counts), expected["fragment_counts"])
        self.assertEqual(list(snapshot.unknown_fragment_types), expected["unknown_fragment_types"])
        self.assertEqual(list(snapshot.non_session_members), expected["non_session_members"])
        expected_session_fields = {"id", "title", "pinned", "current_message_id", "inserted_at", "updated_at", "messages"}
        expected_message_fields = {"id", "parent_id", "role", "status", "thinking_enabled", "search_enabled", "accumulated_token_usage", "inserted_at", "fragments"}
        self.assertTrue(all(expected_session_fields.issubset(session_record) for session_record in snapshot.sessions))
        self.assertTrue(all(
            expected_message_fields.issubset(message_record)
            for session_record in snapshot.sessions for message_record in session_record["messages"]
        ))
        self.assertTrue(all(
            graph.source_order_ids == tuple(message_record["id"] for message_record in session_record["messages"])
            for graph, session_record in zip(snapshot.graphs, snapshot.sessions)
        ))
        self.assertEqual(
            json.loads(read_member_bytes(snapshot.source, "manifest.json")),
            {"export_format_version": 3},
        )


if __name__ == "__main__":
    unittest.main()
