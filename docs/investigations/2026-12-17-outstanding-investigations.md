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

- **Status:** Active — bounded projection pilot. DeepSeek v3 source preservation, graph/fragment reconstruction, portable bundle import and the provisional projection fidelity contract are complete. The adapter implementation-and-acceptance record reports 28 tests passing on Python 3.13.5 with the retained archive supplied.
- **Priority:** Immediate next operation; resume from the completed source and reconstruction layers.
- **Purpose:** Test a small, source-addressable target projection of the retained DeepSeek v3 export without collapsing provider-native evidence, derived structure and presentation.
- **Scope:** Use the 858-message Docker Meta-stack session as the primary branching specimen (662 active-path messages, 196 connected off-path alternatives and three multi-child parents). Use the 540-message session titled “Tree Reconstruction Lab” only as a secondary export-structure edge case for its two branch points and one INCOMPLETE message. Its subject matter and separate repository are explicitly out of scope. Inspect adapter outputs; construct a minimal Markdown projection and disclosure/lineage sidecar; test deterministic regeneration, re-import, target idempotence, conflict detection, staging/rollback and recovery. Do not couple the source adapter to Obsidian or make Markdown the source authority.
- **Questions:** Can every projected item be resolved to exact source message/fragment locators? Are source-array order, parent/child ancestry, active/off-path status and fragment order retained? Can the projection disclose every transformation, inference, omission and unsupported distinction? Can an independent observer continue inquiry without mistaking projection navigation for source structure?
- **Acceptance evidence:** Stable regeneration from pinned source/reconstruction/configuration; source-to-output lineage; preserved/transformed/inferred/omitted/unsupported disclosure; explicit source order and branch treatment; no source mutation; target re-import, idempotence, conflict and recovery tests; independent reconstructive-usefulness assessment.
- **Dependencies:** Retained DeepSeek v3 ZIP, standalone adapter and portable bundle are available. Classic-generation support remains out of scope. Future v4+ requires an evidence-based compatibility assessment. The source immutability policy remains unresolved and must not be inferred by this pilot.
- **Terrain boundary:** This operation concerns the provider-native DeepSeek export. It does not reconstruct the topical content of unrelated projects discussed inside a conversation, nor does it amend their repositories.

### OI-02 — Cross-terrain architecture and OE-owned DSH-free runtime

- **Status:** Queued behind the OI-01 projection pilot. Existing comparative work remains provisional; no universal schema, canonical reconstruction or runtime is selected.
- **Priority:** Resume after OI-01 yields a concrete projection and its loss/disclosure evidence.
- **Purpose:** Identify capabilities genuinely shared across heterogeneous source terrains, then derive the minimum OE₁ orchestration boundary without depending on or simply porting dsh-obsidian-second-brain.
- **Scope:** Compare the two independent LLM Wiki Markdown perturbations; inspect an actual scientific paper and a ChatGPT export when available; distinguish provider-native serialization, transcript reconstruction, documentary argument/evidence reconstruction, analytical chunking, inquiry-context construction and target projection. Treat the DeepSeek adapter as source-specific. Do not inspect or amend the separate Tree Reconstruction Lab repository.
- **Questions:** Which capabilities recur across materially different terrains? Which assumptions are source-specific? What counterexamples prevent a shared abstraction? What is the minimum orchestration needed without imposing one canonical graph or intermediary format?
- **Acceptance evidence:** Comparative matrix grounded in actual specimens and implementation/tests; explicit terrain-specific structures and counterexamples; separate source/reconstruction/observer/inquiry/projection lineage; candidate runtime boundary derived from multiple terrains; no hidden DSH dependency.
- **Dependencies:** OI-01 projection evidence; independent Markdown perturbations; an actual scientific-paper specimen and ChatGPT export when available.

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

Resume OI-01 with the bounded Docker Meta-stack projection pilot. First inspect the existing adapter's derived structure for the 858-message session; preserve source-array order, parent/child ancestry, the active path and all connected alternatives as separate facts. Then create a minimal Markdown projection plus a disclosure/lineage sidecar with exact message/fragment locators and preserved/transformed/inferred/omitted/unsupported treatment. Test deterministic regeneration, target re-import, idempotence, conflict handling and recovery without mutating the source ZIP or portable bundle. Assess reconstructive usefulness independently of mechanical fidelity. The 540-message session titled “Tree Reconstruction Lab” is only a secondary provider-export edge case for INCOMPLETE handling; its subject matter and separate repository are out of scope. After the projection pilot, resume OI-02 with the two independent Markdown perturbations, an actual scientific paper and a ChatGPT export when available. Derive shared capabilities and the DSH-free runtime boundary only from empirical comparison. Do not create a universal schema or runtime package in advance.
