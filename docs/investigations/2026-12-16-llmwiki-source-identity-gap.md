# LLM Wiki source identity and lineage gap — 2026-12-16

## Record identity and status

- **Record type:** source/derived-page identity investigation.
- **Status:** source-level findings; OE remediation options remain provisional.
- **Observer position:** assess the current LLM Wiki source-summary and derived-page model against the source-to-context lineage hypothesis.
- **Upstream identity:** `microsoft/llmwiki`, commit `32da49bf97743431a8cb3ff46e0e31c7fc629b18`.
- **Implementation status:** source and test inspection only; no LLM Wiki instance or test suite executed.

## Current source identity

At the inspected commit, the documented source-summary frontmatter includes:
- `type`;
- `title`;
- `source_path`, a relative path to the original source file;
- `ingested` and `created` dates;
- `tags`.

The source summary body includes the relative path, extension/type, byte size, ingestion date and a preview of approximately the first 500 characters. The raw source remains a separate file under `.wiki/raw/`.

The `listSources` implementation returns filename, relative path, size, last-modified time and extension. No stable source identifier, immutable revision identifier or content hash is present in the inspected source-summary schema or source-list result.

### Filename-derived summary identity

The ingestion implementation:
1. resolves and reads the source file;
2. obtains `basename(resolvedSource)`;
3. slugifies that basename;
4. creates `sources/{slug}-summary.md`;
5. treats the existence of that summary page as evidence that the source is already ingested.

The directory portion of the raw source path is not part of the summary slug. The duplicate check is against the resulting summary-page path.

**Inference from the implementation:** two different raw files with the same basename can map to the same summary page. The second ingestion can be treated as already ingested and skipped; a forced re-ingest can overwrite the existing summary with the other file's path and preview. Derived pages that reference the summary path would then point to a summary whose underlying source has changed without a distinct source-revision identity.

This is a source-code-derived collision risk, not a runtime collision reproduced in this investigation.

## Derived-page provenance

The documented `sources` frontmatter field is an array of wiki-relative paths to source-summary pages, for example `sources/article-summary.md`. It is not a source ID or content revision.

The MCP write tools:
- allow `wiki_create_entity` and `wiki_create_concept` to accept `sources`;
- allow `wiki_update_page` to accept `addSources`;
- require these values to be existing source-summary pages under `sources/`;
- explicitly ignore `addSources` for pages that list no sources.

The core `upsertDerivedPage` implementation adds a source page to a new derived page. When extending an existing page, it adds the new source only when the existing `sources` array is already non-empty. Thus an existing manually created page with no `sources` entry is not automatically upgraded to a source-linked page by that path. The MCP update-tool description confirms the same limitation for `addSources`.

The source relationship is page-level. The inspected model does not identify which sentence, claim or substructure of a derived page is supported by which portion of a source.

## Cleanup semantics

The inspected `fix.ts` and `ARCHITECTURE.md` define cleanup around source-summary page paths:
- entity/concept pages are deleted when all of their listed source-summary pages are definitely missing;
- pages with multiple source-summary dependencies remain while at least one dependency exists;
- pages without a `sources` array are never deleted automatically;
- raw paths, URLs and other non-summary references are treated as still present and do not participate in cleanup.

The inspected tests cover summary-page dependency cleanup, multi-source pages, malformed references, and the intentional treatment of raw paths/URLs as non-missing. A fixture in `tests/shared/wiki.test.ts` still contains a raw-path `sources: ['raw/turing-bio.txt']` example, while current cleanup recognises only summary-page paths. This is a historical/schema-compatibility signal, not evidence that raw paths participate in current cleanup.

The relevant tests were read but not run.

## Consequences for reconstructability

The inspected model provides useful provenance at the level of “this derived page depends on these source-summary pages”. It does not, on its own, provide:
- stable source identity independent of filename/path;
- immutable source-revision identity;
- content-hash verification;
- source acquisition provenance;
- exact claim/section-to-source mapping;
- a guaranteed link from a derived page to a specific source revision;
- automatic cleanup for all legacy/raw-path references.

A source-summary path is therefore a dependency locator inside one Wiki workspace, not a complete provenance identity.

## Candidate remediation boundary

These are options for further investigation, not decisions:

1. **OE-owned source identity mapping:** maintain stable source IDs and source revision IDs independently of LLM Wiki's filename-derived page paths, with mappings to raw paths, source-summary paths and derived page paths.
2. **Extended source-summary metadata:** add OE-specific source/revision fields to source-summary frontmatter, if the LLM Wiki lifecycle preserves them and the chosen ingestion/update path can write them safely.
3. **Separate acquisition/lineage sidecar:** preserve acquisition events, content hashes, source identity and transformation lineage outside the Wiki's current page-level `sources` field.
4. **Adapter-level enforcement:** ensure context projections and derived pages carry references to both the LLM Wiki record and the OE source/revision identity.

A sidecar or adapter could avoid changing LLM Wiki itself, but its persistence, authority and consistency semantics would need to be established. Adding custom frontmatter alone would not resolve the basename collision or the limited MCP metadata schema.

## Minimum unresolved design questions

- What constitutes a stable source identity across path moves, duplicate names and changed content?
- Which digest or upstream revision data is needed to identify an acquired source revision?
- How should an OE source identity map to LLM Wiki's raw path and source-summary page?
- How are existing derived pages with no source links handled when new evidence is added?
- Is page-level provenance sufficient, or are claim/section-level links required?
- How are raw-path legacy references migrated without losing their original meaning?
- Which component owns and validates the mapping when a source is re-ingested or removed?

## Next bounded action

Investigate an OE-owned source identity and acquisition record independently of LLM Wiki's current schema. Establish the minimum record fields and lifecycle for stable source identity/revision, then determine how LLM Wiki paths and derived pages could be mapped to it. Do not patch upstream LLM Wiki or create a production schema in this pass.


## Additional ingestion and write-path findings

The VS Code extension's `ensureInRaw()` copies an external selected file to `raw/<basename>` using `copyFile`, without a unique identity or collision check. This operation can overwrite an existing raw file before the core ingestion duplicate check runs. If the corresponding source-summary page already exists, the core ingestion path can then skip the file as already ingested. This creates a possible mismatch between the current raw bytes and the existing source summary/derived-page lineage. This is an implementation-derived risk, not a runtime failure reproduced here.

The inspected MCP write tools also expose a limitation in source dependency updates:
- `wiki_create_entity` and `wiki_create_concept` can accept existing source-summary page paths.
- `wiki_update_page.addSources` is ignored when the target page has no non-empty `sources` array.
- The relevant `upsertDerivedPage` path similarly adds a source to a new page or an already source-linked page, but does not create the dependency array for a pre-existing page without one.

The inspected tests cover source-summary dependency cleanup, multiple dependencies and raw-path/URL handling. A relevant fixture still contains a raw-path source reference, while cleanup intentionally ignores raw paths. No same-basename collision test was found in the specific test files inspected. Tests were not run.

## Cross-reference

See [Source persistence surfaces](2026-12-16-source-persistence-surfaces.md) for the Obsidian hidden-folder boundary and Git/Git LFS comparison, and [Source authority and mutation boundaries](2026-12-16-source-authority-mutation-boundaries.md) for the proposed mutation controls.
