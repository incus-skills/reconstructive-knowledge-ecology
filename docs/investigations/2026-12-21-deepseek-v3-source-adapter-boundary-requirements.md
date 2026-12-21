# DeepSeek v3 source-adapter boundary requirements

## Status

- **Investigation:** OI-01, derived after the archive and candidate test-inventory passes.
- **Status:** Evidence-derived boundary requirements; not an approved internal schema, parser implementation or Obsidian mapping.
- **Source basis:** The 51-session v3 export audit and three byte-matched per-session specimens; candidate source/test perturbations recorded in the [archive audit](2026-12-21-deepseek-v3-archive-audit-and-candidate-test-review.md) and [858-message investigation](2026-12-21-deepseek-858-branch-reconstruction-and-implementation-perturbations.md).
- **Compatibility:** v3 is the initial adapter target. Classic/older formats are out of scope. A future v4+ must be assessed against an actual specimen; never infer compatibility from a version number.

## 1. Boundary purpose

The source adapter must make provider-native export structure inspectable and recoverable without prematurely deciding how the information ecology is represented in Obsidian or in a future internal topology.

Keep at least these layers distinguishable:

1. Original ZIP bytes and archive identity.
2. Archive member inventory and manifest/version.
3. Session index and per-session source JSON.
4. Source-native messages, their original array order and scalar fields.
5. Parent graph and source-selected current-message pointer.
6. Ordered typed fragments and their complete payloads.
7. Attachment references and actual archived payload bytes, when present.
8. Validated or anomalous source observations.
9. Derived graph/path projections.
10. Human-readable Markdown/Obsidian projections.
11. Import transformations, inferences, omissions and unsupported material.

The adapter must not make a derived projection the only surviving representation of the source.

## 2. Package-level requirements

### Observed v3 package shape

The supplied archive has a `manifest.json` declaring `export_format_version: 3`, a `user.json` metadata member, a `chat_session_index.json` array and 51 files under `chat_sessions/<session-id>.json`. Its 54 ZIP members pass CRC validation and have no duplicate member names.

### Requirements

- Read the original archive without modifying it.
- Record archive hash, byte size and member inventory.
- Check ZIP integrity before trusting member contents.
- Detect the manifest explicitly and require a supported version. Do not parse an absent, malformed or unknown version as v3 by fallback.
- Keep the manifest, session index, session files and user metadata as distinct source records.
- Cross-check index session IDs against session-file IDs and filenames; report missing, duplicate, unindexed or mismatched records.
- Cross-check index message counts against the source arrays, but retain the source values and report mismatches rather than silently rewriting them.
- Treat ZIP paths as untrusted input; prevent path traversal and ambiguous duplicate-member resolution.
- Do not expose or copy personal account metadata into derived outputs by default.

The 2026-11-25 archive contains no non-JSON attachment members. This is an observation about that archive, not a rule that the adapter may assume for all v3 exports.

## 3. Session and message preservation

### Observed source fields

Every observed session record has:

- `id` (string), `title` (string), `pinned` (boolean).
- `current_message_id` (integer).
- `inserted_at` and `updated_at` (strings).
- `messages` (array).

Every observed message record has:

- `id` (integer), `parent_id` (integer or null).
- `role` and `status` (strings).
- `thinking_enabled` and `search_enabled` (booleans).
- `accumulated_token_usage` (integer).
- `inserted_at` (string).
- `fragments` (array).

All fields and original values should remain available to the source-preservation layer. Do not replace source timestamps with converted timestamps; a parsed/normalised timestamp may be an additional derived value.

### Order and graph

- Preserve the original `messages[]` order exactly.
- Preserve message IDs and parent references exactly.
- Build a separate graph index for traversal; do not reorder or rewrite the source array.
- Preserve all roots, branches and off-active-path records.
- Preserve the literal `current_message_id`; derive its path separately.
- Report duplicate IDs, unresolved parents, cycles, disconnected nodes and invalid current pointers explicitly. Do not silently cut cycles, invent roots, climb to an ancestor or substitute an arbitrary leaf.
- The supplied archive has one root per session and no graph anomalies. Treat those as fixture expectations, not proof that every future export will be valid.
- In this archive every current pointer resolves to a leaf. Preserve the pointer even if a future specimen differs; report the non-leaf condition for assessment rather than rewriting it.

The source roles and message content must be used to understand branch operations. In the supplied archive all 18 multi-child parents are ASSISTANT messages with USER-only children; no assistant-sibling regeneration example occurs. The adapter should preserve topology and role/content evidence, not hard-code this observed pattern as the only possible branch type.

## 4. Fragment preservation

The archive contains 8,035 ordered fragments across five observed types:

| Type | Count | Observed payload fields |
|---|---:|---|
| REQUEST | 3,857 | `content` |
| RESPONSE | 3,857 | `content` |
| TOOL_SEARCH | 147 | `queries`, `results`, `status` |
| CONTENT_RISK | 114 | `content`, `style` |
| READ_LINK | 60 | `results` |

Requirements:

- Preserve each fragment as a distinct ordered record.
- Preserve the full source payload, including nested query/result objects and metadata.
- Do not flatten TOOL_SEARCH or READ_LINK results into prose and discard their structured form.
- Do not collapse CONTENT_RISK into a formatting decoration or omit it from the source layer.
- Preserve multiple fragments of the same or different types in their original sequence.
- Keep a raw/opaque representation for unrecognised fragment types; report that the type is not yet semantically interpreted rather than dropping it.
- A Markdown projection may choose how to render fragments, but that choice is a derived transformation with explicit loss/omission reporting.

This archive has no THINK, TEMPLATE_RESPONSE or FILE fragment. Their absence must not be used to conclude that those types are impossible in other v3 exports.

## 5. Attachments and external references

The supplied archive has no FILE fragments, explicit attachment paths or binary attachment members. READ_LINK and TOOL_SEARCH are structured web-result fragments, not file payloads.

The adapter still needs an attachment boundary for other v3 specimens:

- Preserve the source-native reference separately from payload bytes.
- Inventory all non-session members and match references only using evidence in the source record.
- Verify referenced member existence and payload integrity.
- Report missing, duplicate, ambiguous and unreferenced payloads.
- Do not infer a path from a filename alone.
- Keep attachment bytes distinct from a Markdown link or display name.
- Do not claim attachment completeness solely because every observed reference resolves.

## 6. Status and incomplete records

The archive contains 7,710 FINISHED messages and four INCOMPLETE ASSISTANT messages. All four are valid source records in the export.

- Preserve message status.
- Do not silently omit incomplete messages or present them as finished.
- A derived projection may label or visually distinguish incomplete records.
- Import reports must disclose if a target surface cannot represent this status without loss.

## 7. Derived projections and provenance

The adapter should expose derived operations without conflating them with source records:

- Full source-order view.
- Parent/child graph view.
- Active path derived from `current_message_id`.
- All-leaf or all-branch views where useful.
- Fragment-aware human-readable rendering.

Every derived view should remain traceable to the archive hash, session ID, source member, message ID and fragment position/type. The active path is a pointer-selected view; it is not the full source history. A graph visualisation is a projection, not the canonical source record.

## 8. Error and compatibility policy

- Explicitly support the v3 manifest version.
- Classic/older exports are unsupported and out of scope.
- Future v4+ exports require actual specimen review and may require a new adapter or internal-model changes.
- Unknown versions must be rejected or quarantined with a clear diagnostic; never silently parsed as v3.
- Structural anomalies must be reported without silent repair.
- Unknown fragment types should be retained opaquely where safely possible and marked semantically unsupported.
- Preserve the original package and provide a report that separates preserved, transformed, inferred, omitted and unsupported material.

## 9. Source-grounded acceptance corpus

The supplied archive can anchor initial tests:

1. 54 ZIP members, 51 sessions, one manifest, one index and one user metadata member.
2. Manifest v3 and CRC success.
3. Exact one-to-one index/session correspondence and matching message counts.
4. 7,714 messages, 8,035 fragments and the five observed fragment types/counts.
5. All per-session message IDs unique; one root; every parent resolves; no cycles or disconnected nodes.
6. All 51 current pointers resolve to leaves.
7. 18 multi-child parents across nine sessions, including one six-child parent.
8. 7,302 active-path and 412 off-path messages across all sessions.
9. Four INCOMPLETE messages preserved.
10. Byte identity of the three separately stored Library specimens against their archive members.
11. Exact preservation of source message order and fragment order.
12. Structured TOOL_SEARCH and READ_LINK payload preservation.

Mutation tests should add deliberately malformed copies for duplicate ZIP members, unsafe paths, missing or mismatched index entries, duplicate message IDs, missing parents, cycles, invalid pointers, unknown fragment types, unknown manifest versions and missing/duplicate attachment payloads. These are test perturbations, not claims that the supplied archive contains those faults.

## 10. What remains undecided

This boundary does not decide:

- The canonical internal graph ontology or storage schema.
- Whether captured source revisions are immutable under the general project policy.
- How a source session maps to one or more Obsidian files.
- Whether all source messages become individual Markdown files or remain in a structured source record.
- How tool results are indexed for RAG versus retained as source evidence.
- How cognitive trajectory reconstruction is represented independently of source topology.
- The final reversible import transaction and idempotence key.

Those decisions should be derived from the project's OE₁/OE₂ contracts and tested against the source corpus, not copied from a candidate's output format.


## Implementation trace

The requirements have a first bounded implementation in [DeepSeek v3 adapter implementation and acceptance](2026-12-21-deepseek-v3-adapter-implementation-and-acceptance.md). The implementation keeps source reading (`read_archive`) separate from structural reconstruction (`reconstruct_structure`) and provides exact raw member access. It is not a universal schema, Obsidian projection or completed target importer.
