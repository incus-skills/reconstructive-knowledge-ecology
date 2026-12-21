# Agent guidance

## Mandatory ingress

Before making changes or continuing an investigation:

1. Read this file and README.md.
2. Read docs/ingress/README.md and enter through the ingress appropriate to the task.
3. Read PROJECT-STATE.md and PROGRESS.md.
4. Read relevant investigations, interface contracts, source traces and skill instructions.
5. Check actual repository state, branch and recent history before editing. Never infer current state from an earlier handoff.

## Foundational distinctions

- OE₁ is the design ecology; OE₂ is the information ecology produced through OE₁'s operation.
- Design resides in interfaces, relationships and contracts; components provide affordances.
- OE₁'s component operation affords representation and reconstruction of OE₂. Do not collapse the two levels.
- RAG provides textual structure. A/B denotes the question/answer turns in the flattened source transcript. C is an independent agent session that ingests chunked A/B material from a distinct observer position; C's successive responses build a new cognitive structure and an inferred cognitive trajectory. Do not conflate that inference with the original participants' inaccessible internal cognitive states.
- Preserve the A/B source, chunk lineage, C observer position and responses, C's evolving reconstruction, RAG retrieval and generated synthesis as distinct but related records. Retrieval relevance is not proof of a cognitive relationship; C's inference is not source evidence.
- Source evidence, reconstructed structure, interpretation, human-authored notes, synthesised knowledge and operational agent memory are distinct.
- Preserve provenance, observer position, rejected alternatives, unresolved questions and reconstruction pathways. Do not flatten traces into conclusions.
- Candidate components and responsibilities remain provisional until investigated.

## Repository and component boundaries

The parent repository is authoritative for this OE's design records, contracts, ingress, integration decisions and provenance.

Do not create Git submodules merely because an application or plugin is external or independently developed. Admit a submodule only after establishing independent authority and lifecycle, a meaningful boundary, an interface contract, revision identity and a concrete reason to pin its commit. Until then, record upstream components as candidates in the parent.

OE-specific adapters, configuration, contracts and tests normally remain in the parent. Do not vendor third-party source without an explicit decision.

## Working discipline

- Make bounded, reviewable changes.
- Distinguish direct observation, source-defined information, inference, provisional proposal and unresolved matters.
- Mermaid source is canonical for diagrams. Follow the adopted Canonical Diagram Policy and validate semantics, not merely syntax.
- Update PROJECT-STATE.md, PROGRESS.md and relevant ingress/continuation records when the investigative position changes.
- Never claim inspections, tests or validation that were not performed.
