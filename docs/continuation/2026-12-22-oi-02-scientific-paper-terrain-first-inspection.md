# OI-02 — scientific-paper terrain: first structural inspection

**Date:** 2026-12-22  
**Branch:** `investigation/candidate-affordance-reconnaissance`  
**Investigation:** OI-02 — cross-terrain architecture and OE-owned DSH-free runtime  
**Disposition:** A materially distinct source terrain has been identified and inspected at document-structure level. Cross-terrain acceptance remains open.

## 1. Specimen identity and acquisition boundary

Selected specimen:

- **Title:** “Sequential neuronal processing of number values, abstract decision, and action in the primate prefrontal cortex”
- **Authors:** Pooja Viswanathan, Anna M. Stein and Andreas Nieder
- **Publication:** *PLOS Biology* 22(2), e3002520
- **Published:** 16 February 2024
- **DOI:** [10.1371/journal.pbio.3002520](https://doi.org/10.1371/journal.pbio.3002520)
- **Article page:** https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3002520
- **PDF source:** https://journals.plos.org/plosbiology/article/file?id=10.1371%2Fjournal.pbio.3002520&type=printable
- **Source form:** publisher-served 23-page PDF; open access under the Creative Commons Attribution licence stated in the article.
- **Associated data/code DOI:** [10.6084/m9.figshare.25046987](https://doi.org/10.6084/m9.figshare.25046987)

The PDF was opened and inspected through the available document-reading path. The extracted representation exposes page markers, section hierarchy, equations, figure captions, descriptive renderings of visual elements, references, supporting-information descriptions and publication metadata.

**Acquisition limitation:** the PDF could not be downloaded into the working container in this session. No local byte-for-byte copy, file size, SHA-256, PDF object inventory, embedded-image extraction or independent PDF parser run is claimed. The DOI and publisher URL identify the publication; they do not substitute for a captured source-revision digest. The web-extracted line numbers used below are inspection locators, not native PDF coordinates or a proposed permanent locator format.

## 2. Observed document structure

The article is not a flat text document. The inspected PDF exposes a coordinated set of structural and evidential forms:

- Publication metadata, abstract, DOI, editorial and publication dates, licence, data-availability statement and funding declaration.
- Introduction framing a debate and stating hypotheses that can be distinguished by the experimental design.
- Results organised into named subsections, interleaved with references to figures and analyses.
- Seven main figures, each with panels and captions:
  - **Fig 1:** sequential numerical decision task, behavioural performance and recording area.
  - **Fig 2:** single-neuron selectivity for task factors.
  - **Fig 3:** population decoding of task factors.
  - **Fig 4:** sequential tiling of neuronal selectivity, including training/test comparisons.
  - **Fig 5:** sequential and dynamic tiling of neuronal activity.
  - **Fig 6:** number coding in number-decision subspaces over time.
  - **Fig 7:** abstraction of the decision subspace and generalisation across number representations.
- Materials and methods, including experimental subjects, task design, electrophysiological recording, statistical analysis, decoding and subspace analysis.
- Equations and mathematical definitions, including the omega-squared explained-variance measure and subspace calculations.
- Three described supporting figures (S1–S3), author contributions, acknowledgements, and a numbered bibliography with DOI/PMID identifiers.

The article therefore has nested document order, semantic section roles, cross-references, multi-panel visual evidence, mathematical expressions, procedural descriptions and bibliographic relations. A heading/line segmentation alone would preserve only a fraction of these affordances.

## 3. Initial claim-to-evidence reconstruction surface

A bounded candidate reconstruction task is to examine the paper's central claim that numerical information is represented with detail and order earlier in the trial, while the later same/different decision is represented in a lower-dimensional, number-invariant form that can generalise to unseen number pairings.

The visible argument/evidence path is distributed across the article:

1. **Question and competing possibilities.** The introduction distinguishes a decision representation retaining the full number sequence, a condensed representation, and an abstract decision separated from retrospective number information and prospective motor preparation (PDF extraction lines 59–64; page 2).
2. **Experimental discrimination.** Two sequential dot displays use numerosities 1, 3 or 9. A later red/blue rule cue reverses the motor mapping for same/different decisions, separating the decision from the eventual hold/release action. Standard and control stimulus protocols address lower-level visual covariates (lines 66–69, 94–122; pages 2–3).
3. **Behaviour and sample.** The article reports 242 behavioural sessions across two monkeys and 691 recorded neurons (lines 189–212 and 207; pages 3–4). The population decoding analyses use a 537-neuron pseudo-population; a more restricted sequence/decision comparison uses 368 neurons (lines 216–218 and 845–847; pages 4 and 10).
4. **Single-unit and population evidence.** Figures 2–5 connect individual-neuron selectivity, time-resolved explained variance, population decoding and sequential activity. The figures are not interchangeable summaries: their panels answer different parts of the inferential chain (figure captions and Results, especially lines 228–351, 361–445 and 456–584).
5. **Representational transformation.** Figure 6 compares number-decision subspaces during number presentation and the later delay. Figure 7 tests sequence-versus-decision decoding and leave-one-numerosity-out generalisation (lines 857–951 and 962–1056; pages 11–12).
6. **Interpretation and qualification.** The Discussion interprets the results as an abstract decision representation before action preparation, but explicitly says that the study did not investigate the existence of a stable subspace in this population and leaves aspects of recurrent connectivity unresolved (lines 1066–1097; pages 13–14).
7. **Methodological support.** The Methods specify subject details, task timing, recording procedures, filtering criteria, temporal windows, resampling, permutations, pseudo-population construction and subspace calculations (lines 1098–1242; pages 14–18).

This is a navigation and reconstruction plan grounded in the article's own cross-references, not yet a completed independent assessment of every claim against every panel and underlying data point.

## 4. Source-specific evidence objects and qualifications

Several evidence relationships are materially different from the conversation and Markdown specimens:

- A figure is a composite evidence object with panel-level internal structure. The caption provides author-authored interpretation and panel mapping; the rendered plot/image carries visual information not exhausted by the caption.
- A result paragraph may refer to several figure panels and statistical tests. A figure panel may in turn support multiple result statements. These are many-to-many relations, not a simple parent/child tree.
- Methods are not merely adjacent explanatory prose: they constrain what a result can establish. For example, the use of two subjects, the 1/3/9 numerosity set, trial-selection criteria and pseudo-population construction bound the interpretation.
- The Discussion distinguishes reported findings from possible explanations and unresolved mechanisms. Its statements about recurrent connectivity and stable subspaces must not be promoted to direct experimental observations.
- The article links to a Figshare data/code deposit and to supporting-information objects. These are separate evidence resources; their availability in a statement does not mean they have been acquired or inspected here.
- Bibliographic references identify related literature. Citation presence alone does not prove that a cited source supports a particular claim; that would require a separate source-level assessment.

The PDF extraction also emits descriptive text for visual elements. That description is a derived reading aid, not the original figure pixels and not an independently verified quantitative reading of plotted values. Any later analysis that depends on visual details must inspect the actual panel image and, where possible, the underlying data.

## 5. Initial source-relative inspection locators

The following are useful navigation anchors in the inspected PDF representation. Page numbers are the publisher PDF's printed page numbers; extraction line numbers are specific to this reading result and must not be treated as durable source-native offsets.

| Material | Printed PDF page(s) | Extraction lines | Reconstructive role |
|---|---:|---:|---|
| Title, authors, abstract, DOI, licence, data statement | 1 | 0–50 | Source identity and authored overview |
| Introduction and competing hypotheses | 1–2 | 59–64 | Question, prior debate and hypothesis distinctions |
| Task design and behavioural evidence | 2–3 | 65–185 | Experimental separation and controls |
| Single-neuron and decoding results | 4–6 | 206–445 | Early and intermediate evidence |
| Sequential tiling and population dynamics | 6–9 | 456–838 | Temporal organisation and transitions |
| Subspace and generalisation analyses | 10–12 | 839–1056 | Abstraction and held-out numerosity test |
| Discussion | 13–14 | 1066–1097 | Interpretation, alternatives and unresolved mechanism |
| Subjects, task and recording methods | 14–15 | 1098–1135 | Experimental constraints and acquisition |
| Statistical, decoding and subspace methods | 15–18 | 1136–1242 | Analysis procedures and parameters |
| Supporting information and author contributions | 19 | 1243–1288 | Related evidence and responsibility attribution |
| References | 19 onward | 1289 onward | Bibliographic relations |

A future source adapter or document reconstruction may choose PDF page/region, figure/panel, section and paragraph locators. This first pass does not prescribe how those locators should be encoded or whether they should be generated from PDF geometry, publisher HTML/XML or another source representation.

## 6. Cross-terrain implications

The scientific paper confirms that some investigative capabilities may recur across conversation and documentary terrains while their operational meanings differ:

| Capability under investigation | Conversation specimen | Scientific-paper specimen |
|---|---|---|
| Source identity/revision | Provider session/archive identity and source-file digest | DOI/publication identity; exact PDF revision digest still unacquired |
| Native order | Message-array order and parent links | PDF page order, section order, figure order, bibliography order |
| Structural navigation | Message ancestry and branches | Sections, subsections, figure/panel hierarchy, cross-references and bibliography |
| Evidence location | Message/fragment locator | Page, section, paragraph, figure/panel, equation and referenced dataset |
| Alternative/uncertain structure | Off-path branches and competing observer interpretations | Competing hypotheses, control conditions, statistical uncertainty and qualified interpretations |
| Context construction | Backward/forward/lateral conversation traversal | Claim-to-method/result/figure traversal across non-contiguous sections and evidence objects |
| Provenance | Source record, fragment, observer and reconstruction lineage | Author-attributed claims, methods, figures, data deposit and later observer assessment |

The commonality is not a shared message/node/edge schema. In particular, a PDF section hierarchy is not equivalent to a conversation parent graph; a figure caption is not the figure; a citation is not claim support; and a paper's inferential structure is not guaranteed by document order.

The most important new requirement exposed by this terrain is **cross-modal, cross-section claim/evidence navigation**. A task-sufficient reconstruction may need to connect a claim in the abstract or discussion to a result paragraph, one or more figure panels, a method that constrains interpretation, and a data object—while preserving which links are author-authored, mechanically cross-referenced or inferred by the observer.

## 7. OI-02 disposition

**Partial terrain-identification and structural-inspection pass.** The specimen is materially distinct from the DeepSeek conversation export and the two Markdown perturbations. It exposes document-specific structures that the existing conversation-oriented adapter and simple Markdown heading/line pilot do not establish.

Not demonstrated:

- local acquisition and cryptographic identity of the exact PDF bytes;
- independent extraction or comparison of PDF text and visual objects;
- exact page-region/panel locators;
- retrieval of the Figshare data/code or supporting-information files;
- a completed claim-to-evidence reconstruction with explicit author/observer relation provenance;
- a repeatable reconstruction by a second implementation or observer;
- general cross-terrain contract conformance.

This does not close OI-02 or justify a common runtime. It makes the next cross-terrain experiment actionable.

## 8. Next bounded action

Construct one claim/evidence trace for the paper's central abstract-decision claim. Preserve separately:

1. the authors' claim and its exact source location;
2. the experimental design and control conditions that make the claim testable;
3. the relevant Results passages and figure/panel references;
4. the corresponding Methods constraints and analysis parameters;
5. the Discussion's interpretation and explicit unresolved points;
6. the associated data/supporting-information references, marking any unacquired resources;
7. the observer's own assessment, evidence basis, uncertainty and any counter-reading.

Inspect the actual figure panels rather than relying on extraction-generated visual descriptions. Acquire and hash the publisher PDF if the source can be obtained through a supported route. Do not infer that a DOI alone identifies an immutable byte sequence. Do not turn the paper into Markdown merely to reuse the existing segmentation pilot.

Only after this bounded reconstruction should the comparative capability matrix be revised from “terrain identified” to a stronger claim about operationally demonstrated cross-terrain affordances.
