from __future__ import annotations

import json
from pathlib import Path
import tempfile
import zipfile


def message(message_id, parent_id, role="USER", status="FINISHED", fragments=None, **extra):
    return {
        "id": message_id,
        "parent_id": parent_id,
        "role": role,
        "status": status,
        "thinking_enabled": False,
        "search_enabled": False,
        "accumulated_token_usage": 0,
        "inserted_at": f"2026-01-01T00:00:{message_id:02d}.000Z",
        "fragments": fragments if fragments is not None else [{"type": "REQUEST", "content": str(message_id)}],
        **extra,
    }


def session(session_id="session-1", messages=None, current=3, **extra):
    return {
        "id": session_id,
        "title": "synthetic fixture",
        "pinned": False,
        "current_message_id": current,
        "inserted_at": "2026-01-01T00:00:00.000Z",
        "updated_at": "2026-01-01T00:00:00.000Z",
        "messages": messages if messages is not None else [
            message(1, None, "USER"),
            message(2, 1, "ASSISTANT"),
            message(3, 2, "USER"),
        ],
        **extra,
    }


def make_zip(path: Path, sessions=None, *, version=3, index_override=None, extra_members=None):
    sessions = sessions if sessions is not None else [session()]
    index = index_override if index_override is not None else [
        {"id": item["id"], "title": item["title"], "pinned": item["pinned"],
         "message_count": len(item["messages"]), "inserted_at": item["inserted_at"],
         "updated_at": item["updated_at"]}
        for item in sessions
    ]
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("manifest.json", json.dumps({"export_format_version": version}))
        archive.writestr("user.json", json.dumps({"fixture": True}))
        archive.writestr("chat_session_index.json", json.dumps(index))
        for item in sessions:
            archive.writestr(f"chat_sessions/{item['id']}.json", json.dumps(item))
        for name, data in (extra_members or {}).items():
            archive.writestr(name, data)
    return path


class TemporaryArchive:
    def __enter__(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.path = Path(self._tmp.name) / "fixture.zip"
        return self

    def __exit__(self, *args):
        self._tmp.cleanup()
