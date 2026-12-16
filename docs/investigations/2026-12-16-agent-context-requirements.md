# Agent-context requirements — 2026-12-16

## Record identity and status

- **Record type:** requirements reconstruction and interface-boundary analysis.
- **Status:** provisional requirements; not an adopted contract.
- **Observer position:** defining the role and constraints of an agent-context mechanism before comparing or selecting providers.
- **Basis:** repository epistemic/provenance ingress, candidate investigations, Hermes host contract and prior project working formulation.
- **Implementation status:** none. No provider selected, installed or integrated.

## Reconstructed role

The generic harness memory candidate was intentionally left unnamed in prior project work. Its working role is:

> Supply selected, retrievable context to an executing agent, supporting operational agent memory without becoming the authoritative repository for persistent Wiki knowledge or the complete historical archive.

This is a working formulation, not a final contract. It distinguishes three roles:

1. **Knowledge/source environment:** retains source material, reconstructed source structure, synthesis and the relationships needed to inspect and reconstruct them.
2. **Agent-context mechanism:** selects and makes relevant context available during agent execution.
3. **Agent harness:** provides execution, session, tool, lifecycle and extension capabilities through which context is retrieved and used.

These roles may be implemented by several components, but must not be collapsed merely because one provider can store facts, retrieve them and expose tools.

## Candidate requirements

The following are provisional requirements derived from the project's current epistemic and provenance commitments. They should be tested and refined before being promoted to an interface contract.

| ID | Candidate requirement | Basis/status |
|---|---|---|
| AC-01 | **Non-authoritative role.** Retrieved memory supplies context; it does not establish source truth or replace the persistent knowledge/source environment. | Prior project working formulation; retain as a governing constraint unless revised by the operator. |
| AC-02 | **Typed content.** Context items must distinguish source-derived material, reconstructed structure, synthesis/interpretation, human-authored claims, human confirmations, agent inference and operational state. | Derived from provenance ingress; proposed. |
| AC-03 | **Traceback.** Where context derives from a source or Wiki record, it must carry a stable reference to that record and, where available, its revision identity. | Derived from reconstruction requirement; proposed. |
| AC-04 | **Epistemic status.** Human statement, explicit human confirmation, agent inference and source-supported claim must not be conflated. | Derived from provenance ingress and provider sample; proposed. |
| AC-05 | **Temporal distinction.** The mechanism should preserve the distinction between when a claim is valid and when it was recorded or revised, where temporal claims are stored. | Derived from cognitive-trajectory requirement; proposed. |
| AC-06 | **Scoped retrieval.** Retrieval and writes must respect the relevant project, profile, user, conversation, thread and observer boundaries. Cross-scope leakage must be prevented or explicitly governed. | Derived from observer-position and host-scope requirements; proposed. |
| AC-07 | **Inspectable recall.** A recalled item should expose enough identity, status and provenance for the agent to inspect or return to its source, rather than injecting opaque text alone. | Proposed; exact output shape unresolved. |
| AC-08 | **Versioned change.** Correction, change, end, merge and forgetting are distinct operations; silent overwrite must not destroy the history needed for reconstruction. | Derived from source and provider investigations; proposed. |
| AC-09 | **Deletion boundary.** A deletion/forgetting action must state what is removed locally and what copies may remain in Wiki pages, logs, session histories, backups or other services. | Derived from observed provider limits; proposed. |
| AC-10 | **Failure visibility.** Missing, unavailable, stale or provenance-incomplete context must be distinguishable from a valid empty result. The agent must not silently treat uncertain recall as established knowledge. | Proposed; fail-open/fail-closed behaviour unresolved by operation. |
| AC-11 | **Data-boundary disclosure.** Local, self-hosted and remote storage modes, data sent to external services, credentials and retention must be visible at the relationship boundary. | Derived from provider catalogue disclosures; proposed. |
| AC-12 | **Harness/provider separation.** The OE defines the semantic requirements; a Hermes adapter may implement them through the host's `MemoryProvider` ABC; provider storage/retrieval remains replaceable. | Proposed boundary, not an implementation decision. |

## Material that should not become undifferentiated agent memory

Unless a later contract explicitly establishes otherwise, the following should not be treated as interchangeable memory facts:

- raw source files and their acquisition metadata;
- source reconstructions and derived structure;
- Wiki synthesis and interpretation;
- human-authored notes and direct statements;
- human-confirmed claims;
- agent inferences and generated summaries;
- operational workflow/session state;
- records of agent actions and transformations.

The context mechanism may retain selected representations or references to these classes, but their provenance and authority must survive selection. A context item with unknown provenance must remain marked unknown; it must not be silently upgraded to source-supported or human-confirmed status.

## Candidate interface boundary

The semantic boundary should be expressed independently of any provider's API. The following behaviours need to be covered; method names and schemas are deliberately not prescribed here.

### Admission/write

- Accept a context item only with an explicit content class and provenance status.
- Record the originating source/knowledge reference and revision where available.
- Distinguish the agent that proposed an item from the person or source it describes.
- Preserve a review/confirmation state where human confirmation is required.
- Make automatic extraction or writes configurable and observable.

### Retrieval

- Accept a query plus an explicit scope/observer context.
- Return identified context items with provenance, epistemic status, temporal status and source references.
- Distinguish no result from unavailable provider, stale item, rejected item or incomplete provenance.
- Avoid presenting relevance ranking as a truth or authority ranking.
- Permit the agent to inspect the source/knowledge record before relying on a retrieved item where needed.

### Revision and retirement

- Preserve prior versions when a claim changes or is corrected.
- Distinguish a claim ending from a claim being corrected.
- Define merge semantics without erasing lineage.
- Define forgetting and its scope, including downstream copies and tombstones.
- Make provider limitations explicit; do not promise system-wide erasure when the provider cannot reach external copies.

### Lifecycle and failure

- Respect host-provided profile/session/user scope and secret management.
- Define what happens when the provider is unavailable, slow, disabled or returns context with incomplete provenance.
- Define whether the agent continues without memory and how that reduced context state is made visible.
- Ensure provider failure cannot silently alter the authoritative source/knowledge record.

## Host contract versus OE contract

Hermes's `MemoryProvider` ABC supplies a runtime extension contract, including `prefetch`, `sync_turn`, tool dispatch and lifecycle hooks. It does not by itself specify the OE's epistemic categories, source references, authority rules, deletion propagation or reconstructive requirements.

Therefore:
- the **Hermes contract** governs how a provider participates in a Hermes execution lifecycle;
- the **OE agent-context contract**, if adopted, governs what information may cross that boundary and what semantics/provenance must be retained;
- a **provider implementation** supplies a particular persistence and retrieval mechanism;
- the **OE parent repository** owns the semantic contract, adapter decisions, configuration, tests and evidence.

This separation allows the provider to be replaced without transferring OE design authority to the provider.

## Holographic sample evaluated against the provisional requirements

Holographic demonstrates several relevant affordances:
- relevance-based context injection through `prefetch`;
- persistence after turns through `sync_turn`;
- local-by-default SQLite storage;
- profile/user/chat/thread scopes;
- fact version history and valid/recorded time;
- operational origin fields distinguishing said, confirmed and inferred;
- distinct agent-reported task outcomes;
- explicit forgetting and a documented limitation on external copies.

Important gaps or unresolved matches:
- the inspected fact provenance schema records where and through which channel a fact was written, but no typed external Wiki/source-document identifier or source revision was identified;
- `origin` is not a source citation;
- relevance-based recall does not guarantee that every item is present in every turn;
- the experience journal is an agent report, not human verification;
- the plugin's forget operation cannot erase external copies;
- no LLM Wiki integration was found or tested.

Holographic is therefore a useful implementation sample, not an established fit or selected provider. Its internal fact history should not be confused with the complete history of OE₂.

## Provider comparison still required

Hermes's catalogue includes Hindsight, Honcho, Supermemory, Mem0, OpenViking, Holographic and CortexLayer. Their storage locality, data flows, retrieval model, source-link semantics, retention and lifecycle differ. Only Holographic has received the deeper source inspection recorded so far. No comparative selection is justified yet.

## Submodule consequence

No submodule is warranted by the requirements analysis. The semantic agent-context boundary belongs in the OE parent. A future Hermes provider can remain an independently pinned plugin dependency, installed through the host's plugin mechanism. A provider source submodule would need a separate source-level development or reproducibility requirement.

## Unresolved questions

- Which content classes are actually eligible for agent context, and which must remain only in the knowledge/source environment?
- Must all recalled context have a source/knowledge reference, or can explicitly marked agent inferences be retained without one?
- What counts as sufficient human confirmation?
- Which scopes are required and how are they nested or isolated?
- What temporal query or validity semantics are needed?
- Which retention and deletion guarantees are required across multiple stores?
- What is the acceptable remote data boundary?
- What is the minimum observable failure behaviour?
- Which provider best satisfies the requirements, and what additional OE adapter would be necessary?

## Next bounded action

Compare Hermes memory-provider candidates against AC-01 through AC-12, beginning with source-level documentation and pinned implementation evidence for the providers whose published data models appear most relevant. Keep Holographic as a sample, not a default. Do not select or install a provider until the comparison exposes the trade-offs and remaining operator decisions.
