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


---

## 9. Central abstract-decision claim: claim/evidence trace (2026-12-22)

### 9.1 Claim under test and scope

**Author claim (abstract and Discussion):** the neuronal population initially represents numerical values with order-specific detail, then represents a binary same/different decision in a lower-dimensional, number-invariant form before the response rule and motor action are available. The authors infer that this supports generalisation to novel number pairs.

Primary author locations:

- Abstract, printed PDF page 1: the numerical-value / low-dimensional decision / invariance / generalisation formulation.
- Introduction, printed PDF pages 1–2: the three candidate representational hypotheses and the predicted distinction between an abstract decision and number-sequence or motor-plan coding.
- Discussion, printed PDF pages 12–14: the synthesis and qualifications.

This is an author-level interpretation supported by converging analyses. It is not a direct observation of an abstract mental state or a direct measurement of a neural computation independent of the task and analysis choices.

### 9.2 Task design and control: the inferential separation

**Source evidence:** Methods, printed PDF page 15; Results and Fig 1, printed PDF pages 2–3.

- Two rhesus monkeys compared two sequential dot displays, each drawn from numerosities 1, 3 or 9.
- Each display lasted 0.5 s, with a 1 s delay between displays and a further 1 s delay after the second display.
- Only after that second delay did a red/blue rule cue appear. The mapping between same/different and hold/release was inverted across the two cues.
- Standard and control stimulus protocols varied/controlled lower-level visual properties; conditions were counterbalanced.
- The animals had to withhold the bar response until the rule cue.

**Author-authored inference enabled by the design:** before the rule cue, the correct action could not be uniquely selected from the decision alone. This gives the authors an experimental basis for distinguishing a same/different decision from the later rule-dependent action.

**Observer assessment:** this is a strong task-level dissociation of decision and prescribed motor response. It does not prove that no motor-related preparation of any kind exists; it establishes that the specific instructed hold/release response depends on the later rule cue. Likewise, failure to decode rule/action is evidence within the tested recordings and decoder, not proof of absolute absence of all action-related signals.

### 9.3 Evidence path A — factor-selective activity and time-resolved decoding

**Results / Figs 2–3, printed PDF pages 4–6.**

- The authors recorded 691 units overall (291 from monkey 1; 400 from monkey 2).
- Single-unit omega-squared explained-variance analyses report neurons selective for first number, second number and/or decision, with both pure and mixed selectivity (Fig 2; Results).
- For population decoding, the authors formed a pseudo-population of 537 neurons, requiring at least 20 trials per level for each factor. SVM decoding used 20 resampling runs, 10 training trials per level and 10 held-out test trials; significance was assessed against 1,000 shuffled-label permutations at P < 0.01 (Methods, printed PDF pages 16–17).
- Fig 3 reports first- and second-number decoding during the respective presentation periods; same/different decision decoding rises after the second numerosity; stimulus protocol, later rule cue and action are not significantly decoded.

**What this supports:** temporal differentiation of numerical information from the later decision variable, and a dissociation between the decision decoder and the specific future rule/action factors.

**What it does not establish alone:** the internal geometry or dimensionality of the decision representation. Decoding success is not itself proof of a low-dimensional subspace or abstraction.

### 9.4 Evidence path B — sequential organisation and order sensitivity

**Results / Figs 4–5, printed PDF pages 6–9.**

- Neurons are ordered by latency of peak significant encoding in a training half of trials; the same ordering is applied to the test half. The sequential pattern is reported to persist in the test data (Methods and Fig 4).
- Fig 5 combines time-resolved population PEV, cumulative significant-neuron counts, cross-temporal decoding and correlations of tuning/effect sizes.
- Cross-temporal decoding is concentrated mainly along the diagonal for first number, second number and decision, consistent with temporally localised/dynamic coding rather than one time-invariant code across the whole trial.
- Cross-order decoding of number identity is not significant when a decoder trained on first-number presentations is tested on second-number presentations, or vice versa (Fig 5G; Results). The authors interpret this as evidence that sequence/order matters to the population representation.

**What this supports:** an ordered, temporally structured representational progression; the population does not simply carry an interchangeable unordered set of the two number identities.

**Qualification:** the article also reports mixed-selective neurons and correlations of number/decision information. The evidence is not a clean partition into non-overlapping neuron populations. “Sequential transformation” should not be paraphrased as each neuron having exactly one exclusive role or as the earlier number information being wholly erased.

### 9.5 Evidence path C — number/decision subspaces

**Results / Fig 6, printed PDF pages 10–11; Methods, printed PDF page 18.**

- The authors construct separate first-number/decision and second-number/decision condition spaces.
- For each, trials are grouped into six conditions (three number values × two decisions). The condition-mean population response vectors are centred and subjected to PCA.
- The first three principal components define the reduced space; the authors report that these explain an average of 65% of variance in the mean population response across examined time points.
- Training and testing trials are split: PCA axes are derived from training data and test activity is projected onto those axes.
- Fig 6 plots the number planes for same and different decisions during number presentation and the second delay, plus plane area over time. The authors report that number coding is strongest during number presentation and returns toward baseline in the delays.

**What this supports:** a particular low-dimensional analysis in which number-related geometry changes as the trial proceeds and decision conditions become more separable.

**Qualification:** “low-dimensional” is operationalised here through a three-component PCA projection of six condition means, with reported average explained variance of 65%. This is not equivalent to proving that the whole neural system has only three dimensions, nor does it establish a stable subspace. The authors explicitly state that they did not investigate whether a stable subspace exists in this population.

### 9.6 Evidence path D — decision abstraction and held-out numerosity

**Results / Fig 7, printed PDF pages 11–12; Methods, printed PDF pages 17–18.**

Two analyses are relevant and should not be conflated:

1. **Sequence versus decision decoding:** a subpopulation of 368 neurons with at least five trials per number sequence is used. The sequence decoder and decision decoder are compared over time. Sequence decoding is strongest around the second number presentation; decision decoding is strongest later in the second delay. The decoders use three training trials per sequence / decision as described in Methods and ten held-out test trials.
2. **Leave-one-numerosity-out generalisation:** the full 537-neuron pseudo-population is used. For each run, the classifier is trained on same/different decisions involving two of the three numerosities, with five training trials per decision, and tested on ten held-out trials involving the third numerosity. Each of 1, 3 and 9 is left out in turn; 20 runs and 1,000 permutations are reported. The authors report performance well above chance for all held-out numerosities.

**What this supports:** within this stimulus/task domain, decision decoding transfers to trials involving a numerosity withheld from classifier training. This is more informative than training and testing on the same set of number values.

**Scope boundary:** the held-out values are 1, 3 and 9, drawn from the same three-value stimulus set. The result demonstrates interpolation/transfer across the tested combinations involving one held-out member of that set; it does not establish generalisation to arbitrary unseen numerosities, other sensory formats, other tasks or other species. “Novel number pairs” should therefore be qualified whenever used outside the authors' own task-defined meaning.

### 9.7 Methods and sampling constraints that qualify the whole chain

- **Two subjects:** the experimental evidence is from two adult male rhesus monkeys. Session counts and unit counts do not make the biological subject sample larger than two.
- **Pseudo-populations:** neurons recorded over separate sessions were assembled into pseudo-populations for decoding. This is not equivalent to simultaneous recording of all 537 neurons as one concurrently observed biological population. Claims about population decoding are claims about the constructed analysis population.
- **Selection thresholds:** analyses use minimum firing-rate/trial criteria; the decoding pseudo-population requires at least 20 trials per task-factor level. The 368-neuron sequence analysis has its own minimum sequence-trial criterion.
- **Analysis dependence:** PEV uses 200 ms windows moved by 20 ms, 100 balanced subsamples and 1,000 shuffled-label permutations; a secondary 100 ms / 25 ms-window analysis is also reported. Decoding uses 50 ms bins and Gaussian smoothing, resampling and shuffled-label tests. These choices form part of the evidence provenance, not incidental implementation detail.
- **PCA scope:** the three-PC subspaces are derived from condition means; the first three components explain an average of 65% of mean-response variance. That operational construction should accompany claims about dimensionality.
- **Mechanism:** the Discussion's account of recurrent connectivity is contextual interpretation. The authors explicitly leave open how recurrent connectivity supports both dynamic transfer and stable maintenance; they state that a stable subspace was not investigated in this population.
- **Unmeasured downstream process:** the authors suggest that a further transformation after the rule cue selects the action, potentially in PFC or downstream areas. This is a proposed continuation, not a result directly demonstrated by the reported analyses.

### 9.8 Data and figure evidence availability

The article's Data Availability Statement points to Figshare DOI [10.6084/m9.figshare.25046987](https://doi.org/10.6084/m9.figshare.25046987) for data and code underlying the findings. The figure captions also identify this deposit as the underlying data source for Figs 1–7. Supporting information comprises S1–S3 figures in DOCX format.

The Figshare DOI was identified, but the data/code deposit and supporting-information files were not acquired or inspected in this pass. The publisher PDF's figure/panel descriptions and captions were inspected, but original high-resolution panel images could not be fetched through the available route; no independent visual remeasurement or raw-data reanalysis is claimed.

### 9.9 Observer synthesis: supported, qualified and unresolved

**Supported at the level of the reported task and analyses:**

- The task design temporally separates the same/different judgment from the later rule-dependent hold/release response.
- Number identity and order are decodable during number presentation; same/different decision becomes decodable later.
- Rule cue and instructed action are not significantly decoded in the reported pre-rule period.
- The number/decision PCA analyses and leave-one-numerosity-out tests provide convergent evidence for a task-specific decision representation that is less dependent on the tested number identity/order by the late second delay.
- The decision decoder transfers to trials involving each of the three tested numerosities when that numerosity is omitted from training.

**Qualified:**

- “Abstract” means invariant to the tested number identity/order and future rule/action variables under this particular experimental design and analysis. It should not be elevated to an unrestricted or domain-general abstraction.
- “Low-dimensional” refers to the authors' three-PC condition-mean analysis and its reported explained variance, not a universal dimensionality of PFC activity.
- “Generalisation to novel number pairs” is bounded by the leave-one-out procedure over 1, 3 and 9.
- The pseudo-population design constrains what can be inferred about simultaneously evolving population dynamics.

**Unresolved / not established by this article:**

- Whether the representation generalises beyond the tested numerosities, dot stimuli, task rules or two animals.
- Whether the decision subspace is stable in the sense used in other working-memory studies; the authors explicitly did not test this.
- Which recurrent circuit mechanism produces the proposed transformation.
- Where and how the post-rule transformation into the actual motor response occurs.
- Whether the results replicate under simultaneous population recording or an independent analysis implementation.

**Observer conclusion:** the authors' central, bounded claim is supported by a coherent chain of task manipulation, single-unit selectivity, time-resolved pseudo-population decoding, PCA-based representational geometry and leave-one-numerosity-out classification. The evidence is stronger than a summary-level assertion because each inferential step has a corresponding method and figure. The evidence does not warrant the unqualified statements “the PFC has an abstract decision module,” “the neural population is intrinsically three-dimensional,” or “the result generalises to arbitrary novel numbers.” Those would exceed the study's operational tests and stated limitations.

### 9.10 Cross-terrain affordance exposed by this reconstruction

This claim trace required a non-tree set of relations:

- Abstract claim → Introduction hypothesis and prediction.
- Task separation → Fig 1 and Methods task timing/rule contingencies.
- Time-dependent number/decision evidence → Results and Figs 2–5.
- Representational geometry → Fig 6, Fig 7A–B and PCA Methods.
- Abstraction/generalisation → Fig 7C–D and leave-one-out decoding Methods.
- Qualification → sample composition, pseudo-population construction, selection/analysis parameters and Discussion limitations.
- External evidence → Figshare deposit and S1–S3 supporting figures (linked, not acquired).

These relations have different origins: some are explicit author cross-references, some are procedural dependencies stated in Methods, and some are observer-constructed links needed to assess the claim. They must remain distinguishable. This is a concrete cross-terrain requirement for claim/evidence reconstruction; it is not yet a proposed universal graph or schema.

## 10. Acquisition attempt and next test

A direct download attempt against the university-hosted PDF mirror failed in the working container. The publisher PDF was readable through the document source path, so the article content could be inspected, but no local PDF byte sequence or SHA-256 could be produced. The Figshare DOI was likewise identified but its record could not be opened through the available retrieval route.

The next test is not another overview. It is acquisition of the original Figshare files and supporting DOCX, then checking whether the data/code and panel images reproduce or qualify the selected Fig 3/Fig 7 claims. If the source files remain inaccessible, preserve that as a retrieval limitation rather than treating a data-availability statement as data access.
