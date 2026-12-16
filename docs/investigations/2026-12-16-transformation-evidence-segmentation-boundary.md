# Transformation and evidence-segmentation boundary — 2026-12-16

## Record identity and status

- **Record type:** source-level transformation boundary reconstruction.
- **Status:** documented candidate affordances and gaps; no extraction component or schema selected.
- **Primary upstream:** `microsoft/llmwiki`, commit `32da49bf97743431a8cb3ff46e0e31c7fc629b18`.
- **Observer position:** investigate how a captured source representation becomes extracted/normalized evidence and source-relative segments, without allowing transformation to erase the identity or structure of its input.
- **Implementation status:** source inspection only; no extraction runtime, parser, OCR or adapter was executed.

## Boundary under examination

The transformation boundary sits between:
1. a captured source representation (or an explicitly pointer-only source);
2. a derived representation produced by parsing, decoding, OCR, normalization, chunking or extraction;
3. evidence segments addressable within the source or derived representation;
4. observations and reconstructions made from those segments.

These are not interchangeable artifacts. A transformed representation can improve access, but it may also omit, reorder, normalize or infer material. The boundary must expose what transformation occurred and what was not preserved.

## LLM Wiki transformation path at the inspected commit

### Mechanical ingestion

The inspected `packages/core/src/ingest.ts` implementation:
- resolves the source path and reads the source using `readFile(..., 'utf-8')`;
- obtains filesystem stat metadata;
- derives the summary page from a slug of the source basename;
- checks whether that summary page already exists;
- if not forced and the summary exists, returns `skipped`;
- creates a source-summary page containing the relative source path, extension/type, byte size, ingestion date and an excerpt of the first approximately 500 characters;
- updates the index and appends an ingestion event to the log.

No segment records, stable source-relative ranges, branch references, extraction maps or content hashes are produced by this function.

### Contextual ingest

The inspected `packages/core/src/ingest-context.ts` implementation:
- detects a content type from the file extension;
- excludes PDF, Word and rich-text types from its text-based keyword analysis;
- for other types, reads the source as UTF-8 and counts words;
- extracts up to 200 unique keywords from an initial text window (approximately 2,000 characters);
- uses the first 20 keywords to query the existing wiki;
- returns related pages, excerpts and suggested actions.

This is a context-discovery affordance, not a source segmentation or evidence extraction interface. It does not return stable source-relative locations for the keywords or related-page matches.

The core mechanical ingest path still reads the source as UTF-8 to create its preview. The inspected files do not show a PDF/DOCX parser or OCR path for producing a faithful text representation. The workflow documentation lists PDF and DOCX as supported source types, but the inspected implementation path does not establish how their internal structure is extracted. This is a documented implementation gap in the examined path, not a claim about uninspected extensions or external tools.

### Smart-ingest synthesis

The upstream smart-ingest workflow describes a second stage after mechanical ingestion:
- an agent analyses the returned context;
- creates entity and concept pages;
- adds crosslinks;
- enriches existing pages;
- runs wiki lint.

The worked example explicitly notes that the LLM-generated concept content includes information synthesized from its training knowledge, beyond what the source article itself contains.

This means the workflow produces several materially different outputs:
- mechanical source summary;
- agent-selected entities and concepts;
- synthesized explanatory content;
- page links and enrichments.

The inspected workflow does not establish claim-level or sentence-level evidence links from synthesized content back to exact source segments. The source dependency array is page-level and points to source-summary pages.

## Candidate affordances beyond LLM Wiki

### Obsidian

Obsidian exposes local files and Markdown content through its Vault and Adapter APIs. The inspected documentation supports file access and mutation but does not define a general source-aware segmentation, OCR, parser or transformation-provenance contract.

A plugin or external process could perform transformations, but this is a possible extension, not an evidenced built-in capability. Hidden `.wiki/` visibility remains a separate integration constraint.

### Git and Git LFS

Git supplies file-level snapshots, blob identities, commits and diffs for tracked content. A diff can expose changes between file revisions, but it is not automatically a semantic segment map or a record of extraction transformations.

Git LFS supplies access to large content through its external object store and pointer references. It does not provide parsing, segmentation or evidence attribution.

### Hermes and memory providers

The harness can orchestrate tools and providers, while memory providers can expose stored facts or snippets. Their provider-local fact/page/resource references do not automatically identify exact source segments or preserve a source transformation chain.

A memory record that cites an upstream resource is not thereby a source extraction record.

## Transformation boundary requirements suggested by the perturbations

| Candidate requirement | Boundary behaviour to investigate |
|---|---|
| Input identity | Every transformation identifies the exact captured source representation or pointer and upstream revision used. |
| Transformation identity | Record transformation type, tool/model/parser version, configuration and execution time. |
| Output identity | Give the derived representation its own identity and integrity reference where applicable. |
| Source-relative location | Preserve page, heading, paragraph, byte/character range, turn, message, branch, timestamp or repository path/commit as available. |
| Structure preservation | Retain order, adjacency, nesting, branch/parent relationships and source-native identifiers where the format exposes them. |
| Transformation map | Where normalization or OCR changes offsets/structure, preserve a mapping from output segments to input regions when feasible. |
| Coverage | Report complete, partial, omitted, inaccessible, failed or ambiguous regions. |
| Extraction vs inference | Distinguish deterministic parsing/OCR/extraction from model-selected observations, inferred relations and generated explanation. |
| Evidence attribution | A claim or observation should refer to one or more exact evidence segments where that relationship is actually supported. |
| Reproducibility | Preserve enough tool/version/configuration information to repeat or compare a transformation where feasible. |
| Limitations | State what the source format or transformation made unavailable or unreliable. |

Not all transformations can be deterministic or reversible. The contract should state the actual property rather than assume reversibility.

## Candidate transformation sequence

This is a relationship model, not a mandatory linear process:

1. Resolve the source identity and exact captured representation.
2. Inspect source-native structure and determine what the adapter can expose.
3. Select a transformation appropriate to the source type and task.
4. Produce a derived representation with its own identity and transformation provenance.
5. Produce source-relative evidence segments or explicit derived-representation locators.
6. Record coverage, omissions, uncertainty and mapping limitations.
7. Allow observation/reconstruction to refer to evidence segments without rewriting them as source facts.

An agent may perform an interpretive pass over a derived representation, but the output must remain distinguishable from the extracted evidence.

## Implications for current candidates

| Candidate | Transformation affordance evidenced | Boundary gap |
|---|---|---|
| LLM Wiki | UTF-8 source read, first-500-character summary preview, keyword extraction for context query, LLM-directed entity/concept synthesis | No source-relative segments, extraction map or claim-level attribution in inspected path |
| Obsidian | File and Markdown access through Vault/Adapter APIs | No built-in source transformation or segment provenance contract evidenced |
| Git/Git LFS | File revisions, blob/commit identity and diffs | No semantic extraction, source-to-segment mapping or transformation record |
| Hermes | Tool orchestration and memory-provider access | No source extraction contract inherent in harness/provider boundary |
| External parser/OCR/segmenter | Not yet identified or inspected | No candidate or contract established |

## Tensions retained from the historical perturbations

- PERT-01's forward, reverse, overlapping and targeted chunking is a useful perturbation, but no current candidate has been shown to implement it as source-aware segmentation.
- PERT-01's interactional-development reconstruction requires preserving turns, branches and adjacency where the source exposes them. A flat transcript is not an equivalent representation.
- PERT-02's source/observation/reconstruction separation requires that extracted evidence remain distinct from subsequent observation and synthesis.
- PERT-02's provenance/TLR/RSR distinction means a segment link alone does not establish developmental lineage or reconstructive sufficiency.
- Both proposals imply that transformations and omissions must remain visible; neither identifies a currently selected implementation.

## Provisional findings

1. The inspected LLM Wiki ingestion path is a source-summary and contextual discovery path, not a source segmentation pipeline.
2. The smart-ingest workflow is an LLM-assisted knowledge synthesis workflow; its generated content must not be treated as direct extraction without further evidence attribution.
3. Obsidian and Git provide file-level access/version affordances but no demonstrated semantic transformation boundary.
4. Hermes and memory providers can orchestrate or retain context but do not inherently provide source-segment lineage.
5. Source-relative location, transformation identity, output identity, coverage and extraction/inference separation are candidate contract requirements.
6. No candidate currently inspected provides the complete transformation/evidence boundary required by the two perturbations.
7. This is a gap in the present evidence, not proof that no suitable component exists.

## Unresolved questions

- Which source formats are in the initial OE₂ terrain, and which structural features must remain addressable?
- Which transformations are required: decoding, PDF parsing, OCR, HTML extraction, conversation-tree parsing, Git diff extraction or others?
- What stable locators can be maintained for dynamic or mutable source formats?
- When a transform changes offsets, what mapping is required to return to the original source?
- How should generated model summaries and interpretations cite evidence without overstating support?
- Is segment identity tied to a source revision, a derived representation, or both?
- Which transformation operations need reproducibility, and which only need provenance and limitation records?
- What is the minimum useful evidence unit for later reconstruction in each source class?

## Next bounded action

Choose a small, source-format-defined pilot set and specify the evidence-segmentation acceptance questions for each format before selecting a parser or segmenter. The pilot should distinguish at least one linear text source and one structurally non-linear or versioned source if both are in scope. Do not treat a component's ability to produce summaries as evidence that it can preserve reconstructive structure.
