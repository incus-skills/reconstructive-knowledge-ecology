# Source identity and acquisition record hypothesis — 2026-12-16

## Record identity and status

- **Record type:** source identity and acquisition model reconstruction.
- **Status:** provisional data-model hypothesis; not an adopted schema or storage design.
- **Observer position:** identify the minimum source identity and acquisition semantics needed to preserve provenance independently of candidate applications.
- **Basis:** LLM Wiki source-schema inspection, Obsidian file/vault affordances, provider source-reference investigation and the project's epistemic/provenance ingress.
- **Implementation status:** no source registry, archive or database created.

## Identity problem

A source filename, path, URL, Wiki page path, provider URI and content revision are different things.

The current LLM Wiki source-summary path is derived from a basename slug. Its `source_path` is a relative path locator, while derived pages refer to source-summary paths. Neither field establishes an immutable source identity or revision. Provider-specific identifiers such as Holographic fact IDs, OpenViking resource URIs and CortexLayer page IDs have their own scope and authority.

The OE therefore needs to distinguish the logical source, a particular acquired representation of that source, and the event through which that representation entered the ecology.

## Three identity layers

The following names are illustrative, not a final field schema.

### 1. Logical source identity

A stable `source_id` identifies the source record as an object of investigation across location changes and revisions.

It should not be generated solely from:
- filename or title;
- current filesystem path;
- URL string without preserving the observed locator;
- an LLM Wiki summary-page slug;
- a provider-local memory/resource/page ID.

An OE-assigned identifier may be required where no reliable upstream identity exists. A known DOI, repository identity or upstream record ID may be retained as an additional external identifier, not silently substituted for the OE identity.

### 2. Acquired source revision

A `source_revision_id` identifies a specific acquired representation of the source.

Candidate semantics:
- retain the original bytes where permitted and feasible;
- compute an integrity digest over the captured byte representation;
- record digest algorithm, digest value, byte length, media type and encoding where known;
- retain upstream revision identifiers, ETags, publication/version identifiers or commit IDs where available;
- distinguish original source bytes from extracted text, OCR, parsed structures and normalized representations.

A content digest identifies byte equality; it does not establish that two acquisitions have the same authorship, authority, provenance or semantic role. Two distinct source records may point to identical content while retaining separate acquisition histories.

If the source bytes cannot be retained, record that the source is pointer-only and explicitly limit what can later be reconstructed.

### 3. Acquisition event

An `acquisition_id` identifies a particular observation or retrieval event. The same source revision may be acquired more than once.

Candidate event attributes:
- source identity and revision;
- observed locator and any canonical locator;
- acquisition timestamp;
- source-reported publication/modification time, distinguished from acquisition time;
- acquisition method and tool/version;
- actor or process responsible for acquisition;
- collection reason or investigative context;
- access/authority conditions and any relevant restrictions;
- success, partial capture, failure or pointer-only status.

The acquisition event preserves observer position and provenance. It is not collapsed into the source's own publication date or file modification time.

## Candidate record envelope

A future source record may need the following groups. Field names and storage format remain open.

| Group | Candidate information | Purpose |
|---|---|---|
| Identity | logical source ID; acquired revision ID; acquisition event ID; upstream identifiers | Distinguish source, representation and observation |
| Locator | original URL/path; observed path; canonical locator if known | Preserve how the source was found and where it was located |
| Content/integrity | retained artifact reference; digest algorithm/value; byte size; media type; encoding | Verify and retrieve the captured representation |
| Temporal | acquired time; source-published time; source-modified time; recorded time | Preserve distinct time bases |
| Provenance | author/publisher where known; acquisition actor; method/tool/version; collection reason | Preserve origin and observer position |
| Authority | source authority, human contribution, external publication or unknown | Avoid conflating source presence with truth |
| Lifecycle | current, superseded, unavailable, pointer-only, deleted, retention-limited | Represent changes without silently overwriting history |
| Relations | derived reconstruction IDs; knowledge record IDs; context projection IDs | Enable traversal through transformations |

This is a candidate envelope, not a requirement that every source has every field. Unknown values should remain unknown rather than be inferred from filenames or paths.

## Identity and lifecycle rules to investigate

1. **Path change:** moving a source does not automatically create a new logical source if identity is established; the observed locator history remains available.
2. **Content change:** a materially changed acquired representation receives a distinct revision identity.
3. **Repeated acquisition:** the same bytes may have one content identity but multiple acquisition events.
4. **Duplicate names:** equal basenames do not establish source identity.
5. **Duplicate content:** equal content digests do not collapse distinct sources or acquisition provenance.
6. **Re-ingestion:** a new acquisition/revision must not silently overwrite the previous revision's identity or downstream lineage.
7. **Deletion:** deletion is a lifecycle event with explicit authority and scope; it does not automatically erase every derived record or operational memory copy.
8. **Unavailable source:** an external locator that no longer resolves remains an unavailable reference, not proof that the source never existed.
9. **Partial capture:** missing pages, failed extraction or incomplete content must be recorded as limitations.
10. **Transformation:** OCR, parsing, normalization and summarisation create derived artifacts with their own identity and transformation provenance.

## Relationship to LLM Wiki

LLM Wiki can continue to provide source-summary pages and derived knowledge pages, but its paths should be treated as application-local locators.

A candidate mapping could connect:

- OE logical source ID;
- OE acquired source revision ID;
- acquisition event;
- retained raw artifact or pointer;
- LLM Wiki raw path;
- LLM Wiki source-summary page path;
- LLM Wiki derived page path and revision.

The LLM Wiki `sources` array can continue to express local page-level dependency. An OE mapping would be needed to resolve that path to the source identity and acquired revision. A derived page with multiple source summaries would map to multiple source/revision pairs.

The mapping must detect when:
- a summary path has been overwritten by a forced re-ingest;
- a source path now refers to different bytes;
- a source-summary path is missing;
- a derived page has incomplete source dependencies;
- the LLM Wiki page has been updated without a corresponding OE lineage update.

The OE should not rely on LLM Wiki's basename slug as the primary key.

## Relationship to Obsidian

An Obsidian vault can expose local Markdown files and other artifacts through the filesystem and plugin APIs. That affords human editing and file exchange, but the vault path is not by itself an immutable source identity.

If a vault file is a source, a capture operation must distinguish:
- the live mutable note;
- the captured bytes/revision at a particular time;
- the author/editor and acquisition context;
- later revisions and derived knowledge.

Git history or another versioning mechanism may contribute revision evidence when present, but no such mechanism is established for the candidate vault.

## Relationship to reconstruction and context

A source revision can produce one or more reconstructed artifacts. Each transformation should reference the exact input revision(s), tool/version and output identity.

Knowledge synthesis can then reference the reconstruction and source evidence it used. Agent context can project selected knowledge or source-derived items, but must preserve the source/knowledge references and its own projection identity.

This separates:
- original source evidence;
- reconstructed structure;
- interpretation and synthesis;
- operational agent context.

The agent-context provider does not become the source registry or historical archive merely because it stores derived facts with provenance metadata.

## Candidate ownership boundary

The source identity model is an OE-level requirement. Its implementation could be a registry, manifest, database, content-addressed store or another mechanism. No storage component is selected.

The parent OE repository should own the semantic requirements and mappings. Whether the actual source bytes belong in this repository, a connected library, a separate store or the original source system is unresolved and depends on source size, rights, retention, access and reconstruction needs.

## Unresolved questions

- Which source types require byte-preserving snapshots?
- What is the minimum digest and upstream revision information needed for each source class?
- What should happen when a source cannot be retained?
- Which identifiers are available from Obsidian, LLM Wiki, external repositories and URLs?
- Does the OE need a persistent source registry separate from the knowledge environment?
- How should registry updates remain consistent with LLM Wiki re-ingestion and source removal?
- Which sources may be copied into the OE's own storage, and under what authority/retention conditions?
- What is the appropriate representation for a source that is a live web page, a mutable Git repository, a local file or a human-authored note?

## Next bounded action

Compare the candidate source-persistence surfaces—Obsidian vault files, LLM Wiki's `.wiki/raw/` collection and Git-backed storage—against this identity/acquisition hypothesis. Establish which affordances each actually provides for revision history, byte integrity, metadata, retention and recovery. Do not select a source store or create a registry until those boundaries are evidenced.


## Authority and mutation boundary

The source identity model depends on who may acquire, revise, supersede, move or delete each representation. See [Source authority and mutation boundaries](2026-12-16-source-authority-mutation-boundaries.md). The captured-source immutability rule remains an operator decision and is not assumed by this hypothesis.
