# Project state

## Identity

- Project: Reconstructive Knowledge Ecology.
- Repository: incus-skills/reconstructive-knowledge-ecology.
- Type: Operational Ecology.
- State: initial establishment complete; candidate and interface-boundary investigations recorded; architecture and component selection remain under investigation.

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
- Obsidian's local Markdown vault and file/plugin APIs.
- LLM Wiki's raw-source, source-summary, generated-wiki and schema layers, including MCP operations and source-cleanup behaviour.
- Hermes's agent/tool execution environment and memory-provider extension contract.
- Holographic as one independent Hermes memory-provider sample, not a selected provider.
- A preliminary comparison of seven Hermes memory-provider catalogue entries.
- OpenViking resource URIs and resource-to-memory references, and CortexLayer's page-linked backend adapter and recall output.

The [agent-context requirements analysis](docs/investigations/2026-12-16-agent-context-requirements.md) records provisional criteria for content classes, provenance, source references, scope, versioning, deletion, failure visibility and host/provider separation. The [provider source-reference investigation](docs/investigations/2026-12-16-provider-source-reference-semantics.md) records the remaining reference and deletion semantics. These are candidate requirements and interface hypotheses, not adopted contracts.

No candidate has been installed or integrated. No interface contract has been approved.

## Methodological anchors

- Operational Ecology definitions and documentation/ingress: https://github.com/incus-skills/operational-method-ecology
- Interface contracts and subsidiarity: https://github.com/incus-skills/open-baffle-lab/blob/main/docs/interface-contracts-and-subsidiarity.md
- MFHIS: https://github.com/incus-skills/MFHIS
- Canonical Diagram Policy: https://github.com/incus-skills/skills-development/tree/master/diagram-policy

These are reference terrains, not templates to copy mechanically. Preserve provenance and distinguish source definitions from this OE's applications.

## Submodule position

No submodules have been admitted. Hermes's provider ecosystem uses independently maintained plugin repositories pinned through its own human-reviewed catalogue. This is evidence that a provider can be external to the harness; it is not, by itself, a reason to vendor it as an OE submodule. See [submodule admission](docs/components/submodule-admission.md).

## Continuation

- Continuation ingress: [docs/continuation/README.md](docs/continuation/README.md)
- Latest trace: [2026-12-16 candidate affordance reconnaissance](docs/continuation/2026-12-16-candidate-affordance-reconnaissance.md)
- Supporting records:
  - [Candidate affordance reconnaissance](docs/investigations/2026-12-16-candidate-affordance-reconnaissance.md)
  - [Harness memory-provider boundary](docs/investigations/2026-12-16-memory-provider-boundary.md)
  - [Agent-context requirements](docs/investigations/2026-12-16-agent-context-requirements.md)
  - [Memory-provider comparison](docs/investigations/2026-12-16-memory-provider-comparison.md)
  - [Provider source-reference semantics](docs/investigations/2026-12-16-provider-source-reference-semantics.md)
- Next bounded action: reconstruct the relationship between source/knowledge records and operational context items independently of provider choice.
