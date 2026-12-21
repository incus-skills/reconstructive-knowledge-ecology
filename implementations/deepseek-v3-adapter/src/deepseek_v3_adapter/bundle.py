"""Create a portable, non-destructive DeepSeek v3 source-ingestion bundle.

The bundle contains the original ZIP byte-for-byte and a separate derived
structure index. Existing destinations are never overwritten. A matching
verified bundle is an idempotent no-op.
"""

from __future__ import annotations

from dataclasses import dataclass
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile
from typing import Any, Mapping
import zipfile

from .reader import ArchiveValidationError, ArchiveSnapshot, inspect_archive

BUNDLE_FORMAT = "reconstructive-knowledge-ecology.source-bundle"
BUNDLE_VERSION = 1
ADAPTER_ID = "deepseek-v3-adapter"
ADAPTER_VERSION = "0.1.0"
STAGING_MARKER = ".rke-staging.json"


class BundleError(RuntimeError):
    """Base error for bundle creation and validation."""


class BundleConflictError(BundleError):
    """Raised when an existing destination is not the same valid bundle."""


@dataclass(frozen=True)
class BundleResult:
    path: Path
    status: str  # created | unchanged
    source_sha256: str


def _sha256(path: Path) -> tuple[int, str]:
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
            size += len(chunk)
    return size, digest.hexdigest()


def _json_bytes(value: Mapping[str, Any]) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n").encode("utf-8")


def _write_bytes(path: Path, data: bytes) -> None:
    with path.open("xb") as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def _structure_payload(snapshot: ArchiveSnapshot) -> dict[str, Any]:
    sessions = []
    for graph in snapshot.graphs:
        sessions.append({
            "session_id": graph.session_id,
            "source_member": f"chat_sessions/{graph.session_id}.json",
            "source_message_order": list(graph.source_order_ids),
            "roots": list(graph.roots),
            "parent_by_id": [[message_id, parent_id] for message_id, parent_id in graph.parent_by_id.items()],
            "children_by_parent": [[parent_id, list(child_ids)] for parent_id, child_ids in graph.children_by_parent.items()],
            "branch_parent_ids": list(graph.branch_parent_ids),
            "current_message_id": graph.current_message_id,
            "active_path": list(graph.active_path),
            "off_active_path": list(graph.off_active_path),
        })
    return {
        "structure_format": "reconstructive-knowledge-ecology.deepseek-v3-structure",
        "structure_version": 1,
        "source_archive_sha256": snapshot.archive_sha256,
        "session_count": len(snapshot.sessions),
        "message_count": snapshot.message_count,
        "session_index_order": [record["id"] for record in snapshot.session_index],
        "sessions": sessions,
        "fragment_counts": dict(snapshot.fragment_counts),
        "incomplete_message_count": snapshot.incomplete_message_count,
        "unknown_fragment_types": list(snapshot.unknown_fragment_types),
    }


def _bundle_manifest(snapshot: ArchiveSnapshot, structure_bytes: bytes) -> dict[str, Any]:
    return {
        "bundle_format": BUNDLE_FORMAT,
        "bundle_version": BUNDLE_VERSION,
        "adapter": {"id": ADAPTER_ID, "version": ADAPTER_VERSION},
        "source": {
            "archive_name": snapshot.archive_path.name,
            "format": "deepseek",
            "format_version": snapshot.format_version,
            "size_bytes": snapshot.archive_size,
            "sha256": snapshot.archive_sha256,
        },
        "source_members": [
            {
                "name": member.name,
                "size": member.size,
                "compressed_size": member.compressed_size,
                "crc32": member.crc32,
                "sha256": member.sha256,
            }
            for member in snapshot.members
        ],
        "files": {
            "source.zip": {"size_bytes": snapshot.archive_size, "sha256": snapshot.archive_sha256},
            "structure.json": {
                "size_bytes": len(structure_bytes),
                "sha256": hashlib.sha256(structure_bytes).hexdigest(),
            },
        },
    }


def _verify_bundle(path: Path, *, staging_destination: str | None = None) -> Mapping[str, Any]:
    if not path.is_dir():
        raise BundleConflictError(f"destination exists but is not a bundle directory: {path}")
    expected_names = {"bundle.json", "source.zip", "structure.json"}
    actual_names = {item.name for item in path.iterdir()}
    has_marker = STAGING_MARKER in actual_names
    if actual_names not in (expected_names, expected_names | {STAGING_MARKER}):
        raise BundleConflictError(f"existing destination has unexpected bundle contents: {sorted(actual_names)}")
    try:
        manifest = json.loads((path / "bundle.json").read_text(encoding="utf-8"))
        structure_bytes = (path / "structure.json").read_bytes()
        source_size, source_hash = _sha256(path / "source.zip")
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise BundleConflictError(f"existing destination is not a readable bundle: {exc}") from exc
    if not isinstance(manifest, dict):
        raise BundleConflictError("existing bundle manifest is not a JSON object")
    if manifest.get("bundle_format") != BUNDLE_FORMAT or manifest.get("bundle_version") != BUNDLE_VERSION:
        raise BundleConflictError("existing destination uses an unsupported bundle format/version")
    source_info = manifest.get("source")
    files_info = manifest.get("files")
    adapter_info = manifest.get("adapter")
    if not isinstance(source_info, dict) or not isinstance(files_info, dict) or not isinstance(adapter_info, dict):
        raise BundleConflictError("existing bundle manifest is missing required object fields")
    if source_info.get("format") != "deepseek" or source_info.get("format_version") != 3:
        raise BundleConflictError("existing bundle does not declare the supported DeepSeek v3 source")
    if adapter_info.get("id") != ADAPTER_ID or adapter_info.get("version") != ADAPTER_VERSION:
        raise BundleConflictError("existing bundle was produced by a different adapter version")
    source_file_info = files_info.get("source.zip")
    structure_info = files_info.get("structure.json")
    if not isinstance(source_file_info, dict) or not isinstance(structure_info, dict):
        raise BundleConflictError("existing bundle manifest is missing file identity records")
    if source_hash != source_info.get("sha256") or source_hash != source_file_info.get("sha256"):
        raise BundleConflictError("existing bundle source archive digest does not match its manifest")
    if source_size != source_info.get("size_bytes") or source_size != source_file_info.get("size_bytes"):
        raise BundleConflictError("existing bundle source archive size does not match its manifest")
    if hashlib.sha256(structure_bytes).hexdigest() != structure_info.get("sha256"):
        raise BundleConflictError("existing bundle structure digest does not match its manifest")
    if len(structure_bytes) != structure_info.get("size_bytes"):
        raise BundleConflictError("existing bundle structure size does not match its manifest")
    try:
        structure = json.loads(structure_bytes)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise BundleConflictError(f"existing bundle structure is invalid JSON: {exc}") from exc
    if not isinstance(structure, dict):
        raise BundleConflictError("existing bundle structure is not a JSON object")
    if structure.get("source_archive_sha256") != source_hash:
        raise BundleConflictError("existing bundle structure refers to a different source archive")
    member_inventory = manifest.get("source_members")
    if not isinstance(member_inventory, list):
        raise BundleConflictError("existing bundle has no ordered source-member inventory")
    member_names = [item.get("name") for item in member_inventory if isinstance(item, dict)]
    if len(member_names) != len(member_inventory) or len(set(member_names)) != len(member_names):
        raise BundleConflictError("existing bundle source-member inventory is malformed or duplicated")
    if has_marker:
        try:
            marker = json.loads((path / STAGING_MARKER).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise BundleConflictError(f"existing staging marker is invalid: {exc}") from exc
        expected_destination = staging_destination if staging_destination is not None else path.name
        if not isinstance(marker, dict) or marker.get("format") != BUNDLE_FORMAT:
            raise BundleConflictError("existing staging marker has an unsupported format")
        if marker.get("destination") != expected_destination or marker.get("source_sha256") != source_hash:
            raise BundleConflictError("existing staging marker does not match this bundle")
        if staging_destination is None:
            (path / STAGING_MARKER).unlink()
    return manifest


def _cleanup_stale_staging(parent: Path, destination_name: str) -> None:
    """Remove only adapter-marked staging directories for this destination.

    The importer assumes a single writer per destination. Unmarked paths are
    never removed, and an existing completed destination is never overwritten.
    """

    prefix = f".{destination_name}.staging-"
    for candidate in parent.iterdir():
        if not candidate.is_dir() or not candidate.name.startswith(prefix):
            continue
        marker_path = candidate / STAGING_MARKER
        try:
            marker = json.loads(marker_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            continue
        if isinstance(marker, dict) and marker.get("format") == BUNDLE_FORMAT and marker.get("destination") == destination_name:
            shutil.rmtree(candidate)


def _copy_archive(source: Path, target: Path) -> None:
    shutil.copyfile(source, target)
    with target.open("rb") as stream:
        os.fsync(stream.fileno())


def import_bundle(archive_path: str | Path, destination: str | Path) -> BundleResult:
    """Create a portable bundle containing exact source bytes and derived structure.

    Existing valid bundles with the same source hash are returned unchanged.
    Different, incomplete or corrupted destinations raise a conflict; they are
    never overwritten. Writes are staged beside the destination and committed
    with a same-filesystem directory rename.
    """

    snapshot = inspect_archive(archive_path)
    destination_path = Path(destination).expanduser().resolve()
    if destination_path.exists():
        manifest = _verify_bundle(destination_path)
        if manifest.get("source", {}).get("sha256") != snapshot.archive_sha256:
            raise BundleConflictError("destination already contains a different source revision; refusing overwrite")
        expected_members = _bundle_manifest(snapshot, b"")["source_members"]
        if manifest.get("source_members") != expected_members:
            raise BundleConflictError("existing bundle member inventory differs from the source archive")
        return BundleResult(destination_path, "unchanged", snapshot.archive_sha256)

    parent = destination_path.parent
    parent.mkdir(parents=True, exist_ok=True)
    _cleanup_stale_staging(parent, destination_path.name)
    stage = Path(tempfile.mkdtemp(prefix=f".{destination_path.name}.staging-", dir=parent))
    marker = {
        "format": BUNDLE_FORMAT,
        "destination": destination_path.name,
        "source_sha256": snapshot.archive_sha256,
    }
    try:
        _write_bytes(stage / STAGING_MARKER, _json_bytes(marker))
        _copy_archive(snapshot.archive_path, stage / "source.zip")
        copied_size, copied_hash = _sha256(stage / "source.zip")
        if copied_size != snapshot.archive_size or copied_hash != snapshot.archive_sha256:
            raise BundleError("copied source archive does not match the original archive identity")

        structure_bytes = _json_bytes(_structure_payload(snapshot))
        _write_bytes(stage / "structure.json", structure_bytes)
        manifest_bytes = _json_bytes(_bundle_manifest(snapshot, structure_bytes))
        _write_bytes(stage / "bundle.json", manifest_bytes)
        _verify_bundle(stage, staging_destination=destination_path.name)
        if destination_path.exists():
            raise BundleConflictError("destination appeared during import; refusing overwrite")
        os.rename(stage, destination_path)
        (destination_path / STAGING_MARKER).unlink()
    except Exception:
        if stage.exists():
            shutil.rmtree(stage)
        raise

    return BundleResult(destination_path, "created", snapshot.archive_sha256)


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a non-destructive DeepSeek v3 source bundle")
    parser.add_argument("archive", help="path to the original DeepSeek v3 ZIP export")
    parser.add_argument("destination", help="new bundle directory; existing content is never overwritten")
    args = parser.parse_args()
    try:
        result = import_bundle(args.archive, args.destination)
    except (ArchiveValidationError, BundleError) as exc:
        parser.error(str(exc))
    print(json.dumps({"path": str(result.path), "status": result.status, "source_sha256": result.source_sha256}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
