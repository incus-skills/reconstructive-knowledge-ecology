# Operational-affordance and contract analysis — Docker Meta-stack projection

## Status and evidence

Date: 2026-12-22. OI-01 analysis, feeding OI-02/OI-03/OI-04. First evidence-grounded task assessment complete; candidate requirements only, not an adopted API/schema/ontology/runtime. Branch at ingress: `investigation/candidate-affordance-reconnaissance`, HEAD `0294eae2348a62c8eb8524aa3180d9322c07418e`. No source specimen, adapter or unrelated repository was modified.

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| `branching-specimen.md` | 51,038 | `3e73507fbae1e621231595acf222bfa92a2b1a9fda1bfc4855fd511371f913ca` |
| `lineage.json` | 13,527 | `c96a2bb603b08aaab677853a8d356c8de570bd99066c9a71f9b5eb187c37db6b` |
| `fd900b12-c0ae-4bd4-9155-cdc3fb1faa08.json` | 3,045,152 | `94b453b2c754c204ad3cb634939dac161d18c3af04451d67af6fe71dff96fc09` |

The sidecar's Markdown and source digests match the inspected bytes. All 13 selected message locators, parent IDs and source-array positions resolve; all 14 selected fragment canonical digests were recomputed without mismatch. The archive digest is recorded as previously recomputed; the ZIP was not reopened. An older duplicate `lineage(1).json` is 13,413 bytes and was not substituted for the current named sidecar.

The projection selects 13 messages and 14 fragments from 858 messages and 916 fragments (about 1.52% and 1.53%). It includes all three multi-child parents and direct children in source-array order; adjacent active-path context is locator-only. This is a bounded branch-point inspection set, not a complete conversation context.

## Observed affordances and limitations

The combination of session identity, source-member path, source digest, message ID, source-array index, parent ID, fragment index/type and fragment digest provides useful source-addressable lineage. Selected records can be verified against the exact source revision. However, message/fragment digests do not establish claim-level support for arbitrary propositions. Array indices are revision-bound; byte-offset locators are unsupported. The sidecar does not record every operation and observer decision behind its interpretations.

| Parent | Direct children (source-array order) | Active child | Off-path | Parent source-array / active-path index |
|---:|---|---:|---|---|
| 144 | 145, 149, 151, 153, 155, 157 | 157 | 145, 149, 151, 153, 155 | 143 / 143 |
| 164 | 165, 167 | 167 | 165 | 163 / 151 |
| 300 | 301, 483 | 483 | 301 | 299 / 285 |

Source-native `parent_id`, source-array order and active path are distinct. Active path is derived backward from `current_message_id=858`; it is not a quality score or proof of canonical truth. Message 483 is at source-array index 482 but active-path index 286 and is a child of 300.

### Observer tasks

**A — Parent 144 alternatives and outcomes.** The projection exposes six USER alternatives (145, 149, 151, 153, 155, 157) and active child 157. Their assistant descendants (146, 150, 152, 154, 156, 158) are absent. The choice set and selected path are recoverable; resulting assistant behaviours and alternative trajectories are not. Branch discovery is not branch reconstruction.

**B — Parent 164 transition.** Alternatives 165 and 167 are visible; 165 critiques descriptive rather than constructive work, while 167 advances “compile MFHIS into Docker”. The active child is 167. Assistant descendants 166 and 168 are absent, so response outcomes and trajectory differences cannot be assessed.

**C — Evidence behind message 300.** Message 300 contains TOOL_SEARCH fragment 0 and RESPONSE fragment 1. The response is rendered; TOOL_SEARCH is omitted. Its locator, key inventory and digest are retained, so an observer can fetch it, but the search evidence is not in the projected context. A locator to omitted evidence is not equivalent to including it.

**D — Meaning of children 301 and 483.** Child 301 reports monitoring/Traefik status; 483 asks about adding Forgejo to Komodo using “Files on Server”. Parent 300 responds about slow `apache2-utils` installation. Parentage is source-native, but semantic continuity with the immediate response is weak or unresolved. Assistant descendants 302 and 484 are absent. This is a counterexample to treating ancestry as topical continuity, evidence, causality or entailment.

**E — Lateral context.** Siblings are discoverable, but no general lateral retrieval across related topics, independent evidence, contradictions, parallel reconstructions or observer positions is represented. Parent/child ancestry does not supply lateral semantics.

**F — Observer position.** Speaker role, order, status, active path and provisional branch labels are preserved. The analyst/observer, task/context, evidence spans supporting branch labels and changes in that observer's reconstruction are not independently lineage-bound. Speaker role is not observer position; USER/ASSISTANT is not a record of inaccessible internal cognitive states.

**G — Task sufficiency.** The selection rule (all branch parents and direct children) is reproducible but not task-specific. It has no context budget, required RSR, stopping condition or sufficiency test. Small coverage is not itself a defect; missing descendants/tool evidence matter when the task requires them.

## Operational findings

1. Locate is not reconstruct: source resolution does not make omitted material part of current context.
2. Ancestry is not semantic relation: preserve source-native parentage without promoting it to agreement, causality or entailment.
3. Active path is not canonical truth: alternatives remain addressable.
4. Branch discovery is not branch-trajectory reconstruction: descendants and effects matter.
5. Document-level lineage is not claim-level attribution.
6. Speaker role is not observer position.
7. Projection is a bounded view, not the ecology.
8. Correct export does not establish operational substitutability.

## Candidate operational contract clauses

| Affordance | Observer operation | Required guarantee/disclosure |
|---|---|---|
| Capability discovery | Discover supported source/relationship types and operations | Declared semantics, constraints, unavailable capabilities and conformance evidence |
| Resolve/retrieve | Resolve task-relevant seeds against exact revisions | Stable source-relative locators and provenance; relevance/ranking distinct from evidential authority |
| Traverse/reconstruct | Move backward, forward and laterally | Relationship identity, direction and origin (source-native, derived, inferred, curated); preserve alternatives and uncertainty |
| Construct context | Assemble task-relative context under a budget | Task/RSR, selected routes/reasons, alternatives, provenance, observer positions, omissions, inaccessible paths and gaps |
| Assess observation | Compare candidate contributions with topology | Contribution-level correspondence, novelty, independent convergence, contradiction, divergence and reconstructive value, with evidence/uncertainty |
| Integrate contribution | Apply explicit disposition | Whole, partial, provisional or withheld; preserve source/prior topology; no silent overwrite/merge/propagation |
| Project/materialise | Produce target-specific views | Input revisions, parameters, per-element lineage and preserved/transformed/inferred/omitted/unsupported disclosure |
| Re-evaluate/feedback | Let substrate observations initiate reassessment/reconstruction | Traceable new observation/revision, not implicit source mutation or forced linear return |

A contract states purpose/semantics, accepted inputs/revisions, output meaning, relationship guarantees, parameters/defaults, provenance and observer-position obligations, uncertainty/incompleteness, losses/failure modes and task-grounded conformance examples. Shared JSON shape without these semantics is not an operational contract.

### Configuration, substitution, extension

- **Configuration:** changes a parameter within the same contract; chosen values become operation provenance.
- **Substitution:** replaces implementation while retaining operational guarantees; prove through equivalent task outcomes and counterexamples, not matching fields. Disclose any unmet guarantee.
- **Extension:** adds an affordance the contract cannot express; requires an explicit extension point or contract revision and compatibility statement. An optional field is not necessarily an operational extension.

This permits components to be reconfigured, replaced or extended and composed in multiple topologies. Reconstructions and projections may branch, recombine and feed observations back without a prescribed linear pipeline.

## Feed-forward to OI-01–OI-04

- **OI-01:** selected-record identity/locator/digest check passes. Task pass shows partial reconstructability at branch-descendant and omitted-tool-evidence boundaries. Remains active for independent-observer assessment and target-side re-import/determinism/recovery; do not recreate specimen or reopen adapter.
- **OI-02:** parent graph, message/fragment IDs, current-message pointer and fragment types remain DeepSeek-specific. Test shared capabilities as task outcomes (revision-bound resolution, provenance, disclosure, observer-position lineage, context construction), not common message/graph fields. Another materially distinct terrain is required before inferring runtime boundary.
- **OI-03:** focus on task success through backward/forward/lateral recovery under a budget. Counterexamples require descendant traversal, ancestry/semantic-link distinction, and context manifests exposing omitted evidence and missing branch outcomes.
- **OI-04:** keep assessment separate from ingestion/integration. Parent 300 shows native relation with semantic divergence. Assess at contribution level, preserve independent convergence/contradiction, record evidence/uncertainty, and permit withholding without losing source addressability.

## Next empirical operation

This pass is an analyst's source-to-projection comparison, not an independent-observer test. Give an independent observer the Markdown projection and lineage sidecar without the full source JSON. Test Tasks A–G; record what they answer, retrieve, infer incorrectly and leave unresolved, then compare with source. Also expand one branch child through descendants and test one lateral relation that is not a parent/child edge. Keep these as separately attributed reconstruction/assessment, not source-record mutations. No renderer, universal graph, runtime or canonical substrate is needed.
