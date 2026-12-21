# Outstanding investigations and adaptive priorities

## Purpose and use

This is the live register of investigations needed to move the Reconstructive Knowledge Ecology from documentary reconnaissance toward evidenced interfaces, contracts and a working implementation. It is not a fixed backlog or a commitment to complete every entry.

The register must be revised when findings change the investigative terrain. An entry may be **continued, narrowed, split, deferred, superseded, merged or closed**. Supersession is not deletion: retain the earlier entry's identity, findings, provenance and the reason it no longer governs the next action. Link the replacing investigation and state which questions or evidence were carried forward, left unresolved or made irrelevant.

Do not preserve an investigation's priority merely because work has already been invested in it. Conversely, do not silently discard practical work because broader architectural questions have emerged.

## Current architectural position

The OE₁/OE₂ distinction remains foundational:

- **OE₁** is the design ecology. Design resides in component interfaces, relationships and contracts; components provide affordances.
- **OE₂** is the information ecology produced through OE₁'s operation. It has an accumulating state-space topology, load-bearing structure and cognitive trajectory.

The collection will exceed any one context window. Retrieval therefore identifies one or more entry points into the accumulated representation; it does not return a necessarily self-sufficient context. A bounded context is constructed from retrieved seed nodes by purpose-relative traversal:
- backward through antecedents, evidence, dependencies and prior developments;
- forward through subsequent developments, consequences and unresolved trajectories;
- laterally through related, parallel, contrasting or contradictory structures.

The context budget constrains the projection assembled for an operation, not the size of the underlying ecology. Reconstructive sufficiency must be assessed against the task and its required RSR, not merely by hop count or retrieved volume. Context assembly should preserve provenance and disclose material omissions, inaccessible paths and unresolved gaps.

Candidate additions are assessed against the existing topology before integration. Assessment may identify correspondence, novelty, convergence, contradiction, divergence, structural contribution and reconstructive value. Integration is contribution-level, not necessarily source-level: a source may be included wholly, partially, retained provisionally, or not structurally integrated. Source identity and provenance remain available regardless. Similarity is not evidential agreement, and the existing topology is an evaluative reference, not an unquestionable authority.

This is a working architectural position, not an adopted graph ontology, schema, storage design or component decomposition.

## Adaptive status vocabulary

| Status | Meaning |
|---|---|
| Active | Investigation is currently actionable and not displaced. |
| Queued | Relevant, but another dependency or higher-value action comes first. |
| Blocked | Cannot proceed without a specific source, artifact, decision or capability. |
| Superseded | Replaced or materially reframed by findings; retain lineage and disposition. |
| Deferred | Still relevant, intentionally postponed with reason. |
| Closed | Adequately answered for the present purpose; reopening conditions recorded. |

For every status change, record date, evidence/finding, affected scope, successor or dependency, and remaining uncertainty. A later investigation may supersede only part of an earlier entry; identify the retained remainder explicitly.

## Priority register

### OI-01 — DeepSeek source preservation and inquiry-projection pilot

- **Status:** Deferred at the projection stage pending the source-terrain/intermediary architecture clarification. Archive preservation, provider-native structural reconstruction, adapter implementation and portable source-bundle import are complete; the standalone v3 package reports 28 tests passing against synthetic edge cases and the fixed real archive on Python 3.13.5. Portable bundle idempotence/no-overwrite/recovery are tested. A provisional projection fidelity contract and Tree Reconstruction Lab specimen selection are recorded, but no projection renderer or target integration should be built until the relationship among source-native structures, analytical chunks, inquiry contexts and projections is clarified. See [projection fidelity contract](2026-12-21-projection-fidelity-contract.md), [specimen selection](2026-12-21-deepseek-projection-specimen-selection.md) and [adapter implementation and acceptance](2026-12-21-deepseek-v3-adapter-implementation-and-acceptance.md).
- **Priority:** Resume after the cross-terrain/intermediary boundary is clarified; retain the selected specimen and completed adapter as evidence.
- **Purpose:** Resume the work that began this project: acquire a real DeepSeek conversation export and investigate importing it into an Obsidian vault while preserving the source-native structure that is actually present.
- **Scope:** Obtain and identify an actual export specimen; initial specimen layout is now recorded in [DeepSeek export initial structural inventory](2026-12-21-deepseek-export-initial-structural-inventory.md). The observed export has a version-3 manifest, a session index with UUID-like IDs/titles/pin state/message counts/session timestamps, and a `chat_sessions/<id>.json` directory. Three Library session specimens (32, 200 and 858 messages) have now been inspected; see [branching, fragments and format generations](2026-12-21-deepseek-branching-fragments-and-format-generations.md). Branch-point inspection and active-path derivation are complete for the 858-message specimen; see [858-message branch reconstruction and implementation perturbations](2026-12-21-deepseek-858-branch-reconstruction-and-implementation-perturbations.md). The original ZIP is now required to inspect archive members, attachment references and hashes. Candidate source/test inventory remains a bounded reference, not a dependency-selection exercise. The first adapter/importer is isolated under `implementations/deepseek-v3-adapter/`; `read_archive` preserves package/session records, `reconstruct_structure` derives graph/path/fragment views separately, and `import_bundle` creates a portable exact-source bundle with a distinct derived structure index. Do not couple this package to Obsidian or make Markdown the source authority. The projection contract is recorded as a provisional independent-consumer boundary. Its representative projection test is deferred until the architecture clarification establishes what is being selected and projected.
- **Questions:** What does the export actually preserve? What has already been flattened or omitted by the provider? Which structures can be represented directly in Markdown/Obsidian, which require linked records or another representation, and which cannot be faithfully represented there? How are source identity, export event, revision and import transformation linked? How will partial or failed imports be reported?
- **Acceptance evidence:** Source fidelity and structural reconstruction are executable and pass the retained 51-session archive plus synthetic malformed fixtures. The package is read-only and DSH/Obsidian independent. Still required after architectural clarification: define the inquiry representation to be tested; representative target projection; explicit preserved/transformed/inferred/omitted/unsupported report; deterministic regeneration; reversible target writes; re-import, target-side idempotence and recovery tests; independent-agent/human reconstructive-usefulness assessment. The portable bundle has separate same-source idempotence, no-overwrite conflict and staging recovery tests. These do not establish Obsidian/Markdown projection idempotence.
- **Dependencies:** The original DeepSeek export ZIP and three per-session JSON specimens are now available and audited. A usable Obsidian vault/runtime will be required for the later pilot. Classic-generation structure is explicitly out of scope. The source immutability policy remains unresolved and must not be assumed by this pilot.
- **Terrain boundary:** Provider-export serialization and acquisition is distinct from reconstructing observer position from flattened transcripts, and distinct from structural inference over scientific papers.

### OI-02 — Cross-terrain architecture and OE-owned DSH-free runtime

- **Status:** Active — empirical comparison phase. The immediate deliverable is a comparative capability matrix and reconstruction-lineage analysis, grounded first in DeepSeek v3, Tree Reconstruction Lab, and the two independent Markdown perturbations. The architecture clarification now requires multiple independently addressable reconstructions per source and distinct revision histories for source, reconstruction, observer interpretation, inquiry context and projection. No universal schema, canonical reconstruction or runtime is selected. See [architecture clarification](2026-12-21-source-terrains-reconstruction-and-intermediary-architecture.md) and [comparative capability matrix](2026-12-21-comparative-capability-matrix-and-reconstruction-lineage.md).
- **Priority:** Current architectural priority; complete the empirical capability matrix before deriving interfaces. Keep target-specific projection deferred.
- **Purpose:** Investigate an OE-owned runtime that can accommodate different source terrains without depending on or simply porting dsh-obsidian-second-brain. The DeepSeek adapter is a source-specific first component, not the runtime or canonical ontology. DSH remains a design perturbation only.
- **Scope:** First build an empirical comparative capability matrix from existing implementations and specimens; do not immediately define common interfaces. Sequence: (1) DeepSeek v3 adapter/archive, (2) the Tree Reconstruction Lab repository snapshot (matched to the session's recorded historical Forgejo `origin/master`) and its in-session reconstruction, separately from its provider graph, (3) both independent LLM Wiki Markdown perturbations, (4) an actual scientific paper, (5) an actual ChatGPT export when available, (6) cross-terrain comparison, and (7) runtime boundary. Record direct observations, implemented operations, derived structures, interpretive reconstructions, candidate shared capabilities, counterexamples and untested requirements. Preserve multiple competing/complementary reconstructions per source and independent revision histories for source, reconstruction, observer interpretation, inquiry context and projection.
- **Repository artefact access (2026-12-21):** The DeepSeek session records Forgejo origin `https://git.ring-zero.co.uk/operational-ecology/tree-reconstruction-lab.git` (message 501) and `75706b2 (HEAD -> master, origin/master)` with the seven-commit log at message 509. The private GitHub copy `incus-skills/tree-reconstruction-lab` has exact HEAD `75706b27722f2e87af18d39c3687327030c01e6` and the same seven-commit history; its 94-entry tree (80 Markdown files and one `.gitignore`) has been inspected. This establishes a historical commit-state match, not the current live Forgejo HEAD or uncommitted worktree. See [repository identity/access boundary](2026-12-21-tree-reconstruction-lab-repository-identity-and-access.md), [repository snapshot inspection](2026-12-21-tree-reconstruction-lab-repository-snapshot-inspection.md) and [artifact/reconstruction lineage map](2026-12-21-tree-reconstruction-lab-artifact-lineage.md).
- **Questions:** Which capabilities must be OE-owned? Which can be supplied by Obsidian or other adapters? What is the minimum useful path from captured source to evidence structure, topology assessment, retrieval seed and bounded context projection? How are writes, approvals, revisions and rollback governed?
- **Acceptance evidence:** A comparative capability matrix grounded in actual implementations/specimens, with evidence class and confidence recorded; explicit separation of source-native structure, derived indexes, multiple analytical reconstructions, observer interpretations, inquiry contexts and projections; reconstruction lineage showing independent revision/supersession without erasure; a common-envelope candidate supported by multiple terrains; a minimal runtime boundary derived from at least two structurally distinct terrains; explicit counterexamples, interfaces/non-goals and no hidden dependency on DSH schema or automation.
- **Dependencies:** OI-01 source specimen/import findings; current architecture and interface investigations. Does not require adopting DSH or any other candidate.

### OI-03 — Retrieval, topology traversal and context construction contract

- **Status:** Active — architecture investigation.
- **Priority:** High; develop alongside OI-01 where it informs source representation, but avoid premature implementation.
- **Purpose:** Specify how retrieval seeds are expanded into task-relative contexts across an information ecology larger than any context window.
- **Scope:** Define candidate relationships and traversal semantics for backward, forward and lateral hops; distinguish direct, inferred and navigational edges; examine ranking and traversal ordering; define context budgets, stopping/sufficiency criteria, omission reporting and provenance return.
- **Questions:** What makes a node a useful entry point? How is relevance separated from evidential authority and reconstructive necessity? How are branches, contradictions and multiple observer positions traversed? When is a distant antecedent essential? How is context sufficiency evaluated without reducing it to fixed hop count? How can a context projection be reproduced and audited?
- **Acceptance evidence:** Comparative traversal examples over actual source structures; explicit relationship semantics; task-relative context examples; omission and provenance records; candidate tests for reconstructive sufficiency. No graph schema or fixed hop policy is presumed.

### OI-04 — Candidate-addition assessment and controlled topology integration

- **Status:** Active — architecture investigation.
- **Priority:** High; coupled to OI-03 but separately testable.
- **Purpose:** Assess a candidate source or processed contribution against the existing information topology before deciding what, if anything, to integrate.
- **Scope:** Examine correspondence, novelty, independent convergence, contradiction, divergence, structural contribution and reconstructive value. Distinguish source-level disposition from contribution-level inclusion.
- **Possible outcomes:** Whole inclusion; partial inclusion of identified contributions; provisional retention pending evidence; no topology integration with a recorded rationale. These are candidate dispositions, not final state labels.
- **Questions:** How are candidate contributions compared without treating existing interpretations as unquestionable? How are conflicting observer positions and independent evidence preserved? How are additions prevented from silently overwriting, merging or propagating across existing structures? How are topology changes previewed, approved, versioned and evaluated?
- **Acceptance evidence:** At least one candidate assessed against an existing, provenance-grounded topology; explicit inclusion/exclusion rationale per contribution; preserved source lineage; before/after topology comparison; tests for contradiction retention and false convergence.

### OI-05 — Comparative interface/contract matrix and selected mechanism inspection

- **Status:** Queued.
- **Priority:** Medium-high; keep bounded and evidence-led.
- **Purpose:** Compare the inspected alternative approaches for the interface relationships and contracts they expose, then inspect only mechanisms that materially affect OI-01 through OI-04.
- **Starting evidence:** [Alternative knowledge-ecology approaches](2026-12-17-alternative-knowledge-ecology-approaches.md).
- **Focus:** Transaction authority/concurrency/recovery; source and claim provenance; retrieval/context projection and evaluation; portable capabilities/runtime adapters; propagation and human governance.
- **Acceptance evidence:** Matrix separating documented affordance, inferred interface implication, candidate invariant, authority/lifecycle, evidence strength, derivative relationship and unresolved assumption. Deeper code/test inspection must be clearly distinguished from documentary claims.

### OI-06 — Second source-format pilot beyond Markdown

- **Status:** Queued.
- **Priority:** Medium; coordinate with OI-01, which may supply the actual provider-export specimen.
- **Purpose:** Test source-native structure and source-relative evidence location on a format materially different from the existing linear Markdown pilot.
- **Candidate:** A real branching conversation export, potentially the DeepSeek artifact from OI-01 if its structure makes it suitable.
- **Boundary:** Do not conflate provider serialization parsing with session-thread reconstruction from flattened transcripts. Do not conflate either with scientific-paper argument/dependency reconstruction using cross-terrain-structural-chunking.
- **Acceptance evidence:** Actual artifact, inspected serialization, source-relative locators, explicit preserved/absent/inferred structure, and an omission/loss report.

### OI-07 — Source identity, revision, custody and mutation policy

- **Status:** Blocked on operator decision for the general policy; bounded observations may continue.
- **Priority:** Important governance dependency; do not let it block non-destructive specimen inspection.
- **Purpose:** Resolve the authority and lifecycle of captured source revisions and the relationship among logical source identity, acquired revision and acquisition event.
- **Unresolved operator question:** Should captured source revisions be immutable after acquisition, with changed bytes creating a new addressable revision rather than overwriting the earlier captured representation?
- **Constraint:** No overwrite, re-ingestion or deletion policy may be implemented by inference from candidate defaults or historical proposals. The immutability position in PERT-LLMWIKI-02 is not operator approval.

### OI-08 — Reconstructive sufficiency and evaluation

- **Status:** Queued.
- **Priority:** Medium-high; define evaluation criteria as OI-03/OI-04 examples emerge.
- **Purpose:** Establish how the system tests whether source processing, topology representation, retrieval and context assembly preserve sufficient RSR for the intended reconstruction of observer position and cognitive trajectory.
- **Scope:** Separate mechanical validation from interpretive assessment; test reconstruction against source evidence; preserve uncertainty and observer plurality; measure omissions, false links, unsupported synthesis and retrieval failure.
- **Acceptance evidence:** Task-grounded test cases with source-grounded expected conditions, independent assessment where appropriate, traceable failures and no claim that a score alone establishes reconstructive sufficiency.

## Cross-cutting safeguards

- Preserve source terrain distinctions: flattened session transcripts; scientific papers; provider-native conversation exports; ordinary Markdown; repositories and histories are not interchangeable ingestion cases.
- Preserve direct observation, source-defined information, reconstruction, interpretation, provisional proposal and unresolved status.
- Preserve source identity, acquisition event, revision, extraction, evidence segment, reconstruction, synthesis, topology assessment, context projection and retrieval event as distinguishable lineage concerns. This is not yet a schema.
- A search ranking is not evidential authority; graph proximity is not proof; similarity is not agreement; context inclusion is not canonical adoption.
- The context budget limits the assembled projection, not access to the larger ecology.
- No candidate, schema, graph ontology, component split, submodule or source mutation policy is selected by this register.
- Record when findings from one investigation supersede only part of another; never silently rewrite historical observer positions.

## Review protocol

At the beginning and end of each bounded action:
1. Reassess whether the current priority is still the best next action.
2. Check whether new findings make any entry redundant, narrower, newly actionable or out of scope.
3. Update affected entries with a dated disposition and successor links.
4. Preserve unresolved work and source traces even when an entry is superseded.
5. Continue automatically when no operator input or decision is genuinely required; ask only for a missing artifact or decision that cannot be responsibly inferred.

## Current next movement

Make OI-02's [comparative capability matrix and reconstruction-lineage analysis](2026-12-21-comparative-capability-matrix-and-reconstruction-lineage.md) the immediate deliverable. Begin with the DeepSeek v3 adapter/archive; inspect the Tree Reconstruction Lab in-session reconstruction separately from its provider-native graph; compare both independent LLM Wiki Markdown segmentation perturbations without merging them; then inspect an actual scientific paper and, when available, a ChatGPT export. Preserve multiple reconstructions per source and independent revision histories for source, reconstruction, observer interpretation, inquiry context and projection. Derive common capabilities and the runtime boundary only after empirical comparison. Keep OI-01's Tree Reconstruction Lab specimen and provisional [projection fidelity contract](2026-12-21-projection-fidelity-contract.md) intact but defer the Markdown projection experiment. Do not create a universal schema or runtime package.
