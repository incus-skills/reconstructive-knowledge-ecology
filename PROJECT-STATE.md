# Project state

## Identity

- Project: Reconstructive Knowledge Ecology.
- Repository: incus-skills/reconstructive-knowledge-ecology.
- Type: Operational Ecology.
- State: initial establishment complete; candidate and source-boundary reconnaissance recorded; current architectural position now includes topology-aware retrieval/context construction and prospective candidate assessment. Architecture and component selection remain under investigation.

## External anchor

Investigate and develop a design ecology whose component affordances, interfaces, relationships and contracts enable the collection and ingestion of information and its representation and reconstruction as a distinct information ecology, sufficiently preserving load-bearing structure and cognitive trajectory for continued AI inference. This is a working formulation; its adequacy remains open.

## Recursive distinction

- **OE₁ — design ecology:** design resides in interfaces, relationships and contracts; participating components provide affordances.
- **OE₂ — information ecology:** arises through OE₁'s operation and has its own accumulating state-space topology, load-bearing structure and cognitive trajectory.
- OE₁'s component operation provides affordances for representing and reconstructing OE₂. They are recursively related, not identical.

The collection is expected to exceed any one context window. The context budget limits a task-specific projection, not the size of the underlying ecology.

## Current reconstructive position

Search identifies one or more entry points into OE₂; a result is not assumed to be a self-sufficient context. Context is assembled from seed nodes by purpose-relative traversal:

- **Backward:** antecedents, source evidence, prior reasoning, dependencies and conditions.
- **Forward:** subsequent developments, consequences, refinements, decisions and unresolved trajectories.
- **Lateral:** related, parallel, alternative, contrasting and contradictory structures.

A fixed hop count may constrain retrieval but cannot establish reconstructive sufficiency. The assembled projection must preserve provenance and disclose material omissions, inaccessible paths and unresolved gaps. Sufficiency is assessed against the task's RSR requirements.

Candidate sources and processed structures are assessed against the existing topology for correspondence, novelty, independent convergence, contradiction, divergence, structural contribution and reconstructive value. Integration may be whole, partial, provisional or withheld at contribution level; source identity and provenance remain addressable. Similarity is not evidential agreement. The existing topology is an evaluative reference, not an unquestionable authority.

These are current architectural positions and investigation requirements, not an adopted graph ontology, schema, storage design or component decomposition.

## Candidates and prior investigations

Obsidian, LLM Wiki, Hermes and a harness memory plugin remain candidates. A reconstruction foundation is recorded as a capability area under investigation, not yet a named component.

A prior project working formulation treats the generic harness memory candidate as retrievable context and operational agent memory for Hermes, distinct from Wiki knowledge and not a complete historical archive. It should not become authoritative storage for OE source evidence. No specific provider was previously identified.

Source-level investigations have examined:
- Obsidian's local Markdown vault and file/plugin APIs, including hidden-folder and deletion behaviour.
- LLM Wiki's raw-source, source-summary, generated-wiki and schema layers, including filename-derived identity, page-level source dependencies and cleanup behaviour.
- Hermes's agent/tool execution environment and memory-provider extension contract.
- Holographic as one independent Hermes memory-provider sample, not a selected provider.
- A preliminary comparison of seven Hermes memory-provider catalogue entries, including deeper source-reference inspection of OpenViking and CortexLayer.
- Git/Git LFS as potential persistence/versioning affordances, not selected components.
- Alternative LLM-Wiki/Obsidian/Hermes architectures and skills as design perturbations, not templates.

The following provisional records are maintained:
- [DeepSeek export initial structural inventory](docs/investigations/2026-12-21-deepseek-export-initial-structural-inventory.md)
- [DeepSeek branching, fragments and format generations](docs/investigations/2026-12-21-deepseek-branching-fragments-and-format-generations.md)
- [Agent-context requirements](docs/investigations/2026-12-16-agent-context-requirements.md)
- [Source-to-context lineage hypothesis](docs/investigations/2026-12-16-source-to-context-lineage-hypothesis.md)
- [Source identity/acquisition record hypothesis](docs/investigations/2026-12-16-source-identity-record-hypothesis.md)
- [Source persistence surfaces](docs/investigations/2026-12-16-source-persistence-surfaces.md)
- [Source authority and mutation boundaries](docs/investigations/2026-12-16-source-authority-mutation-boundaries.md)
- [Alternative knowledge-ecology approaches](docs/investigations/2026-12-17-alternative-knowledge-ecology-approaches.md)

These are investigations and hypotheses, not adopted schemas or interface contracts. No candidate has been installed or integrated.

## Practical implementation threads

The project began with investigating **DeepSeek conversation export import into an Obsidian vault**. This remains outstanding and is the first practical investigation to resume. The export-level specimen has now been observed: version-3 manifest, session catalogue and per-session JSON file tree. The per-session message/event schema and archive relationship remain uninspected; do not design a parser or assert preserved message relationships until those are examined.

An **OE-owned DSH-free implementation** has not yet begun. Here DSH-free means not depending on or simply porting dsh-obsidian-second-brain. DSH remains a design perturbation, not a required runtime or canonical architecture. This is the next implementation-facing target after the DeepSeek/import boundary has been examined sufficiently to ground it.

See [the adaptive outstanding investigations register](docs/investigations/2026-12-17-outstanding-investigations.md) for priorities, dependencies, acceptance evidence and supersession rules.

## Submodule position

No submodules have been admitted. Hermes's provider ecosystem uses independently maintained plugin repositories pinned through its own human-reviewed catalogue. This is evidence that a provider can be external to the harness; it is not, by itself, a reason to vendor it as an OE submodule. See [submodule admission](docs/components/submodule-admission.md).

## Methodological anchors

- Operational Ecology definitions and documentation/ingress: https://github.com/incus-skills/operational-method-ecology
- Interface contracts and subsidiarity: https://github.com/incus-skills/open-baffle-lab/blob/main/docs/interface-contracts-and-subsidiarity.md
- MFHIS: https://github.com/incus-skills/MFHIS
- Canonical Diagram Policy: https://github.com/incus-skills/skills-development/tree/master/diagram-policy

These are reference terrains, not templates to copy mechanically. Preserve provenance and distinguish source definitions from this OE's applications.

## Unresolved operator decision

Before specifying general source mutation permissions or implementing a source registry, the project still requires an operator decision on whether captured source revisions are immutable after acquisition. Historical proposals and candidate defaults do not answer this question. Non-destructive inspection of actual exports may proceed without silently resolving it.

## Continuation

- Continuation ingress: [docs/continuation/README.md](docs/continuation/README.md)
- Latest trace: [2026-12-17 reconstructive context and investigation priorities](docs/continuation/2026-12-17-reconstructive-context-and-investigation-priorities.md)
- Live register: [outstanding investigations and adaptive priorities](docs/investigations/2026-12-17-outstanding-investigations.md)
- Next bounded action: resume the actual DeepSeek export acquisition/serialization inspection; do not invent an export specimen or design its parser before inspection.
