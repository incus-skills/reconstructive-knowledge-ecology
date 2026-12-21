# DeepSeek v3 archive audit and candidate test review

## Status and provenance

- **Investigation:** OI-01, DeepSeek export acquisition and Obsidian-vault import pilot.
- **Archive audit:** Complete for the supplied export ZIP `deepseek_data-2026-11-25.zip`.
- **Candidate review:** Source and test-inventory pass advanced; no candidate was selected or executed. Further source/test comparison remains open.
- **Compatibility scope:** DeepSeek v3 and later. Classic/older exports remain explicitly out of scope. A future v4 requires an actual specimen and a new compatibility assessment.
- **Archive source:** Library path `/deepseek/deepseek_data-2026-11-25.zip`.
- **Archive size:** 9,901,753 bytes.
- **Archive SHA-256:** `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df`.
- **Inspection method:** Materialised the original ZIP bytes; inspected ZIP members, CRCs, JSON structures, graph invariants, index correspondence, fragment inventories and available Library specimen copies. No source archive was modified.

## A. Archive and manifest inventory — direct observations

The ZIP contains **54 members**:

| Member class | Count |
|---|---:|
| `manifest.json` | 1 |
| `user.json` | 1 |
| `chat_session_index.json` | 1 |
| `chat_sessions/<session-id>.json` | 51 |
| **Total** | **54** |

There are no other member classes or attachment directories. The manifest declares `export_format_version: 3`. The index is an array of 51 session records.

- ZIP CRC validation completed successfully (`testzip()` returned no failing member).
- No duplicate member names were found.
- All 51 indexed session IDs correspond one-to-one with a session JSON member and the session record's own ID.
- Every index `message_count` equals the number of messages in its session file.
- No unindexed session JSON member or index entry without a corresponding session file was found.
- Total uncompressed member size: **38,031,937 bytes**.
- The three previously inspected Library session files (32, 200 and 858 messages) are byte-for-byte identical to their archive members. Their SHA-256 values were independently recomputed from both copies.

The archive contains a `user.json` metadata member. Personal account values are deliberately not reproduced in this investigation record.

## B. Session and message inventory — direct observations

Across the 51 session JSON files:

- **7,714 messages** in total.
- **3,857 USER** and **3,857 ASSISTANT** messages.
- All 51 sessions have exactly one root.
- All message IDs are unique within their session.
- Every non-null `parent_id` resolves within its session.
- Every message is reachable from the session root.
- No parent cycles, disconnected records, missing parent references or duplicate message IDs were found.
- Every `current_message_id` resolves to a message with no children (a leaf).
- The index message counts match all session arrays.
- Four messages have status `INCOMPLETE`; the remaining 7,710 are `FINISHED`. All four incomplete records are ASSISTANT messages. They remain source records and must not be silently dropped or treated as completed responses.

The active path was independently derived for every session by following `parent_id` from `current_message_id` to the root:

- Active-path messages across the archive: **7,302**.
- Off-active-path messages: **412**.
- Nine sessions contain off-path alternatives.
- Off-path records remain connected to their session roots and are part of the source graph; the active path is a pointer-selected projection, not a complete history.

The original array order is preserved separately from parent traversal order. No sorting or rewriting of the source message arrays was performed.


The observed session-record fields and types are consistent across all 51 files: `id` (string), `title` (string), `pinned` (boolean), `current_message_id` (integer), `inserted_at` and `updated_at` (strings), and `messages` (array).

Every message record has the same observed fields: `id` (integer), `parent_id` (integer or null), `role` and `status` (strings), `thinking_enabled` and `search_enabled` (booleans), `accumulated_token_usage` (integer), `inserted_at` (string), and `fragments` (array). The 51 null parent IDs correspond to the 51 session roots.


## C. Branch-point inventory — direct observations and bounded interpretation

There are **18 multi-child parents across 9 sessions**:

- 17 parents have two children.
- One parent has six children.
- Every multi-child parent is an ASSISTANT message.
- Every child at every observed multi-child parent is a USER message.
- No sibling ASSISTANT responses occur in this archive.

This is a strong structural pattern of user-originated branching from an earlier assistant response. It provides no example of an assistant-response regeneration branch. The exact user-message contents vary: some siblings are visibly revised or elaborated prompts, while others are distinct continuations from a shared assistant ancestor. Therefore, retain the source roles and content and classify branch semantics from the actual records; do not label every multi-child parent as a regenerated assistant response or assume child count determines operation type.

The earlier 858-message specimen's three branch points remain as previously documented. The archive-wide result broadens the evidence without changing that specimen's 662-message active path and 196 off-path messages.

## D. Ordered fragment inventory — direct observations

The 7,714 messages contain **8,035 fragments**:

| Type | Count |
|---|---:|
| REQUEST | 3,857 |
| RESPONSE | 3,857 |
| TOOL_SEARCH | 147 |
| CONTENT_RISK | 114 |
| READ_LINK | 60 |
| **Total** | **8,035** |

Only these five fragment types occur in this archive. Their observed payload shapes are:

- REQUEST and RESPONSE: `type`, `content`.
- TOOL_SEARCH: `type`, `queries`, `results`, `status`.
- CONTENT_RISK: `type`, `content`, `style`.
- READ_LINK: `type`, `results`.

Fragment order is not uniform and is source-significant. Examples include TOOL_SEARCH before RESPONSE, READ_LINK before RESPONSE, and risk fragments after RESPONSE. Some messages have more than one tool-search or multiple fragment types. The maximum observed fragments in one message is four.

No `FILE` fragments, fragment-level `files[]` arrays, `export_path` fields or other explicit attachment-path fields were found in any session. The archive contains no binary attachment members. READ_LINK and TOOL_SEARCH carry structured result data; they are not file payloads.

This is an archive-wide finding for this supplied export only. It does not establish that every DeepSeek v3 export is attachment-free.

## E. Attachment and payload completeness

For this archive, the member inventory and all session fragments show:

- No attachment payload members.
- No explicit FILE-fragment references.
- No `export_path` or equivalent explicit attachment path.
- No missing, duplicate or ambiguous attachment path can be identified because no attachment reference exists.
- No unreferenced attachment payload exists among the 54 enumerated members; all non-session members are the manifest, user metadata and session index.

The last point is bounded to the actual archive member set. It is not a claim that the provider never emits attachments or that this specimen covers every possible v3 payload form.

## F. Candidate implementation test-inventory review

The following repositories were inspected at the recorded default-branch tree commits. They remain independent design perturbations, not selected dependencies.

### 1. jingxuliao/deepseek-export-kit

- Repository: https://github.com/jingxuliao/deepseek-export-kit
- Inspected tree commit: `6b21d058216f27751f5b8c326f65fa7f09b3a6a4`.
- The tree contains `tests/test_kit.py` and five synthetic fixtures (four v3-oriented ZIP/JSON fixtures and one classic fixture).
- The test module contains 12 unittest cases covering fixture parsing/counts, dates, malformed inputs and partial success, Markdown/TXT export combinations, non-UTF8 ZIP names, loose/repacked ZIP layouts, attachment presence, classic virtual nodes, active-branch selection/fallback, cycles and unsafe output names, PNG/ZIP layout, JSON attachments and CRC diagnostics.
- These tests provide useful perturbations for archive handling, branch projections, filename safety and attachments. The fixtures are synthetic and are not the supplied 51-session export.
- Important test expectations conflict with this project's preservation boundary: invalid or absent active pointers are allowed to fall back to a leaf; cycles are cut and processing continues. Those behaviours must not be copied as silent repairs.
- The inspected parser's Markdown/TXT projection does not preserve every source fragment type as a typed source record. The tests do not establish lossless typed-fragment round-trip, source-array-order preservation, complete index/session correspondence, or duplicate/unreferenced attachment auditing.
- The candidate test suite was inspected, **not executed**.

### 2. selsie/DeepSeek-Chat-Archive-Migrator

- Repository: https://github.com/selsie/DeepSeek-Chat-Archive-Migrator
- Inspected tree commit: `8c202f30a6038a1123dcb188edcb7e0f688c2a16`.
- The inspected recursive repository tree contains the migration scripts and documentation but no visible test directory or test module.
- Source-level affordances and limitations remain as recorded in the earlier [858-message reconstruction and implementation perturbation investigation](2026-12-21-deepseek-858-branch-reconstruction-and-implementation-perturbations.md): iterative graph traversal, retained target parent/child mapping and active pointer, attachment staging and path checks; timestamp/ID sorting rather than source-array-order preservation; flattening of typed fragments; possible omission of empty/unrenderable messages; and attachment bytes staged outside the target JSON archive.
- No tests were run.

### 3. AndVoido/dsh-deepseek-exporter

- Repository: https://github.com/AndVoido/dsh-deepseek-exporter
- Inspected tree commit: `7a3974568d7e73570a24d0760c40552cfa4dab23`.
- The inspected recursive repository tree contains the exporter source and package metadata but no visible test directory or test module.
- This is a DSH-to-DeepSeek-v3 writer, not an importer. Its sequential message-chain conversion, FILE emission and tool mapping remain useful writer-side perturbations, but it does not preserve branching from a branching source.
- No tests were run.

### Candidate-review boundary

No candidate was installed, imported, executed or adopted. No candidate tests were run. The repository tree inspection is limited to the recorded commits and visible tree contents; absence of a visible test directory is not proof that no external or unpublished tests exist.

## G. Implications for the v3 source boundary

The archive provides a concrete initial v3 evidence set, but it does not yet approve an internal schema. The next boundary exercise should keep these concerns distinct:

1. Original ZIP bytes, hash and archive-member identity.
2. Manifest version and session-index records.
3. Session JSON records and source array order.
4. Message IDs, roles, statuses, timestamps and parent references.
5. The source-selected current-message pointer.
6. Ordered typed fragments and their full payloads.
7. Structured READ_LINK and TOOL_SEARCH results.
8. Incomplete messages and off-active-path alternatives.
9. Normalised graph/reconstruction records.
10. Derived Markdown/Obsidian projections.
11. Transformation, inference, omission and unsupported-data reports.

Do not flatten typed fragments into a Markdown-only source model. Do not discard off-path messages, incomplete messages or tool result payloads merely because a default human-readable projection omits them. Do not infer a missing attachment or FILE representation where none exists. Preserve source order independently of graph traversal. Unknown versions or fragment types must be reported or quarantined rather than silently parsed as known v3 structures.

## H. Next bounded actions

1. Complete the comparative source/test review of the v3-capable references, with emphasis on how each handles typed fragment preservation, active-pointer errors, graph anomalies, index correspondence and payload accounting.
2. Derive the smallest evidence-grounded v3 source adapter and loss-aware preserved representation. Keep the source-native archive and records addressable.
3. Define source-grounded acceptance cases from this actual archive, including all 51 session records, branch points, active pointers, four incomplete messages, fragment order and structured tool results.
4. Build a reversible Obsidian projection only after the source boundary is explicit. Test re-import, idempotence, recovery and explicit preserved/transformed/inferred/omitted/unsupported reporting.

No importer has been implemented. No runtime import, Obsidian pilot, idempotence test or recovery test has been performed.
