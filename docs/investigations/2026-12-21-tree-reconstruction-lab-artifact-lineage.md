# Tree Reconstruction Lab — artifact and reconstruction lineage

## Status

- **Status:** Initial lineage reconstruction; provisional and non-canonical.
- **Repository snapshot:** `incus-skills/tree-reconstruction-lab`, historical master HEAD `75706b27722f2e87af18d39c3687327030c01e6`.
- **Conversation specimen:** DeepSeek session `57fc2195-285e-47fa-8625-75f34431d72c`.
- **Related inspection:** [repository snapshot inspection](2026-12-21-tree-reconstruction-lab-repository-snapshot-inspection.md).
- **Purpose:** Preserve the identities and relationships of the distinct source artifacts, layer variants, operational reconstructions, observer records and later in-session formulations. This is not a canonical Tree model or a schema proposal.

## 1. Governing distinction

The repository and conversation use “Tree” for several related but non-identical things. Keep at least these apart:

1. **Tree of Life preservation artifact:** a culturally and historically situated artifact with its own labels, doctrine, visual arrangement and possible preservation/generative functions.
2. **Operational Tree candidate representations:** particular graphs, cycles, projections and mappings reconstructed from or associated with source artifacts.
3. **Tree discipline:** the later structural-navigation discipline applied over an Operational Ecology (OE), exposing relations, adjacency, reachability and possible re-entry. It is not the terrain, traversal or topology itself, and does not prescribe a route.
4. **Tree Reconstruction Lab corpus:** the repository containing baseline descriptions, overlays, candidate graphs, cultural mappings, dialogue traces, test protocols and methodology. It is not itself one terrain or one Tree.

The relation between the historical/cultural system, its preservation artifact and the operational discipline remains open. Do not collapse them into one ontology or assume they are wholly independent.

## 2. Artifact lineage map

The diagram distinguishes recorded derivation from candidate or unresolved relationships. Dotted edges are not claims of proven derivation.

```mermaid
flowchart TB
  subgraph Terrain["Terrain-specific source descriptions"]
    TOL["Tree of Life baseline\n10 nodes / 22 undirected edges"]
    TRF["Transformer baseline\n12 nodes / 15 edges"]
    CULT["Cultural / doctrinal source traditions\nprimary evidence not bundled"]
  end

  subgraph Layers["Parallel and superposed layer records"]
    L1["tree_of_life_layers.md\nrelational, gradient, interpretive views"]
    L2["tree_of_life_layers2.md\nparallel variant; no supersession record"]
    HIST["Historic labels + doctrine\nretained as semantic compressions"]
    STRUCT["Structural description"]
    OPER["Operational language\nadditional compression layer"]
  end

  subgraph Candidates["Distinct operational reconstructions"]
    P11["tree-probe.md\n11 nodes / 22 channels\nDa'at as node"]
    G14["diagram 01 full topology\n14 states / 24 link statements\nDa'at as four-state interface"]
    PATH22["topology/04\n22 prescribed paths\nnot enumerated"]
    DISC["topology/05\nMFHIS / Tree / Calendar\nover shared OE"]
  end

  subgraph Methods["Methods, tests and cross-terrain projections"]
    M18["methodology/18\nlayer discipline + testable homology"]
    TEST["tree_of_life_TEST\nprotocol, not result"]
    XMAP["experiments / cross-cultural mappings\nclaims and projections"]
    TOLCHAT["TOL_alignment_chat\ntraversal may be observer projection"]
  end

  subgraph Conversation["In-session reconstruction sequence"]
    EARLY["Messages 443–480\nsemantic compression, seed, layers"]
    NAV["Messages 460 / 464\nTree as structural navigation"]
    SUPER["Message 471\noverlays retained in superposition"]
    SEED["Message 540\nrecursive seed / declaration stack"]
    EOP["Message 542\nMFHIS, Tree, Calendar, Tree × Calendar; EOP"]
  end

  TOL --> L1
  TOL --> L2
  L1 -. "parallel layer view" .-> HIST
  L2 -. "parallel layer view" .-> HIST
  HIST -. "co-preserved; not replaced" .-> OPER
  STRUCT -. "comparison layer" .-> OPER
  CULT -. "candidate homology; evidence incomplete" .-> XMAP
  M18 -. "constraints / test requirement" .-> XMAP
  TOLCHAT -. "challenges intrinsic traversal claim" .-> PATH22
  P11 -. "relationship unresolved" .-> G14
  G14 -. "relationship unresolved" .-> PATH22
  DISC -. "discipline definition, not graph identity" .-> G14
  EARLY -. "conversation precedes repository commits" .-> L1
  EARLY --> NAV
  EARLY --> SUPER
  SUPER -. "conceptual correction reflected in layer/seed docs; exact file lineage unrecorded" .-> M18
  SUPER -. "conceptual correction reflected in seed model" .-> OPER
  SEED -. "later than repository HEAD" .-> EOP
  NAV -. "later session formulation" .-> DISC
```

The diagram is a working index of relationships and unresolved edges. It does not assert that the 11/22 and 14/24 models derive from one another, or that the cross-cultural mappings validate either model.

## 3. Source and layer records

| Artifact | Current identity | Relationship and status |
|---|---|---|
| Tree of Life baseline | `tree_of_life_baseline_record.md`; ten nodes, 22 undirected edges | Baseline description. No directionality or operational interpretation should be silently added. |
| Layer record 1 | `tree_of_life_layers.md`; 328 lines | Adds relational, gradient and optional interpretive grids while preserving the baseline. The “where are we now” note points to this file. |
| Layer record 2 | `tree_of_life_layers2.md`; 400 lines | Distinct variant with potential orientation constraint, symmetry candidates and observational freedoms. No explicit supersession/derivation link to Layer record 1. |
| Transformer baseline | `transformer_layers.md`; 12 nodes, 15 edges | A separate terrain record, not a Tree of Life overlay. |
| Historical/cultural overlays | Yggdrasil, Mount Meru, Ashvattha, Egyptian, Lurianic and other traditions in experiment/layer files | Preserve native vocabulary, doctrine, narratives and relations. The repository's references index does not yet provide source passages or precise locators. |

### Superposition, not replacement

The repository's “overlay → layer” wording describes an attempt to prevent flattening and forced projection. It must not be interpreted as deleting the original overlays once an operational layer exists.

The user's message 471 makes the intended relation explicit: the overlays remain in superposition; each is a semantic compression that may preserve load-bearing relations, asymmetries, movement and cultural/doctrinal structure. Each layer can provide a grammar for examining Tree-likes. Operational language is another semantic compression for the current observer/audience, not a replacement vocabulary and not a reason to discard historic terms.

`methodology/18_layer_separation.md` partly captures this through distinct historic-label, historic-doctrine, structural-description and candidate-homology layers, together with the rule to test every homology and orient against the observer's own semantic field. This should be read as addressability and disciplined comparison, not destructive separation.

## 4. Competing operational Tree reconstructions

| Reconstruction | What it says | Unresolved issue |
|---|---|---|
| `tree-probe.md` | Eleven-node model, 22 channels; Da'at is represented as an eleventh node; speculative hybrid-dynamical, fractal and state-space descriptions | The probe's model is not reconciled with the ten-node baseline or later Da'at-as-interface formulation. Many claims are generated interpretations, not tested results. |
| `topology/02_hidden_engine.md` | Da'at is not a Sefirah in the standard diagram; it is an organizing absence/hidden engine with an Osiris–Set–Isis–Horus cycle | This is not the same representation as Da'at as an eleventh node. |
| `diagrams/01_full_topology.md` | Three upper states, four hidden-engine cycle states and seven lower states: 14 labelled states; 24 explicit link statements | The four-state cycle is grouped under Da'at; it is not a single Da'at node. Relation to 22 paths is unspecified. |
| `topology/04_operational_paths.md` | Claims 22 paths and calls them prescribed routes; traversal through the Da'at cycle is said to activate topology | The 22 paths are not enumerated. “Prescribed routes” conflicts with the Tree discipline's negative constraint. |
| `topology/05_three_disciplines.md` | MFHIS, Tree and Calendar are distinct disciplines over shared OE; Tree exposes structural re-entry and must not become a prescribed sequence | Consistent with messages 460/464, but not reconciled with `topology/04`. |

The numbers 10/22, 11/22 and 14/24 count different units in different representations. They are not interchangeable merely because 22 recurs. Da'at's role also changes between a node, organizing absence/interface and a four-state process group.

## 5. Methodology and evidence status

| Artifact | Stated role | Evidence status in the snapshot |
|---|---|---|
| `methodology/15_empirical_mapping.md` | Four-stage movement from observation through structural topology to emergent node alignment | Method proposal; no associated test dataset included |
| `methodology/16_operational_protocols.md` | Predictive stress-test matrix and precision scoring | Thresholds (>80%, <50%) lack defined metric, sample and validation basis |
| `methodology/17_operational_field_protocols.md` | General field mapping and trajectory protocol | Protocol; not a recorded experiment |
| `methodology/18_layer_separation.md` | Historic label/doctrine, structural description, operational language, candidate homology; falsifiable tests | Important governing constraint; some other documents do not meet its own evidence requirements |
| `methodology/19_mermaid_diagram_policy.md` | Mermaid-only diagram policy | Later policy; earlier text/ASCII diagrams remain in files |
| `tree_of_life_TEST.md` | Cross-terrain observer/overlay-removal protocol | Test design, not a test result |
| `experiments/README.md` and mapping files | Marks experiments “Completed” and several co-preservations “Confirmed” | Source-authored status claims; primary-source locators, datasets and falsification records are insufficient in the repository |
| `OBSERVER_LOGS/001_initial_position.md` | Initial observer position, dated 2026-07-15 | One log only; says no collapse events are stabilized and orthogonal-disciplines hypothesis remains open |
| `TOL_alignment_chat.md` | Second-order critique of TOL assumptions | Explicitly says traversal may be an observer projection and TOL is not a measured system pending observed traversal failures |

The “confirmed” and “completed” labels must remain preserved as claims made by the repository. They should not be reported as independently validated findings until source passages, methods, test observations and failure records are available.

## 6. Conversation and commit chronology

The session and repository have related but distinct revision histories.

| Time (UTC) | Evidence event | Lineage interpretation |
|---|---|---|
| 2026-08-31 to 2026-10-08 09:39 | Messages 448–480 | Earlier conversation develops MFHIS/Tree/OE distinctions, seed model, historic/cultural overlays, semantic compression, superposition and falsifiable homology. These precede the repository's first commit. |
| 2026-10-08 10:37:58 | Commit `ab97126` | Initial v2 corpus: 89 files, 14,033 insertions, including root probes, baseline records, lab topology/ecology, experiments, methods, ingresses and one observer log. |
| 2026-10-08 10:46:49 | Commit `adbea76` | Amends ecology/12 and /13, methodology/18 and /19, topology/05 and /06, and READMEs; also introduces temporary `emit_mermaid_update_v2r1` scaffolding. The commit subject says “Add” several concepts, but the diff shows these named files were already present and were modified. |
| 2026-10-08 11:08–11:48 | Commits `b64dbbe`, `303e433`, `4193e05`, `b6e8a56`, `75706b2` | Remove generation scaffolding, add provenance record and root README, clean the ignore policy. Final snapshot reaches the exact commit later recorded as `origin/master`. |
| 2026-10-08 11:50 | Session message 509 | Terminal records `75706b2 (HEAD -> master, origin/master)` and the full seven-commit history. |
| 2026-11-04 01:42 | Session message 540 | Extends seed model to a recursive stack of seeds/declarations with a finite topmost commitment. |
| 2026-11-04 04:20 | Session message 542 | Restates MFHIS, Tree and Calendar as orthogonal but coupled disciplines over OE; defines Tree × Calendar and places EOP as programming context. |

The current repository snapshot ends on 2026-10-08. Messages 540/542 are later conversational revisions without a corresponding later commit in the inspected repository copy. The current Forgejo HEAD and any uncommitted state remain unknown.

## 7. Lineage conclusions

1. The repository is a collection of source descriptions, layered records, candidate reconstructions, protocols, projections and observer traces—not a single Tree terrain.
2. The Tree of Life baseline, 11/22 probe, 14/24 full topology, 22-path operational statement and Tree navigation discipline must remain separately identified.
3. The layer-separation method and seed model preserve historic labels/doctrine as potentially load-bearing compression and activation conditions. The user's superposition correction makes clear that operational language adds a layer; it does not replace the historic overlays.
4. The repository's own method requires testable homologies, but several cross-cultural mappings and experiment statuses exceed the evidence stored with them.
5. The conversation contains later revisions to the recursive seed and EOP relation that are not committed in the historical repository snapshot.
6. The repository commit history records file-level change events, but not enough claim-level provenance, observer interpretation history or reconstruction supersession rationale. That gap is itself an OI-02 lineage requirement candidate.

## 8. Next bounded actions

1. Trace which exact source passages and conversation fragments support each Tree of Life overlay and each cross-cultural mapping; keep unsupported claims as hypotheses.
2. Identify whether the 11/22 probe, 14/24 topology and 22-path statement are alternative reconstructions, different abstraction levels or unrelated models. No inference from the shared number 22.
3. Trace the Tree navigation discipline from messages 448/449 through 460/464 and 542, preserving the corrections and negative constraints.
4. Compare repository `ecology/11–12` with message 540's recursive declaration stack; record the additional layer and its provenance without rewriting the earlier seed model.
5. Compare `topology/05` with message 542's addition of EOP as programming context.
6. Reassess “completed/confirmed” cross-cultural experiments against primary-source evidence and actual test records.

No canonical graph, universal ontology, intermediary schema, runtime package or projection implementation is selected by this lineage map.
