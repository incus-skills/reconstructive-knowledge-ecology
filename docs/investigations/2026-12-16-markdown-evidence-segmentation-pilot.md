# Markdown evidence-segmentation pilot — 2026-12-16

## Record identity and status

- **Record type:** source-format pilot for evidence locators.
- **Status:** candidate acceptance model; no parser or schema selected.
- **Pilot sources:** PERT-LLMWIKI-01 and PERT-LLMWIKI-02, two separately preserved Markdown proposals.
- **Purpose:** test what source-relative evidence segmentation can mean for ordinary Markdown documents before generalising to conversation trees, repositories or other source formats.

## Pilot source identities

| Source | Repository path | Current branch blob SHA | Lines | Source SHA-256 from Library capture |
|---|---|---|---:|---|
| PERT-LLMWIKI-01 | `sources/perturbations/2026-12-16/MFHIS_llmwiki.md` | `28e34f08c832c5dacc8a01df3a768d0bdb232a85` | 1,406 | `d09702c44adcd813b826de94e1e2689ac3ee389beff7f41e54ac6ab6a7c2c730` |
| PERT-LLMWIKI-02 | `sources/perturbations/2026-12-16/MFHIS_llmwiki2.md` | `5427650f557d19c06006294ffce6e5eff6c0ee00` | 815 | `c46bdb8899708bc9257f318439c4e5143e7b53c30c772efbfef3718998493714` |

The Git blob SHAs identify the repository copies at the observed branch state. The Library SHA-256 values identify the separately materialized Library source bytes. These are different hash domains/representations; no equality is assumed.

## Source-relative locator proposal for Markdown

A minimal Markdown locator can be expressed as:

- source identity;
- exact source revision (Git blob SHA or another immutable revision reference);
- heading path (including nested headings);
- one-based line range within that revision;
- optional paragraph/block ordinal where line ranges are too coarse;
- extraction method and tool/version if the segment is generated rather than selected directly.

Illustrative locator, not a final schema:

`source=PERT-LLMWIKI-01; revision=28e34f08c832c5dacc8a01df3a768d0bdb232a85; heading="9. Source ingestion and reconstruction / 9.3 Chunking strategy"; lines=647-663`

The source revision is essential: a line range without a revision can silently point to different content after edits.

Heading text alone is not guaranteed unique. A robust locator needs the full heading path and a revision-bound line range, with optional heading occurrence index if duplicate headings exist.

## Candidate section segments

These section ranges provide a pilot segmentation of the two source documents. They are navigational/evidence locators, not claims that each section is a semantically atomic unit.

### PERT-LLMWIKI-01

| Segment | Heading / concern | Lines |
|---|---|---:|
| PERT-01-S01 | Proposal framing and executive summary | 1–62 |
| PERT-01-S02 | Reconstructive model and retained distinctions | 63–133 |
| PERT-01-S03 | MFHIS observing discipline and reconstruction gait | 134–264 |
| PERT-01-S04 | The Tree as structural field / branching and re-entry | 265–348 |
| PERT-01-S05 | OE as observational examination of recurrence and necessity | 349–422 |
| PERT-01-S06 | EOP assigned programming-context role | 423–466 |
| PERT-01-S07 | LPL retained as provisional material | 467–504 |
| PERT-01-S08 | Loci as situated occurrences | 505–594 |
| PERT-01-S09 | Source ingestion, source-specific inspection and chunking | 595–679 |
| PERT-01-S10 | Record families, provenance and evidence/interpretation separation | 680–736 |
| PERT-01-S11 | Source, reconstruction, Tree, OE and reorientation views | 737–819 |
| PERT-01-S12 | Retrieval and search dimensions | 820–864 |
| PERT-01-S13 | Diagram policy and semantic validation | 865–963 |
| PERT-01-S14 | Technical architecture and functional layers | 964–1043 |
| PERT-01-S15 | Proposed repository structure | 1044–1103 |
| PERT-01-S16 | Reconstruction data model example | 1104–1159 |
| PERT-01-S17 | Authority and change governance | 1160–1212 |
| PERT-01-S18 | Evaluation strategy | 1213–1301 |
| PERT-01-S19 | Risks and what not to build | 1302–1353 |
| PERT-01-S20 | Development sequence and initial deliverables | 1354–1391 |
| PERT-01-S21 | Final architectural statement | 1392–1406 |

### PERT-LLMWIKI-02

| Segment | Heading / concern | Lines |
|---|---|---:|
| PERT-02-S01 | Proposal framing and architectural change | 1–44 |
| PERT-02-S02 | MFHIS, Tree, OE, EOP, LPL and loci placements | 45–192 |
| PERT-02-S03 | Six-area functional architecture | 193–261 |
| PERT-02-S04 | Record families and locus record example | 262–354 |
| PERT-02-S05 | Provenance, TLR lineage and RSR sufficiency | 355–393 |
| PERT-02-S06 | Tree as a revisable projection system | 394–437 |
| PERT-02-S07 | LPL as emergent compression | 438–466 |
| PERT-02-S08 | EOP role retained unresolved | 467–481 |
| PERT-02-S09 | Navigation indexes and explicit link semantics | 482–527 |
| PERT-02-S10 | INGEST, QUERY, LINT, RECONSTRUCT and REORIENT | 528–632 |
| PERT-02-S11 | Append-only event history | 633–667 |
| PERT-02-S12 | Non-linear status and stabilisation model | 668–689 |
| PERT-02-S13 | Diagram policy and proposed diagram set | 690–768 |
| PERT-02-S14 | Operating schema | 769–797 |
| PERT-02-S15 | Deliberately small first implementation | 798–815 |

## What this pilot demonstrates

- Both files are structurally Markdown and expose headings, nested headings, paragraphs, tables and code blocks.
- A revision-bound heading path plus line range is a usable first-level locator for section-sized evidence.
- The two proposals remain separately addressable; their content is not merged into a single composite source.
- The section ranges make it possible to compare specific conceptual perturbations without treating the entire documents as undifferentiated text.
- A section locator is not sufficient for claim-level attribution where a claim depends on only one paragraph, table row or code block. Finer-grained block/paragraph locators may be needed.

## Acceptance questions for a Markdown segment interface

1. Can a segment always be resolved against the exact source revision?
2. Does the locator survive a re-ingest or edit by making revision changes explicit rather than silently reusing old line ranges?
3. Can the interface return heading ancestry and neighbouring context, not just isolated text?
4. Can it distinguish prose, table rows, code blocks, quotations and embedded diagrams?
5. Can a smaller paragraph/block segment be addressed within a section?
6. Can the returned segment preserve its original Markdown text without normalization?
7. If normalized text is also returned, is it separately identified and linked to the original range?
8. Can extraction report missing or malformed content rather than silently omitting it?
9. Can two independent sources with overlapping wording remain separate?
10. Can a later observation cite the exact segment(s) it used without implying that the segment alone proves the interpretation?

## Limits of this pilot

- Both pilot sources are linear Markdown documents. They do not test conversation branching, source-native timestamps, dynamic web pages, PDF layout, OCR or repository-history reconstruction.
- The section ranges are human-readable locators. No automated parser, segmenter or locator resolver has been implemented or tested.
- Line ranges are tied to the observed repository blob; they are not permanent identifiers across revisions.
- The source proposals contain their own conceptual assertions. Segmentation preserves where those assertions occur; it does not validate them.

## Next bounded action

For a second pilot format, choose a source whose native structure is materially different from Markdown prose. A branching conversation export would test observer/branch/turn identity; a Git history would test file revision and change lineage. The current candidate register does not yet identify an actual pilot artifact for either format. Do not simulate a branch structure from a linear Markdown document.
