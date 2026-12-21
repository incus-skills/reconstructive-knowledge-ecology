# Continuation — source terrains, reconstruction methods and intermediary architecture

## Observer position

The work had been moving between three source terrains, their reconstruction methods, the shared structural-chunking capability, an intermediary representation, projection and the eventual DSH-free runtime. This created a risk that a source-specific representation or target renderer would accidentally define the architecture.

The governing clarification is that **heterogeneous source terrains retain their own native structures and reconstruction methods; shared capabilities do not require a shared source ontology**.

## Repository ingress

The active repository was checked before editing:

- Repository: `incus-skills/reconstructive-knowledge-ecology`
- Branch: `investigation/candidate-affordance-reconnaissance`
- Ingress HEAD: `7a828cbb1c29b1fa7f8061849b854f8ff6faac48`
- Main at ingress: `37986b6403ababe5b63a28e3464c209cc6153986`
- Ahead/behind at ingress: 229 / 20
- Merge base: `bb9bd852bdfd65adb37d7daf26473ad3a68c28cb`

The branch remains divergent. No merge or rebase was performed.

The two skills were inspected in `incus-skills/skills-development`:

- `session-thread-mining/SKILL.md`, blob `66b02dd870a9c8d73e7b39d386aba60791a41d96`, version 1.3.2.
- `cross-terrain-structural-chunking/SKILL.md`, blob `abc6de31408394f2ee33ac467dc04c2131a567ac`.

No edits were made to the skills-development repository.

## What the existing skills already establish

Session Thread Mining explicitly delegates reusable structural chunking to Cross-Terrain Structural Chunking while retaining conversation-specific parsing/application, observation points, traversal, reconstructive and intentional observer positions, A–B–C relationships and import/inference concerns.

Cross-Terrain Structural Chunking explicitly separates source units, reconstructed structure and analytical chunks. It does not prescribe a universal chunk size, schema, extraction algorithm or terrain-specific strategy. It states that source-specific extraction rules and schemas remain in the relevant terrain's skill, adapter or investigation record. Reuse requires renewed observation in each terrain.

The relationship is therefore already present in the skills. The missing clarification was how those skills relate to provider-native adapters, the common preservation envelope, inquiry/context construction, projection and the eventual runtime.

## Architectural clarification recorded

Created [source terrains, reconstruction methods and intermediary architecture](../investigations/2026-12-21-source-terrains-reconstruction-and-intermediary-architecture.md).

The record distinguishes:

1. Source terrain and acquisition.
2. Source adaptation and preservation.
3. Structural reconstruction.
4. Analytical selection and inquiry construction.
5. Projection and operation for a particular consumer.

It makes these boundaries explicit:

- CTSC is a shared investigative capability, not an intermediary format or universal parser.
- Session Thread Mining is a conversation-specific method applying that capability.
- Scientific-paper reconstruction must establish documentary/argument-specific structures from actual specimens; CTSC does not supply a paper parser.
- Provider-native adapters preserve and validate provider serialization before any further conversation analysis.
- A common preservation envelope may carry source identity, revision, acquisition provenance, adapter identity and source-relative locators without imposing one source graph.
- Terrain-specific source and reconstructed structures remain separately typed and addressable.
- Analytical chunks, inquiry contexts and target projections are different operations.
- The DSH-free runtime is an OE₁ orchestration capability, not the envelope, intermediary representation or OE₂ itself.

A Mermaid relationship hypothesis is included, explicitly not an adopted component diagram.

## Specimen and projection disposition

The 858-message Docker Meta-stack session is the primary branching specimen for OI-01 projection. The 540-message session titled “Tree Reconstruction Lab” is retained only as a secondary provider-export edge case for its INCOMPLETE record and two branch points. Its topic and separate repository are outside scope.

The Markdown projection experiment now resumes as a bounded OI-01 pilot. It consumes the preserved DeepSeek source and separately reconstructed provider-native structure; it does not collapse either into analytical chunks or an inquiry context. Test the two independent criteria:

- mechanical fidelity and disclosure of the projection;
- whether an independent observer can use it to continue inquiry, recover alternatives and identify unresolved questions.

No Obsidian architecture, universal intermediary schema, graph ontology, runtime package or new component split was selected.

## Repository records updated

- [Adaptive investigation register](../investigations/2026-12-17-outstanding-investigations.md): OI-01 projection is the immediate next operation; OI-02 resumes after its evidence is available.
- [PROGRESS.md](../../PROGRESS.md): records the clarification and deferred projection experiment.
- [PROJECT-STATE.md](../../PROJECT-STATE.md): records the source-terrain/reconstruction boundary.
- [README.md](../../README.md): links the architectural clarification.
- [Continuation index](README.md): indexes this trace and the investigation.

The source adapter, source archive and existing skill documents were not changed.

## Architectural correction carried forward

This clarification is extended by [comparative capability matrix and reconstruction lineage](../investigations/2026-12-21-comparative-capability-matrix-and-reconstruction-lineage.md). The envelope must reference multiple reconstructions per source/revision, and reconstruction history must be preserved independently from source, observer interpretation, inquiry context and projection history. OI-02 now begins with empirical capability comparison rather than interface definition. See the new continuation record for the updated sequence and evidence boundaries.

## Next bounded actions

1. Review the clarification against the current Session Thread Mining and CTSC skill text; amend this repository's architecture record if it misstates their boundary, but do not rewrite the skills by assumption.
2. Complete the Docker Meta-stack Markdown projection and disclosure/lineage sidecar; use the 540-message session only as a secondary INCOMPLETE-status test.
3. Map the two independent LLM Wiki Markdown segmentation perturbations onto documentary source-relative evidence, without treating them as scientific-paper argument reconstruction.
4. Inspect an actual scientific paper and formulate a bounded reconstruction question spanning more than one convenient paragraph or section.
5. Inspect an actual ChatGPT export when available, preserving its own serialization rather than assuming DeepSeek equivalence.
6. Compare the terrains to identify truly shared envelope and lineage capabilities, while keeping their structural semantics distinct.
7. After OI-01, resume cross-terrain comparison and derive the DSH-free runtime boundary only from recurring capabilities and counterexamples.

No operator input is currently required. Do not implement a universal intermediary schema or runtime during this investigation.
