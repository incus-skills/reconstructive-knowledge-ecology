# Continuation trace — 2026-12-16

## Identity and observer position

- **OE:** Reconstructive Knowledge Ecology.
- **Repository:** `incus-skills/reconstructive-knowledge-ecology`.
- **Observer position:** reconstructing the source identity, persistence and authority relationships through which candidate components may support OE₂ reconstruction and operational agent context.
- **Traversal status:** active; one operator policy decision is now required before the next bounded action.
- **Record status:** current continuation trace after source identity, persistence and mutation-boundary investigations.

## Repository state observed

- Default branch: `main`.
- Starting main commit: `bb9bd852bdfd65adb37d7daf26473ad3a68c28cb`.
- Working branch: `investigation/candidate-affordance-reconnaissance`, created from that main commit.
- Last observed branch head before this trace update: `4a52c8c313b09f9e544d04a256fa023af0de1620`.
- At that point the branch was **40 commits ahead of main and 0 behind**, with 17 changed/added files in the compare result.
- GitHub search returned no open pull requests and no open issues for this repository at the latest check.
- The work was committed to the working branch; main was not modified.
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

LLM Wiki was inspected at `32da49bf97743431a8cb3ff46e0e31c7fc629b18`.

Findings:
- external files are copied into `.wiki/raw/` using their basename, with overwrite behaviour and no unique identity;
- source-summary identity is generated from a slug of the basename;
- the summary records path, extension/type, byte size, dates and a short preview, not a demonstrated content hash or immutable source revision;
- derived page dependencies are page-level source-summary paths;
- existing pages without a non-empty `sources` array cannot be given new dependencies through the inspected `addSources` path;
- cleanup recognises source-summary paths, while raw paths and URLs are treated differently;
- generated wiki pages can include LLM synthesis beyond direct source extraction;
- Obsidian is depicted as a read-only Markdown reader, but no Obsidian-specific implementation was found in the inspected LLM Wiki repository.

The collision and overwrite risks are source-code-derived, not runtime failures reproduced in an installation. Relevant tests were read but not run.

Records:
- [LLM Wiki source identity gap](../investigations/2026-12-16-llmwiki-source-identity-gap.md)
- [Source persistence surfaces](../investigations/2026-12-16-source-persistence-surfaces.md)

### 3. Hermes memory-provider boundary and one provider sample

Record:
- [Harness memory-provider boundary](../investigations/2026-12-16-memory-provider-boundary.md)

Hermes was inspected at `5a5164914337892860a8c7b85c8712f85b888fb3`. Its maintainers require new memory providers to be standalone plugin repositories; the host supplies the `MemoryProvider` contract and catalogue pinning mechanism. Holographic was inspected at catalogue pin `c059ef7376e8bddcd37cec529fe55fca4328f76d` as one sample, not a selected provider.

The sample has local-by-default fact memory, fact versions, valid/recorded time and operational origin fields. Its origin metadata is not an external source citation. Its experience journal is an agent report, not a human confirmation. Its forgetting guarantee does not extend to copies held by other systems.

Prior project conversation records the generic memory candidate as a placeholder with a working role of retrievable context and operational agent memory, distinct from Wiki knowledge and not a complete historical archive. No specific provider was named.

### 4. Agent-context requirements and provider comparison

Records:
- [Agent-context requirements](../investigations/2026-12-16-agent-context-requirements.md)
- [Memory-provider comparison](../investigations/2026-12-16-memory-provider-comparison.md)
- [Provider source-reference semantics](../investigations/2026-12-16-provider-source-reference-semantics.md)

A provisional AC-01–AC-12 requirement set was derived for non-authoritative agent context. Seven Hermes catalogue entries were compared at documentation level. OpenViking exposes resource URIs and memory references, but revision identity and deletion propagation remain unresolved. CortexLayer uses a hosted page-linked backend, but ordinary recall returns text/snippets rather than page identifiers. No provider was selected.

### 5. Source-to-context lineage and source identity

Records:
- [Source-to-context lineage hypothesis](../investigations/2026-12-16-source-to-context-lineage-hypothesis.md)
- [Source identity/acquisition record hypothesis](../investigations/2026-12-16-source-identity-record-hypothesis.md)

The investigation distinguished logical source identity, acquired source revision and acquisition event. It also separated source artifact, reconstruction, knowledge synthesis, context projection, retrieval event and agent action/feedback. These are provisional relationships, not an adopted schema.

### 6. Source persistence and mutation authority

Records:
- [Source persistence surfaces](../investigations/2026-12-16-source-persistence-surfaces.md)
- [Source authority and mutation boundaries](../investigations/2026-12-16-source-authority-mutation-boundaries.md)

Obsidian affords local file editing and plugin access; its normal Vault API does not expose hidden `.wiki/` folders. LLM Wiki provides a raw-file collection but has basename overwrite/identity risks. Git provides content-addressed tracked-file revisions and commit snapshots; Git LFS places large-file content outside the Git object database. None of these surfaces alone establishes the full source acquisition and authority model.

A candidate authority model distinguishes source authority, custody authority, editorial authority, operational authority and retention/deletion authority.

## Current reconstruction

The repository's component choices remain provisional. The design ecology must be specified through the interfaces, relationships and contracts between participating components; the component affordances are not themselves the design.

The source persistence boundary cannot yet be specified because the captured-source mutation policy is unresolved. That policy affects source identity, LLM Wiki ingestion, Obsidian editing, Git versioning, retention and deletion.

No component has been installed or integrated. No runtime interoperability, security, performance or deletion test has been performed. No diagram has been authored. No submodule has been admitted.

## Submodule position

No candidates are admitted as Git submodules. Hermes's provider ecosystem already distributes independent plugin repositories through its catalogue with exact commit pins. The OE parent remains authoritative for semantic contracts, integration configuration, tests and provenance. No concrete need to vendor provider source has been established.

## Operator decision required

Before specifying source mutation permissions or implementing a source registry, the project requires a decision on the following:

**Should captured source revisions be immutable after acquisition, with any changed bytes creating a new revision while the earlier captured representation remains addressable, rather than allowing in-place overwrite?**

This is a policy decision, not a question that can safely be inferred from Obsidian, LLM Wiki or Git defaults. Until answered, retain the source authority/mutation model as provisional and do not implement overwrite, re-ingestion or deletion policy.

## Next bounded action

After the operator decision, refine the source authority/mutation contract and the source identity/acquisition record accordingly. Then determine the minimum source registry and adapter needed to map source IDs/revisions to Obsidian paths, LLM Wiki raw/source-summary/derived-page paths and any Git object identities.

## Handoff state

Enter through:
- [Operational ingress](../ingress/operational.md)
- [Continuation index](README.md)
- [Source identity/acquisition record hypothesis](../investigations/2026-12-16-source-identity-record-hypothesis.md)
- [Source authority and mutation boundaries](../investigations/2026-12-16-source-authority-mutation-boundaries.md)

Do not restart the repository foundation or promote provisional observations into architecture. Resume after the operator decision above.
