# Harness memory-provider boundary — 2026-12-16

## Record identity and status

- **Record type:** host-extension and provider source investigation.
- **Status:** preliminary; one provider implementation inspected as a sample.
- **Observer position:** investigating whether a harness memory provider can serve the OE's agent-context requirement without becoming authoritative knowledge storage.
- **Host source identity:** `NousResearch/hermes-agent`, commit `5a5164914337892860a8c7b85c8712f85b888fb3`.
- **Provider source identity:** `itpartypattaya/hermes-plugin-holographic`, commit `c059ef7376e8bddcd37cec529fe55fca4328f76d`, catalog version `0.52.2`.
- **Implementation status:** source inspection only; no installation, configuration or runtime test.
- **Selection status:** no provider selected.

## Prior project working formulation

Prior project conversation records the generic “harness memory plugin” as a placeholder, not a named implementation. Its proposed role was to provide retrievable context and operational agent memory to Hermes during work, distinct from the persistent Wiki knowledge and not a complete historical archive.

This is retained as a **working formulation**, not promoted to a settled interface contract. The candidate should not become the authoritative repository for OE source evidence or the full history of the information ecology. No specific provider was identified in the prior project record.

## Hermes host contract

At the inspected Hermes commit:

- The host exposes a `MemoryProvider` abstract base class in `agent/memory_provider.py`.
- A configured `memory.provider` selects one external provider at a time. Hermes's built-in `MEMORY.md` / `USER.md` memory remains separately active.
- The lifecycle includes availability checking, initialization with profile/session context, per-turn recall through `prefetch`, persistence through `sync_turn`, optional tool schemas and calls, optional hooks, and shutdown.
- Provider discovery supports bundled, user, project-local (opt-in) and Python package-entry-point locations.
- Provider lifecycle and scope are host-defined. Providers must respect the supplied profile/session context and secret-scope mechanisms.

**Sources**
- https://github.com/NousResearch/hermes-agent/blob/5a5164914337892860a8c7b85c8712f85b888fb3/agent/memory_provider.py
- https://github.com/NousResearch/hermes-agent/blob/5a5164914337892860a8c7b85c8712f85b888fb3/plugins/memory/__init__.py
- https://github.com/NousResearch/hermes-agent/blob/5a5164914337892860a8c7b85c8712f85b888fb3/apps/docs/content/en/developer-guide/memory-provider-plugin.md

## Upstream provider boundary and distribution policy

Hermes's `plugins/AGENTS.md` and `CONTRIBUTING.md` explicitly state that new memory providers are no longer accepted in the Hermes core repository. Former in-tree providers have moved to standalone plugin repositories. New backends are expected to implement the same `MemoryProvider` ABC and be distributed independently through user/project plugin directories or Python entry points.

The Hermes plugin catalogue:
- admits entries through human-reviewed pull requests;
- pins a full 40-character upstream commit SHA;
- scans and validates the pinned plugin;
- updates pins through separately reviewed changes;
- records declared capabilities and relevant installation disclosures.

This is a host-maintainer placement policy, not automatically an OE submodule policy. It establishes that a provider can have an independent repository and lifecycle while integrating through a host-defined contract.

**Sources**
- https://github.com/NousResearch/hermes-agent/blob/5a5164914337892860a8c7b85c8712f85b888fb3/plugins/AGENTS.md
- https://github.com/NousResearch/hermes-agent/blob/5a5164914337892860a8c7b85c8712f85b888fb3/CONTRIBUTING.md
- https://github.com/NousResearch/hermes-agent/blob/5a5164914337892860a8c7b85c8712f85b888fb3/plugin-catalog/README.md

## Provider sample: Holographic

Holographic was inspected as one catalog-listed provider because its published contract exposes explicit fact provenance and history. It is an investigative sample, not a selected provider.

### Context affordance

- The provider implements Hermes's `MemoryProvider` interface.
- `prefetch` supplies a relevance-selected set of facts to the next turn.
- `sync_turn` runs after completed turns and can perform automatic extraction when `auto_extract` is enabled; that option is off by default.
- Its default store is a local SQLite database under the Hermes profile. The README states that no API key, network access or model calls are required by default; optional embeddings and cross-encoder reranking can introduce online endpoints.
- It supports different storage scopes, including profile, user, chat and thread.

This is an operational context mechanism, not a raw-source document archive. Its relevance-based recall is not guaranteed to surface every stored fact on every turn. The provider's own README directs standing rules that must always be present to Hermes's built-in memory files.

### Fact history and provenance

The provider's `docs/history.md` and `history.py` define and implement versioned fact history.

- Valid time (`valid_from`, `valid_to`) is distinguished from recorded time (`recorded_at`, `recorded_on`).
- Fact changes, endings, corrections, reverts, merges and forgetting have distinct semantics.
- Each fact version records where it was written: `via`, platform, chat type, chat/thread/session identifiers, user identity fields, workspace and origin.
- The documentation explicitly distinguishes “where it was written” from “who said it”.
- The `origin` field distinguishes `said`, `confirmed` and `inferred`; it is not equivalent to a source citation.
- Human confirmations are recorded separately, with time/session/person identifiers and no confirmation text.

This provides useful operational provenance for memory facts. It does not, by itself, establish a link to an immutable source document, a claim-level citation in an external Wiki, or preservation of the complete source and transformation history.

### Forgetting and external copies

The provider's documented `forget` operation deletes the fact and all its versions and keeps a tombstone containing keyed HMAC digests, not the forgotten text. The implementation also rebuilds indexes and attempts secure file scrubbing.

The provider explicitly states that it cannot erase copies held by other software, backups, Hermes session history or exported reports. Any OE-level deletion or retention contract must therefore account for copies outside the provider.

### Agent-reported outcomes

The optional experience journal records task outcomes as agent reports. Its documentation explicitly states that these reports are not authenticated human confirmations and do not change fact truth, trust, origin, confirmations or ranking.

This distinction is important: an agent's report that a recalled fact was useful or wrong must not be represented as human-verified evidence.

### Memory map

The provider's experimental memory map exports a read-only snapshot of one store. It includes facts, provenance, versions, confirmations, contradictions and forgotten-fact counts. Its own documentation marks the format experimental and warns that the export contains personal data.

It is a possible inspection affordance for the provider's memory state, not an OE architecture diagram, source archive or authoritative representation of the full information ecology.

**Provider sources**
- https://github.com/itpartypattaya/hermes-plugin-holographic/blob/c059ef7376e8bddcd37cec529fe55fca4328f76d/README.md
- https://github.com/itpartypattaya/hermes-plugin-holographic/blob/c059ef7376e8bddcd37cec529fe55fca4328f76d/docs/history.md
- https://github.com/itpartypattaya/hermes-plugin-holographic/blob/c059ef7376e8bddcd37cec529fe55fca4328f76d/docs/memory-map.md
- https://github.com/itpartypattaya/hermes-plugin-holographic/blob/c059ef7376e8bddcd37cec529fe55fca4328f76d/docs/experience.md
- https://github.com/itpartypattaya/hermes-plugin-holographic/blob/c059ef7376e8bddcd37cec529fe55fca4328f76d/history.py
- https://github.com/itpartypattaya/hermes-plugin-holographic/blob/c059ef7376e8bddcd37cec529fe55fca4328f76d/__init__.py

## Other catalogue candidates

The inspected Hermes catalogue contains separate memory-provider entries for Hindsight, Honcho, Supermemory, Mem0, OpenViking, Holographic and CortexLayer. The Hermes user guide lists six of these providers and does not mention CortexLayer in the inspected list; the catalogue itself contains a CortexLayer entry. Treat this as a documentation/catalogue difference to verify before installation, not as evidence that the catalogue entry is invalid.

The catalogue descriptions indicate materially different storage, deployment and data-transfer models. They have not been compared at implementation level in this investigation. No provider should be selected from the category label alone.

## Relationship and boundary assessment

The following are supported as source observations:
- Hermes owns the host extension contract and controls when provider hooks are invoked.
- A provider implementation can be an independently maintained repository.
- Holographic offers relevance-based operational memory with local-by-default storage and explicit fact-level history/provenance.
- Holographic's origin metadata is not a citation to the underlying source document.
- Its experience journal is an agent report, not human confirmation.
- Its deletion guarantee does not extend to copies made by other systems.

The following remain **provisional relationship hypotheses**:
1. A memory provider could supply selected context to Hermes during execution.
2. LLM Wiki could remain the knowledge-maintenance environment while the provider supplies selected, retrievable operational context.
3. Source identifiers or page references could be carried into memory facts so recalled context can point back to the knowledge/source record.
4. The provider's internal history could help reconstruct memory-state changes without being treated as the full history of OE₂.

No integration between LLM Wiki and Holographic was found or tested. No provider-to-Wiki source-link contract has been established.

## Submodule assessment

No provider submodule is admitted.

Hermes already distributes providers as independently pinned plugins through its catalogue. If the OE later selects a provider for use through Hermes, the initial integration surface is the Hermes provider contract and a recorded external plugin identity/pin. The provider's source need not be copied into this OE repository merely to use it.

A submodule would require a separate OE-specific reason to check out and work against that provider's source in this repository. No such reason has been established.

The OE parent repository remains authoritative for:
- the agent-context role and its limits;
- provenance requirements linking context back to OE₂ source/knowledge records;
- integration configuration and tests;
- decisions about trust, retention, deletion and observer scope.

## Unresolved questions

- What classes of context may enter operational agent memory: human-authored notes, source-derived facts, synthesised knowledge, workflow state, or agent-generated summaries?
- What evidence link must accompany a recalled item so the agent can return to the source/knowledge record?
- How are agent inference, human statement, human confirmation and source-supported claims kept distinct?
- Which observer, profile, user, chat or project scopes are required?
- What retention, correction, merge, forgetting and export guarantees are required?
- Which memory operations are allowed to run automatically, and which require human approval?
- Is a local-only provider required, or are remote/self-hosted services within scope?
- Is Holographic's fact-oriented recall model suitable, or is another provider's retrieval model more appropriate?
- What happens when the memory provider is unavailable, stale or returns context with incomplete provenance?
- What evidence would show that a provider is useful without allowing it to become authoritative knowledge storage?

## Work not performed

- No provider installed or enabled.
- No live Hermes or LLM Wiki integration.
- No sample data imported.
- No tests, security scan, performance test or deletion test executed.
- No provider selected and no submodule created.
