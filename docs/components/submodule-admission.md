# Submodule admission

## Current decision

No candidate component is admitted as a Git submodule. This is a deferred decision, not a rejection of submodules.

## Admission conditions

Consider a submodule only when evidence establishes:

1. An independently maintained repository and authority.
2. An independently meaningful lifecycle.
3. A bounded component identity and interface contract.
4. An identifiable revision that the parent needs to pin.
5. A concrete benefit to reproducibility, lineage or reconstruction.
6. A clear allocation of ownership: upstream component versus OE-specific integration.

An external application is not automatically a submodule. A plugin capability may be part of a harness rather than an independently bounded component. A Markdown collection does not become a separate repository merely because it can be consumed by another application.

The parent remains authoritative for this OE's interfaces, contracts, integration decisions, tests and provenance. Reassess candidates individually as evidence accumulates.

## Evidence accumulated — 2026-12-16

### LLM Wiki

LLM Wiki is an independently maintained upstream repository. Its documented integration surface includes a core package and MCP server; the VS Code extension provides another operational surface. The OE has not established a need to modify or develop LLM Wiki source in this repository. Its source revision can be recorded as an external dependency if an integration is later selected.

The source-level investigation also identified unresolved reconstruction questions in its ingestion model: summary identity is derived from the basename, the inspected ingestion path records no content hash, and generated wiki pages may include model enrichment beyond direct source extraction. These concerns require OE-level interface and provenance requirements; they do not require importing LLM Wiki source as a submodule.

### Hermes and memory providers

At Hermes commit `5a5164914337892860a8c7b85c8712f85b888fb3`, Hermes maintainers explicitly require new memory providers to be distributed as standalone plugin repositories. The host supplies the `MemoryProvider` ABC and discovery/lifecycle mechanisms. Its plugin catalogue pins each provider to a full 40-character commit SHA through a human-reviewed admission process.

This creates a distinct dependency path:
- provider implementation: independently maintained plugin repository;
- provider integration contract: Hermes host API;
- OE responsibility: specify the agent-context role, its limits, provenance obligations and deployment relationship.

The catalogue pin is a host-level dependency identity. It does not by itself establish a need for the OE parent to add that provider repository as a Git submodule.

One provider, Holographic, was inspected at the catalogue pin `c059ef7376e8bddcd37cec529fe55fca4328f76d`. It remains an unselected sample. Its independent repository and lifecycle are established, but the OE has not established a concrete benefit from checking its source out as a submodule.

### Current assessment

The evidence supports retaining the current no-submodule position. If the OE later uses a Hermes catalogue provider, first record the provider name, upstream repository, catalogue SHA, host contract version and OE-specific configuration/integration tests. Reconsider a submodule only if the OE itself needs source-level co-development, reproducible local patching or another concrete parent-workspace capability that the host's plugin installation and pinning mechanism does not provide.

This is an evidence-based deferral, not a final prohibition. No component has been admitted.
