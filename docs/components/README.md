# Candidate components

This register records candidates, not an approved architecture. A candidate's name does not establish its role, authority, suitability or interface.

| Candidate | Initial description | Status |
|---|---|---|
| Obsidian | Note-taking and human-facing vault environment | Candidate |
| LLM Wiki | LLM-mediated wiki and knowledge synthesis over Markdown collections | Candidate |
| Hermes | Agentic harness | Candidate |
| Harness memory plugin | Agent-context capability: retrievable context and operational agent memory. Prior working formulation distinguishes this from Wiki knowledge and the complete historical archive; it should not become authoritative source storage. | Candidate; no provider named or selected |
| Reconstruction foundation | Source ingestion, reconstruction and provenance capabilities | Under investigation |

For each candidate, investigate actual version and upstream source, affordances, constraints, persistence model, lifecycle and authority, input/output representations, permissions, failure modes, provenance behaviour and supporting evidence.

Then investigate possible relationships. Interface contracts describe required relational behaviour without prematurely prescribing implementation.

## Current investigation records

- [Candidate affordance reconnaissance](../investigations/2026-12-16-candidate-affordance-reconnaissance.md)
- [Harness memory-provider boundary](../investigations/2026-12-16-memory-provider-boundary.md)

## Submodule status

No candidate is currently a submodule. Reconsider only when independent authority and lifecycle, meaningful boundary and contract, revision identity, and a concrete commit-pinning requirement are evidenced.
