# Tree Reconstruction Lab repository snapshot inspection

## Status and scope

- **Investigation:** OI-02 — cross-terrain architecture and OE-owned DSH-free runtime.
- **Status:** Historical repository snapshot inspected; artifact-level lineage and comparison with the later in-session reconstruction remain in progress.
- **Repository copy inspected:** [incus-skills/tree-reconstruction-lab](https://github.com/incus-skills/tree-reconstruction-lab), branch `master`.
- **HEAD:** `75706b27722f2e87af18d39c3687327030c01e6`.
- **Root tree:** `f060af818a85baaea2089dfd56c478874affcb2c`.
- **Tree inventory:** 94 entries, not truncated: 81 blobs (80 Markdown files and one `.gitignore`) and 13 tree entries. No executable implementation or source binary is present in the inspected tree.
- **Commit history:** seven linear commits on the single observed branch `master`.

This is not a claim that the live Forgejo remote or any local worktree has been inspected.

## 1. Repository identity and historical remote match

The DeepSeek session `Tree Reconstruction Lab` (`57fc2195-285e-47fa-8625-75f34431d72c`) supplies the provenance bridge:

- Message 501 (2026-10-08 11:36 UTC) records `origin` as `https://git.ring-zero.co.uk/operational-ecology/tree-reconstruction-lab.git` and a successful push to `master`.
- Message 509 (2026-10-08 11:50 UTC) records the complete seven-commit log and `75706b2 (HEAD -> master, origin/master)`.
- The accessible GitHub copy has the exact full HEAD `75706b27722f2e87af18d39c3687327030c01e6` and the same seven commit subjects/short SHAs listed in message 509.

The GitHub snapshot therefore matches the exact commit state that the session's terminal recorded as both local `master` and `origin/master` after the push. This is a commit-identity match, not merely a repository-name match.

**Boundary:** the Forgejo host itself remains inaccessible from this execution environment. Its current HEAD after 2026-10-08, any later pushes, other refs, and uncommitted worktree changes are not verified. The GitHub copy is used here as the matching historical snapshot, not asserted to be a live mirror.

### Seven-commit history

| Commit | Recorded purpose |
|---|---|
| `75706b2` | Add descriptions for `.gitignore` entries |
| `b6e8a56` | Remove cleanup script after provenance is documented |
| `4193e05` | Remove stray emit files and add `emit_*` to `.gitignore` |
| `303e433` | Add root README |
| `b64dbbe` | Remove emit scaffolding and erroneous screenshot |
| `adbea76` | Add generative seed model, experimental frame, polytropos entry condition, layer separation and Mermaid policy |
| `ab97126` | Initial Tree Reconstruction Lab v2 |

The user-session terminal output at message 509 is the primary evidence for the full short-SHA sequence and the historical `origin/master` tracking state.

### Commit-level change trace

The API commit diffs provide a more precise change record than commit subjects alone:

- `ab97126` (10:37:58 UTC) introduced 89 files and 14,033 lines: the baseline/layer records, root probes, the lab corpus, diagrams, ecology, experiments, ingresses, methodology, topology and the initial observer log.
- `adbea76` (10:46:49 UTC) changed 12 files (1,184 additions, 133 deletions). It amended `ecology/12`, `ecology/13`, `methodology/18`, `methodology/19`, `topology/05`, `topology/06` and directory READMEs, while also adding two `emit_mermaid_update_v2r1` scaffolding files. Its subject says “Add” these conceptual elements, but the diff shows several named documents were modifications to files already present in the initial commit.
- `b64dbbe` (11:08:53 UTC) removed ten earlier `emit_*` files and an erroneous screenshot, added `docs/provenance/removed-scaffolding.md`, and temporarily added a cleanup script.
- `303e433` (11:30:13 UTC) added the root README.
- `4193e05` (11:33:24 UTC) removed the remaining `emit_mermaid_update_v2r1` Markdown/shell files and added the `emit_*` ignore rule.
- `b6e8a56` (11:46:47 UTC) removed the now-redundant cleanup script.
- `75706b2` (11:48:18 UTC) reorganized and annotated `.gitignore` entries.

This sequence shows that the current corpus was assembled and amended in a short burst, followed by scaffolding cleanup. It does not provide fine-grained conceptual lineage for every claim inside the documents.

## 2. Repository is a corpus, not one terrain or one representation

The repository contains several kinds of artifacts. They must not be treated as one canonical Tree model.

| Artifact family | Examples | Evidence role |
|---|---|---|
| Baseline source descriptions | `tree_of_life_baseline_record.md`, `transformer_layers.md` | Terrain-specific node/edge inventories and explicit observation boundaries |
| Layered terrain records | `tree_of_life_layers.md`, `tree_of_life_layers2.md` | Separate baseline, relational, gradient and interpretive views |
| Dialogue/probe records | `tree-probe.md`, `tree-probe_TRL.md`, `TOL_alignment_chat.md`, `calendar-probe.md` | Observer dialogue, prompts, competing interpretations and corrections; not primary terrain evidence |
| Test/protocol proposals | `tree_of_life_TEST.md`, `methodology/15–19`, `ecology/12_experimental_frame.md` | Proposed methods and tests; not proof that the tests were performed |
| Operational reconstructions | `diagrams/01_full_topology.md`, `topology/01–06`, `ecology/02–13` | Candidate structures and operational descriptions |
| Cross-cultural projections | `experiments/01–05`, `experiments/methodology/01–14` | Interpretive comparisons and candidate homologies |
| Governance/provenance | Root and lab READMEs, `methodology/18–19`, `docs/provenance/removed-scaffolding.md`, observer log | Repository orientation, method constraints and limited change trace |

The full current tree inventory is available at the repository's [master snapshot](https://github.com/incus-skills/tree-reconstruction-lab/tree/75706b27722f2e87af18d39c3687327030c01e6).

## 3. Keep three different meanings of “Tree” separate

### A. Tree of Life as a preservation artifact

[`tree_of_life_baseline_record.md`](https://github.com/incus-skills/tree-reconstruction-lab/blob/75706b27722f2e87af18d39c3687327030c01e6/tree_of_life_baseline_record.md) records a ten-node, 22-edge graph. Edges are undirected in the record; it explicitly does not assume edge direction. The labels are inherited terms, and the record reserves observation positions without applying an interpretive framework.

[`tree_of_life_layers.md`](https://github.com/incus-skills/tree-reconstruction-lab/blob/75706b27722f2e87af18d39c3687327030c01e6/tree_of_life_layers.md) keeps relational, gradient and traditional interpretive overlays distinct from the baseline. It does not delete those overlays; it records them separately and reserves their structural validity for later testing.

[`tree_of_life_layers2.md`](https://github.com/incus-skills/tree-reconstruction-lab/blob/75706b27722f2e87af18d39c3687327030c01e6/tree_of_life_layers2.md) is a distinct 400-line variant. It adds a “Potential Orientation Constraint”, “Symmetry Candidates” and “Layer 3 — Observational Freedoms”; it also changes some descriptions. The 328-line `tree_of_life_layers.md` and 400-line `tree_of_life_layers2.md` have different blob identities, but no explicit supersession or derivation record. The “where are we now” note points to `tree_of_life_layers.md`, not the second file. Neither should be silently selected as the canonical successor.

### B. Operational Tree models in the lab

The lab contains several candidate reconstructions of operational structure. They are not identical to the baseline Tree of Life graph.

- [`tree-probe.md`](https://github.com/incus-skills/tree-reconstruction-lab/blob/75706b27722f2e87af18d39c3687327030c01e6/tree-probe.md) describes an eleven-node model with 22 channels, includes Da'at as an eleventh node, and develops speculative fractal, state-machine and hybrid-dynamical-system descriptions.
- [`diagrams/01_full_topology.md`](https://github.com/incus-skills/tree-reconstruction-lab/blob/75706b27722f2e87af18d39c3687327030c01e6/tree_reconstruction_lab/diagrams/01_full_topology.md) instead presents three upper states, a four-state “Hidden Engine (Da'at)” cycle, and seven lower states: 14 labelled state nodes grouped into three regions. Da'at is represented as the group/interface, not as a single node. Counting the diagram's explicit link statements gives 24, not 22.
- [`topology/04_operational_paths.md`](https://github.com/incus-skills/tree-reconstruction-lab/blob/75706b27722f2e87af18d39c3687327030c01e6/tree_reconstruction_lab/topology/04_operational_paths.md) asserts 22 paths and calls them prescribed transition routes, but does not enumerate those 22 paths.

These are distinct reconstructions with unresolved relationships. The repeated number 22 does not establish that the 22 baseline Tree of Life edges, the 22 channels in `tree-probe.md`, and the 22 operational paths are the same structure.

### C. Tree as a structural navigation discipline

The later in-session formulation is different again:

- Message 460 describes Tree as exposing structural adjacency, reachability and branching possibilities over OE.
- Message 464 defines a Tree as “a navigable structural representation of relations and reachability”; it is not the terrain, traversal or topology itself, and it must not prescribe a sequence.
- Message 542 restates Tree as the structural navigation discipline, distinct from MFHIS (observation) and Calendar (temporal availability), with Tree × Calendar as conditioned structural re-entry. EOP is the programming context, not another discipline.

This is a discipline applied to the shared field, not a synonym for the Tree of Life artifact or any one operational graph. The relationship between the historical cultural system, the preservation artifact and the operational discipline remains a reconstruction question, not a settled identity or separation.

## 4. The repository contains both the generative-seed correction and its later development

[`ecology/11_generative_seed_model.md`](https://github.com/incus-skills/tree-reconstruction-lab/blob/75706b27722f2e87af18d39c3687327030c01e6/tree_reconstruction_lab/ecology/11_generative_seed_model.md) states that a preservation object is a generative seed, not a recording, and that doctrine is co-preserved with the object as part of the activation environment.

[`ecology/12_experimental_frame.md`](https://github.com/incus-skills/tree-reconstruction-lab/blob/75706b27722f2e87af18d39c3687327030c01e6/tree_reconstruction_lab/ecology/12_experimental_frame.md) gives:

`(O, S, E, K, T) -> (R, Failure Mode, Traceability)`

It makes the seed/environment partition observer-dependent and sufficiency conditional on the perturbation class `T`.

The later session message 540 extends this into a recursive stack of seeds/declarations, with a finite stack and a topmost commitment that is not itself derived. That recursive-stack formulation is present in the conversation but is not recorded in the current repository snapshot as a corresponding revision to `ecology/11` or `ecology/12`.

The user's message 471 is a material correction: historical overlays are not to be discarded after extraction. They remain in superposition as semantic compression layers; each can carry a grammar and a preservation function; operational language adds a further compression for the current observer rather than replacing the historical layers. The repository's layer documents preserve historical/mystical material, but the “overlay → layer evolution” wording can be read as sequential replacement. The later correction requires a stricter reading: separation is for addressability and comparison, not deletion or loss of co-preservation.

## 5. Internal tensions and unsupported status claims

These are not to be reconciled by choosing one document as canonical. They are evidence of multiple positions whose lineage and test status need to be reconstructed.

### Traversal: intrinsic property or observer projection?

- `topology/04_operational_paths.md` calls routes prescribed and says traversal activates the Tree topology.
- `topology/05_three_disciplines.md` says Tree must not become a prescribed sequence.
- `TOL_alignment_chat.md` explicitly cautions that traversal may be an observer's reconstruction procedure rather than a historically intrinsic property. It says TOL is still a hypothesis of traversal invariants, not a measured system, and that traversal rules should not be defined before traversal failures have been observed.

The later in-session definition at message 464 supports the negative constraint: Tree exposes reachability but does not prescribe traversal. The repository's stronger operational-path statements remain a competing/provisional reconstruction, not a settled rule.

### Topology counts and Da'at

The ten-node/22-edge baseline, eleven-node/22-channel probe, and 14-state/24-link operational diagram differ in both unit identity and edge semantics. Da'at is variously an eleventh node, a hidden interface, and a four-state cycle. `topology/04` does not supply enough detail to reconcile the path count. These models need separate identifiers and lineage.

### Cross-cultural “invariants”

[`layers/historical_mystical_operational_separation.md`](https://github.com/incus-skills/tree-reconstruction-lab/blob/75706b27722f2e87af18d39c3687327030c01e6/tree_reconstruction_lab/layers/historical_mystical_operational_separation.md) asserts an invariant across Yggdrasil, Mount Meru, Ashvattha, Egyptian and Lurianic artifacts. `layers/layer_application_notes.md` instructs mapping structural features to the operational Tree and refining topology from cross-artifact invariants.

By contrast, `methodology/18_layer_separation.md` says not to derive structure from names, to distinguish historic label from historic doctrine, to treat homology as a testable hypothesis, and to test every homology. The cross-cultural mapping files generally do not supply source passages, page/line locators, test observations or falsification records. Their “invariant” and “confirmed” labels therefore exceed the evidence preserved in this repository snapshot. They should be retained as authored hypotheses/projections, not promoted to verified findings.

### “Completed” versus actually tested

- `experiments/README.md` labels experiments completed.
- Individual mapping files label several co-preservations “Confirmed”.
- `OBSERVER_LOGS/001_initial_position.md` (2026-07-15) says no collapse events are stabilized and the orthogonal-disciplines hypothesis remains open.
- `TOL_alignment_chat.md` says traversal failure modes have not yet been observed and TOL is not a measured system.

The repository contains proposed test protocols, but no corresponding experiment dataset or systematic failure log sufficient to substantiate the broad “confirmed” status. `methodology/16_operational_protocols.md` proposes >80% / <50% precision thresholds without defining a metric, sample, scoring procedure or validation basis. `ecology/13_polytropos_entry_condition.md` labels the fifth-word positional claim “stabilized” but does not identify an edition, line locator or independent test record.

### Provenance and artifact hygiene

- `references/README.md` names broad primary/secondary source categories but does not provide full bibliographic records or source-relative evidence locators.
- There is only one observer log in the current tree. It does not record the later changes in observer position visible in the conversation.
- `ingresses/ecological.md` contains shell heredoc/generation fragments and an obsolete `01_operational_topology.md` reference, so it is not a clean, self-contained ingress record.
- `methodology/19_mermaid_diagram_policy.md` requires Mermaid, while older topology/ecology/experiment documents still contain fenced text/ASCII diagrams. The policy's introduction is recorded, but migration/compliance is not complete.
- The root README's repository map focuses on `tree_reconstruction_lab/` and `docs/provenance/`, while numerous dialogue/probe Markdown files remain at repository root. Message 509 explicitly notes these as candidates for a later cleanup pass.
- The seven-commit history preserves the repository's initial corpus, scaffold removal and README/ignore changes. It does not provide fine-grained revision history for each conceptual claim or reconstruction.

## 6. The repository snapshot and the later conversation are separate revision surfaces

The repository's last commit is 2026-10-08 11:48 UTC. The DeepSeek session continues into November and includes later reconstruction statements at messages 540 and 542. Those later statements are not represented by a later commit in the inspected repository snapshot.

This is not evidence that the repository is wrong or that the conversation supersedes it. It means the two surfaces have distinct revision histories:

- the repository snapshot preserves the committed documentary artifacts at `75706b2`;
- the conversation preserves a later sequence of observer positions, corrections and reconstructions;
- the current Forgejo state and any uncommitted worktree state remain unknown.

Do not silently copy the later session's formulations into the repository artifacts as though they had always been present. Record the lineage and the differences.

## 7. Implications for the comparative capability matrix

The Tree Reconstruction Lab repository must not be represented as one homogeneous source terrain. It is a **multi-artifact reconstruction corpus** containing:

1. at least two explicit baseline terrains (Tree of Life and Transformer);
2. parallel and layered descriptions of those terrains;
3. multiple operational Tree candidate graphs;
4. cultural/doctrinal overlays and cross-terrain projections;
5. dialogue/probe records and observer-position changes;
6. test protocols and claimed findings with uneven evidential support;
7. a generative-seed model and an evolving Tree navigation discipline.

The next comparison should assign identities and lineage to these artifact families before deriving shared capabilities. In particular, preserve separately:

- Tree of Life source/baseline graph;
- each overlay/layer revision;
- each operational Tree topology candidate;
- each cross-cultural mapping;
- each observer's reconstruction of the Tree discipline;
- the seed/environment/activation model;
- the in-session Tree discipline formulation;
- traversal observations versus traversal hypotheses.

## 8. Next bounded actions

1. Build an artifact-level lineage map from the current repository snapshot and the session's message sequence (especially 443–480, 460, 464, 471, 540 and 542). Keep exact source locators and observer corrections.
2. Establish which operational Tree graphs are alternatives, transformations or unrelated reconstructions; do not reconcile the 10/22, 11/22 and 14/24 models by assumption.
3. Compare the “historical layers in superposition” correction with the repository's layer-separation discipline and generative-seed model. Preserve historic label, doctrine, structural description and operational compression as related but independently addressable layers.
4. Reconcile the claimed “completed/confirmed” cross-cultural experiments with the available primary-source locators and actual test records. Downgrade nothing destructively; record evidence status and unresolved support.
5. Inspect current Forgejo HEAD and any uncommitted worktree only if an updated bundle/snapshot becomes available.
6. Continue the wider OI-02 comparison with the two independent Markdown perturbations, an actual scientific paper and an actual ChatGPT export when specimens are available.

No universal schema, canonical reconstruction, runtime package or Markdown projection is selected by this inspection.
