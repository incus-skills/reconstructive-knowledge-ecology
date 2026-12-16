# Continuation trace — 2026-12-16

## Identity and observer position

- **OE:** Reconstructive Knowledge Ecology.
- **Repository:** `incus-skills/reconstructive-knowledge-ecology`.
- **Observer position:** reconstructing the initial OE establishment and investigating source-defined candidate affordances, source-authority boundaries and the role of operational agent context.
- **Traversal status:** active; no completeness judgement.
- **Record status:** updated after three bounded documentary investigations.

## Repository state observed

- Default branch: `main`.
- Starting main commit: `bb9bd852bdfd65adb37d7daf26473ad3a68c28cb`.
- Working branch: `investigation/candidate-affordance-reconnaissance`, created from that main commit.
- The working branch has been verified as ahead of main and not behind it.
- GitHub search returned no open pull requests and no open issues for this repository at ingress.
- The first bounded update added the candidate investigation and continuation ingress, then refreshed project state, progress and operational ingress.
- Subsequent bounded updates added LLM Wiki source-authority findings, the Hermes memory-provider investigation, submodule evidence and updated ingress/state records.
- **Local checkout limitation:** the connected GitHub surface exposes remote repository state, not the user's local working tree. Local uncommitted changes, local HEAD, local remotes and local test state have not been inspected.

## Ingress traversed

Read:
- `AGENTS.md`
- `README.md`
- `docs/ingress/README.md`
- `docs/ingress/operational.md`
- `docs/ingress/architectural.md`
- `docs/ingress/provenance.md`
- `PROJECT-STATE.md`
- `PROGRESS.md`
- `docs/components/README.md`
- `docs/components/submodule-admission.md`
- `skills/README.md`

The requested `docs/continuation/` index and trace did not exist at initial ingress. The inspected initial history did not evidence an earlier continuation record. A continuation index and trace have now been created rather than inventing an earlier history.

The visible local skill surface is currently `skills/README.md`; no individual local skill was evidenced in the inspected initial repository records.

## Methodological sources inspected

- Operational Method Ecology: documentation/ingress definition, current investigative position and Investigation 02. Sufficiency, adequacy and completeness remain distinct; the source OE's stopped traversal is not transferred to this OE.
- Open-baffle-lab: provisional synthesis on interface contracts, cross-terrain observation and subsidiarity. It informs questions, not a fixed taxonomy.
- Skills-development: Canonical Diagram Policy revision 2.3 and its diagram-policy skill. No diagram work was needed in this traversal.
- MFHIS: repository identity confirmed at `incus-skills/MFHIS`; root README lookup returned 404. Its contents have not been sufficiently traversed to ground a new MFHIS application in this pass.

## Completed bounded actions

### 1. Preliminary candidate affordance reconnaissance

Record:
- [Candidate affordance reconnaissance](../investigations/2026-12-16-candidate-affordance-reconnaissance.md)

Source-level observations were recorded for Obsidian, Microsoft LLM Wiki, Hermes, the generic harness memory candidate and the reconstruction-foundation capability area. No candidate was installed, tested, selected or integrated.

### 2. Obsidian–LLM Wiki file and source-authority boundary

The upstream LLM Wiki implementation was inspected at `32da49bf97743431a8cb3ff46e0e31c7fc629b18`.

Findings:
- external selected files are copied into `.wiki/raw/` using the basename;
- source-summary identity is generated from a slug of the basename;
- the summary records path, extension/type, byte size, dates and a short preview;
- the inspected path does not record a content hash;
- generated wiki pages can include LLM synthesis beyond direct source extraction;
- derived-page cleanup follows source-summary page dependencies;
- the Obsidian read-only depiction is not an implemented Obsidian-specific integration in the inspected repository.

The same-basenamed-file collision is an inference from source code, not a runtime failure observed in a deployment. No Obsidian/LLM Wiki instance was installed or tested.

### 3. Hermes memory-provider boundary and one provider sample

Record:
- [Harness memory-provider boundary](../investigations/2026-12-16-memory-provider-boundary.md)

Hermes was inspected at `5a5164914337892860a8c7b85c8712f85b888fb3`. Its maintainers require new memory providers to be standalone plugin repositories; the host supplies the `MemoryProvider` contract and catalogue pinning mechanism. Holographic was inspected at catalogue pin `c059ef7376e8bddcd37cec529fe55fca4328f76d` as one sample, not a selected provider.

The provider sample has local-by-default fact memory, fact versions, valid/recorded time and provenance fields. Its own documentation distinguishes where a fact was written from who said it, and marks experience outcomes as agent reports rather than human confirmations. Its forgetting guarantee does not extend to copies held by other systems.

Prior project conversation records the generic memory candidate as a placeholder with a working role of retrievable context and operational agent memory, distinct from Wiki knowledge and not a complete historical archive. No specific provider was named. This is retained as a working formulation, not a final contract.

## Current reconstruction

The strongest concrete source-defined surfaces now visible are:
- Obsidian's local Markdown vault and file/plugin APIs;
- LLM Wiki's raw-source, source-summary, generated-wiki and schema layers, plus its MCP operations;
- Hermes's agent/tool execution environment and memory-provider host contract;
- an independent memory-provider distribution path through Hermes's catalogue.

The distinction between source material, generated/synthesised knowledge and operational agent context is now explicit in the candidate register. Holographic demonstrates one way to store and retrieve versioned facts with operational provenance, but it does not establish a complete source archive or claim-level link to LLM Wiki.

## Submodule position

No candidate is admitted as a Git submodule. Hermes's standalone-provider policy and exact catalogue SHA pins support using a provider as an external plugin dependency if one is later selected. They do not establish a need to vendor the provider source into the OE repository. The OE parent remains authoritative for its own integration contracts, configuration, tests and provenance.

## Unresolved matters

- Is LLM Wiki's source/wiki/schema ownership arrangement adequate for OE₂ reconstruction?
- What content classes may enter operational agent memory?
- What source/knowledge references must accompany recalled context?
- How are human statement, human confirmation, agent inference and source-supported claims distinguished?
- What scope, retention, correction, forgetting, export and failure guarantees are required?
- Which provider model best supports those requirements?
- What evidence would establish reconstructive sufficiency for particular OE₂ observer positions?
- Does any component eventually meet the full submodule-admission conditions?

## Next bounded action

Derive the **requirements and interface boundary for a non-authoritative agent-context mechanism** before selecting a provider.

The requirements pass should distinguish:
1. eligible context and excluded material;
2. the relationship between a memory item and its source/knowledge record;
3. human statement, confirmation, agent inference and source-derived claims;
4. retrieval scope and observer/profile/session boundaries;
5. versioning, correction, retention, forgetting and external copies;
6. provider unavailability, stale context and incomplete provenance;
7. the role of Hermes's host contract versus the OE's own relational contract.

Then compare the available provider options against those requirements. This action is sufficiently determined by the repository and prior project working formulation; no additional operator input is required to begin it. Do not install or select a provider during the requirements pass.

## Handoff state

Enter through:
- [Operational ingress](../ingress/operational.md)
- [Continuation index](README.md)
- [Candidate affordance reconnaissance](../investigations/2026-12-16-candidate-affordance-reconnaissance.md)
- [Harness memory-provider boundary](../investigations/2026-12-16-memory-provider-boundary.md)

Do not restart the repository foundation or promote documentary observations into architecture. Continue from the next bounded action above.
