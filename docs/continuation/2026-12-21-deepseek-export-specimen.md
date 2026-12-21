# Continuation trace — 2026-12-21 DeepSeek export specimen

## Identity and observer position

- **OE:** Reconstructive Knowledge Ecology.
- **Repository:** `incus-skills/reconstructive-knowledge-ecology`.
- **Branch:** `investigation/candidate-affordance-reconnaissance`.
- **Observer position:** OI-01 has moved from awaiting a real export to an initial export-level structural inventory. The actual per-session message/event structure remains unknown.
- **Prior verified head:** `08d434c15d1dfc310daa03d33e1cc0ecaea39e36`.

## Ingress traversed

Re-read `AGENTS.md`, continuation ingress, the current continuation trace, outstanding investigations register, `PROJECT-STATE.md` and `PROGRESS.md`. The remote branch head was checked before changes. Work used the GitHub connector; no local checkout or runtime test was performed.

## New source evidence

The user supplied terminal output from `/var/tmp/deepseek` showing:
- `manifest.json` with `export_format_version: 3`;
- `chat_session_index.json` as an array whose displayed session objects contain `id`, `title`, `pinned`, `message_count`, `inserted_at` and `updated_at`;
- `chat_sessions/<uuid>.json` files whose displayed filenames correspond to index IDs;
- `user.json` with account metadata (values excluded from project records);
- `deepseek_data-2026-11-25.zip` alongside the expanded directory.

This is user-supplied terminal output, not independently inspected raw bytes. The archive contents, per-session JSON bodies, attachment payloads and completeness of the file listing have not been checked.

The inventory is recorded in [DeepSeek export initial structural inventory](../investigations/2026-12-21-deepseek-export-initial-structural-inventory.md).

## Initial interpretation and boundaries

The index appears to provide a session-level catalogue and a UUID join key to individual session files. Session timestamps and message counts are available as catalogue metadata. It is not yet established what counts as a message, whether the session file repeats index metadata, or whether message IDs, parentage, branches, tool events, attachments, edits or regeneration are represented.

The terminal output shows `cat` aliased to colour-enabled `bat`; piping that alias to `jq` can introduce ANSI escape sequences and explain the parse errors. Use `jq . file.json` or `command cat file.json | jq .` to test the underlying JSON without the presentation layer.

Account metadata is not part of the knowledge-ingestion target by default. Do not copy account identifiers/contact details into notes, fixtures or repository records.

## Current OI-01 state

- Export-level layout: observed and documented.
- Per-session serialization: three Library specimens inspected (32, 200 and 858 messages); common envelope and typed ordered fragments observed.
- ZIP versus expanded directory equivalence: not yet inspected.
- Message parent relationships and fragment types observed; branch semantics (regeneration and prompt editing) and active-path meaning supplied by operator's external research, pending independent verification. Attachment completeness remains unknown.
- Obsidian import mapping: not designed or tested.
- Source immutability policy: still unresolved; specimen inspection does not decide it.

## Updated structural findings

See [DeepSeek branching, fragments and format generations](../investigations/2026-12-21-deepseek-branching-fragments-and-format-generations.md). The three specimens contain explicit parent_id relationships, an existing current_message_id reference, and ordered typed fragments. The largest sample contains non-sequential parent links and multi-child parents. Operator research identifies regeneration and prompt editing as the two branch operations, and current_message_id as the active branch leaf. Treat these semantics as operator-supplied external findings until checked against primary source material.

The external landscape also identifies a classic export generation using conversations.json and a mapping tree. A format-neutral internal reconstruction model with version-specific adapters is a provisional direction, not an approved contract. Preserve source-native graph and fragment data; do not flatten branches or reorder fragments.

## Next bounded action

Inspect the branch points in the 858-message specimen and verify regeneration versus prompt-editing patterns; inspect attachment references and compare them with ZIP members; acquire a classic-generation specimen and verify mapping/current_node/content/reasoning_content semantics; inspect candidate reference implementations and tests. No additional v3 session file is needed at this point.

## Repository changes

Added the specimen inventory and updated the OI-01 entry, project state and progress. This records observed export-level structure without claiming a parser, import or runtime test. Continue through the repository ingress and adaptive investigation register.
