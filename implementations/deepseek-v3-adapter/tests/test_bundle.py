from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest import mock

from deepseek_v3_adapter import ArchiveValidationError
from deepseek_v3_adapter import bundle
from tests.helpers import TemporaryArchive, make_zip, session


class ImportBundleTests(unittest.TestCase):
    def test_bundle_preserves_original_zip_and_writes_separate_structure(self):
        with TemporaryArchive() as temp:
            source = make_zip(temp.path)
            destination = Path(temp._tmp.name) / "imported-source"
            result = bundle.import_bundle(source, destination)
            self.assertEqual(result.status, "created")
            self.assertEqual(hashlib.sha256((destination / "source.zip").read_bytes()).hexdigest(), result.source_sha256)
            manifest = json.loads((destination / "bundle.json").read_text())
            structure = json.loads((destination / "structure.json").read_text())
            contents = {p.name for p in destination.iterdir()}
        self.assertEqual(manifest["bundle_format"], bundle.BUNDLE_FORMAT)
        self.assertEqual(len(manifest["source_members"]), 4)
        self.assertEqual(structure["session_index_order"], ["session-1"])
        self.assertEqual(structure["session_count"], 1)
        self.assertEqual(structure["sessions"][0]["active_path"], [1, 2, 3])
        self.assertEqual(contents, {"bundle.json", "source.zip", "structure.json"})

    def test_reimport_of_same_source_is_idempotent(self):
        with TemporaryArchive() as temp:
            source = make_zip(temp.path)
            destination = Path(temp._tmp.name) / "bundle"
            first = bundle.import_bundle(source, destination)
            before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in destination.iterdir()}
            second = bundle.import_bundle(source, destination)
            after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in destination.iterdir()}
        self.assertEqual(first.status, "created")
        self.assertEqual(second.status, "unchanged")
        self.assertEqual(before, after)

    def test_bundle_bytes_are_deterministic_when_source_filename_changes(self):
        with TemporaryArchive() as temp:
            source = make_zip(temp.path)
            renamed_source = Path(temp._tmp.name) / "renamed-export.zip"
            shutil.copyfile(source, renamed_source)
            first_destination = Path(temp._tmp.name) / "bundle-one"
            second_destination = Path(temp._tmp.name) / "bundle-two"
            bundle.import_bundle(source, first_destination)
            bundle.import_bundle(renamed_source, second_destination)
            first_hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in first_destination.iterdir()}
            second_hashes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in second_destination.iterdir()}
        self.assertEqual(first_hashes, second_hashes)

    def test_different_source_revision_cannot_overwrite_existing_bundle(self):
        with TemporaryArchive() as temp:
            source_one = make_zip(Path(temp._tmp.name) / "one.zip", [session(title="one")])
            source_two = make_zip(Path(temp._tmp.name) / "two.zip", [session(title="two")])
            destination = Path(temp._tmp.name) / "bundle"
            bundle.import_bundle(source_one, destination)
            before = hashlib.sha256((destination / "source.zip").read_bytes()).hexdigest()
            with self.assertRaisesRegex(bundle.BundleConflictError, "refusing overwrite"):
                bundle.import_bundle(source_two, destination)
            after = hashlib.sha256((destination / "source.zip").read_bytes()).hexdigest()
        self.assertEqual(before, after)

    def test_corrupted_existing_bundle_is_not_accepted_as_idempotent(self):
        with TemporaryArchive() as temp:
            source = make_zip(temp.path)
            destination = Path(temp._tmp.name) / "bundle"
            bundle.import_bundle(source, destination)
            (destination / "structure.json").write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(bundle.BundleConflictError, "structure digest"):
                bundle.import_bundle(source, destination)

    def test_failed_staging_rolls_back_and_retry_succeeds(self):
        with TemporaryArchive() as temp:
            source = make_zip(temp.path)
            destination = Path(temp._tmp.name) / "bundle"
            with mock.patch.object(bundle, "_copy_archive", side_effect=OSError("simulated copy failure")):
                with self.assertRaisesRegex(OSError, "simulated copy failure"):
                    bundle.import_bundle(source, destination)
            self.assertFalse(destination.exists())
            self.assertEqual(list(Path(temp._tmp.name).glob(".bundle.staging-*")), [])
            result = bundle.import_bundle(source, destination)
        self.assertEqual(result.status, "created")

    def test_post_commit_marker_is_recovered_after_interrupted_return(self):
        with TemporaryArchive() as temp:
            source = make_zip(temp.path)
            destination = Path(temp._tmp.name) / "bundle"
            real_rename = bundle.os.rename

            def rename_then_interrupt(src, dst):
                real_rename(src, dst)
                raise RuntimeError("simulated interruption after atomic commit")

            with mock.patch.object(bundle.os, "rename", side_effect=rename_then_interrupt):
                with self.assertRaisesRegex(RuntimeError, "after atomic commit"):
                    bundle.import_bundle(source, destination)
            self.assertTrue((destination / bundle.STAGING_MARKER).exists())
            result = bundle.import_bundle(source, destination)
            self.assertFalse((destination / bundle.STAGING_MARKER).exists())
        self.assertEqual(result.status, "unchanged")

    def test_stale_adapter_staging_directory_is_recovered(self):
        with TemporaryArchive() as temp:
            source = make_zip(temp.path)
            parent = Path(temp._tmp.name)
            destination = parent / "bundle"
            stale = parent / ".bundle.staging-abandoned"
            stale.mkdir()
            (stale / bundle.STAGING_MARKER).write_text(json.dumps({
                "format": bundle.BUNDLE_FORMAT,
                "destination": "bundle",
                "source_sha256": "old-attempt",
            }), encoding="utf-8")
            result = bundle.import_bundle(source, destination)
        self.assertEqual(result.status, "created")
        self.assertFalse(stale.exists())


class RealExportBundleAcceptanceTests(unittest.TestCase):
    @unittest.skipUnless(os.environ.get("DEEPSEEK_V3_FIXTURE"), "real export fixture path not supplied")
    def test_real_archive_import_bundle_is_byte_exact_and_reproducible(self):
        source = Path(os.environ["DEEPSEEK_V3_FIXTURE"])
        with tempfile.TemporaryDirectory() as directory:
            destination = Path(directory) / "deepseek-v3-bundle"
            first = bundle.import_bundle(source, destination)
            second = bundle.import_bundle(source, destination)
            manifest = json.loads((destination / "bundle.json").read_text(encoding="utf-8"))
            structure = json.loads((destination / "structure.json").read_text(encoding="utf-8"))
            copied_hash = hashlib.sha256((destination / "source.zip").read_bytes()).hexdigest()
        self.assertEqual(first.status, "created")
        self.assertEqual(second.status, "unchanged")
        self.assertEqual(copied_hash, manifest["source"]["sha256"])
        self.assertEqual(len(manifest["source_members"]), 54)
        self.assertEqual(structure["session_index_order"], [item["session_id"] for item in structure["sessions"]])
        self.assertEqual(structure["session_count"], 51)
        self.assertEqual(structure["message_count"], 7714)
        self.assertEqual(sum(len(item["off_active_path"]) for item in structure["sessions"]), 412)


if __name__ == "__main__":
    unittest.main()
