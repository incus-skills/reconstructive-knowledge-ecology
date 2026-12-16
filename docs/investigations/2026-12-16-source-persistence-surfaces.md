# Source persistence surfaces — 2026-12-16

## Record identity and status

- **Record type:** comparative persistence-affordance investigation.
- **Status:** documentary observations; no source store selected.
- **Observer position:** compare Obsidian vault files, LLM Wiki raw sources and Git-backed storage against the provisional source identity/acquisition model.
- **Basis:** upstream documentation and source inspection.
- **Implementation status:** no vault, raw-source store, Git LFS configuration or source archive created.

## Obsidian vault

### Source-defined affordances

- A vault is a folder and its subfolders. Notes are stored as ordinary files, commonly Markdown.
- Plugins can access the filesystem; the Vault API provides file/folder operations and the Adapter API exposes hidden folders.
- The Vault API only exposes files visible inside the app. Files in hidden folders require the Adapter API.
- `Vault.read()` is intended when reading content that will be changed; `cachedRead()` is suitable for display. `Vault.process()` performs a read/modify operation without an intervening file change and is recommended for atomic modifications.
- The developer guidelines recommend `FileManager.processFrontMatter()` for atomic frontmatter updates.
- `Vault.delete()` removes a file without a trace; `Vault.trash()` moves it to the system trash or a local `.trash` folder.

**Sources**
- https://docs.obsidian.md/Plugins/Vault
- https://docs.obsidian.md/Plugins/Reference/TypeScript%20API/Vault
- https://docs.obsidian.md/plugins/releasing/guidelines

### Implications

The vault affords human editing and plugin-mediated file operations. It does not, by itself, establish an immutable revision history or source acquisition record. Any revision history depends on a separate mechanism such as Git or a sync/versioning service; Obsidian Sync's detailed versioning semantics were not examined in this pass.

The API's serial/atomic operations are useful within the Obsidian file-operation boundary. They do not establish a transaction spanning Obsidian, LLM Wiki, an external agent or other filesystem writers.

### Obsidian–LLM Wiki hidden-folder boundary

LLM Wiki's workspace directory is `.wiki/`. If Obsidian opens the containing project directory as its vault, `.wiki/` is hidden and is not visible through the normal Vault API. An integration would need to use the Adapter API or open `.wiki/` itself as a vault root. This is a concrete interface constraint, not a proven integration.

No Obsidian vault, plugin or sync configuration was inspected locally.

## LLM Wiki raw-source collection

### Source-defined affordances

- LLM Wiki stores raw source files in `.wiki/raw/`, with source summaries and generated knowledge pages in separate subdirectories.
- Its documentation says raw sources are not modified by the normal synthesis process.
- The VS Code extension's `ensureInRaw()` copies an external file to `raw/<basename>`; if the file is already within the workspace it uses the existing path.
- The copy operation uses `copyFile` to that basename destination without a collision check or a unique source identity.
- The core ingestion path derives the source-summary page from the basename slug and uses the summary page's existence for duplicate detection.
- The source-summary schema records relative source path, type/extension, size, dates and preview; no content hash or immutable source revision is established.

**Upstream identity**
- Repository: https://github.com/microsoft/llmwiki
- Inspected commit: `32da49bf97743431a8cb3ff46e0e31c7fc629b18`
- Inspected paths: `packages/vscode/src/commands.ts`, `packages/core/src/ingest.ts`, `packages/core/src/sources.ts`, `packages/core/src/init.ts`.

### Implications

The raw directory is a convenient source collection, but not a versioning or source-identity mechanism by itself.

The external-file copy path can overwrite an existing `raw/<basename>` file. In that case the summary path may already exist and ingestion can be skipped, leaving the summary page associated with a previous representation while the raw bytes have changed. This is an implementation-derived risk, not a reproduced runtime failure.

If the raw directory is tracked by Git, Git may preserve successive file contents at commits. That would supply a revision history for tracked bytes, but it would not automatically create a logical source identity or acquisition event. The OE would still need to map Git blob/commit identities to source IDs and LLM Wiki page paths.

## Git-backed storage

### Source-defined affordances

Git stores file contents as blobs and directory structures as trees. Commits refer to a tree snapshot, parent commits, author/committer metadata, timestamps and a message. Git objects are immutable after creation and identified by a hash of their type and content; exact contents can be recovered while the object remains available.

**Source**
- https://git-scm.com/docs/gitdatamodel.html

### Implications

Git can provide:
- content-addressed identities for tracked file contents;
- commit-level snapshots of a collection;
- explicit parent relationships and branches;
- a recoverable history of tracked revisions, subject to object retention and reference/history management.

Git does not automatically record:
- why a source was acquired;
- the original source locator or publisher;
- the acquisition method and observer position;
- whether the file is source evidence, reconstruction, synthesis or operational memory;
- the transformation that produced a derived representation.

Commit author/committer fields record the values written into the commit; they are not, by themselves, proof of identity or source authority.

### Large files and Git LFS

Git LFS stores a pointer file in the repository and keeps the actual large-file content elsewhere. The pointer records an SHA-256 object identifier and size. A clone without Git LFS receives the pointer rather than the original content. GitHub source archives may also omit LFS objects unless repository settings include them.

**Sources**
- https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage
- https://docs.github.com/en/enterprise-cloud%40latest/repositories/working-with-files/managing-large-files/collaboration-with-git-large-file-storage

Therefore, a Git commit containing an LFS pointer does not by itself guarantee that the underlying source bytes are available to every reconstruction environment. The LFS object store, permissions, availability and archive behaviour are part of the persistence boundary.

## Comparative relationship

| Surface | Useful affordance | Identity/revision evidence | Main limitation for OE source reconstruction |
|---|---|---|---|
| Obsidian vault | Human-readable/editable local files; plugin file APIs | Path and file state; external versioning may be added | Vault alone does not establish immutable revisions, acquisition provenance or cross-tool transaction semantics |
| LLM Wiki raw | Convenient raw-file collection associated with summaries and generated knowledge | Relative path, size, modification time, summary path | Basename copy/summary collisions; no content hash or stable source ID in inspected schema; no version history by itself |
| Git | Content-addressed blobs and commit snapshots with parent lineage | Blob/object ID and commit/tree identity | Does not record source acquisition semantics; large-file objects may live outside the repository; history/object retention must be managed |

These surfaces are complementary rather than interchangeable:
- Obsidian can provide a human-facing editing environment.
- LLM Wiki can provide source ingestion and knowledge synthesis.
- Git can provide version history for files it actually tracks.
- An OE-owned acquisition/identity record can connect these without making any one component the source of all authority.

## Provisional source-persistence boundary

The following is a relationship hypothesis, not a selection:

1. A source acquisition operation records the logical source, captured revision and acquisition event.
2. The original bytes or a resolvable retained artifact are stored in a persistence location appropriate to their size, rights and retention requirements.
3. Git may version source files and metadata when they are suitable for repository storage; Git LFS or another object store may be needed for larger artifacts.
4. LLM Wiki receives a working copy or reference and creates application-local source-summary and derived-page records.
5. Obsidian may present or edit selected Markdown material, subject to the hidden-folder and authority boundaries.
6. OE mappings preserve the relation between source IDs/revisions, Git blob/commit identities, LLM Wiki paths and any later context projections.

The OE source record must remain independent of mutable paths and component-local identifiers. A component can provide a locator or revision affordance without owning the complete source identity model.

## Unresolved questions

- Which source classes can be retained as original bytes, and which are pointer-only due to rights, size or access restrictions?
- Is Git an acceptable persistence mechanism for the intended source volume and binary content?
- Would Git LFS or an external object store be required, and who guarantees object availability?
- Should Obsidian open the LLM Wiki `.wiki/` folder as a vault, use the Adapter API, or remain separate?
- Which files are human-editable, agent-editable, or immutable after acquisition?
- What deletion and retention policy applies across vault, raw-source folder, Git history, LFS/object store and backups?
- Who is authorised to re-ingest, overwrite or remove a source?
- Does the OE need a separate source registry and content-addressed artifact store, or can the source acquisition record live in the parent repository?

## Next bounded action

Reconstruct the authority and mutation boundaries across the source lifecycle: who may acquire, modify, re-ingest, supersede, move or delete each source representation, and which system records each event. Do not choose a persistence substrate until those authority and retention constraints are established.


### Hidden-folder interaction with Obsidian

The `.wiki/` directory used by LLM Wiki is hidden. If Obsidian opens the containing workspace as its vault, the normal Vault API does not expose that folder; access would require the Adapter API or opening `.wiki/` itself as the vault root. The architecture diagram's “Obsidian read-only” depiction does not establish which arrangement is intended or configured.

See [Source authority and mutation boundaries](2026-12-16-source-authority-mutation-boundaries.md) for the proposed distinction between live editable notes and captured source revisions.
