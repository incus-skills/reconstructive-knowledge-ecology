# DSH-free runtime boundary and source-adapter separation

## Status and purpose

- **Status:** Parallel architecture investigation opened; no general runtime, ontology or cross-source schema is selected.
- **Relationship to OI-01:** The standalone DeepSeek v3 adapter is the first tested source component and an evidence source for runtime requirements. It is not the runtime itself.
- **Non-goal:** Recreate, port or depend on `dsh-obsidian-second-brain`.
- **Observer position:** Identify the OE-owned capabilities needed to support different source terrains while preserving their own affordances and reconstructability.

## 1. Why a parallel investigation is needed

The DeepSeek v3 adapter addresses one provider-native serialization. The longer-term OE must also accommodate:

- DeepSeek and ChatGPT provider exports;
- other AI conversation formats;
- flattened transcripts;
- scientific literature and other documentary sources;
- human-authored material;
- previously reconstructed knowledge ecologies.

These sources do not share one file format or necessarily one native topology. Their commonality is not a universal parent/child graph. It is that each may contain load-bearing structure whose preservation and reconstruction can support continuing inquiry.

The first adapter must therefore not become the ontology or runtime architecture by accident.

## 2. Keep four operations distinguishable

1. **Acquisition:** capture an artifact/revision and its acquisition provenance.
2. **Source adaptation:** expose source-native records, ordering, locators, relationships, payloads and unsupported features without silently flattening them.
3. **Reconstruction:** infer or validate additional relationships from source evidence, with observer position, uncertainty and derivation retained.
4. **Projection/operation:** make selected source and reconstructed material available to a human or agent through a particular interface, context or tool.

A/B source turns and C's independent cognitive reconstruction remain distinguishable. RAG contributes textual structure; it does not by itself recover cognitive structure. A graph produced by one adapter is one source affordance, not a mandatory structure for every terrain.

## 3. Candidate adapter/runtime relationship

The following is a boundary hypothesis, not an approved schema:

- A format-specific adapter owns parsing and source-specific validation.
- It exposes the original artifact identity and a route back to the exact source bytes/records.
- It preserves source ordering and source-native locators/relationships.
- It reports recognized, opaque, absent and unsupported features separately.
- Reconstruction consumes adapter output and derives relationships without rewriting the source layer.
- Projection consumes both source and reconstructed records and remains replaceable.

A future runtime may provide shared lifecycle, provenance, testing and orchestration capabilities. It should not require every adapter to map its source into a universal conversation graph, Markdown note or agent-memory record.

The DeepSeek adapter currently demonstrates this separation locally: `read_archive` returns source records; `reconstruct_structure` derives a graph; no Obsidian or DSH dependency is present. This is a useful first perturbation, not proof that the same representation fits other source classes.

## 4. DSH-free objective

DSH remains a design perturbation. The OE-owned implementation must be independently justified from its own requirements and source evidence.

Do not inherit DSH assumptions about:
- Markdown file-per-message storage;
- Obsidian vault layout as canonical topology;
- frontmatter or wikilinks as the source identity system;
- a single agent-memory or RAG representation;
- workflow automation, synchronization or mutation authority.

Reuse of an individual mechanism remains possible only after its affordance, dependency, authority, lifecycle and provenance behaviour have been inspected and justified.

## 5. Cross-source capability questions

The next investigation should compare source terrains by what they actually preserve, not by forcing their records into a common schema prematurely:

| Terrain | Candidate native structure to inspect | Distinct reconstruction question |
|---|---|---|
| Provider-native conversation export | Message IDs, parent links, active pointer, typed fragments, tool payloads | How do branching and source-selected trajectories survive export? |
| Flattened conversation transcript | Turn sequence, speaker labels, chunk boundaries, source references | What branching/context is already lost, and what can C infer from chunk lineage? |
| Scientific literature | Sections, claims, citations, figures, methods, data and argument dependencies | Which relations are explicit and which are reconstructed from evidence? |
| Human-authored material | Document structure, edits, references, authorship and revision history | How are authorial intent and later interpretation distinguished? |
| Previously reconstructed ecology | Source lineage, observer position, inferred relations, synthesis and unresolved alternatives | How can another observer continue or challenge reconstruction without treating prior inference as raw source? |

A common runtime contract may eventually expose capability declarations and provenance hooks while leaving source-specific structures intact. That possibility remains to be tested.

## 6. Next bounded actions

1. Derive a capability comparison from the existing DeepSeek v3 adapter and the already documented flattened-transcript and scientific-literature investigations.
2. Identify which responsibilities are genuinely shared (artifact identity, source-relative locators, provenance, transformation lineage, diagnostics) and which remain terrain-specific.
3. Inspect one second structurally distinct source before proposing a common adapter interface.
4. Keep OI-01 moving toward projection only after source and graph contracts remain independently testable.
5. Establish the OE-owned runtime boundary from demonstrated cross-source needs, not by extending the DeepSeek package into a premature universal core.

No source registry, universal graph model, runtime framework, package dependency or Obsidian integration is selected by this record.


## Governing acceptance distinction

The runtime investigation is governed by the distinction: **successful ingestion preserves the source; successful reconstruction recovers its load-bearing structure; successful operation makes that structure available for continuing inquiry.** These are separate acceptance claims. The DeepSeek adapter currently tests the first two for one provider-native export. The third requires a separately evidenced runtime and projection, and cannot be inferred from successful parsing or graph validation.


## Second source-terrain pass

A first comparison between the provider-native DeepSeek v3 archive and a separately preserved Markdown documentary source is now recorded in [Cross-source affordance comparison — DeepSeek v3 and Markdown](2026-12-21-cross-source-affordance-comparison-deepseek-v3-and-markdown.md).

The Markdown specimen is `sources/perturbations/2026-12-16/MFHIS_llmwiki.md` (61,893 bytes; 1,406 lines; SHA-256 `d09702c44adcd813b826de94e1e2689ac3ee389beff7f41e54ac6ab6a7c2c730`). It exposes heading hierarchy, prose, tables, lists, fenced blocks and source-authored diagrams, but no conversation message IDs, parent links or active pointer. The existing Markdown evidence-segmentation pilot already proposes revision-bound heading/line locators. This supports a narrow shared-capability hypothesis around source identity, revision, locators, provenance and raw/derived separation, while leaving graph and document structures terrain-specific.

No ChatGPT export or scientific-paper PDF specimen was located in the scoped Library search pass. Their serialization/structure remains unexamined; no adapter assumptions are made.


## Portable ingestion extension

The DeepSeek first-source component now includes a portable source-bundle importer in addition to its reader and structural reconstruction operations. The bundle preserves the original ZIP byte-for-byte and places the derived structure in a separate, versioned JSON artifact. Same-source idempotence, conflict/no-overwrite behaviour, staging rollback and stale-stage recovery are tested. This strengthens the source-ingestion/reconstruction evidence without selecting a general runtime or projection layer.
