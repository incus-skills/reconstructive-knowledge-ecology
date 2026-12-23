# Progress

## Initial establishment and source investigations

- [x] Repository identity and purpose recorded.
- [x] Recursive OE₁/OE₂ distinction recorded.
- [x] Mandatory ingress and agent guidance established.
- [x] Candidate components recorded without assigning final responsibilities.
- [x] Submodule admission deferred pending evidence.
- [x] Initial position-specific ingress surfaces established.
- [x] Preliminary source-level candidate reconnaissance recorded.
- [x] Investigate the Obsidian–LLM Wiki file and source-authority boundary (documentary pass).
- [x] Investigate Hermes memory-provider host boundary and one provider implementation (documentary pass only).
- [x] Derive provisional requirements and interface boundary for non-authoritative agent context.
- [x] Preliminary comparison of seven Hermes memory-provider catalogue entries.
- [x] Inspect OpenViking resource-reference and CortexLayer page-link semantics at pinned commits.
- [x] Reconstruct source-to-context lineage and provisional source identity/acquisition semantics.
- [x] Compare Obsidian, LLM Wiki raw and Git/Git LFS persistence affordances.
- [x] Reconstruct candidate source authority and mutation boundaries.
- [x] Retrieve and register both prior LLM Wiki proposals as separate perturbations.
- [x] Translate the two historical perturbations into an OE₁/OE₂ interface-perturbation matrix.
- [x] Reconstruct candidate acquisition/evidence interface boundary.
- [x] Reconstruct transformation/evidence-segmentation boundary.
- [x] Establish Markdown evidence-segmentation pilot using two independent historical perturbations.
- [x] Conduct preliminary alternative approach reconnaissance across LLM-Wiki/Obsidian/Hermes projects and skills.
- [x] Record candidate interface implications and preserve non-decisions.

## Current architecture investigations

- [x] Clarify OE₁ design ecology / OE₂ information ecology distinction: design is in interfaces, relationships and contracts; components provide affordances.
- [x] Record retrieval as entry-point identification rather than context delivery.
- [x] Record purpose-relative backward, forward and lateral traversal as the candidate context-construction model.
- [x] Record that context-window capacity limits the assembled projection, not the underlying ecology.
- [x] Record candidate additions as topology-assessed contributions with whole/partial/provisional/withheld integration possibilities.
- [ ] Specify and test retrieval, traversal, context assembly and reconstructive-sufficiency criteria.
- [ ] Specify and test candidate-addition assessment and controlled topology integration.
- [ ] Build comparative interface/contract matrix and inspect selected mechanisms against implementation/tests.

## Practical implementation investigations

- [x] **OI-01a:** Record the user-supplied DeepSeek export-level specimen layout (version-3 manifest, session index and per-session file tree); document privacy and shell-output caveats.
- [x] **OI-01b:** Inspect three actual v3 per-session JSON specimens (32, 200 and 858 messages); record message graph, current-message pointer and ordered typed fragments.
- [x] **OI-01c (branch portion):** Inspect every multi-child parent and its actual parent/child records in the 858-message specimen; derive the active path from `current_message_id`; verify graph integrity and preserve off-path alternatives. Interpretation corrected: parents 144 and 164 are prompt-editing/reframing; parent 300 is divergent continuation with weak or unresolved semantic relation to its immediate parent response.
- [x] **OI-01c (archive portion):** Inspect the original v3 ZIP, member inventory, manifest/index correspondence, session IDs/counts, CRC, attachment references and payload members. 54 members; 51 indexed sessions; all index/session correspondences and graph invariants pass; no duplicate members, FILE fragments, explicit attachment paths or binary payload members. See [v3 archive audit](docs/investigations/2026-12-21-deepseek-v3-archive-audit-and-candidate-test-review.md).
- [x] **OI-01d (adapter boundary requirements):** Derive and record source-preservation, graph, fragment, attachment, error, compatibility and acceptance-corpus requirements from the actual archive. This is a requirements record, not an approved schema or implementation: [v3 source-adapter boundary requirements](docs/investigations/2026-12-21-deepseek-v3-source-adapter-boundary-requirements.md).
- [ ] **OI-01c (candidate portion; non-blocking):** Revisit candidate source/test review only if the projection pilot exposes a concrete requirement not covered by the existing adapter and acceptance suite. Do not delay the Docker Meta-stack projection for further candidate reconnaissance. The existing candidate review found pointer-fallback and cycle-cutting expectations that conflict with the preservation boundary; no candidate code or tests were executed. Classic export support remains out of scope.
- [x] **OI-01e:** Establish an isolated Python source package after repository-tree investigation; implement read-only v3 package reading and a separately callable graph/fragment reconstruction operation. See [adapter implementation and acceptance](docs/investigations/2026-12-21-deepseek-v3-adapter-implementation-and-acceptance.md).
- [x] **OI-01f:** Add synthetic malformed-archive/graph tests and a fixed external-archive acceptance test keyed by SHA-256. 28 tests pass on Python 3.13.5 with the real archive supplied.
- [x] **OI-01g:** Implement a portable, non-destructive source-bundle importer: exact source ZIP copy, ordered member inventory, separate derived structure, same-source idempotence, no-overwrite conflict, staging rollback and stale-stage recovery. See [adapter implementation and acceptance](docs/investigations/2026-12-21-deepseek-v3-adapter-implementation-and-acceptance.md).
- [x] **OI-01 projection contract:** Record a provisional, target-independent projection fidelity contract, keeping preservation, reconstruction and projection separate and distinguishing mechanical regeneration fidelity from reconstructive usefulness. See [projection fidelity contract](docs/investigations/2026-12-21-projection-fidelity-contract.md).
- [x] **OI-01 projection specimen selection:** Use the 858-message Docker Meta-stack session as the primary branching specimen (three branch points; 662 active-path and 196 off-path messages). Retain the 540-message session titled “Tree Reconstruction Lab” only as a secondary provider-export edge case for its INCOMPLETE record and two branch points; its topic and separate repository are out of scope. The corrected semantic classification is recorded in [specimen selection](docs/investigations/2026-12-21-deepseek-projection-specimen-selection.md).
- [x] **OI-01 adapter-output/locator schema inspection:** Inspect the committed `bundle.py` serializer and `reader.py` reconstruction fields. `structure.json` carries ordered message IDs and graph/path relations but not explicit per-message numeric array positions or per-message fragment locators; these are deterministically derivable from `source_message_order` and the preserved source member's ordered `messages[].fragments[]` arrays. The local projection draft's 13 messages/14 fragments, positions, ancestry, path indices and canonical fragment digests validate against the mounted source. The implemented `import_bundle()` and its real-archive test were inspected: the test creates, verifies and re-imports the three-file bundle inside `TemporaryDirectory`, so its output is transient and removed at test exit. No persisted bundle instance is evidenced by the available Library/session references. See [adapter output and locator inspection](docs/investigations/2026-12-21-deepseek-adapter-output-and-locator-inspection.md).
- [x] **OI-02 architecture clarification:** Relate Session Thread Mining, Cross-Terrain Structural Chunking, provider-native adapters, documentary reconstruction, preservation envelope, inquiry/context construction, projection and the DSH-free runtime without selecting a universal schema. See [source terrains, reconstruction methods and intermediary architecture](docs/investigations/2026-12-21-source-terrains-reconstruction-and-intermediary-architecture.md).
- [x] **OI-02 reconstruction plurality and lineage clarification:** Require multiple independently addressable reconstructions per source/revision and preserve source, reconstruction, observer interpretation, inquiry-context and projection revisions independently; supersession does not erase prior states.
- [x] **OI-02 initial comparative capability matrix:** Map the DeepSeek v3 adapter/archive and two independent Markdown perturbations; distinguish provider-native graph, derived reconstruction, source segmentation and uninspected terrains. The 540-message session titled “Tree Reconstruction Lab” is a structural edge-case only, not a separate project investigation. See [comparative capability matrix and reconstruction lineage](docs/investigations/2026-12-21-comparative-capability-matrix-and-reconstruction-lineage.md).
- [x] **OI-02 secondary session structural check:** Inspect the 540-message session only for provider-native message graph, branch alternatives, fragment order and INCOMPLETE handling. Its topical content and separate repository are out of scope.
- [x] **OI-02a:** Open parallel DSH-free runtime-boundary investigation; keep source-specific adapters distinct from the eventual cross-source runtime. See [DSH-free runtime boundary](docs/investigations/2026-12-21-dsh-free-runtime-boundary-and-source-adapter-separation.md).
- [x] **OI-02b:** Complete first DeepSeek v3 / Markdown source-terrain comparison using the existing revision-bound Markdown pilot specimen. Shared candidate capabilities and terrain-specific structures are recorded in [cross-source affordance comparison](docs/investigations/2026-12-21-cross-source-affordance-comparison-deepseek-v3-and-markdown.md).
- [ ] **OI-02:** After the OI-01 projection pilot, complete empirical comparison of both Markdown segmentation approaches, an actual scientific paper and an actual ChatGPT export when available; then derive/test the OE-owned DSH-free runtime from multiple terrains. Do not define a common interface or runtime before the matrix exposes recurring capabilities and counterexamples.
- [ ] **OI-06:** Use an actual structurally distinct source format for a second source-format pilot; a DeepSeek export may serve if its inspected structure supports it.

## Governance and unresolved work

- [ ] Confirm captured-source immutability rule with operator.
- [ ] Refine source identity/registry and mutation contract after that decision.
- [ ] Validate candidate interfaces and relationships.
- [ ] Establish evidence and reconstruction requirements for OE₂.
- [ ] Evaluate whether any candidate warrants a submodule.

## Current stopping point

The DeepSeek v3 source-preservation, reconstruction and portable-bundle adapter work is complete; the implementation record reports 28 passing tests. The temporary-directory real-archive test establishes bundle creation and verification during the test, not a retained bundle instance. That distinction is settled and is not a reason to continue adapter or repository archaeology.

The current architectural objective is to discover and implement a non-linear network of independently substitutable components connected by parameterized contracts. The substrate is an operational capability arising from component affordances, not a particular representation. Contracts must describe operations and guarantees—not merely data interchange—including structural capabilities, retrieval/traversal, context construction, provenance and observer-position lineage, uncertainty/incompleteness, candidate assessment/integration, parameters, limitations and declared losses. Configuration, substitution and extension remain distinct.

The Docker Meta-stack specimen and Markdown projection remain an experimental terrain for exposing these requirements. Markdown is one target perturbation, not the architecture's destination. Existing projection/lineage work should now be assessed through concrete observer tasks: what can be retrieved and reconstructed from an entry point; what backward, forward and lateral context can be recovered; whether branches, alternatives, provenance, uncertainty and observer position remain accessible; and how new observations can be assessed against existing topology. Distinguish target-independent requirements from Markdown-specific constraints.

The next operation is recorded in [the 2026-12-22 operational-affordance continuation](docs/continuation/2026-12-22-operational-affordance-pipeline-and-contracts.md). Continue the substantive experiment from the existing specimen. Do not locate or regenerate a historical bundle, modify or rerun the adapter, build a general renderer as a prerequisite, or investigate the Tree Reconstruction Lab subject/separate repository. Keep OI-02 cross-terrain comparison, OI-03 retrieval/context construction and OI-04 candidate integration related but distinct; revise the adaptive register as evidence narrows or supersedes questions.

No universal intermediary schema, canonical graph ontology, target substrate or runtime has been selected. No interface contract has yet been approved. These remain matters for evidence-grounded investigation, not assumptions.

The current architectural position and adaptive priorities are recorded in [PROJECT-STATE.md](PROJECT-STATE.md) and [the outstanding investigations register](docs/investigations/2026-12-17-outstanding-investigations.md).


## 2026-12-22 — operational-affordance assessment

- [x] Read existing Docker Meta-stack Markdown projection, lineage sidecar and exact source session revision from Library.
- [x] Verify Markdown/source digests; resolve all 13 selected message locators and recompute all 14 fragment digests.
- [x] Assess observer tasks at branch parents 144, 164 and 300.
- [x] Establish branch-point discovery does not recover outcomes when assistant descendants are excluded.
- [x] Establish locator to omitted TOOL_SEARCH evidence permits source recovery but does not make it part of projected context.
- [x] Record parent-300 counterexample distinguishing source ancestry from semantic relation.
- [x] Feed findings into OI-01/OI-02/OI-03/OI-04 and candidate contract clauses.
- [ ] Conduct independent-observer assessment of existing projection/sidecar.
- [ ] Test one branch continuation and one lateral relationship outside parent/child ancestry.
- [ ] Assess task-relative sufficiency and omission disclosure under a declared context budget.

No adapter code/tests were changed or rerun. No unrelated repository or source specimen was modified.


## 2026-12-22 — task-level conformance cases

- [x] Specify a bounded, implementation-neutral conformance suite for exact evidence retrieval/integrity, claim-level evidence assessment, source-native branch/descendant traversal, lateral task-context retrieval, budgeted context/omission disclosure, and configuration/substitution guarantees. See the [task-level conformance suite](docs/continuation/2026-12-22-operational-affordance-pipeline-and-contracts.md#task-level-conformance-suite--retrieval-reconstruction-and-evidence--2026-12-22).
- [ ] Exercise TCR-01–TCR-05 through a candidate implementation while preserving the manual source-level results as separate evidence.
- [x] Complete a four-budget manual TCR-05 context-selection exercise with reproducible source/fragment manifest and explicit omission/sufficiency report; implementation conformance remains open.
- [ ] Run TCR-06 only when a second implementation is available for matched task-level substitution assessment.

The suite is a specification with manually grounded cases, not an executable harness or an implementation conformance claim. No common schema, API, runtime or component decomposition was selected. OI-02 still requires another materially distinct source terrain.


## 2026-12-22 — candidate implementation affordance reconnaissance

- [x] Inspect the verified branch tree and identify executable implementation candidates without treating documentary candidates or projection artifacts as installed components.
- [x] Map the DeepSeek v3 adapter's actual operations and guarantees against TCR-01–TCR-06.
- [x] Record that exact member retrieval and structural graph ingredients exist, but fragment-level resolution and explicit traversal operations are not first-class adapter operations.
- [x] Record that claim/evidence assessment, lateral task-context retrieval and budgeted context construction have no executable candidate in this repository.
- [x] Preserve Obsidian, LLM Wiki, Hermes and Holographic as documentary/source-inspected candidates only; no integration or provider selection is evidenced.
- [ ] Exercise a consumer-level exact message/fragment resolution and traversal over the existing adapter outputs, without changing or rerunning the completed adapter.
- [ ] Select and inspect an actually available independent candidate for one missing task (TCR-04 or TCR-05); if none is available, retain the capability gap rather than inventing an interface.
- [ ] Exercise TCR-05 with controlled budgets and explicit omission/provenance reporting when an operational candidate is available.
- [ ] Run TCR-06 only when two implementations can be tested against the same task fixtures and acceptance oracles.

This is repository/source reconnaissance, not implementation conformance. No adapter code or tests were changed or rerun; no provider was installed; no runtime, universal schema, API or component decomposition was selected.


## 2026-12-22 — consumer-level locator and traversal exercise

- [x] Materialize and inspect the exact DeepSeek session JSON source record from Library; verify its recorded source SHA-256.
- [x] Resolve message 300 fragment 0 through a consumer-side message-ID/fragment-index lookup; retrieve the TOOL_SEARCH payload and independently recompute the expected canonical digest.
- [x] Exercise ordered direct-child and recursive-descendant traversal over source-native parent links for branch parents 144, 164 and 300 and representative descendants 145, 165, 301 and 483.
- [x] Record the boundary: the original ZIP and live adapter objects were not available in the active runtime, so this is a source-record consumer exercise, not an adapter integration test.
- [x] Check for an integrated operational candidate for TCR-04/TCR-05; none was evidenced in the inspected repository, so no interface was invented.
- [ ] Exercise the consumer against a live adapter `SourceArchive`/`SessionGraph` or bundle when the exact archive/runtime is available.
- [ ] Identify and inspect an actually available independent operational candidate for lateral discovery or budgeted context construction.
- [ ] Implement/execute TCR-02, TCR-04 and TCR-05 only when an appropriate operational candidate exists; preserve their distinct responsibilities.
- [ ] Run TCR-06 only when two implementations can be tested against the same fixtures and acceptance oracles.

The consumer exercise validates source-record locator selection and traversal behaviour, but it does not promote these into adapter methods or claim end-to-end integration. No adapter code or tests were changed or rerun.


## 2026-12-22 — TCR-04 Files semantic-search exercise

- [x] Exercise an actually available semantic-search capability against the exact original session JSON, seeded from message 483's Komodo stack-method task.
- [x] Recover relevant snippets from the lateral 479–482 Git Repo/Clone Path trajectory and earlier Forgejo repository context (messages 474 and 447–448).
- [x] Preserve source-native parentage separately from observer-assessed topical/task continuity.
- [x] Record the capability boundary: search returns candidate snippets and source-file references, but does not itself provide typed relationship provenance, complete locator/completeness guarantees, claim-level support, or budgeted context assembly.
- [ ] Establish a reproducible, revision-pinned TCR-04 acceptance test for locator completeness, relationship-origin preservation and retrieval provenance.
- [ ] Exercise TCR-05 with controlled budgets, reproducible selection and explicit omission/sufficiency reporting.
- [ ] Run TCR-06 only when two implementations can be tested against the same fixtures and acceptance oracles.

See [TCR-04 Files semantic-search exercise](docs/continuation/2026-12-22-tcr-04-files-semantic-search-exercise.md). This is a partial candidate-capability result, not full TCR-04 conformance and not evidence of a repository-integrated retrieval component.


## 2026-12-22 — TCR-05 budgeted context and omission exercise

- [x] Define a point-in-time task at message 483 with cutoff at response 484; prevent later search hits from leaking into the decision-time context.
- [x] Apply a deterministic group-atomic selection policy to the exact source revision, preserving seed, off-active-path antecedent chain, prior source-authority context and response/evidence as separate groups.
- [x] Run four constrained/expanded word budgets (100, 1,200, 1,400, 2,300) and record selected words, excluded groups and task-relative sufficiency.
- [x] Verify source identity, source-array positions, parent locators and selected fragment digests; hash the bounded 474 excerpt separately from its source fragment.
- [x] Disclose omitted 475–478, redundant 448, unselected 474 material, later 485–486/533–536, and unknown live host/Komodo state with retrieval routes or reasons.
- [x] Distinguish Files search top_k retrieval volume from an assembled context budget.
- [ ] Exercise an operational context-construction candidate against this selection/omission oracle; no repository-integrated candidate is evidenced.
- [ ] Repeat the same task on a materially different source terrain for OI-02; no cross-terrain generality is inferred.
- [ ] Run TCR-06 only when two implementations can be tested against the same fixtures and acceptance oracles.

See [TCR-05 budgeted context exercise](docs/continuation/2026-12-22-tcr-05-budgeted-context-exercise.md). This is a partial manual pass, not implementation conformance or proof of live infrastructure state.


## 2026-12-22 — OI-02 second-terrain availability check

- [x] Check Library for an available structurally distinct source candidate (PDF, DOC/DOCX, HTML, EPUB, and conversation JSON).
- [x] Identify that the surfaced 200-message Directed Theory of Mind JSON uses the same DeepSeek-style session envelope and message/parent_id/fragments structure; retain it as another specimen in the same source terrain, not cross-terrain evidence.
- [x] Record that no PDF, DOC, DOCX, HTML or EPUB candidate was available in the bounded Library listing.
- [x] Identify and structurally inspect an actual scientific-paper terrain: PLOS Biology 2024, DOI 10.1371/journal.pbio.3002520; retain PDF byte acquisition and claim/evidence reconstruction as open.

See the OI-02 availability check in the [operational-affordance continuation](docs/continuation/2026-12-22-operational-affordance-pipeline-and-contracts.md#oi-02-source-terrain-availability-check--2026-12-22).


## 2026-12-22 — OI-02 scientific-paper terrain first inspection

- [x] Identify a materially distinct scientific-paper source outside the bounded Library corpus: Viswanathan, Stein and Nieder (2024), *PLOS Biology* 22(2), e3002520, DOI 10.1371/journal.pbio.3002520.
- [x] Inspect the publisher-served 23-page PDF through the document-reading path; record section, figure/panel, methods, equation, supplementary-information, author-contribution and bibliography structures.
- [x] Map a provisional claim/evidence route from competing hypotheses and task design through Results/Figs 1–7, Methods constraints and Discussion qualifications.
- [x] Preserve the acquisition boundary: publisher PDF was inspected, but no local byte copy, SHA-256, original figure pixels or PDF object inventory was obtained.
- [ ] Acquire and hash the exact PDF bytes through a supported route; inspect original figure panels and page-region coordinates.
- [x] Complete a bounded first claim-to-evidence reconstruction, preserving author-authored, mechanically cross-referenced and observer-inferred relations separately; retain raw-data and independent-figure inspection as open.
- [ ] Retrieve and inspect the linked Figshare data/code and supporting-information files only where they materially bear on the selected claim.
- [ ] Compare the resulting task-level affordances with the conversation and Markdown terrains; do not infer a common schema or runtime from field-name similarity.

See [OI-02 scientific-paper terrain first inspection](docs/continuation/2026-12-22-oi-02-scientific-paper-terrain-first-inspection.md). This is a partial terrain-identification/structural-inspection pass, not cross-terrain conformance.


## 2026-12-22 — OI-02 central claim/evidence reconstruction

- [x] Trace the central abstract-decision claim through the Introduction's competing hypotheses, task design and response-rule orthogonalisation, Results/Figs 1–7, Methods and Discussion.
- [x] Distinguish task-level decision/action separation from the authors' stronger interpretation of abstract decision coding.
- [x] Record the 537-neuron and 368-neuron pseudo-population analyses, their trial-selection rules, training/test splits, permutations and PCA construction.
- [x] Bound the leave-one-numerosity-out result to the tested values 1, 3 and 9; do not inflate it into arbitrary numerical generalisation.
- [x] Preserve the authors' explicit statement that a stable subspace was not investigated and the recurrent mechanism remains unresolved.
- [x] Record pseudo-population construction as a limitation on inference about simultaneous population activity.
- [ ] Acquire and inspect the Figshare data/code and S1–S3 supporting files; current DOI retrieval failed.
- [ ] Inspect original high-resolution figure panels and, where feasible, independently reproduce/qualify Fig 3 and Fig 7 results.
- [ ] Acquire a local source PDF and record byte-level identity; the attempted mirror download failed.
- [ ] Conduct an independent second-observer reconstruction against the same source revision and acceptance questions.

See [OI-02 scientific-paper terrain first inspection, sections 9–10](docs/continuation/2026-12-22-oi-02-scientific-paper-terrain-first-inspection.md). This is a source-grounded claim/evidence reconstruction from publisher PDF text, captions and extracted figure descriptions, not raw-data reanalysis or full independent figure inspection.

## 2026-12-23 — Primary objective and continuation hierarchy correction

- [x] Reassert the DeepSeek v3 Docker Meta-stack export as the primary end-to-end specimen and acceptance terrain.
- [x] Distinguish the primary objective from supporting terrain/method investigations: flattened conversational transcripts (Session Thread Mining), flattened non-transcript documents (Cross-Terrain Structural Chunking), and structurally explicit conversation exports (approach remains to be investigated).
- [x] Preserve the three-level distinction between source-native textual structure, observer-reconstructed cognitive structure and inferred cognitive trajectory.
- [x] Record that the scientific-paper terrain is a comparative method experiment, not a replacement project objective; supporting work must state how it advances or challenges the DeepSeek end-to-end objective.
- [x] Establish continuation ingress requirements so clean sessions restore the primary objective before resuming local work.
- [ ] Resume the DeepSeek specimen at the next uncompleted end-to-end acceptance gap; do not default to more repository archaeology or another terrain survey.
- [ ] Build an evidence-linked end-to-end status map showing which capabilities are demonstrated, partially demonstrated, absent or unresolved for the DeepSeek specimen.
- [ ] Determine the next concrete operation from that map and execute it against the existing specimen without reopening completed adapter work absent a specific gap.

See [2026-12-23 DeepSeek end-to-end objective and continuation correction](docs/continuation/2026-12-23-deepseek-end-to-end-objective-and-continuation-correction.md). This correction changes investigation priority and continuation discipline; it does not claim the end-to-end objective is complete or select a linear pipeline/schema.