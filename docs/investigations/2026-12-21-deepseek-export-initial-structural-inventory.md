# DeepSeek export specimen — initial structural inventory

## Status and evidence boundary

- **Investigation:** OI-01, DeepSeek export acquisition and Obsidian-vault import pilot.
- **Status:** Initial export-level structure observed; per-session schema not yet inspected.
- **Evidence:** User-supplied terminal output from a local export directory at `/var/tmp/deepseek`, including JSON renderings of `manifest.json` and `chat_session_index.json`, a redacted display of `user.json`, and a directory tree.
- **Not inspected:** Raw file bytes, ZIP contents independently, any `chat_sessions/<uuid>.json` body, attachments or other unlisted files. No parser, import or runtime test has been run.
- **Privacy:** Account identifiers, contact details and other account-level fields in `user.json` are not needed for conversation reconstruction. Do not copy them into vault notes, logs, test fixtures or repository records. Treat export archives as sensitive.

## Directly observed export layout

The displayed directory contains:

```text
/var/tmp/deepseek/
├── user.json
├── manifest.json
├── chat_session_index.json
├── chat_sessions/
│   ├── <session-uuid>.json
│   └── ...
└── deepseek_data-2026-11-25.zip
```

The user displayed these file contents/values:

- `manifest.json`: JSON object with `export_format_version: 3`.
- `user.json`: account metadata object with a user identifier and contact/authentication-related fields. Values intentionally omitted here.
- `chat_session_index.json`: JSON array of session catalogue objects. The displayed entries contain:
  - `id`: UUID-like session identifier;
  - `title`;
  - `pinned`;
  - `message_count`;
  - `inserted_at`;
  - `updated_at`.
- `chat_sessions/`: one visible JSON filename per listed session, with filenames matching the index `id` values in the displayed tree.
- A ZIP archive is present alongside the expanded directory. Its exact contents and relationship to the expanded files have not been verified.

The index is therefore a promising session-level catalogue and lookup surface. The filename/index correspondence is directly visible in the supplied sample, but must be checked across the complete export before treated as an invariant.

## Initial structural implications (provisional)

1. **Export manifest/version boundary:** parser behaviour should be selected or validated against `export_format_version`; version 3 is the only version evidenced by this specimen.
2. **Session identity boundary:** index `id` and per-session filename appear to provide a stable join key within this export. Stability across repeated exports, account scope and session revisions is not yet known.
3. **Catalogue versus content:** the index carries session-level metadata and counts, while per-session files presumably carry message-level content. Their actual schema must be inspected before specifying message identity, ordering, parentage, branches, tool events, attachments or other fields.
4. **Chronology:** `inserted_at` and `updated_at` are present at session level. Their semantics, timezone normalisation and relationship to message timestamps remain unverified.
5. **Completeness checks:** `message_count` can be compared with parsed session content after inspection. It is not yet known whether it counts all message/event types or only user-visible messages.
6. **Archive relationship:** compare ZIP member paths and hashes with expanded files before deciding which representation is acquisition input or whether they are identical copies.
7. **Privacy separation:** account metadata should be excluded from ordinary knowledge ingestion unless a narrowly justified, consented operational need exists. Do not retain account identifiers in derived notes.

## Tooling observation

The terminal transcript shows `cat` aliased to `bat --style=plain --color=always ...`. Piping that alias to `jq` can feed ANSI colour escape sequences to the JSON parser, explaining the reported parse errors even though the displayed content looks like JSON. For machine-readable validation, bypass the alias (for example, `command cat chat_session_index.json | jq .`) or use `jq` directly on the file (`jq . chat_session_index.json`). This is a shell presentation issue, not evidence that the JSON is malformed.

## Next bounded inspection

Inspect one representative `chat_sessions/<uuid>.json` file, preferably a session with a useful message count and a topic relevant to the project's reconstruction work. Record the complete top-level shape and representative message/event objects, preserving exact key names and types. Then inspect a second session if needed to distinguish invariant schema from optional fields.

Specifically test for:
- session identity and metadata repeated from the index;
- message identifiers and ordering fields;
- role/speaker and content representation;
- parent/reply/branch or other explicit relationship fields;
- timestamps and edit/regeneration/version history;
- tool calls/results and non-text event types;
- attachment references and whether referenced bytes are in the archive;
- null, absent and polymorphic fields;
- relationship between `message_count` and actual record counts.

Do not infer a parent/branch structure from array order or adjacency. Mark absent fields as absent in this specimen, not as provider-wide guarantees. After this inspection, compare archive and expanded directory, then design the smallest reversible import pilot and its loss/omission report.

## Scope and supersession

This record supplements OI-01 in the live register. If later inspection shows the archive and expanded directory are duplicate packaging, or reveals a better canonical acquisition boundary, revise the OI-01 scope and supersede only the affected assumptions. Preserve this specimen observation and link the replacement record. The export-format version and source-native schema findings should remain version-scoped rather than generalised to all DeepSeek exports.
