# Source-to-context lineage hypothesis — 2026-12-16

## Record identity and status

- **Record type:** relationship reconstruction and interface hypothesis.
- **Status:** provisional; not an approved architecture or interface contract.
- **Observer position:** reconstruct the relationship between OE₂ source/knowledge records and the operational context supplied to an agent, independently of provider choice.
- **Basis:** candidate source investigations, provider comparisons, agent-context requirements and epistemic/provenance ingress.
- **Implementation status:** no registry, adapter, schema or diagram implemented.

## Why this relationship must be reconstructed

The source investigations expose several incompatible identities:
- LLM Wiki derives source-summary identity from a filename slug and records a relative source path, not a demonstrated content-addressed source revision.
- Holographic uses provider-local fact and version IDs and operational origin metadata, but no native OE source-document ID was identified.
- OpenViking uses scoped resource URIs and can attach them to memory metadata, but a resource URI is not a demonstrated immutable content revision.
- CortexLayer uses backend page IDs, but its Hermes adapter returns text/snippets without page identifiers in ordinary recall.

These identities cannot be treated as interchangeable. A provider-local memory ID does not identify the source artifact from which the memory was derived. A path or URI does not necessarily identify the bytes or revision that were read. A generated summary page does not replace the source artifact.

## Distinct records and transformations

The following is a **candidate relationship sequence**, not a prescribed implementation:

| Layer | Record being identified | What it represents | Required lineage to preserve |
|---|---|---|---|
| 1. Source acquisition | Source artifact and acquisition event | The material obtained from an external source or human contributor | Original locator, acquisition time/conditions, content identity/revision, media type, custody and source authority |
| 2. Source reconstruction | Reconstructed structure | Parsed, extracted or reconstructed structure derived from a source revision | Source revision(s), transformation identity/version, parameters and resulting artifact identities |
| 3. Knowledge synthesis | Knowledge record and revision | Human-authored or agent-synthesised interpretation, relation or summary | Evidence references, contributing reconstructions, authorship/agent, epistemic status, revision and transformations |
| 4. Context projection | Operational context item and revision | A selected representation made available to an agent | Source/knowledge record references, context class, projection operation, provenance, validity and scope |
| 5. Context retrieval | Retrieval event and emitted items | What the provider selected and the harness made available during a turn | Provider and version, context item identities/versions, observer scope, session/turn and retrieval time |
| 6. Agent action/feedback | Operational event or reported outcome | An action, correction or outcome following context use | Referenced retrieval event, actor, action/outcome type and whether the outcome is an agent report or human-confirmed |

A later layer must not overwrite the identity or authority of an earlier layer. A context projection is a derived representation, not a new source artifact.

## Candidate identity semantics

### Source artifact

A source identity should not depend solely on a filename, title or mutable path. A candidate model is:

- stable `source_id` for the logical source record;
- `source_revision_id` for a specific acquired representation, ideally backed by a content digest or immutable upstream revision;
- original locator/path and observed metadata;
- acquisition event and conditions;
- source authority and access constraints.

A source may change while retaining its logical identity; each materially distinct acquired representation should remain distinguishable. A moved path should not silently create a new source identity if the source is known to be the same, and a same-named file should not silently be treated as the same source.

This is a proposed requirement, not a claim that the current LLM Wiki implementation provides it.

### Reconstructed structure

A reconstruction record should identify:
- the source revision(s) it derives from;
- the transformation or parser and its version;
- relevant configuration/parameters;
- output artifact identity and revision;
- any uncertainty or unresolved structure.

Reconstruction and interpretation remain separate. A parsed table, OCR transcription or extracted hierarchy is not itself an interpretation of what the source means.

### Knowledge record

A knowledge record should retain:
- its own stable identity and revision;
- the source/reconstruction references supporting it;
- whether it is human-authored, source-derived, synthesised or agent-inferred;
- the transformation or editorial operation that produced it;
- any human confirmation or correction as a separate event.

A Wiki page may aggregate multiple sources and may contain synthesis not directly present in any one source. Its source list should not be treated as proof that every sentence is supported by every listed source.

### Context item

A context item should retain:
- its provider-local identity and version;
- an OE-owned context identity or mapping;
- its content class and epistemic status;
- references to the knowledge record and, where required, the underlying source revision;
- the projection/extraction operation;
- validity/recorded time and retrieval scope;
- state such as current, superseded, stale, unresolvable or forgotten.

If the provider cannot carry this information natively, an OE-owned adapter or mapping record may be needed. The provider's own identifier should remain visible as provider-local identity rather than being misrepresented as a global source ID.

### Retrieval event

A retrieval event should distinguish:
- what the provider found;
- what the harness actually injected into the model context;
- what the model later reported using, if anything.

A retrieval event can establish that context was made available; it cannot establish that the model attended to it or used it. Any task outcome is a separate event and must distinguish agent report from human confirmation.

The trace should preserve observable operations and decisions, not claim to reconstruct inaccessible internal model reasoning.

## Authority relationships

The following authority allocation is a **working hypothesis** for further investigation:

- **Source environment:** authoritative for retained source artifacts and their acquisition/revision records.
- **Reconstruction environment:** authoritative for its own derived structural outputs and transformation records, not for the source bytes.
- **Knowledge environment:** authoritative for its own authored/synthesised records and revisions, with explicit source links; not a substitute for source artifacts.
- **Agent-context provider:** authoritative only for its own operational context items and provider history; non-authoritative relative to the source/knowledge environment.
- **Agent harness:** authoritative for execution lifecycle and the record of what context it exposed, not for the truth of the context content.

This is not a claim that these roles must map one-to-one to Obsidian, LLM Wiki, Hermes or any selected provider.

## Source-change and deletion states

A relationship should distinguish at least:

- **Current:** source/knowledge revision still resolves.
- **Superseded:** a newer revision exists; the earlier revision remains identifiable.
- **Stale:** the context projection has not been refreshed against a newer source/knowledge revision.
- **Unavailable:** the referenced record cannot currently be retrieved.
- **Deleted:** the source or knowledge record was explicitly removed under its own authority.
- **Unresolvable:** the reference no longer identifies a known record/revision.

A source update should not silently mutate an existing context item into the new meaning. It should either create a new context revision or mark the existing projection stale until explicitly refreshed.

Deletion of a source and deletion of a context item are separate operations. The contract must state whether deletion should:
- remove the context item;
- retain the context item with a tombstoned/unavailable source reference;
- or require a human decision.

No provider's local `forget` operation can be assumed to propagate to all other stores, session logs or backups.

## Candidate interface relationships

These relationships may later be formalised:

1. **Source acquisition → source record:** creates or updates a source identity and immutable revision record.
2. **Source record → reconstruction:** binds a derived structure to exact source revision(s) and transformation metadata.
3. **Reconstruction → knowledge synthesis:** preserves evidence links and epistemic status as interpretation/synthesis is added.
4. **Knowledge record → context projection:** selects a bounded context item while retaining source/knowledge references and authority labels.
5. **Context provider → Hermes:** returns selected context with its identity, version, provenance and scope; Hermes makes availability visible to the executing agent.
6. **Agent feedback → source/knowledge/context:** routes correction or confirmation to the appropriate record owner without conflating agent reports with human evidence.

No one candidate has been shown to implement all these relationships. OE-specific mapping and verification may be required.

## Implications for current candidates

- **LLM Wiki:** its source summaries and generated pages provide useful intermediate records, but the inspected implementation's basename-derived summary identity and missing content-hash evidence leave source revision identity unresolved.
- **Obsidian:** its Markdown vault provides human-readable files and plugin/file operations, but no OE source identity or revision contract has been established.
- **Holographic:** its fact/version identity and origin metadata are useful for operational memory history; they do not identify an external source revision.
- **OpenViking:** resource URIs and memory references are useful locators, but revision identity and deletion propagation remain unresolved.
- **CortexLayer:** page IDs exist in its backend integration, but ordinary Hermes recall returns text/snippets without those IDs; the plugin is hosted-only at the inspected pin.
- **Hermes:** supplies the execution and provider lifecycle; it does not define the OE's source/knowledge lineage semantics.

## Unresolved questions

- Which source classes and acquisition conditions require immutable content snapshots?
- Is a content digest sufficient for source revision identity, or must upstream revision IDs and acquisition metadata also be preserved?
- What granularity is required for links from knowledge pages to source material: page-level, section-level, claim-level or a combination?
- How should contradictions and synthesis across multiple sources be represented?
- Which context items must resolve to a source/knowledge record, and which may be explicitly marked as operational or agent-inferred?
- What source-change and deletion policies are required?
- Which component owns the source-reference registry, if one is needed?
- How much retrieval history is required to preserve an observable cognitive trajectory without asserting access to hidden model state?

## Next bounded action

Inspect the current LLM Wiki source-summary and derived-page structures against this relationship hypothesis. Determine the smallest source/revision/provenance extension or OE-owned mapping that would be required to prevent basename collisions and preserve traceability through synthesis. Do not edit LLM Wiki or approve an adapter contract until the required identity model is independently established.


## Source persistence and mutation boundary

The comparison of Obsidian, LLM Wiki raw storage and Git/Git LFS is recorded in [Source persistence surfaces](2026-12-16-source-persistence-surfaces.md). The candidate authority and mutation model is recorded in [Source authority and mutation boundaries](2026-12-16-source-authority-mutation-boundaries.md).

The key unresolved policy is whether acquired source revisions remain addressable and immutable after capture, with any changed bytes creating a new revision rather than overwriting the prior representation.
