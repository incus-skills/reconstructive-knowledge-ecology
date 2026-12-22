# Projection fidelity contract — provisional investigation

## Status and boundary

- **Status:** Provisional investigation contract; not an adopted schema, renderer design or target-specific implementation.
- **Investigation:** OI-01 projection fidelity.
- **Inputs under test:** Preserved DeepSeek v3 source bundle and separately reconstructed structural index.
- **First representative target:** A small, reviewable Markdown projection. Obsidian is not the contract and is not yet selected as the implementation architecture.
- **Non-goal:** Reconstructing or claiming the original author's inaccessible mental state. The projection must preserve evidence and conditions from which a later observer can reconstruct and challenge an observer position.

The governing separation is:

1. **Preservation** retains acquired source evidence, source identity, revision and source-relative ordering/locators.
2. **Reconstruction** derives relationships and structural views from preserved evidence without replacing it.
3. **Projection** selects and renders preserved and reconstructed material for a particular use or target.

A projection consumes the preceding layers. It does not become their authority, and its generated content must not be written back as if it were source evidence. Failure, regeneration or target-side edits must not damage the preserved source or silently replace an earlier committed projection.

## Contract responsibilities

### 1. Inputs and identity

A projection run must identify, at minimum:

- the preserved source artifact and exact acquired revision (including content digest);
- the preservation bundle or record-set identity;
- the reconstruction result/version and the source revision from which it was derived;
- projection contract/renderer version and configuration;
- the selected source and reconstructed items, including selection rationale or rule;
- the target identity and target revision/state against which the run is applied.

Source records and reconstructed structures are distinct inputs. A projection may consume either or both, but it must declare which supplied each output element. A target path or note title is not a sufficient source locator.

No general source-identity schema is selected here. The DeepSeek bundle is the first test input, not a universal input model.

### 2. Selection

Selection is an explicit operation, not an implicit consequence of rendering. It must preserve:

- inclusion and exclusion decisions at the smallest practical source-addressable unit;
- source order where order is meaningful, alongside any deliberately introduced presentation order;
- alternative branches and off-active-path material unless an explicit projection policy excludes them;
- the distinction between active-path material, historical alternatives, reconstructed relationships and editorial navigation;
- unresolved, incomplete, contradictory and unknown material where relevant to the projection's purpose.

Every material omission must be attributable to a declared selection rule, target limitation, operator decision or documented failure. “Not rendered” must not be mistaken for “not present in source”.

### 3. Transformation and lineage

Each transformation must be identifiable as a step with:

- input locators and input revision identities;
- operation type and version (for example rendering, normalization, segmentation, summarisation, linking or generated navigation);
- parameters/configuration that materially affect output;
- output locator(s);
- whether the result is mechanically derived, editorially supplied or inferential;
- the responsible actor/process and any review/approval state where applicable.

Normalization must not silently erase distinctions such as source order, fragment type, branch status, incomplete state or uncertainty. Segmentation must retain source-relative spans/locators and must not claim that a chunk is a source-native unit when it is a projection-created boundary.

Claim-level attribution is a separate requirement from document-level citation. A source link or a nearby citation does not establish which source span supports a particular claim. Where claim-level attribution cannot be supplied, disclose that limitation rather than implying support.

### 4. Relationship preservation

Where a target can represent a relationship directly, retain its identity and direction. Where it cannot, use an explicitly labelled linked record or a documented representation strategy. Where neither is possible, report the relationship as unsupported.

At minimum, test treatment of:

- source sequence and source-array order;
- parent/child ancestry and branch alternatives;
- active-path membership versus off-path status;
- fragment sequence and type;
- source-to-reconstruction and reconstruction-to-projection lineage;
- contradictions, unresolved relations and incomplete records.

Do not force source-specific relationships into one universal graph. Markdown links, headings and note adjacency are not equivalent to source ancestry. A projection-created navigation link must not be mistaken for an observed source relationship.

### 5. Disclosure

Every projection run must produce a machine-readable and human-inspectable disclosure report. Its coverage categories are:

| Category | Meaning |
|---|---|
| **Preserved** | The relevant source or reconstructed distinction is represented without material change; locator/lineage remains available. |
| **Transformed** | Content or structure is represented through a declared operation; input and output remain linked. |
| **Inferred** | A relationship, label or statement is derived rather than directly present in source; inference basis and uncertainty are declared. |
| **Omitted** | Material exists in the inputs but is not included in this projection; reason and affected locators are reported. |
| **Unsupported** | The target/renderer cannot represent a required distinction or operation; the limitation and affected material are reported. |

These categories describe treatment, not epistemic truth. They may apply at different granularities; do not force an entire source into one status. A transformed element may also contain inferred content. Preserve per-element lineage and report aggregate counts without losing item-level detail.

The report must distinguish “absent from source”, “not acquired”, “not selected”, “not rendered”, “unsupported by target” and “unknown”. These are not interchangeable omissions.

### 6. Determinism and revision handling

For fixed source revision, reconstruction revision, selection policy, renderer version and configuration, regeneration should produce the same logical projection and stable output bytes where the target format permits. Volatile timestamps, random identifiers and environment-specific ordering must not create spurious changes.

A projection identity must bind the output to its complete input/configuration set. If any bound input or transformation version changes, create a new projection revision or explicitly report a no-op after comparison. Never silently relabel an old output as generated from new inputs.

Deterministic regeneration is a mechanical fidelity question. It does not establish that the projection retains sufficient context for a human or independent agent to continue inquiry.

### 7. Reversible writes and recovery

Projection writes must be non-destructive and recoverable:

- stage generated output and its disclosure report before changing the target;
- validate the staged result and its input bindings;
- detect target conflicts rather than overwrite unrelated or concurrently changed material;
- commit output and report as one logical unit where possible;
- retain the prior committed projection until the new one is committed and verified;
- on failure, leave source evidence and the prior committed projection intact;
- make retry behavior explicit and idempotent;
- record partial commits and provide a bounded recovery path.

A target-side edit is not automatically source evidence and must not be overwritten on regeneration without an explicit conflict policy. Concurrent-writer semantics remain unresolved; the representative pilot must state its assumptions.

## Two independent acceptance questions

### A. Projection fidelity

Can the projection be regenerated from the pinned preservation and reconstruction inputs with the declared transformations, stable output, complete disclosure and no source mutation?

Evidence should include deterministic repeat generation, exact input/output lineage checks, explicit handling of all five disclosure categories, relationship-preservation tests, target re-import, idempotence, conflict detection and failure/recovery tests.

### B. Reconstructive usefulness for continuing inquiry

Can a human or independent agent use the projection, its locators and disclosure report to reconstruct sufficient context to continue, challenge or redirect inquiry without being misled about source evidence, alternatives, provenance or uncertainty?

This requires task-grounded examples and independent assessment. Test whether the observer can locate supporting source spans, recover relevant ancestry/alternatives, distinguish direct evidence from inference, identify omissions and explain what remains unresolved. A deterministic renderer can pass A and fail B.

Neither acceptance question substitutes for the other. Mechanical fidelity is necessary but not sufficient for reconstructive usefulness.

## Representative DeepSeek projection test

Use a deliberately small sample from the audited v3 archive and its portable bundle. The sample should include, at minimum:

- one active-path chain with source message and fragment ordering;
- one branch point with at least two user-originated alternatives, retaining active/off-path distinction;
- one typed non-text fragment or a clearly declared unsupported case;
- one INCOMPLETE message if available in the selected session;
- source locators back to exact session/message/fragment records.

Do not select only a clean linear conversation. The point is to perturb the target with actual source structure. Keep the original archive and bundle unchanged.

Produce a minimal Markdown projection plus a disclosure/lineage sidecar. Do not settle whether the sidecar should be JSON, YAML or Markdown front matter until the sample reveals the actual information needs. Avoid embedding large payloads merely to make the Markdown look complete.

Acceptance should check:
1. every projected item resolves to its preserved input and, where applicable, reconstructed relation;
2. ordering and alternatives are represented or explicitly disclosed as transformed/unsupported;
3. no claim-level evidence is implied where only document-level lineage exists;
4. omitted and unsupported material is enumerated with reasons;
5. repeated generation from identical inputs is deterministic;
6. re-import identifies the same projection revision without duplicating output;
7. an interrupted or conflicting write leaves the source and previous committed projection intact;
8. an independent observer can use the projection to resume a bounded inquiry and identify its limitations.

## Existing evidence and constraints

The two historical LLM Wiki proposals remain independent perturbations with separate preserved source files and separate revision-bound Markdown segmentation records. Their heading structures, source locators and conceptual differences must not be collapsed into a single canonical document or assumed to share one segmentation. The existing Markdown evidence-segmentation pilot is prior evidence for source-relative segmentation, not a projection contract.

The existing transformation/evidence-segmentation investigation already distinguishes extraction and synthesis from claim-level attribution. This contract carries that distinction forward: rendering a citation or source link does not establish claim-to-span support.

The DeepSeek v3 adapter and portable bundle remain stable upstream consumers. Their source and reconstruction tests do not establish projection fidelity. The source bundle's same-source idempotence and staging recovery are not substitutes for target projection idempotence and recovery.



## 2026-12-22 specimen feedback — operational affordances

The existing projection/sidecar has been checked against the exact session JSON revision: Markdown/source digests match; all 13 selected message locators/parent IDs/source-array positions and all 14 fragment digests resolve. Branch discovery, active/off-path distinction and source recovery are afforded, but branch outcomes are not: assistant descendants are absent. At parent 300, TOOL_SEARCH is omitted while RESPONSE is rendered; its locator/digest permit recovery but do not make evidence part of current context. Children 301 and 483 have source-native ancestry under 300 but weak/unresolved semantic continuity with its response. This counters treating parentage as semantic entailment.

The specimen distinguishes source-relative lineage from task-sufficient context; branch discovery from branch-trajectory reconstruction; ancestry from inferred semantic/lateral relations; speaker role from later observer position; and mechanical fidelity from reconstructive usefulness. The 13 messages/14 fragments are a bounded entry surface, not a complete context. Their small proportion is not itself a failure; sufficiency depends on task-specific RSR and budget. Candidate requirements include descendant expansion, typed relationship provenance, task-relative backward/forward/lateral traversal, context manifests exposing routes/alternatives/omissions/gaps, observer/task lineage for interpretations, and contribution-level assessment separate from integration.

See [the 2026-12-22 operational-affordance and contract analysis](2026-12-22-operational-affordance-and-contract-analysis.md).

## Non-decisions and open questions

- No Obsidian dependency, plugin, vault layout or note ontology is selected.
- No canonical projection manifest or sidecar schema is selected.
- No universal graph model is inferred from DeepSeek ancestry.
- No source immutability policy beyond the bounded non-destructive pilot is adopted.
- No concurrent-writer protocol is selected.
- The granularity and cost of claim-level attribution remain to be tested.
- The first Markdown sample may reveal that some information belongs in a linked structured sidecar rather than the rendered document.

## Next bounded action

The specimen now exists and has passed a first source-relative identity/locator/digest check. Do not recreate it. Conduct an independent-observer assessment using the existing Markdown projection and lineage sidecar, including branch-descendant recovery and one lateral relation outside parent/child ancestry. Record task-level successes, failures, retrieval effort, omissions and unsupported inferences. Revise the provisional contract before considering target-specific implementation.
