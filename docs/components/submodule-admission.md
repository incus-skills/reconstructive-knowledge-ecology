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
