# Candidate affordance reconnaissance — 2026-12-16

## Record identity and status

- **Record type:** source-level candidate investigation.
- **Status:** preliminary; documentary observations only.
- **Observer position:** investigating candidate components and possible relationships for the OE₁ design ecology.
- **Access date:** 2026-12-16.
- **Implementation status:** no candidate installed, configured, integrated or tested.
- **Architectural status:** no component role, relationship, interface contract or submodule boundary approved.

This record captures a bounded first pass over the candidate register. It does not establish a preferred stack or assume that the candidate list is exhaustive.

## Governing distinction

OE₁ is the design ecology. Its design resides in interfaces, relationships and contracts; participating components provide affordances. OE₂ is the information ecology arising through OE₁'s operation. The source-handling and knowledge products of a candidate component may participate in OE₂, but they are not thereby the design of OE₁.

Keep separate:
- a component's documented capability;
- an affordance available in a particular configuration;
- a possible relationship to another component;
- a proposed interface contract;
- the observed behaviour of an actual integration.

Only the first is directly available from the documentation reviewed here. The remainder require further investigation or enactment.

## Candidate observations

### 1. Obsidian

**Source-defined observations**

- Obsidian describes a vault as a folder on the local filesystem containing Markdown plain-text notes and other files.
- Vault content can be accessed by other file tools and editors; Obsidian refreshes its view after external changes.
- Vault synchronisation is not inherent in the file format: Obsidian documents first-party and third-party synchronisation approaches, including Git.
- Vault-specific configuration, including themes and community plugins, resides in the vault's `.obsidian` directory.
- The developer Vault API exposes file and Markdown operations; access to hidden files is distinguished from access through the normal Vault API.

**Sources**
- https://obsidian.md/help/data-storage
- https://obsidian.md/help/sync-notes
- https://docs.obsidian.md/Plugins/Vault

**Interpretive boundary**

The file-based vault is a possible shared persistence surface, not an established system-of-record contract. File accessibility does not establish safe concurrent editing, conflict resolution, provenance, access control or semantic agreement between consumers. The role of Obsidian as a human-facing editor, a knowledge environment, a source collection, or some combination remains unresolved.

No Obsidian version, vault configuration or plugin set was inspected locally.

### 2. LLM Wiki

**Source-defined observations**

- The upstream project identifies LLM Wiki as a VS Code extension with a core package and an MCP server, and also provides an agent-plugin distribution.
- Its documented data organisation separates human-owned raw source documents, LLM-maintained Markdown wiki pages, and a co-evolved `AGENTS.md` schema/conventions layer.
- Its extension supports ingestion, indexing, search, linting, source removal and wiki maintenance.
- Its MCP surface includes read operations and write/update/delete operations. The server can be bound to a specified wiki root; otherwise it has workspace discovery behaviour.
- The architecture document depicts Obsidian as a read-only human interface. That is a source-authored architectural representation, not evidence that an Obsidian integration has been configured or tested in this OE.
- The README describes source removal as an explicit operation that can remove a raw source and pages derived only from it. Thus “immutable” describes the LLM's ordinary treatment of raw source content, not an absolute prohibition on an authorised removal operation.

**Upstream identity**
- Repository: https://github.com/microsoft/llmwiki
- Default branch: `main`
- Inspected upstream commit: `32da49bf97743431a8cb3ff46e0e31c7fc629b18`
- Inspected records: `README.md`, `ARCHITECTURE.md`
- The inspected commit is a dependency update; it is used as a source identity, not as evidence that the entire current main branch was tested.

**Interpretive boundary**

LLM Wiki offers a concrete source-ingestion and derived-wiki capability with an MCP interface. Its three-layer ownership arrangement is relevant to authority and provenance questions, but it is not automatically suitable as the OE's complete preservation model. In particular, the project must investigate whether the distinctions needed for reconstruction survive ingestion, synthesis, correction, deletion and re-ingestion.

The MCP interface is a possible relationship surface for an agent harness. No contract with Hermes or Obsidian is established by the presence of MCP tools.

### 3. Hermes

**Source-defined observations**

- The upstream project describes Hermes as an agentic harness with multiple execution surfaces, tools/toolsets, skills, persistent memory, session search, scheduled work and subagent delegation.
- The harness supports multiple terminal execution backends and external integrations. These are capabilities of the upstream product, not capabilities verified in an OE deployment.
- Hermes has a documented memory-provider extension point distinct from its built-in memory files and distinct from context-engine plugins.

**Upstream identity**
- Repository: https://github.com/NousResearch/hermes-agent
- Default branch: `main`
- Inspected upstream commit: `5a5164914337892860a8c7b85c8712f85b888fb3`
- Inspected records: `README.md`, `apps/docs/content/en/developer-guide/memory-provider-plugin.md`, `agent/memory_provider.py`

**Interpretive boundary**

Hermes is a candidate execution environment, not the definition of the OE's architecture. Its own agent, memory, skills, tool and delegation mechanisms must be distinguished from the OE₁ interfaces and contracts that may use them. Runtime-specific facilities should not be promoted into runtime-independent requirements without evidence.

No Hermes deployment, profile, tool permissions, memory configuration or agent workflow was inspected or tested.

### 4. Harness memory plugin

**Source-defined observations, conditional on Hermes as the host**

Hermes documents a `MemoryProvider` abstract base class and a provider-plugin mechanism. Its documentation describes:
- a single selected external provider via `memory.provider`;
- provider discovery from bundled, user, project-local (opt-in) and Python package-entry-point locations;
- an explicit lifecycle including availability checks, initialization, per-turn hooks, optional prefetch/synchronisation, tool dispatch and shutdown;
- optional hooks around session end and pre-compression;
- a checkpoint API that can make some lossy context-compression paths fail closed when a provider explicitly implements the required durable checkpoint contract.

These are host-defined extension contracts. A provider may be distributed as a directory or package, but independent packaging alone does not establish independent authority, lifecycle or a need for a Git submodule.

**Source**
- https://github.com/NousResearch/hermes-agent/blob/5a5164914337892860a8c7b85c8712f85b888fb3/apps/docs/content/en/developer-guide/memory-provider-plugin.md
- https://github.com/NousResearch/hermes-agent/blob/5a5164914337892860a8c7b85c8712f85b888fb3/agent/memory_provider.py

**Unresolved identity**

The OE candidate register says “a harness memory plugin” but does not name a particular provider or establish that Hermes is its intended host. The Hermes provider mechanism is therefore a relevant observed extension point, not an identification or selection of the candidate plugin.

### 5. Reconstruction foundation

The candidate register currently describes this as a capability area rather than a named upstream component. Its boundaries cannot yet be assessed as a repository, application or plugin.

The requirement to reconstruct source structure, transformations, provenance and relationships is an OE-level concern. It should not be prematurely assigned to a single product. Investigation must determine which participating components provide which affordances, and which relationships or contracts are needed to preserve reconstructability across their operation.

## Candidate relationships visible for further investigation

These are **relationship hypotheses**, not approved interfaces:

1. **Obsidian ↔ Markdown/vault files:** possible file-level exchange through a shared filesystem. Concurrency, authority, metadata, plugin effects and conflict handling are unexamined.
2. **LLM Wiki ↔ raw source collection:** documented ingestion and derived-page relationships. The treatment of source identity, deletion, revision and transformation lineage needs direct examination.
3. **LLM Wiki ↔ agent harness:** the MCP server offers a possible tool interface. Required permissions, read/write boundaries, error semantics and provenance obligations have not been specified.
4. **Hermes ↔ memory provider:** Hermes defines a host-side extension contract. The actual provider, its data authority, persistence model and independent lifecycle are unknown.
5. **Obsidian ↔ LLM Wiki:** the LLM Wiki architecture depicts Obsidian as read-only, but the actual shared-vault arrangement and its operational semantics have not been verified.
6. **All candidates ↔ OE₁:** no candidate's role in the design ecology has been established. Their affordances do not, individually or collectively, constitute the design.

## Submodule implications at this stage

No submodule admission condition is satisfied merely by these observations.

- Obsidian is an external application; this does not make its application source a submodule of the OE.
- LLM Wiki is an independently maintained repository, but the OE-specific adapter, configuration, interface contracts and integration evidence would remain parent-repository concerns. A concrete pinning requirement has not been established.
- Hermes is an independently maintained harness; the OE has not established a need to vendor or pin its source as a submodule.
- A Hermes memory provider may be bundled, user-installed, project-local or package-distributed. The provider's actual identity and lifecycle must be established before considering a boundary.
- The reconstruction foundation is not yet a named component.

The existing deferred submodule decision remains unchanged.

## Unresolved questions

- What role is intended for Obsidian, and which data is it authoritative to create or modify?
- Is the LLM Wiki raw/wiki/schema ownership arrangement compatible with the distinctions OE₂ must preserve?
- How are source revisions, derived pages, transformations, contradictions and deletion lineage represented and recovered?
- Is the intended memory plugin for Hermes? If so, which provider is under consideration?
- Which memory state is human-authored, source-derived, synthesised, operational, or selected as agent context?
- What authority and persistence boundaries exist between a harness's native memory and an external provider?
- Which integration paths are actually required: shared files, MCP, plugin APIs, or another mechanism?
- What failure, conflict, permission and recovery behaviour must the interfaces expose?
- What evidence would establish reconstructive sufficiency for a particular OE₂ observer position?

## Methodological references consulted

- Operational Method Ecology: documentation/ingress definition and current-position record. These inform preservation, observer-position and control distinctions; the source OE's own stopped traversal is not imported as the state of this OE.
- Open-baffle-lab: *Interface contracts, cross-terrain observation and subsidiarity*, explicitly marked provisional investigative synthesis. Used as a methodological reference, not a universal component taxonomy.
- Canonical Diagram Policy revision 2.3 and its associated diagram-policy skill. No diagram was authored in this pass.
- MFHIS repository identity was confirmed, but its root `README.md` lookup returned not found. No MFHIS proposition is adopted from this incomplete review.

## Work not performed

- No software installation or configuration.
- No runtime integration or interoperability test.
- No permission/security review.
- No performance, reliability or reconstruction-sufficiency validation.
- No diagram authoring.
- No component selection, contract approval or submodule creation.


## Further source-level investigation: LLM Wiki file and source-authority boundary

At upstream commit `32da49bf97743431a8cb3ff46e0e31c7fc629b18`, the source implementation clarifies the documented workflow:

- The VS Code extension copies an external selected file into `.wiki/raw/` using its basename. A file already inside the workspace is used in place.
- The core ingestion path reads the raw file, detects an existing summary by a slug derived from the basename, and writes a summary page under `wiki/sources/`. The summary records `source_path`, type/extension, byte size, ingestion/creation dates and a preview of the first 500 characters. It also updates `index.md` and appends to `log.md`.
- The source list exposes name, relative path, size, modification time and extension. The inspected ingestion and source-list code does not record a content hash.
- Duplicate detection and summary naming use the source basename rather than its full relative path. **Inference:** two raw files with the same basename can collide in the summary namespace; this was not exercised in a running installation.
- The smart-ingest workflow is explicitly more than mechanical extraction: the LLM analyses the source, creates entity/concept pages, crosslinks and enriches existing pages. Its worked example includes model-supplied knowledge beyond the source. These outputs must therefore not be treated as direct source evidence without further provenance controls.
- Entity/concept pages can list source-summary dependencies. Cleanup removes a source summary and deletes derived entity/concept pages only when all recorded summary dependencies are gone. The cleanup mechanism relies on summary-page paths, not content-addressed source identity.
- The Obsidian reference appears in the upstream architecture diagram as a read-only Markdown reader. A repository-wide source search at this commit found no Obsidian-specific implementation; the diagram does not establish an actual Obsidian integration or enforce read-only access.

**Inspected source files:** `packages/vscode/src/commands.ts`, `packages/vscode/src/extension.ts`, `packages/core/src/ingest.ts`, `packages/core/src/sources.ts`, `packages/core/src/fix.ts`, `packages/core/src/ingest-context.ts`, `docs/workflows/smart-ingest.md`, `docs/mcp-tools.md`, `ARCHITECTURE.md`.

**Implications for the OE investigation:** the raw directory, source-summary layer, generated knowledge pages and agent-supplied enrichments are distinct states. The current implementation's source links are summary-page dependencies, not demonstrated claim-level lineage or content-hash revision identity. The OE must not assume that the LLM Wiki source model alone satisfies its reconstruction requirements.

This remains documentary source analysis; no Obsidian or LLM Wiki instance was installed or tested.

## Harness memory-provider boundary

The separate record [Harness memory-provider boundary](2026-12-16-memory-provider-boundary.md) investigates Hermes's provider contract, its standalone-plugin distribution policy and Holographic as one non-selected provider sample. The generic memory candidate remains a context-supply capability, not a named provider.
