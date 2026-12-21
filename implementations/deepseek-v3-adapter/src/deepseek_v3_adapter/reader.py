"""Read-only inspection and structural reconstruction for DeepSeek v3 ZIP exports.

The adapter retains parsed source records without normalising or reordering them.
Derived graph indexes are separate immutable views. The original ZIP remains the
byte-level authority and is never modified by this module.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path, PurePosixPath
from types import MappingProxyType
from typing import Any, Mapping
import zipfile


SUPPORTED_FORMAT_VERSION = 3
_REQUIRED_MEMBERS = {"manifest.json", "user.json", "chat_session_index.json"}
_OBSERVED_FRAGMENT_TYPES = {"REQUEST", "RESPONSE", "TOOL_SEARCH", "CONTENT_RISK", "READ_LINK"}


class ArchiveValidationError(ValueError):
    """Raised when an archive cannot be safely interpreted as a valid v3 export."""

    def __init__(self, diagnostics: list[str] | tuple[str, ...]):
        self.diagnostics = tuple(diagnostics)
        super().__init__("; ".join(self.diagnostics))


@dataclass(frozen=True)
class MemberRecord:
    name: str
    size: int
    compressed_size: int
    crc32: int
    sha256: str


@dataclass(frozen=True)
class SessionGraph:
    """A derived graph index; source message order and source records remain separate."""

    session_id: str
    source_order_ids: tuple[int, ...]
    roots: tuple[int, ...]
    parent_by_id: Mapping[int, int | None]
    children_by_parent: Mapping[int, tuple[int, ...]]
    branch_parent_ids: tuple[int, ...]
    current_message_id: int
    active_path: tuple[int, ...]
    off_active_path: tuple[int, ...]


@dataclass(frozen=True)
class SourceArchive:
    """Source-fidelity layer: package and parsed source records only."""

    archive_path: Path
    archive_size: int
    archive_sha256: str
    format_version: int
    manifest: Mapping[str, Any]
    user_metadata: Mapping[str, Any]
    session_index: tuple[Mapping[str, Any], ...]
    sessions: tuple[Mapping[str, Any], ...]
    members: tuple[MemberRecord, ...]

    @property
    def message_count(self) -> int:
        return sum(len(session["messages"]) for session in self.sessions)


@dataclass(frozen=True)
class ArchiveSnapshot:
    """A source archive plus independently derived structural reconstruction."""

    source: SourceArchive
    graphs: tuple[SessionGraph, ...]
    fragment_counts: Mapping[str, int]
    incomplete_message_count: int
    unknown_fragment_types: tuple[str, ...]

    @property
    def archive_path(self) -> Path:
        return self.source.archive_path

    @property
    def archive_size(self) -> int:
        return self.source.archive_size

    @property
    def archive_sha256(self) -> str:
        return self.source.archive_sha256

    @property
    def format_version(self) -> int:
        return self.source.format_version

    @property
    def session_index(self) -> tuple[Mapping[str, Any], ...]:
        return self.source.session_index

    @property
    def sessions(self) -> tuple[Mapping[str, Any], ...]:
        return self.source.sessions

    @property
    def members(self) -> tuple[MemberRecord, ...]:
        return self.source.members

    @property
    def message_count(self) -> int:
        return self.source.message_count

    @property
    def non_session_members(self) -> tuple[str, ...]:
        session_paths = {f"chat_sessions/{session['id']}.json" for session in self.source.sessions}
        return tuple(member.name for member in self.source.members if member.name not in session_paths)


def _sha256_file(path: Path) -> tuple[int, str]:
    digest = hashlib.sha256()
    size = 0
    with path.open("rb") as stream:
        while chunk := stream.read(1024 * 1024):
            digest.update(chunk)
            size += len(chunk)
    return size, digest.hexdigest()


def _safe_member_name(name: str) -> bool:
    if not name or "\\" in name or name.startswith("/"):
        return False
    parts = name.split("/")
    if name.endswith("/"):
        parts = parts[:-1]
    if not parts or ":" in parts[0]:
        return False
    return all(part not in {"", ".", ".."} for part in parts)


def _decode_json(data: bytes, member_name: str) -> Any:
    try:
        return json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ArchiveValidationError([f"{member_name}: invalid UTF-8 JSON: {exc}"]) from exc


def _require_mapping(value: Any, where: str) -> Mapping[str, Any]:
    if not isinstance(value, dict):
        raise ArchiveValidationError([f"{where}: expected JSON object"])
    return value


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _build_graph(session: Mapping[str, Any]) -> SessionGraph:
    session_id = session.get("id")
    messages = session.get("messages")
    if not isinstance(session_id, str) or not session_id:
        raise ArchiveValidationError(["session: id must be a non-empty string"])
    if not isinstance(messages, list):
        raise ArchiveValidationError([f"session {session_id}: messages must be an array"])

    diagnostics: list[str] = []
    source_order: list[int] = []
    by_id: dict[int, Mapping[str, Any]] = {}
    parent_by_id: dict[int, int | None] = {}
    children: dict[int, list[int]] = {}

    for position, raw_message in enumerate(messages):
        message = _require_mapping(raw_message, f"session {session_id} messages[{position}]")
        message_id = message.get("id")
        parent_id = message.get("parent_id")
        if not _is_int(message_id):
            diagnostics.append(f"session {session_id}: messages[{position}].id must be an integer")
            continue
        if message_id in by_id:
            diagnostics.append(f"session {session_id}: duplicate message id {message_id}")
            continue
        if parent_id is not None and not _is_int(parent_id):
            diagnostics.append(f"session {session_id}: message {message_id} parent_id must be integer or null")
        by_id[message_id] = message
        source_order.append(message_id)
        parent_by_id[message_id] = parent_id if _is_int(parent_id) else None
        children.setdefault(message_id, [])

    for message_id, parent_id in parent_by_id.items():
        if parent_id is None:
            continue
        if parent_id not in by_id:
            diagnostics.append(f"session {session_id}: message {message_id} references missing parent {parent_id}")
        else:
            children[parent_id].append(message_id)

    roots = tuple(message_id for message_id in source_order if parent_by_id.get(message_id) is None)
    if len(roots) != 1:
        diagnostics.append(f"session {session_id}: expected exactly one root, found {len(roots)}")

    completed: set[int] = set()
    for start in source_order:
        trail: list[int] = []
        positions: dict[int, int] = {}
        current: int | None = start
        while current is not None and current in by_id and current not in completed:
            if current in positions:
                cycle = trail[positions[current]:] + [current]
                diagnostics.append(f"session {session_id}: parent cycle {' -> '.join(map(str, cycle))}")
                break
            positions[current] = len(trail)
            trail.append(current)
            current = parent_by_id[current]
        completed.update(trail)

    if len(roots) == 1:
        root = roots[0]
        for message_id in source_order:
            current: int | None = message_id
            seen: set[int] = set()
            while current is not None and current in by_id and current not in seen:
                seen.add(current)
                current = parent_by_id[current]
            if current is None and root not in seen:
                diagnostics.append(f"session {session_id}: message {message_id} is not connected to root {root}")
                break

    current_id = session.get("current_message_id")
    if not _is_int(current_id) or current_id not in by_id:
        diagnostics.append(f"session {session_id}: current_message_id {current_id!r} does not identify a message")
    elif children.get(current_id):
        diagnostics.append(f"session {session_id}: current_message_id {current_id} is not a leaf")

    if diagnostics:
        raise ArchiveValidationError(diagnostics)

    reverse_path: list[int] = []
    cursor: int | None = current_id
    while cursor is not None:
        reverse_path.append(cursor)
        cursor = parent_by_id[cursor]
    active_path = tuple(reversed(reverse_path))
    active_set = set(active_path)
    off_path = tuple(message_id for message_id in source_order if message_id not in active_set)

    return SessionGraph(
        session_id=session_id,
        source_order_ids=tuple(source_order),
        roots=roots,
        parent_by_id=MappingProxyType(dict(parent_by_id)),
        children_by_parent=MappingProxyType({key: tuple(value) for key, value in children.items()}),
        branch_parent_ids=tuple(key for key in source_order if len(children[key]) > 1),
        current_message_id=current_id,
        active_path=active_path,
        off_active_path=off_path,
    )


def read_archive(archive_path: str | Path) -> SourceArchive:
    """Read and validate the v3 package while preserving source records and order.

    This source-fidelity layer does not reconstruct message relationships or
    interpret fragment semantics.
    """

    path = Path(archive_path).expanduser().resolve()
    if not path.is_file():
        raise ArchiveValidationError([f"archive path is not a regular file: {path}"])
    try:
        archive_size, archive_sha256 = _sha256_file(path)
    except OSError as exc:
        raise ArchiveValidationError([f"cannot read archive bytes: {exc}"]) from exc

    try:
        archive = zipfile.ZipFile(path, "r")
    except (OSError, zipfile.BadZipFile) as exc:
        raise ArchiveValidationError([f"invalid ZIP archive: {exc}"]) from exc

    with archive:
        infos = archive.infolist()
        names = [info.filename for info in infos]
        duplicates = sorted(name for name, count in Counter(names).items() if count > 1)
        if duplicates:
            raise ArchiveValidationError([f"duplicate ZIP member names: {duplicates}"])
        unsafe = [name for name in names if not _safe_member_name(name)]
        if unsafe:
            raise ArchiveValidationError([f"unsafe ZIP member paths: {unsafe}"])
        missing = sorted(_REQUIRED_MEMBERS - set(names))
        if missing:
            raise ArchiveValidationError([f"missing required ZIP members: {missing}"])

        member_records: list[MemberRecord] = []
        member_bytes: dict[str, bytes] = {}
        for info in infos:
            try:
                data = archive.read(info.filename)
            except (OSError, zipfile.BadZipFile, RuntimeError, NotImplementedError) as exc:
                raise ArchiveValidationError([
                    f"ZIP member failed integrity/read check: {info.filename}: {exc}"
                ]) from exc
            member_bytes[info.filename] = data
            member_records.append(MemberRecord(
                name=info.filename,
                size=info.file_size,
                compressed_size=info.compress_size,
                crc32=info.CRC,
                sha256=hashlib.sha256(data).hexdigest(),
            ))

    manifest = _require_mapping(_decode_json(member_bytes["manifest.json"], "manifest.json"), "manifest.json")
    version = manifest.get("export_format_version")
    if not _is_int(version) or version != SUPPORTED_FORMAT_VERSION:
        raise ArchiveValidationError([
            f"unsupported export_format_version {version!r}; this adapter explicitly supports v3 only"
        ])
    user_metadata = _require_mapping(_decode_json(member_bytes["user.json"], "user.json"), "user.json")
    index_raw = _decode_json(member_bytes["chat_session_index.json"], "chat_session_index.json")
    if not isinstance(index_raw, list):
        raise ArchiveValidationError(["chat_session_index.json: expected JSON array"])

    index_records = [
        _require_mapping(item, f"chat_session_index.json[{i}]")
        for i, item in enumerate(index_raw)
    ]
    index_ids = [item.get("id") for item in index_records]
    if any(not isinstance(item, str) for item in index_ids):
        raise ArchiveValidationError(["chat_session_index.json: every record must have a string id"])
    duplicate_index_ids = sorted(key for key, count in Counter(index_ids).items() if count > 1)
    if duplicate_index_ids:
        raise ArchiveValidationError([f"duplicate session ids in index: {duplicate_index_ids}"])

    session_member_names = [
        name for name in member_bytes
        if name.startswith("chat_sessions/")
        and name.endswith(".json")
        and PurePosixPath(name).parent == PurePosixPath("chat_sessions")
    ]
    session_records_by_id: dict[str, Mapping[str, Any]] = {}
    for member_name in session_member_names:
        record = _require_mapping(_decode_json(member_bytes[member_name], member_name), member_name)
        session_id = record.get("id")
        expected_id = PurePosixPath(member_name).stem
        if not isinstance(session_id, str) or session_id != expected_id:
            raise ArchiveValidationError([
                f"{member_name}: session id {session_id!r} does not match member filename id {expected_id!r}"
            ])
        session_records_by_id[session_id] = record

    file_session_ids = list(session_records_by_id)
    duplicate_session_ids = sorted(key for key, count in Counter(file_session_ids).items() if count > 1)
    if duplicate_session_ids:
        raise ArchiveValidationError([f"duplicate session ids in session files: {duplicate_session_ids}"])
    if set(index_ids) != set(file_session_ids):
        missing_files = sorted(set(index_ids) - set(file_session_ids))
        unindexed_files = sorted(set(file_session_ids) - set(index_ids))
        raise ArchiveValidationError([
            f"session index/file mismatch; missing files={missing_files}, unindexed files={unindexed_files}"
        ])

    session_records = [session_records_by_id[session_id] for session_id in index_ids]
    index_by_id = {item["id"]: item for item in index_records}
    for session in session_records:
        session_id = session["id"]
        messages = session.get("messages")
        if not isinstance(messages, list):
            raise ArchiveValidationError([f"session {session_id}: messages must be an array"])
        expected_count = index_by_id[session_id].get("message_count")
        if not _is_int(expected_count) or expected_count != len(messages):
            raise ArchiveValidationError([
                f"session {session_id}: index message_count {expected_count!r} does not match {len(messages)} source messages"
            ])

    return SourceArchive(
        archive_path=path,
        archive_size=archive_size,
        archive_sha256=archive_sha256,
        format_version=version,
        manifest=MappingProxyType(dict(manifest)),
        user_metadata=MappingProxyType(dict(user_metadata)),
        session_index=tuple(index_records),
        sessions=tuple(session_records),
        members=tuple(member_records),
    )


def read_member_bytes(source: SourceArchive, member_name: str) -> bytes:
    """Return exact archived member bytes, refusing a changed source archive."""

    expected = next((member for member in source.members if member.name == member_name), None)
    if expected is None:
        raise ArchiveValidationError([f"member is not present in source inventory: {member_name}"])
    current_size, current_digest = _sha256_file(source.archive_path)
    if current_size != source.archive_size or current_digest != source.archive_sha256:
        raise ArchiveValidationError(["source archive identity changed after read_archive"])
    try:
        with zipfile.ZipFile(source.archive_path, "r") as archive:
            data = archive.read(member_name)
    except (OSError, zipfile.BadZipFile, KeyError, RuntimeError, NotImplementedError) as exc:
        raise ArchiveValidationError([f"cannot read source member {member_name}: {exc}"]) from exc
    if hashlib.sha256(data).hexdigest() != expected.sha256:
        raise ArchiveValidationError([f"source member digest changed: {member_name}"])
    return data


def reconstruct_structure(source: SourceArchive) -> ArchiveSnapshot:
    """Derive graph/path and fragment inventory without modifying source records."""

    graphs = tuple(_build_graph(session) for session in source.sessions)
    fragment_counts: Counter[str] = Counter()
    incomplete_count = 0
    unknown_types: set[str] = set()
    for session in source.sessions:
        for message_position, message_raw in enumerate(session["messages"]):
            message = _require_mapping(message_raw, f"session {session['id']} messages[{message_position}]")
            if message.get("status") == "INCOMPLETE":
                incomplete_count += 1
            fragments = message.get("fragments")
            if not isinstance(fragments, list):
                raise ArchiveValidationError([
                    f"session {session['id']} message {message.get('id')}: fragments must be an array"
                ])
            for fragment_position, fragment_raw in enumerate(fragments):
                fragment = _require_mapping(
                    fragment_raw,
                    f"session {session['id']} message {message.get('id')} fragments[{fragment_position}]",
                )
                fragment_type = fragment.get("type")
                if not isinstance(fragment_type, str) or not fragment_type:
                    raise ArchiveValidationError([
                        f"session {session['id']} message {message.get('id')} fragment {fragment_position}: type must be a non-empty string"
                    ])
                fragment_counts[fragment_type] += 1
                if fragment_type not in _OBSERVED_FRAGMENT_TYPES:
                    unknown_types.add(fragment_type)

    return ArchiveSnapshot(
        source=source,
        graphs=graphs,
        fragment_counts=MappingProxyType(dict(fragment_counts)),
        incomplete_message_count=incomplete_count,
        unknown_fragment_types=tuple(sorted(unknown_types)),
    )


def inspect_archive(archive_path: str | Path) -> ArchiveSnapshot:
    """Convenience composition of source reading and structural reconstruction."""

    return reconstruct_structure(read_archive(archive_path))
