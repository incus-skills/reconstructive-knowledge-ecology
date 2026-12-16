# Acquisition and evidence boundary — candidate affordance reconstruction — 2026-12-16

## Record identity and status

- **Record type:** bounded candidate-interface investigation.
- **Status:** source-level affordance reconstruction and candidate contract questions; no contract approved.
- **Inputs:** current candidate reconnaissance, LLM Wiki source identity inspection, source persistence comparison, source identity hypothesis, and the two prior LLM Wiki perturbations.
- **Observer position:** reconstruct the acquisition/evidence boundary before assigning a component or storage authority.
- **Implementation status:** no adapter, source registry, archive, permission policy or runtime integration implemented.

## Boundary under examination

The acquisition/evidence boundary is where a source-bearing component makes material available to the OE and where the OE obtains a representation that can support later observation and reconstruction.

This boundary must not collapse:
- the external or human-authored source;
- the locator through which it was accessed;
- the captured representation;
- an extracted or normalized representation;
- source-relative segments;
- direct observations;
- interpretations or synthesis.

The interface contract must describe what is available and what transformation occurred. It must not pretend that all source types expose the same structure.

## Candidate affordances already evidenced

### Obsidian vault/filesystem

**Observed affordances**
- A vault is a local folder containing Markdown notes and other files.
- The Vault API exposes file operations and content access.
- The Adapter API can access hidden folders; the normal Vault API does not expose hidden folders.
- The Vault API distinguishes reading, cached reading, processing and deletion/trashing operations.

**Boundary implications**
- Obsidian can expose local file content and filesystem-level location.
- A vault path and current file contents do not establish a stable logical source identity or immutable acquired revision.
- File editing and deletion are affordances, not OE-authorised source mutation policy.
- If Obsidian opens the LLM Wiki workspace root, the hidden `.wiki/` folder is outside normal Vault API visibility; an Adapter API path or a different vault root would be required.

**Evidence status:** documentation-level. No vault or plugin was installed or tested in this OE.

### LLM Wiki raw/source-summary path

**Observed affordances at upstream commit** `32da49bf97743431a8cb3ff46e0e31c7fc629b18`:
- External files can be copied into `.wiki/raw/` using their basename.
- The source-summary page path is derived from a slug of that basename.
- The summary records a relative `source_path`, type/extension, size, dates and a short preview.
- Derived pages can refer to source-summary paths in a page-level `sources` array.
- The normal synthesis workflow leaves raw source contents untouched, while explicit re-ingestion/removal operations can affect source and derived pages.
- The inspected schema does not establish a stable source ID, immutable revision ID or content hash.
- Existing pages without a non-empty source dependency list are not automatically upgraded by the inspected `addSources` path.

**Boundary implications**
- LLM Wiki provides a useful ingestion and derived-knowledge affordance, but its application-local paths are not OE source identities.
- Basename-derived copying and summary naming create collision/overwrite risks.
- Page-level source dependencies are insufficient as claim-level or segment-level evidence lineage.
- LLM Wiki's own source-removal semantics must not become the OE's deletion policy by default.

**Evidence status:** source-code inspection only. Collision and lineage risks are inferred from implementation, not reproduced as runtime failures. Tests were not run.

### Git and Git LFS

**Observed affordances**
- Git commits reference trees and content-addressed blobs, preserving snapshots and parent relationships while objects remain retained.
- Git does not automatically record why a source was acquired, the observed locator, access authority or the observer's purpose.
- Git LFS stores pointer files in Git while large content resides in an external LFS object store; a clone without the object may expose only the pointer.

**Boundary implications**
- Git can contribute byte-level revision identity and recoverability for tracked content.
- Git commit/blob identity does not replace logical source identity or acquisition-event provenance.
- LFS availability, permissions, retention and backup behaviour are part of the evidence retrieval contract.
- Git history is a candidate revision affordance, not a selected source store.

**Evidence status:** documentary. No OE repository storage policy or LFS configuration has been implemented or tested.

### Hermes and memory providers

**Observed affordances**
- Hermes is a candidate execution harness with tool and plugin interfaces.
- Its memory-provider extension contract provides an operational context extension point.
- A provider's stored facts and retrieval references are provider-local context, not automatically original source artifacts or complete source lineage.

**Boundary implications**
- The harness may orchestrate acquisition tools and pass source references between components.
- A memory provider should not be assigned source custody or source-authority responsibilities merely because it can retain and retrieve context.
- An acquisition event and an agent-context retrieval event are different operations and should remain distinguishable.

**Evidence status:** host/provider source inspection; no runtime deployment or integration test.

## Candidate acquisition interface information

The following is a candidate information envelope for the boundary. It is not a final schema and does not assume that every source can supply every value.

| Information group | Candidate information to expose | Why it matters |
|---|---|---|
| Source reference | observed locator; canonical locator if known; upstream identifier if available | Distinguish how the source was found from OE identity |
| Source type | source class, media type, encoding, source-format/version | Determine which structure and transformations are available |
| Acquisition event | acquisition time, actor/process, method/tool/version, request scope | Preserve observer position and how the material entered |
| Capture result | full, partial, pointer-only, failed, inaccessible; explicit coverage/limitations | Avoid implying complete capture where none occurred |
| Captured representation | artifact reference, byte length, digest algorithm/value where available | Support integrity checking and later retrieval |
| Upstream revision | ETag, commit, DOI version, publication/version ID or other upstream marker where available | Preserve source-provided revision evidence without assuming it is authoritative |
| Structure exposed | turns, branches, headings, file paths, repository commits, metadata fields or other source-specific structure | Preserve affordances and limitations of each source type |
| Transformation | extraction, OCR, parsing, normalization, redaction, chunking; tool/version and input/output references | Distinguish original representation from derived artifacts |
| Segment locator | stable source-relative locator, range, turn/branch/page/heading or equivalent | Make evidence addressable without flattening source structure |
| Authority/access | known author/publisher, access mode, rights/retention restrictions, unknowns | Separate source authority from custody and technical access |
| Mutation semantics | whether operation reads, copies, overwrites, moves, deletes or changes source; collision outcome | Make component side effects visible to the OE |
| Failure semantics | errors, omissions, partial success, retry/idempotency behaviour | Prevent silent data loss or false success claims |

## Candidate evidence interface information

An extraction or segment interface should, where the source affords it:
- identify the exact captured input representation or upstream revision used;
- provide stable source-relative segment locations;
- preserve ordering, adjacency and branch/parent relationships;
- state extraction method and tool/version;
- distinguish source text from OCR, normalized text, parser output and model-generated reconstruction;
- report omitted, inaccessible or failed portions;
- return provenance references that can be attached to observations and later reconstructions;
- avoid asserting semantic support merely because a segment is linked.

The interface should allow a reconstruction to refer to one or more source segments without requiring that the source adapter understand the reconstruction's domain semantics.

## Candidate interaction sequence

This is a relationship hypothesis, not a prescribed linear workflow:

1. An acquisition-capable component exposes a source locator and its available metadata/structure.
2. An acquisition operation records the observation of that source and the capture result.
3. A retained representation or pointer is made addressable.
4. A source-format-aware extraction operation produces segments or a structured representation with provenance to its input.
5. An observation operation refers to the source segment(s) it examined and records its observer position.
6. A reconstruction operation refers to observations and exact evidence inputs, preserving interpretations and limitations separately.

The source may be partially captured, pointer-only or inaccessible. The contract must represent these outcomes without manufacturing a complete artifact.

## Interface questions raised by the two historical perturbations

- PERT-01's source-specific chunking and interactional reconstruction raise the need to preserve source order, adjacency and branching.
- PERT-02's explicit source/provenance and reconstruction layers raise the need to keep source, observation and reconstruction as different records.
- PERT-02's provenance/TLR/RSR distinction raises the need to expose provenance links without pretending they establish developmental lineage or reconstructive sufficiency.
- Both proposals raise observer position as a material part of the operation, not decorative metadata.
- Neither proposal establishes which current component should own acquisition, custody or persistence.

## Current candidate fit — provisional

| Candidate | Potential contribution to this boundary | Missing or weak affordance evidenced so far | Current disposition |
|---|---|---|---|
| Obsidian | Local file access, human-authored Markdown and plugin-mediated operations | No intrinsic immutable source revision/acquisition event; hidden-folder visibility constraint | Candidate source surface/editor; role unresolved |
| LLM Wiki | Raw-source ingestion, source summaries, derived pages, MCP operations | Basename identity/collision risk; no content hash/revision ID in inspected schema; page-level dependencies | Candidate ingestion/knowledge surface; not sufficient as sole source identity layer |
| Git/Git LFS | Content-addressed file versions, commit snapshots, tracked history | No acquisition purpose/locator/authority semantics; LFS object availability is external | Candidate revision/persistence affordance; no storage selection |
| Hermes | Tool orchestration and provider lifecycle | No source archive identity semantics established by harness alone | Candidate orchestrator, not source authority |
| Memory provider | Operational context retrieval and storage | Provider-local references and lifecycle do not establish original source custody or complete lineage | Non-authoritative context boundary |

## Decisions explicitly not made

- No component is assigned ownership of source identity.
- No source registry is specified.
- No persistence substrate is selected.
- No rule requiring all source bytes to be retained is adopted.
- No captured-source immutability policy is adopted.
- No overwrite, re-ingestion, retention or deletion authority is approved.
- No Obsidian–LLM Wiki integration is assumed.
- No claim-level provenance schema is finalised.

## Unresolved questions

- Which source classes require byte-preserving capture, and which can only be referenced?
- What upstream identifiers and revision markers are available for each source type?
- Which acquisition actor is authorised to capture or recapture a source?
- How will the system represent partial or inaccessible sources?
- What minimum source-relative locator is stable for conversation branches, dynamic web pages and mutable repositories?
- Which component, if any, can safely retain bytes while exposing a stable retrieval interface?
- How are content identity and logical source identity connected without collapsing distinct sources with identical bytes?
- What is the consistency boundary when LLM Wiki, Obsidian and Git are changed independently?

## Next bounded action

Investigate the transformation boundary between captured source representations and extracted evidence segments. Establish which candidate components can preserve source-relative location, structure, transformation metadata and limitations. Keep storage and mutation policy decisions separate.
