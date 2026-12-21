# DeepSeek projection specimen selection — provisional test record

## Status

- Status: specimen-selection and source inspection complete; projection generation not yet implemented.
- Investigation: OI-01 projection fidelity.
- Source: retained DeepSeek v3 export `deepseek_data-2026-11-25.zip`.
- Archive SHA-256: `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df`.
- Inspection performed against the Library ZIP materialized for read-only programmatic inspection.
- No source archive or session record was modified.

## Candidate specimens

### Primary: Tree Reconstruction Lab

- Session ID: `57fc2195-285e-47fa-8625-75f34431d72c`.
- Session title: `Tree Reconstruction Lab`.
- Message count: 540.
- `current_message_id`: 542.
- Two multi-child parents:
  - Parent 378 (ASSISTANT): USER children 379 and 385.
  - Parent 482 (ASSISTANT): USER children 483 and 485.
- Incomplete record: message 250 (ASSISTANT, status `INCOMPLETE`), parent 249.
- Observed fragment types in the session: REQUEST, RESPONSE, TOOL_SEARCH, READ_LINK and CONTENT_RISK.

This is the preferred first projection specimen because one source session contains branch alternatives, typed fragment events and an incomplete message. The branch semantics are not classified by the source adapter; the projection must preserve the source relationships and identify any semantic classification as a separate inference.

### Secondary: Docker Meta-stack

- Session ID: `fd900b12-c0ae-4bd4-9155-cdc3fb1faa08`.
- Message count: 858.
- `current_message_id`: 858.
- Three multi-child parents: 144 (six USER children), 164 (two USER children), and 300 (two USER children).
- The session contains REQUEST, RESPONSE, READ_LINK, CONTENT_RISK and TOOL_SEARCH fragments.
- No INCOMPLETE message occurs in this session.

Retain this as a later branch-density stress specimen. Do not combine it with Tree Reconstruction Lab merely to create one synthetic session.

## Direct observations versus interpretation

Direct observations from the source records include session identifiers, message identifiers, parent references, roles, statuses, fragment arrays and their order, and the current-message pointer.

The existence of multiple USER children under an ASSISTANT parent establishes a source graph branch point. It does not, by itself, establish the user's motivation or the semantic category of the branch. Labels such as prompt editing or regeneration require a separately recorded interpretation based on surrounding records.

The `INCOMPLETE` status on message 250 is source evidence and must remain visible. It must not be silently treated as a complete assistant response or discarded as malformed.

## Projection experiment boundary

The first projection should remain small and source-addressable. It should include:

1. A selected path segment around parent 378 and both USER alternatives.
2. A selected path segment around parent 482 and both USER alternatives.
3. The incomplete message 250 and its immediate ancestry/context.
4. Ordered fragment type and position information for selected records.
5. Explicit distinction between source-array order, parent/child traversal and the active path selected by `current_message_id`.
6. Locators back to exact session, message and fragment positions.

The Markdown rendering is a presentation surface, not the source authority. Any navigation links introduced for readability must be labelled as projection-created navigation rather than source-native relationships.

A separate disclosure/lineage record must report preserved, transformed, inferred, omitted and unsupported material. Its format remains open until the specimen reveals the necessary fields.

## Acceptance questions

### Mechanical projection fidelity

- Can every rendered item be resolved to an exact source record and fragment position?
- Are source order, branch ancestry, active/off-path distinction and incomplete status retained or explicitly disclosed?
- Are source-native relationships distinguished from projection-created navigation?
- Does repeated generation from fixed inputs produce the same logical output and stable bytes?
- Can target re-import, conflict handling and recovery be tested without mutating the source bundle?

### Reconstructive usefulness

- Can an independent observer identify the selected path and its alternatives?
- Can the observer distinguish source evidence from interpretation?
- Can the observer recover the context around the incomplete record?
- Can the observer identify what was omitted, why it was omitted and where to retrieve it?
- Can the observer continue, challenge or redirect the inquiry without mistaking the projection for a complete account?

Passing the mechanical questions does not establish reconstructive usefulness.

## Remaining work

- Inspect the adapter's public API and derived structure output against this specimen.
- Construct the minimal Markdown projection and disclosure/lineage sidecar.
- Test deterministic regeneration and target-side idempotence/recovery.
- Conduct an independent observer assessment.
- Revise the provisional projection contract where the specimen exposes underspecification.

No renderer, Obsidian integration, target layout or sidecar schema is selected by this record.
