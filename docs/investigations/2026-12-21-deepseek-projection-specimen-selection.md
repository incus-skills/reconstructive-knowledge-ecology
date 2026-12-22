# DeepSeek projection specimen selection — provisional test record

## Status

- Status: primary specimen remains available for operational-affordance and reconstructability assessment; source-relative validation of the selected 13 messages and 14 fragments was completed in the resumed session. The adapter's real-archive bundle test proves transient bundle creation; no retained bundle instance is a prerequisite.
- Investigation: OI-01 projection specimen as an experimental terrain within the wider operational-affordance/contract investigation.
- The purpose is not to produce a DeepSeek-to-Markdown converter. Markdown is one target perturbation used to expose target-specific constraints and target-independent operational requirements.


- Status: corrected specimen selection; local projection draft and source-relative locator validation completed; existing portable-bundle byte inspection remains pending.
- Investigation: OI-01 projection fidelity.
- Source: retained DeepSeek v3 export `deepseek_data-2026-11-25.zip`.
- Archive SHA-256: `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df`.
- Inspection performed against the Library ZIP materialized for read-only programmatic inspection.
- No source archive or session record was modified.

## Primary specimen: Docker Meta-stack

- Session ID: `fd900b12-c0ae-4bd4-9155-cdc3fb1faa08`.
- Message count: 858.
- `current_message_id`: 858.
- Three multi-child parents: 144 (six USER children), 164 (two USER children), and 300 (two USER children).
- The session contains REQUEST, RESPONSE, READ_LINK, CONTENT_RISK and TOOL_SEARCH fragments.
- No INCOMPLETE message occurs in this session.
- The active path contains 662 messages; 196 connected messages remain off-path alternatives.

This is the primary projection specimen because it is the already-inspected, 858-message evidence base for reconstructing branching semantics. Parents 144 and 164 are prompt-editing/reframing cases supported by their surrounding records. Parent 300 is different: its children are divergent continuations with apparent topic shifts, and their semantic relationship to the immediate parent response is weak or unresolved. The source-native parent/child graph must be preserved; all semantic classifications remain provisional interpretations, not provider-native fields. See [adapter output and locator inspection](2026-12-21-deepseek-adapter-output-and-locator-inspection.md).

## Secondary edge-case specimen: 540-message session

- Session ID: `57fc2195-285e-47fa-8625-75f34431d72c`.
- Session title in the export: `Tree Reconstruction Lab`.
- Message count: 540.
- `current_message_id`: 542.
- Two multi-child parents: 378 (ASSISTANT): USER children 379 and 385; 482 (ASSISTANT): USER children 483 and 485.
- Message 250 is an ASSISTANT record with status `INCOMPLETE`.
- Observed fragment types include REQUEST, RESPONSE, TOOL_SEARCH, READ_LINK and CONTENT_RISK.

This session is retained only as a secondary provider-export edge case for testing branch alternatives and preservation of an INCOMPLETE status. Its topical content and any separate Tree Reconstruction Lab repository are outside the scope of this importer investigation. Do not use its subject matter to direct the architecture or amend another project.

## Direct observations versus interpretation

Direct observations include session and message identifiers, parent references, roles, statuses, timestamps, fragment arrays and their order, and the current-message pointer.

A multi-child parent establishes a source graph branch point. It does not, by itself, establish the user's motivation or semantic category of the branch. Semantic labels require a separately recorded interpretation based on surrounding records.

The INCOMPLETE status on message 250 is source evidence and must remain visible when that secondary specimen is used. It must not be silently treated as a complete assistant response or discarded as malformed.

## Projection experiment boundary

The first projection should use the Docker Meta-stack specimen and remain small and source-addressable. It should include:

1. A selected active-path segment around each of the three branch points and all corresponding USER alternatives.
2. The exact parent/child relationships and source-array positions for those records.
3. Ordered fragment type and position information for selected records.
4. Explicit distinction between source-array order, parent/child traversal and the active path selected by `current_message_id`.
5. Locators back to exact session, message and fragment positions.
6. An explicit disclosure that this primary specimen contains no INCOMPLETE message; INCOMPLETE handling is exercised separately against the secondary specimen.

The Markdown rendering is a presentation surface, not the source authority. Any navigation links introduced for readability must be labelled as projection-created navigation rather than source-native relationships.

A separate disclosure/lineage record must report preserved, transformed, inferred, omitted and unsupported material. Its format remains open until the specimen reveals the necessary fields.

## Acceptance questions

### Mechanical projection fidelity

- Can every rendered item be resolved to an exact source record and fragment position?
- Are source order, branch ancestry, active/off-path distinction and fragment ordering retained or explicitly disclosed?
- Are source-native relationships distinguished from projection-created navigation?
- Does repeated generation from fixed inputs produce the same logical output and stable bytes?
- Can target re-import, conflict handling and recovery be tested without mutating the source bundle?

### Reconstructive usefulness

- Can an independent observer identify the selected path and its alternatives?
- Can the observer distinguish source evidence from interpretation?
- Can the observer identify what was omitted, why it was omitted and where to retrieve it?
- Can the observer continue, challenge or redirect the inquiry without mistaking the projection for a complete account?

Passing the mechanical questions does not establish reconstructive usefulness.

## Remaining work

- The source-relative projection/lineage check now passes for 13 messages and 14 fragments against the mounted Docker Meta-stack session JSON. The refreshed Markdown/lineage working copies have corrected provenance and recorded hashes; the original Library artifacts were not mutated.
- The importer implementation and real-archive test establish transient portable-bundle creation; no retained bundle instance is evidenced. Do not treat bundle-byte inspection as a prerequisite to the projection pilot.
- Test deterministic regeneration and target-side idempotence/recovery. The current manually authored projection has no committed renderer/generator, so a byte-determinism claim must wait until a reproducible generation procedure exists; do not substitute a same-file hash check for regeneration.
- Conduct an independent observer assessment.
- Revise the provisional projection contract where the specimen exposes underspecification.

## 2026-12-22 operational task assessment

The existing Library artifacts were inspected directly. Current `branching-specimen.md`: 51,038 bytes, SHA-256 `3e73507fbae1e621231595acf222bfa92a2b1a9fda1bfc4855fd511371f913ca`. Current named `lineage.json`: 13,527 bytes, SHA-256 `c96a2bb603b08aaab677853a8d356c8de570bd99066c9a71f9b5eb187c37db6b`. Source JSON: 3,045,152 bytes, SHA-256 `94b453b2c754c204ad3cb634939dac161d18c3af04451d67af6fe71dff96fc09`. All 13 message locators/parent IDs/source-array positions and all 14 fragment digests resolve. Older duplicate `lineage(1).json` is 13,413 bytes and was not treated as current.

- Parent 144: six alternatives and active child 157 visible; assistant descendants 146, 150, 152, 154, 156, 158 absent.
- Parent 164: alternatives 165/167 visible, 167 active; assistant descendants 166/168 absent.
- Parent 300: RESPONSE rendered, TOOL_SEARCH 300/0 omitted but source-locatable; children 301/483 have weak/unresolved semantic continuity with parent's `apache2-utils` response; descendants 302/484 absent.
- Siblings are discoverable, but general lateral relations are not. Analyst observer position/task/context/evidence for semantic labels is not lineage-bound.

The projection is a useful branch-discovery/source-location surface with verified selected-record integrity, not sufficient context for tasks depending on branch outcomes, omitted tool evidence or wider lateral relations. See [the operational-affordance and contract analysis](2026-12-22-operational-affordance-and-contract-analysis.md). Next OI-01 action: independent-observer assessment of existing projection/sidecar, not another projection. Test one branch continuation and one lateral relationship outside parent/child ancestry.
