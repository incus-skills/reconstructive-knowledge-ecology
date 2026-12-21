# DeepSeek 858-message branch reconstruction and implementation perturbations

## Status and provenance

- **Investigation:** OI-01, DeepSeek export acquisition and Obsidian-vault import pilot.
- **Branch reconstruction:** Complete for the supplied Docker Meta-stack v3 session specimen.
- **Archive completeness:** Blocked; the original export ZIP is not present in the accessible Library or current conversation attachments.
- **Candidate implementation review:** Initial source review completed for three v3-relevant approaches; deeper test review and comparative assessment remain open.
- **Specimen:** Docker Meta-stack, session ID `fd900b12-c0ae-4bd4-9155-cdc3fb1faa08`, 858 messages, `current_message_id=858`.
- **Source file:** `fd900b12-c0ae-4bd4-9155-cdc3fb1faa08.json`, 3,045,152 bytes.
- **SHA-256:** `94b453b2c754c204ad3cb634939dac161d18c3af04451d67af6fe71dff96fc09`.
- **Evidence boundary:** Direct observations below apply to this one supplied session JSON. They do not establish provider-wide invariants or archive-wide attachment completeness.

## A. Direct observations — message graph

The file contains 858 messages with unique IDs. Message 1 is the only root. Every non-null `parent_id` resolves to a message in the same array. Traversal from the root reaches all 858 records. No duplicate IDs, missing parent references, cycles or disconnected records were found.

Exactly three parents have multiple children:

| Parent | Parent role | Child IDs | Child roles | Selected child on active path |
|---:|---|---|---|---:|
| 144 | ASSISTANT | 145, 149, 151, 153, 155, 157 | USER × 6 | 157 |
| 164 | ASSISTANT | 165, 167 | USER × 2 | 167 |
| 300 | ASSISTANT | 301, 483 | USER × 2 | 483 |

The exact parent and child records were inspected. At parent 144, the USER children introduce successive formulations of the implementation instruction; later siblings refine and restate the prompt. At parent 164, the later USER child introduces a more developed implementation direction. At parent 300, the two USER children start distinct continuations from the same assistant response.

## B. Interpretation — branch operation

All three observed multi-child parents have an ASSISTANT parent and only USER children. The surrounding message content supports classifying these branch points as **prompt editing**: a new user message branches from an earlier assistant response.

No observed multi-child parent has sibling ASSISTANT children. Therefore this specimen provides no direct example of regeneration. This is a bounded specimen finding, not a claim that regeneration cannot occur in DeepSeek v3.

Child count alone is not a branch-operation classifier. The classification depends on the actual parent and child roles, their content and their surrounding ancestry. Preserve this distinction in any future branch classifier.

## C. Active-path reconstruction

The active path was derived independently by starting at `current_message_id=858` and repeatedly following `parent_id` until the root:

- Root-to-leaf path length: **662 messages**.
- Off-path alternatives: **196 messages**.
- Selected branch transitions: `144 → 157`, `164 → 167`, and `300 → 483`.
- Active leaf: `858`; root: `1`.

The path includes non-sequential parent links. The source array is ordered by its original message sequence, but parent traversal is a different ordering. Neither should overwrite the other.

All 196 off-path messages remain connected to the root and must be preserved as historical alternatives. The active path is a projection selected by the source pointer, not the complete conversation history.

## D. Fragment and attachment observations in this specimen

There are 916 fragments across the 858 messages:

| Type | Count |
|---|---:|
| REQUEST | 429 |
| RESPONSE | 429 |
| CONTENT_RISK | 21 |
| READ_LINK | 26 |
| TOOL_SEARCH | 11 |

The largest message has three fragments; 56 messages have more than one fragment.

No `FILE` fragments, fragment-level `files[]` arrays or `export_path` fields occur in this session. READ_LINK and TOOL_SEARCH records contain structured result data; they are not attachment payloads.

This is evidence only about this session JSON. It does not establish whether other sessions have attachments or whether the archive contains unreferenced payloads.

## E. Archive completeness — blocked

The accessible Library contains the three JSON specimens under `/deepseek/chat_sessions/`, but no original DeepSeek ZIP was found in that folder, the Library root or current conversation attachments.

Consequently, the following checks have **not** been performed:

- Archive member inventory and manifest/index correspondence.
- Session JSON references versus archive members.
- Attachment byte/hash correspondence.
- Missing, duplicate, unreferenced or ambiguous payload detection.
- Archive CRC and packaging integrity checks.

Do not infer archive completeness from the presence of session JSON files. Resume this action when the original ZIP is supplied.

## F. Candidate implementation perturbations

These are independent design perturbations, not selected dependencies or approved schemas.

### 1. jingxuliao/deepseek-export-kit

Source inspected: `deepseek_export_kit.py`; documentation inspected: README and `docs/format-spec.md`.

Observed affordances:

- Detects v3 session records and also supports classic format; only its v3 behaviour is relevant to this OE's declared scope.
- Builds an ID/parent map, detects duplicate IDs, identifies leaves and follows `current_message_id` for the current path.
- Offers current-path and all-leaf-branches Markdown/TXT projections.
- Checks ZIP CRC, locates session JSON records, validates referenced attachment paths against non-empty archive members and warns about missing attachments.
- Handles certain repackaged ZIP layouts and filename encoding variants.

Important limitations and assumptions:

- If the active pointer is invalid or absent, the implementation falls back to a leaf. That is a convenience behaviour, not an acceptable silent importer rule: an invalid active pointer must be reported as unsupported or unresolved.
- Cycle handling cuts a parent reference and continues; missing or non-visible parents can be normalised to root-like relationships. These repairs must not silently replace source-native topology.
- The Markdown projection recognises REQUEST, RESPONSE, TEMPLATE_RESPONSE, THINK and FILE. Other typed fragments are not preserved as typed records in that projection.
- Attachment checking reports missing referenced paths, but the inspected code does not establish a complete duplicate/unreferenced-payload audit.
- The tool's classic-format support is outside this OE's scope and must not pull classic parsing into the v3+ implementation.

No candidate tests were run. A test suite was not located in this inspection pass.

### 2. selsie/DeepSeek-Chat-Archive-Migrator

Source inspected: `build_gemini_import.py` and `export_individual_chats.py`; README inspected.

Observed affordances:

- Normalises message IDs and validates basic message-record shape.
- Traverses the parent graph iteratively, avoiding recursive traversal depth limits.
- Builds a target mapping with parent and child links and resolves `current_message_id` to a target `current_node`.
- Retains off-path nodes in the generated mapping rather than exporting only the selected path.
- Checks attachment paths remain within the export root; stages copies and reports missing/copy-failed attachments.
- Uses staged output and best-effort rollback protections.

Important limitations and assumptions:

- The traversal sorts roots and siblings by timestamp and ID. This is a derived chronological order, not preservation of source-array order.
- The target mapping retains parent/child relationships, but message fragments are flattened into text. THINK is rendered as a `<thought>` block; FILE references become textual links. Typed READ_LINK, TOOL_SEARCH, CONTENT_RISK and unknown fragment payloads are not preserved as source-native typed records.
- Empty or unrenderable messages may be omitted from the target mapping; parent resolution then climbs to a valid ancestor or root.
- Attachment bytes are copied to a separate output directory; the generated import ZIP contains `conversations.json`, not the attachment payloads.
- The optional handover anchor adds new messages to the imported conversation. This is an explicit transformation, not faithful source preservation.

No candidate tests were run. Test paths checked in this inspection pass were not found.

### 3. AndVoido/dsh-deepseek-exporter

Source inspected: `lib/export-core.js`, `lib/index.js` and `package.json`; README inspected.

This is a DSH-session exporter that writes DeepSeek v3 ZIPs, not a DeepSeek-v3 importer.

Observed affordances:

- Writes the v3 manifest, session index and per-session JSON layout.
- Writes FILE fragments and image payloads where source bytes can be recovered.
- Emits TOOL_SEARCH and TOOL_OPEN for supported web tools; other tool calls are represented as text.
- Reports missing images, dropped replies and other export outcomes.
- Streams ZIP entries to avoid holding the entire archive in memory.

Important limitations and assumptions:

- The source DSH event model is converted into a sequential USER/ASSISTANT chain: each emitted message points to the immediately preceding message, and `current_message_id` is the final emitted message. It does not preserve branching from a branching DeepSeek source.
- Non-image files are described in FILE metadata but are not embedded; their `export_path` is null.
- FILE fragments are emitted before other fragments in a message, so original interleaving of file and text/tool blocks is not preserved by this conversion.
- Tool filtering is an explicit export option and can omit tool calls.
- Its source event model and output purpose differ from the DeepSeek import problem; it is useful for understanding v3 writer expectations, not as an importer template.

No candidate tests were run. Test files were not located in this inspection pass.

### 4. Tsunamistr/deepseek-viewer

README inspected. It is a classic `conversations.json` mapping-tree viewer and Markdown exporter. It is not a v3+ importer candidate under the current compatibility decision. No classic-format investigation is reopened.

## G. Implications retained for later boundary work

These observations do not yet define an importer schema. They reinforce the need to keep distinct:

1. Original export bytes and archive-member identity.
2. Source-native session and message records.
3. Source-native parent references and the active-message pointer.
4. Original message-array order and derived graph traversal order.
5. Ordered typed fragments and their complete payloads.
6. Attachment references and actual archived bytes.
7. Normalised reconstruction records.
8. Human-readable Markdown/Obsidian projections.
9. Import transformations, inferred repairs, omissions and unsupported structures.

The source-native record must remain recoverable even when a projection is linearised. Invalid pointers, cycles, missing parents, unknown fragment types and unavailable payloads require explicit reports; do not silently repair or discard them.

Version detection must remain explicit. v3 is the initial target; classic is out of scope; a future v4 requires an actual specimen and a new compatibility assessment. Unknown versions must never be interpreted silently as v3.

## H. Skills and provenance

The repository's `skills/README.md` defines local, adapted, external and candidate skill provenance categories. No individual local `SKILL.md` was found through repository code search in this pass. No skill was copied or adopted. External implementation repositories remain references with their own authority and lifecycle.

## I. Next bounded actions

1. Obtain the original DeepSeek export ZIP and perform the archive/member/attachment/hash audit. This is the only current operator-dependent blocker.
2. Continue source and test inspection of the v3-capable references, recording exact test coverage and omissions; do not run or import their code into this repository merely because it is available.
3. Reconcile candidate findings against the actual ZIP and session specimens.
4. Only then derive the minimal v3 source adapter and preserved reconstruction boundary.
5. Build a reversible Obsidian pilot against the actual export, with explicit preserved/transformed/inferred/omitted/unsupported reporting and tests for re-import, idempotence and recovery.

No importer has been implemented. No candidate has been adopted. No test or import validation is claimed.
