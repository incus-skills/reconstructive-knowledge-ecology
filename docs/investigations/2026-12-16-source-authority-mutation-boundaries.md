# Source authority and mutation boundaries — 2026-12-16

## Record identity and status

- **Record type:** authority and lifecycle boundary reconstruction.
- **Status:** candidate authority model; operator confirmation required before adoption.
- **Observer position:** determine who or what may acquire, modify, re-ingest, supersede, move, delete and project source material across the candidate ecology.
- **Basis:** project epistemic/provenance principles and source-persistence investigations.
- **Implementation status:** no permissions, policies or lifecycle enforcement implemented.

## Distinctions that must remain separate

“Authority” is not one property. At least five different authorities are relevant:

1. **Source authority:** who authored, issued or controls the original source and its claims.
2. **Custody authority:** who is responsible for the retained captured representation and its integrity.
3. **Editorial authority:** who may create, revise or withdraw a derived knowledge record.
4. **Operational authority:** who or what may add, revise, retrieve or forget operational agent context.
5. **Retention/deletion authority:** who may authorise destruction, withdrawal or expiry of each retained copy.

A human may be the author of a note, but an agent may acquire and reconstruct it. A publisher may have source authority, while the OE has custody of a captured copy. A memory provider may control its own database without becoming authoritative for the knowledge represented there.

These relationships must not be collapsed into a single “owner” field.

## Candidate authority model

The following matrix is a **proposal for review**, not an adopted permission policy.

| Representation | Candidate mutation authority | Candidate custody/authority rule | Required trace |
|---|---|---|---|
| External source as acquired | Acquisition process may capture; it does not edit source bytes | Captured revision is preserved as an acquired representation | Locator, actor, method, time, digest, source authority |
| Human-authored note | Human author/editor may revise; agents may propose changes | A captured revision remains distinguishable from the live mutable note | Author/editor, revision, acquisition/capture event |
| Raw source snapshot | No in-place mutation after capture | New bytes create a new revision; previous revision remains addressable subject to retention | Source ID, revision ID, acquisition ID, content integrity |
| Reconstructed structure | Reconstruction process may create new output; corrections create a new output revision | Derived artifact is not the source itself | Input revision(s), tool/version, parameters, output ID/revision |
| Knowledge synthesis | Human/agent editorial process may propose or make authorised edits | Derived knowledge has its own identity, revisions and evidence links; it does not replace source evidence | Author/agent, evidence refs, epistemic status, transformation |
| Agent context item | Provider/adapter may create or update within explicit policy | Operational context is non-authoritative relative to source and knowledge records | Context ID/version, source/knowledge refs, origin, scope |
| Retrieval event | Harness records what was exposed | Retrieval proves availability to the agent, not truth or actual use | Provider, context IDs/versions, session/turn, observer scope |
| Deletion/withdrawal event | Designated human or policy authority | Each system reports what it can and cannot remove | Actor, scope, affected copies, outcome, tombstone/reference state |

## Candidate lifecycle rules

### Acquisition and capture

- Acquiring a source creates an acquisition event.
- Capturing bytes creates or identifies a specific source revision.
- A source snapshot should not be silently rewritten after acquisition.
- If the same source is acquired again, compare its captured representation. Identical bytes may refer to the same content revision but remain separate acquisition events.
- If the content differs, create a new source revision and retain the relationship to the previous one.
- If the source cannot be retained, record a pointer-only or partial-capture state.

### Modification and re-ingestion

- Editing a live human-authored note is distinct from modifying a captured source snapshot.
- Re-ingestion is not synonymous with replacing a source revision.
- Re-ingestion should create a new acquisition/revision event or an explicit unchanged-content result.
- A component's `force` flag is not sufficient authority to overwrite an acquired source representation.
- A move or rename may update a locator while preserving source identity, if identity is established.
- A same-basename file is not presumed to be the same source.

### Reconstruction and synthesis

- Reconstruction outputs are separate artifacts linked to exact input revisions and transformation metadata.
- Knowledge pages may be edited or extended under an editorial policy, but source dependencies and previous knowledge revisions must remain reconstructable.
- Human confirmation is a separate event; an agent's report or inference must not be promoted to human confirmation.
- A source deletion must not silently delete unrelated or multi-source knowledge without applying an explicit dependency policy.

### Operational agent context

- A provider may store selected facts, summaries or workflow context within its own operational boundary.
- It must not silently change source records or claim authority over the Wiki.
- Context changes should preserve provider-local history and OE source/knowledge references where available.
- A provider's `forget` operation is not assumed to delete source files, Wiki pages, session logs or backups.

### Deletion, withdrawal and retention

At least four operations must be distinguished:
- **source withdrawal:** source authority or collection policy says the source should no longer be used;
- **source artifact deletion:** retained bytes are removed from a particular store;
- **knowledge withdrawal:** a derived knowledge record is marked withdrawn or removed;
- **context forgetting:** a provider removes an operational memory item.

These operations may be related, but none automatically implies the others without an explicit policy.

A deletion request must identify the relevant scope and authority. Each component must report whether it removed bytes, removed references, retained a tombstone, retained a derivative, or could not affect external copies.

## Current candidate behaviour against the proposed boundary

### Obsidian

The Vault API permits file modification and deletion. Its `delete()` operation is documented as removing a file without a trace; `trash()` is recoverable. The Vault API's atomic `process()` operation helps avoid concurrent file-edit conflicts within the API boundary, but it does not establish an OE-wide authority policy.

Obsidian therefore affords editing and deletion; it does not enforce immutable source capture.

### LLM Wiki

- The normal synthesis process does not edit raw source contents.
- The VS Code extension copies external files to `raw/<basename>` with overwrite behaviour; it does not establish unique source identity before copying.
- The core ingestion path can skip an existing summary or overwrite it with `force`.
- The `removeSource` command deletes a raw source, its summary and derived pages that depend only on that summary.
- The source/derived cleanup model uses page-level source-summary paths.

These are component operations, not an OE-approved source mutation policy. They are insufficient as the sole enforcement of immutable acquired revisions.

### Git and Git LFS

Git can preserve tracked file snapshots through commits and content-addressed objects while those objects remain available. Branch and tag references can move; history can be rewritten; unreachable objects can be removed. Git LFS stores pointers in Git and actual file content elsewhere.

Git provides revision and integrity affordances, not acquisition authority or retention policy. A commit does not by itself establish source authenticity or acquisition provenance.

### Hermes and memory providers

Hermes controls the execution lifecycle and provider extension contract. A provider controls its own operational memory state. Neither should be authorised to mutate source or knowledge records by virtue of having memory tools or storage APIs.

## Candidate interface controls

Before implementation, the OE may need to define:
- which actor classes may invoke acquisition, re-ingestion, source replacement, deletion and context forgetting;
- whether raw captured revisions are immutable;
- whether all source updates create new revisions;
- how a source move or rename is distinguished from a new source;
- how derived knowledge dependencies are checked before deletion;
- whether human approval is required for destructive actions;
- how retention exceptions, unavailable source bytes and external copies are represented;
- which operations must be logged and whether logs are themselves immutable.

## Unresolved operator decision

The most fundamental unresolved policy is whether **captured source revisions are immutable**: after an acquisition event, should any change in bytes create a new revision while the earlier captured representation remains addressable, rather than allowing in-place overwrite?

This decision materially affects the source registry, LLM Wiki adapter, Obsidian editing relationship, Git strategy and deletion semantics. It should not be silently inferred from component defaults.

## Next bounded action

Await operator determination of the captured-source immutability rule before specifying mutation permissions or implementing a source registry. Other provider and component investigations can continue without committing to a storage substrate.
