# Project state

## Identity

- Project: Reconstructive Knowledge Ecology.
- Repository: incus-skills/reconstructive-knowledge-ecology.
- Type: Operational Ecology.
- State: initial establishment complete; candidate, source identity and interface-boundary investigations recorded; architecture and component selection remain under investigation.

## External anchor

Investigate and develop a design ecology whose component affordances, interfaces, relationships and contracts enable the collection and ingestion of information and its representation and reconstruction as a distinct information ecology, sufficiently preserving load-bearing structure and cognitive trajectory for continued AI inference. This is a working formulation; its adequacy remains open.

## Recursive distinction

- **OE₁ — design ecology:** design resides in interfaces, relationships and contracts; participating components provide affordances.
- **OE₂ — information ecology:** arises through OE₁'s operation and has its own state-space topology, load-bearing structure and cognitive trajectory.
- OE₁'s component operation provides affordances for representing and reconstructing OE₂. They are recursively related, not identical.

## Candidates

Obsidian, LLM Wiki, Hermes and a harness memory plugin remain candidates. A reconstruction foundation is recorded as a capability area under investigation, not yet a named component.

A prior project working formulation treats the generic harness memory candidate as retrievable context and operational agent memory for Hermes, distinct from Wiki knowledge and not a complete historical archive. It should not become authoritative storage for OE source evidence. No specific provider was previously identified.

Source-level investigations have examined:
- Obsidian's local Markdown vault and file/plugin APIs, including hidden-folder and deletion behaviour.
- LLM Wiki's raw-source, source-summary, generated-wiki and schema layers, including filename-derived identity, page-level source dependencies and cleanup behaviour.
- Hermes's agent/tool execution environment and memory-provider extension contract.
- Holographic as one independent Hermes memory-provider sample, not a selected provider.
- A preliminary comparison of seven Hermes memory-provider catalogue entries, including deeper source-reference inspection of OpenViking and CortexLayer.
- Git/Git LFS as potential persistence/versioning affordances, not selected components.

The following provisional records are maintained:
- [Agent-context requirements](docs/investigations/2026-12-16-agent-context-requirements.md)
- [Source-to-context lineage hypothesis](docs/investigations/2026-12-16-source-to-context-lineage-hypothesis.md)
- [Source identity/acquisition record hypothesis](docs/investigations/2026-12-16-source-identity-record-hypothesis.md)
- [Source persistence surfaces](docs/investigations/2026-12-16-source-persistence-surfaces.md)
- [Source authority and mutation boundaries](docs/investigations/2026-12-16-source-authority-mutation-boundaries.md)

These are investigations and hypotheses, not adopted schemas or interface contracts. No candidate has been installed or integrated.

## Submodule position

No submodules have been admitted. Hermes's provider ecosystem uses independently maintained plugin repositories pinned through its own human-reviewed catalogue. This is evidence that a provider can be external to the harness; it is not, by itself, a reason to vendor it as an OE submodule. See [submodule admission](docs/components/submodule-admission.md).

## Methodological anchors

- Operational Ecology definitions and documentation/ingress: https://github.com/incus-skills/operational-method-ecology
- Interface contracts and subsidiarity: https://github.com/incus-skills/open-baffle-lab/blob/main/docs/interface-contracts-and-subsidiarity.md
- MFHIS: https://github.com/incus-skills/MFHIS
- Canonical Diagram Policy: https://github.com/incus-skills/skills-development/tree/master/diagram-policy

These are reference terrains, not templates to copy mechanically. Preserve provenance and distinguish source definitions from this OE's applications.

## Current operator decision

Before specifying source mutation permissions or implementing a source registry, the project requires an operator decision on whether captured source revisions are immutable after acquisition. See the latest continuation trace.

## Continuation

- Continuation ingress: [docs/continuation/README.md](docs/continuation/README.md)
- Latest trace: [2026-12-16 candidate affordance reconnaissance](docs/continuation/2026-12-16-candidate-affordance-reconnaissance.md)
- Next bounded action: confirm the captured-source immutability rule, then refine the source authority/mutation contract.


## Historical LLM Wiki perturbations

Two prior proposals from the Library folder `/llmwiki` have been registered as independent source perturbations, not as a sequential revision chain:
- [PERT-LLMWIKI-01](sources/perturbations/2026-12-16/MFHIS_llmwiki.md)
- [PERT-LLMWIKI-02](sources/perturbations/2026-12-16/MFHIS_llmwiki2.md)
- [Comparative perturbation reconstruction](docs/investigations/2026-12-16-prior-llmwiki-proposals-as-independent-perturbations.md)

Their distinct conceptual placements and tensions are preserved. In particular, neither proposal's use of “OE” replaces the current OE₁ design ecology / OE₂ information ecology distinction. EOP remains unresolved; the source immutability policy remains an operator decision.


## Interface perturbation work

The two prior LLM Wiki proposals have been translated into an [interface perturbation matrix](docs/investigations/2026-12-16-interface-perturbation-matrix.md). The first bounded interface investigation, [acquisition and evidence boundary](docs/investigations/2026-12-16-acquisition-evidence-interface-boundary.md), reconstructs candidate affordances and candidate information to expose without selecting an owner, storage substrate or mutation policy.

The next investigative boundary is transformation from captured source representations to extracted evidence segments. The captured-source immutability decision remains open and is not required to investigate what transformation provenance and source-relative location must be exposed.


## Transformation boundary and pilot position

The [transformation/evidence-segmentation boundary](docs/investigations/2026-12-16-transformation-evidence-segmentation-boundary.md) has been reconstructed from current candidate source evidence. LLM Wiki's inspected ingest path creates a source summary and contextual keyword query; it does not establish source-relative evidence segmentation. Its smart-ingest workflow adds LLM-generated synthesis, which must remain distinct from source extraction.

The two historical proposals now form a [Markdown evidence-segmentation pilot](docs/investigations/2026-12-16-markdown-evidence-segmentation-pilot.md), with revision-bound section locators. This does not test branching or other structurally distinct source formats. The next step requires selecting an actual second-format artifact; no branching conversation export is currently registered in this investigation.


## Alternative approach reconnaissance — 2026-12-17

A preliminary GitHub survey has examined alternative LLM-Wiki/Obsidian/Hermes architectures and skills as design perturbations, not templates. The [alternative knowledge-ecology investigation](docs/investigations/2026-12-17-alternative-knowledge-ecology-approaches.md) records r0b0tlab LLM Wiki Brain, claude-obsidian and its Hermes port, hlonety's agent-neutral skill, dsh-obsidian-second-brain and ace-wiki. The investigation extracts candidate interface concerns around evidence/derived representations, transaction-mediated mutation, provenance ledgers, portable capability adapters, retrieval/evaluation, propagation and human governance. No graph ontology, LLM-Wiki pattern, component, schema or source-mutation policy has been selected. The captured-source immutability decision remains open.

The current design investigation must treat component affordances as a substrate for OE₁ interface and contract design. Graphs, Markdown wikis, indexes, context packets, ledgers and agent skills are possible representations or mechanisms with different roles and authority; none defines OE₂ by default.

## Current continuation

- [Alternative knowledge-ecology approaches as interface-design perturbations](docs/investigations/2026-12-17-alternative-knowledge-ecology-approaches.md)
- Next bounded action: compare the inspected approaches at the interface/contract level, then deepen selected mechanisms against their source code and tests. Do not let this work silently resolve captured-source immutability.
