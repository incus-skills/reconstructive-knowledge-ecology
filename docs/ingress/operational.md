# Operational ingress

## Current position

The initial repository foundation and several source-level investigations are established. The current observer is reconstructing source identity, persistence and mutation authority before specifying the source acquisition interface or selecting a persistence substrate.

## External anchor

Investigate and develop a design ecology whose component affordances, interfaces, relationships and contracts enable collection and ingestion of information and its representation and reconstruction as a distinct information ecology, sufficiently preserving load-bearing structure and cognitive trajectory for continued AI inference.

## Observer position

The present observer is reconstructing candidate affordances, source-defined behaviours and authority boundaries. No candidate is an approved part of the OE architecture. Documentary claims are not treated as evidence of an installed or tested OE configuration.

## Current reconstruction

OE₁ is the design ecology. OE₂ is the information ecology arising through OE₁'s operation. Design resides in interfaces, relationships and contracts; components provide affordances. Their operation affords representation and reconstruction of OE₂.

The source investigations show that:
- Obsidian affords local file editing and plugin-mediated access, but a vault does not itself establish immutable source revisions.
- LLM Wiki provides raw-source collection and derived knowledge pages, but uses basename-derived summary paths and page-level source dependencies.
- Git provides content-addressed file objects and commit snapshots for tracked files; Git LFS places large-file content outside the Git object database.
- The source/context relationship requires identities independent of mutable paths and provider-local IDs.
- The memory-provider role remains a non-authoritative operational context mechanism, not a source archive.

See [source identity/acquisition hypothesis](../investigations/2026-12-16-source-identity-record-hypothesis.md), [source persistence surfaces](../investigations/2026-12-16-source-persistence-surfaces.md) and [source authority/mutation boundaries](../investigations/2026-12-16-source-authority-mutation-boundaries.md).

## Next investigative movement

A source authority/mutation model has been reconstructed, but one operator decision is necessary before refining its contract or implementing a source registry:

**Should captured source revisions be immutable after acquisition, with any changed bytes creating a new revision while the earlier captured representation remains addressable, rather than allowing in-place overwrite?**

Until that is answered, do not implement source replacement, re-ingestion or deletion policy. Continue to preserve the candidate model as provisional.

## Unresolved

- Which source classes require byte-preserving snapshots?
- What constitutes stable source identity and revision identity?
- Who may acquire, edit, re-ingest, supersede, move or delete each representation?
- What retention and deletion policy applies across Obsidian, LLM Wiki raw, Git, LFS/object storage, Wiki pages and agent memory?
- Which source persistence surface, if any, should be authoritative for acquired bytes?
- What exact provenance links must survive from source material through reconstruction, synthesis and operational context?
- Which relationships require explicit contracts, and what evidence would establish their adequacy?
- Does any candidate have an independent boundary that justifies a submodule?


## Historical perturbations now available

Two earlier LLM Wiki proposals are preserved as independent perturbations. Read [the comparative reconstruction](../investigations/2026-12-16-prior-llmwiki-proposals-as-independent-perturbations.md) and, where needed, the [first source](../../sources/perturbations/2026-12-16/MFHIS_llmwiki.md) and [second source](../../sources/perturbations/2026-12-16/MFHIS_llmwiki2.md). Do not assume the second supersedes the first. Their use of OE, Tree, EOP, LPL and loci differs and must remain provenance-qualified.

The next action is to map candidate capabilities onto OE₁ interface boundaries and OE₂ representation needs, without selecting components or importing a source ontology.


## Current interface investigation

The two prior LLM Wiki proposals are registered as independent perturbations. Their candidate capabilities are mapped in [the interface perturbation matrix](../investigations/2026-12-16-interface-perturbation-matrix.md). The acquisition/evidence boundary is documented in [the acquisition/evidence interface investigation](../investigations/2026-12-16-acquisition-evidence-interface-boundary.md).

Next bounded action: reconstruct the transformation boundary between captured source representations and extracted evidence segments, especially source-relative location, source-specific structure, transformation provenance and partial-capture limitations. This can proceed without deciding captured-source immutability or selecting a persistence component.


## Transformation and segmentation position

The [transformation/evidence-segmentation boundary](../investigations/2026-12-16-transformation-evidence-segmentation-boundary.md) records that the inspected LLM Wiki ingestion path is not a source-aware segmentation pipeline. The two prior proposals have been used for a [Markdown evidence-segmentation pilot](../investigations/2026-12-16-markdown-evidence-segmentation-pilot.md), with section locators tied to the repository blob revisions.

A second pilot should use a materially different source-native structure. A branching conversation export is a candidate, but no such artifact is currently registered in the investigated source set. Operator input is needed to identify the next actual source format/artifact; do not manufacture a branching structure from Markdown.


## Alternative approach reconnaissance — 2026-12-17

The user clarified that component affordances are a substrate for the informational OE, not a commitment to graph/node representation or default LLM-Wiki. A preliminary GitHub survey is recorded in [alternative knowledge-ecology approaches](../investigations/2026-12-17-alternative-knowledge-ecology-approaches.md). It treats existing architectures and skills as design perturbations whose direct affordances can inform OE₁ interfaces, relationships and contracts. It does not adopt their ontologies or select components.

The first sample exposes candidate patterns for layered evidence/knowledge/index representations; transaction-mediated mutation and concurrency control; separate source and claim provenance; portable capability adapters; retrieval/context evaluation; and bounded propagation with human governance. The next action is comparative interface/contract reconstruction followed by deeper implementation inspection of selected patterns. The source-format investigations remain distinct terrain concerns. The captured-source immutability decision remains open.
