"""Command-line entry point for read-only archive inspection."""

from __future__ import annotations

import argparse
import json

from .reader import ArchiveValidationError, inspect_archive


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect a DeepSeek v3 export without modifying it")
    parser.add_argument("archive", help="path to the original DeepSeek v3 ZIP export")
    args = parser.parse_args()
    try:
        snapshot = inspect_archive(args.archive)
    except ArchiveValidationError as exc:
        parser.error(str(exc))
    result = {
        "archive": str(snapshot.archive_path),
        "archive_size": snapshot.archive_size,
        "archive_sha256": snapshot.archive_sha256,
        "format_version": snapshot.format_version,
        "member_count": len(snapshot.members),
        "session_count": len(snapshot.sessions),
        "message_count": snapshot.message_count,
        "active_path_message_count": sum(len(graph.active_path) for graph in snapshot.graphs),
        "off_active_path_message_count": sum(len(graph.off_active_path) for graph in snapshot.graphs),
        "branch_point_count": sum(len(graph.branch_parent_ids) for graph in snapshot.graphs),
        "incomplete_message_count": snapshot.incomplete_message_count,
        "fragment_counts": dict(snapshot.fragment_counts),
        "unknown_fragment_types": list(snapshot.unknown_fragment_types),
        "non_session_members": list(snapshot.non_session_members),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
