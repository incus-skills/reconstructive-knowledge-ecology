# Source terrains, reconstruction methods and intermediary architecture

## Status and purpose

- **Status:** Architectural clarification; working hypothesis, not an approved schema, runtime design or implementation plan.
- **Purpose:** Resolve the relationship among the Session Thread Mining and Cross-Terrain Structural Chunking skills, provider-native export adapters, an intermediary representation and the OE-owned DSH-free runtime.
- **Decision for sequencing:** The initial skill-boundary review is complete. Keep the Tree Reconstruction Lab Markdown projection experiment deferred while OI-02 builds and tests the comparative capability matrix and reconstruction-lineage requirements. The selected specimen and its source audit remain valid; no source or adapter work is discarded.
- **Scope:** Connect the two skills in `incus-skills/skills-development` with the architecture investigation in `incus-skills/reconstructive-knowledge-ecology`. This record does not modify either skill's method or declare a cross-repository implementation dependency.

## 1. The confusion: several different things have been called an intermediary

The current work spans at least five distinct concerns:

1. **Source terrain and acquisition:** what was supplied, in what native form, and with what identity, revision and acquisition history.
2. **Source adaptation and preservation:** how the source's own records, ordering, relationships, payloads and limitations are exposed without flattening or rewriting them.
3. **Structural reconstruction:** what load-bearing relationships, dependencies, changes, qualifications and uncertainties can be established from that evidence.
4. **Analytical selection and inquiry construction:** which parts of the reconstructed structure are needed for a particular question, observer position or continuing investigation.
5. **Projection and operation:** how that selected material is rendered or made available to a particular consumer, such as a human reader, an AI context, a Markdown collection or a future tool.

These are related responsibilities, not interchangeable formats. In particular:

- **Cross-Terrain Structural Chunking (CTSC) is a shared investigative capability, not an intermediary format.**
- **An analytical chunk is not a source unit and is not necessarily a contiguous source range.**
- **An analytical chunk is not the same thing as a Markdown note, context packet or other target projection.**
- **A source adapter is not a reconstruction method or the eventual runtime.**
- **A common preservation envelope does not require a common internal source ontology.**

The three acceptance responsibilities remain distinct: preservation retains source evidence; reconstruction derives evidence-bearing structure without replacing that evidence; projection communicates selected material without replacing either preceding layer.

## 2. Three source terrains and their distinct reconstruction problems

### 2.1 Flat conversation transcripts — Session Thread Mining

[Session Thread Mining](https://github.com/incus-skills/skills-development/tree/master/session-thread-mining) is the conversation-specific method.

A flattened transcript may expose message boundaries, speaker labels and sequence while omitting parent relationships, branches or other source-native structure. The method must inspect what is actually available and must not invent unavailable graph structure from textual proximity.

Its concerns include:

- A–B interaction and the distinction between source contribution and associated AI response;
- C as an independent observer session that constructs its own interpretation from selected A–B evidence;
- observation-point selection and forward, backward and lateral traversal;
- corrections, reformulations, constraints and changing distinctions;
- reconstructive and intentional observer positions, kept independent before reconciliation;
- non-contiguous analytical chunks that retain relationships among source units;
- provenance, uncertainty, insufficiency and the inferable trajectory available to a later observer.

A message is a source unit, not a default analytical chunk. A distinction may depend on a request, a later correction, an intervening example and a subsequent qualification. Session Thread Mining therefore reconstructs interactional structure before selecting purpose-bounded analytical chunks.

For a flattened source, unavailable ancestry and branches remain unavailable. The method can reconstruct relationships supported by the sequence and content, but must not present them as provider-native graph facts.

### 2.2 Scientific papers and other documentary sources — CTSC applied to documentary argument

[Cross-Terrain Structural Chunking](https://github.com/incus-skills/skills-development/tree/master/cross-terrain-structural-chunking) supplies the shared investigative capability used to observe load-bearing structure and construct task-sufficient analytical representations.

For a scientific paper, the source terrain is documentary rather than interactional. Relevant structures may include:

- document hierarchy and section relationships;
- claims, arguments, evidence and qualifications;
- dependencies across sections;
- figures, tables, equations, methods and references;
- limitations, contradictions and unresolved questions;
- relationships between observations, analysis and conclusions.

Paragraphs, headings and page ranges are source affordances, not automatic analytical chunk boundaries. A claim may depend on a method, figure, result and qualification distributed across the paper.

CTSC does not prescribe a scientific-paper parser or a universal argument ontology. The paper-specific extraction and reconstruction procedures must be developed from actual specimens. CTSC provides the shared discipline: observe before constructing; identify what is load-bearing for the stated purpose; preserve provenance and uncertainty; assess task sufficiency; and keep terrain-specific rules local.

### 2.3 Semi-structured provider exports — DeepSeek and ChatGPT

Provider-native exports expose some structure directly, but each provider has its own serialization and affordances.

The source-specific adapter must first preserve and validate what the export actually supplies. For DeepSeek v3 this includes message identities, parent references, branch alternatives, a selected current-message pointer, source-array order and ordered typed fragments. The adapter does not classify branch semantics as prompt edits or regenerations; it preserves observed topology. Any semantic classification belongs to a separately attributable reconstruction.

ChatGPT exports expose a different representation, including mapping nodes, parent/child relationships and typed content structures. Their exact affordances must be established from an actual export specimen rather than inferred from DeepSeek.

The adapter is responsible for parsing and source-native validation. It is not itself Session Thread Mining, CTSC, a common intermediary schema or the runtime. Once preserved, provider-native conversation material may be examined using conversation-specific reconstruction methods. That does not make the provider's source graph identical to the analytical structure produced by Session Thread Mining.

| Concern | Source evidence | Reconstruction or analysis |
|---|---|---|
| Message identity | Provider-supplied IDs | Identity and reference validation |
| Parent/child links | Provider-supplied references | Validated topology and branch points |
| Active path | Provider pointer, if supplied | Derived selected path |
| Fragment order/type | Provider arrays and type labels | Ordered event/content interpretation |
| Interactional development | Content plus source relationships | Conversation-specific observer analysis |
| Cognitive dependencies | Not necessarily explicit | Candidate inference, separately attributed |
| Inquiry selection | Not a source-native property | Purpose- and observer-relative selection |

The adapter must not silently fill missing structure, classify branches by assumed intent, or replace source records with a reconstructed narrative.

## 3. Where the two skills fit together

The relationship between the skills is already stated in their boundaries and should be retained:

- **CTSC owns reusable investigative capability:** observe load-bearing structure, reconstruct relationships supported by evidence, construct purpose-relative analytical representations, preserve provenance and uncertainty, and assess task sufficiency.
- **Session Thread Mining owns the conversation-specific application:** source recognition for linear and tree-preserving conversation representations, observation points, traversal, reconstructive and intentional observer positions, A–B–C relationships, reconciliation and C import/inference concerns.
- **Other terrains own their own application methods:** documentary/scientific-paper extraction and reconstruction must express paper-specific structure; provider adapters own provider serialization and validation.

CTSC is not a catalogue of source parsers or a store of every terrain-specific recipe. Session Thread Mining delegates the reusable structural-chunking capability to CTSC but retains the conversation-specific semantics. A future scientific-paper method should use the same shared capability without inheriting conversation concepts such as message ancestry, A–B turns or branch traversal where they do not apply.

The reuse boundary is therefore a method of investigation and adequacy, not a common source schema. Reuse requires renewed observation in each terrain.

## 4. What should be common: an envelope, not a universal source model

The phrase **intermediary format** currently hides at least three distinct candidates. They should not be collapsed.

### 4.1 Common preservation envelope

A common envelope may describe source custody and lineage across terrains. Candidate shared fields/capabilities include:

- logical source identity and acquired revision identity;
- original bytes or a stable reference to them, with integrity information;
- acquisition event and provenance;
- declared source format, adapter identity and adapter version;
- source-relative locators and locator-resolution rules;
- processing and transformation history;
- recognized, opaque, absent, incomplete and unsupported features.

The envelope answers: *which source/revision is this, how was it acquired, and how can its evidence be located again?*

It must also be capable of associating one source revision with **multiple independently identified reconstructions**. These may be competing, complementary, differently scoped or produced from different observer positions. The envelope records their identities and lineage relationships; it does not select one as canonical or collapse them into a single reconstructed payload.

It does not dictate whether the source payload is a message graph, a flat sequence, a paper hierarchy, a figure/table collection or another terrain-specific structure. The source-native payload remains separately typed and authoritative for its own representation.

### 4.2 Terrain-specific preserved and reconstructed representations

The next layer must retain native and reconstructed structures without forcing them into one graph. A source may have several concurrent reconstructions, and a reconstruction may relate to more than one source revision. Examples include a document-hierarchy view, an argument reconstruction, an evidence-dependency reconstruction, a cross-paper comparison and an observer-specific interpretation. For conversations, provider-native message topology, interactional reconstruction and cognitive-trajectory reconstruction are related but non-identical. These are addressable contributions, not successive replacements. No single reconstruction is presumed canonical merely because it is newer, more complete or used by a projection.

- **Conversation:** source messages/turns, available ancestry or sequence, branches where explicit, interactional relationships and observer analyses.
- **Scientific paper:** source document hierarchy, claims, evidence, figures/tables/equations, argument dependencies and qualifications.
- **Provider export:** provider-native records, graph/mapping structure, active pointers, typed fragments and serialization-specific metadata.

For each terrain, distinguish at least:
- direct source observation;
- source-defined relationship;
- mechanically derived relationship;
- reconstructed relationship supported by source evidence;
- candidate inference;
- unresolved or unsupported relationship.

A cross-terrain ecology may need to relate these structures, but that does not imply that their internal nodes and edges have identical semantics. Cross-source links should identify their relationship type, evidence basis and derivation rather than pretending every relation is a parent/child edge.

### 4.3 Inquiry representation

An inquiry representation is a task-relative selection from the accumulated ecology. It may combine source evidence, reconstructed structures, observer interpretations, alternatives, contradictions and unresolved insufficiencies.

It should allow a receiving observer to recover, as required by the task:

- the observation point and observer position;
- relevant source evidence and locators;
- how a distinction or interpretation developed;
- relevant antecedents, consequences and lateral alternatives;
- independent or contradictory interpretations;
- unresolved tensions and insufficiencies;
- which statements are source-supported, reconstructed or inferred;
- what was excluded and why.

This is not necessarily a complete copy of the ecology or a new canonical source format. It is a bounded entry into a larger topology whose context budget constrains the selected projection, not the underlying information ecology.

### 4.4 Reconstruction lineage and independent revision histories

The ecology must preserve not only source provenance but also the history of its own reconstructions and interpretations. A later finding may change an interpretation without changing the source; a new source revision may alter the evidence available to a reconstruction; an inquiry may be reassembled for a different task; and a projection may be regenerated for a different consumer. These changes must not be represented as one undifferentiated version number.

Keep at least these revision domains distinct:

| Revision domain | What changes | What must remain traceable |
|---|---|---|
| Source revision | Acquired source bytes or provider-native source state | Logical source identity, exact revision, acquisition event and integrity |
| Reconstruction revision | A derived structural account or reconstruction method/output | Input source/reconstruction revisions, method and version, derivation, observer position, evidence and uncertainty |
| Observer interpretation revision | An observer's interpretation, challenge or assessment | Observer identity/position, evidence/context available, prior interpretation and reason for change |
| Inquiry-context revision | Selected evidence/reconstructions and traversal assembled for a task | Task, observation point, selection/traversal, included alternatives, omissions and sufficiency rationale |
| Projection revision | A target-specific rendering of an inquiry or selected structure | Input inquiry/reconstruction revisions, target, transformation, output identity and disclosure |

These revision domains can change independently. A projection revision does not imply a new reconstruction; a reconstruction revision does not imply changed source bytes; a new source revision does not automatically invalidate every reconstruction; and a changed observer interpretation does not rewrite the source or erase the earlier interpretation.

A superseded reconstruction or interpretation remains addressable with its original evidence, method, observer position, status and supersession rationale. Supersession records a relationship and disposition; it is not deletion or destructive replacement. New evidence may leave earlier reconstructions valid for their original scope while making them insufficient for a later question. Competing reconstructions may remain unresolved. The ecology must be able to explain *what changed, why it changed, which evidence or method changed, who/what made the change, and what earlier state remains usable*.

This is a lineage requirement, not a commitment to append-only event storage, a specific version-control mechanism or a single lifecycle state machine. Those implementation choices remain open.

## 5. Analytical chunking, inquiry construction and projection are different operations

This distinction is essential to the next implementation decision.

**Analytical chunk construction** asks: *what purpose-bounded representation of reconstructed structure is sufficient for this question?* Its unit may link non-contiguous source locations and several reconstructed relationships.

**Inquiry/context construction** asks: *given an observation point and task, what related material must be traversed and assembled so that an observer can continue the inquiry?* It may select multiple analytical chunks, raw evidence spans, competing interpretations and unresolved questions from across the ecology.

**Projection** asks: *how is that selected material communicated to a particular consumer or target, and what transformations or limitations does that rendering introduce?* A projection may be Markdown, a context packet, a structured API response, a visualization or another target representation.

A projection can contain analytical chunks, but it is not defined by them. Nor does a Markdown document become a faithful analytical representation merely because it has headings and links. Its lineage, omissions, transformations and unsupported relationships must be disclosed.

Consequently, the provisional projection fidelity contract remains useful, but it is downstream of the architectural questions above. The Tree Reconstruction Lab specimen remains selected as a test input; the Markdown projection experiment is paused until the role of analytical representation, inquiry selection and target projection is made explicit.

## 6. The DSH-free runtime is an OE₁ capability, not the intermediary

The DSH-free runtime is the eventual orchestration of capabilities needed to operate the information ecology. It should not be confused with the envelope, terrain-specific source representation, reconstructed structure or inquiry projection.

Candidate runtime responsibilities include:

- acquisition and source-revision lifecycle;
- adapter discovery and invocation;
- provenance and lineage services;
- orchestration of terrain-specific reconstruction methods and shared CTSC capabilities;
- storage and retrieval of distinct source and reconstructed artifacts;
- topology-aware entry-point retrieval and backward/forward/lateral traversal;
- observer-position and inquiry-context construction;
- task-relative sufficiency and omission assessment;
- candidate contribution assessment and controlled integration;
- projection to different consumers;
- versioning, conflict handling, recovery and audit.

These are capability candidates, not approved components or a package decomposition. A runtime may coordinate a source adapter and reconstruction method without owning their terrain-specific semantics. It must remain independent of DSH and must not require Obsidian as the canonical store or presentation layer.

The recursive distinction remains:

- **OE₁:** the design ecology of interfaces, relationships and contracts that provides these affordances.
- **OE₂:** the information ecology that accumulates source evidence, native structures, reconstructed structures, observer interpretations, relationships, contradictions and unresolved trajectories through OE₁'s operation.

The design is not a particular toolchain. The ecology is not a folder of projections.

## 7. Candidate architecture in one view

```mermaid
flowchart TB
  subgraph T["Heterogeneous source terrains"]
    A["Flat conversation transcript"]
    B["Scientific / documentary paper"]
    C["Provider-native export"]
  end

  subgraph P["Preservation and source adaptation"]
    E["Common identity / revision / provenance envelope"]
    A1["Conversation source units and available sequence"]
    B1["Document source units and hierarchy"]
    C1["Provider-native records, graph and fragments"]
  end

  subgraph R["Reconstruction"]
    S["Session Thread Mining"]
    X["Cross-Terrain Structural Chunking capability"]
    D["Document-specific reconstruction"]
    V["Provider-native validation and structural derivation"]
  end

  subgraph O["Accumulating information ecology (OE₂)"]
    N["Source evidence + native structures"]
    Q["Reconstructed structures + observer interpretations"]
    Z["Cross-source relationships, contradictions and unresolved matters"]
  end

  subgraph I["Inquiry and operation"]
    Ctx["Observation point + task-relative traversal/context"]
    Proj["Projection to target consumer"]
    Runtime["OE₁ DSH-free orchestration capabilities"]
  end

  A --> E
  B --> E
  C --> E
  A --> A1
  B --> B1
  C --> C1
  A1 --> S
  B1 --> D
  C1 --> V
  X -. shared capability .-> S
  X -. shared capability .-> D
  X -. shared capability where applicable .-> V
  A1 --> N
  B1 --> N
  C1 --> N
  S --> Q
  D --> Q
  V --> Q
  N --> Z
  Q --> Z
  Z --> Ctx
  Ctx --> Proj
  Runtime -. orchestrates .-> E
  Runtime -. orchestrates .-> S
  Runtime -. orchestrates .-> D
  Runtime -. orchestrates .-> V
  Runtime -. orchestrates .-> Ctx
  Runtime -. orchestrates .-> Proj
```

The diagram is a relationship hypothesis, not a component diagram. CTSC is shown as a shared capability used where appropriate, not as a parser or a mandatory stage that every source must implement identically. The envelope and source-native records remain distinct. Runtime orchestration is cross-cutting rather than another serialized data layer.

## 8. Architectural invariants to carry forward

1. Preserve each source in its acquired form and retain source identity, revision, provenance and resolvable locators.
2. Preserve source-native structures and explicitly record absent, opaque, incomplete and unsupported features.
3. Do not infer source-native relationships from proximity or from another terrain's ontology.
4. Keep reconstruction separate from source evidence and attribute its derivation, observer position and uncertainty.
5. Use CTSC for the shared investigative capability; keep terrain-specific parsing and semantics in the relevant adapter or method.
6. Keep Session Thread Mining's conversation-specific concerns, including A–B–C and its observer positions, out of generic documentary and provider schemas unless evidence justifies a relationship.
7. Keep analytical chunks distinct from source units, inquiry contexts and target projections.
8. Keep the common envelope small enough to describe custody and lineage without erasing terrain-specific payloads.
9. Preserve alternative, contradictory and unresolved structures; do not force premature convergence.
10. Treat context and Markdown outputs as projections, not as the ecology or its sole surviving representation.
11. Evaluate mechanical fidelity separately from reconstructive usefulness for continuing inquiry.
12. Let the runtime orchestrate capabilities through explicit contracts; do not let a candidate tool or storage layout define the ontology.
13. Permit multiple independently addressable reconstructions of the same source/revision; do not require one canonical reconstructed structure.
14. Preserve reconstruction, interpretation, inquiry-context and projection lineage as distinct revision domains; supersession must not erase prior states or their rationale.
15. Record the evidence, method/version, observer position, inputs and uncertainty that support each reconstruction revision.
16. Treat cross-source comparison and observer-specific interpretation as additional reconstructions/analyses, not replacements for source-native or terrain-specific structures.

## 9. Investigation sequence and dependencies

OI-02 proceeds from empirical comparison toward candidate interfaces. It does not begin by defining a common envelope or schema.

| Order | Terrain or artifact | What to inspect | Current evidence position |
|---:|---|---|---|
| 1 | DeepSeek v3 adapter and archive | Source records, exact source access, validation, graph/path derivation, fragment handling, bundle and provenance | Adapter and fixed archive are inspected; map each operation to preservation versus derived reconstruction |
| 2 | Tree Reconstruction Lab | The tree/reconstruction expressed in the selected session, separately from the provider's source graph; identify what it preserves, derives, interprets and leaves unresolved | Session selected; inspect its actual reconstruction and compare it with the adapter's graph view before projection |
| 3 | Two LLM Wiki Markdown perturbations | Their independent segmentation approaches, source-relative locators, preserved differences and transformation lineage | Both source proposals and pilot are recorded; compare their distinct segmentation/reconstruction capabilities without merging them |
| 4 | Scientific paper | A real specimen and a bounded question requiring argument/evidence relationships across sections, figures/tables, methods or qualifications | Specimen and question still to be selected |
| 5 | ChatGPT export | Actual provider-native serialization, source graph/mapping, typed content, branch/current-path affordances and omissions | No actual export specimen inspected; do not infer equivalence with DeepSeek |
| 6 | Cross-terrain comparison | Shared capabilities, terrain-specific structures, incompatible assumptions, counterexamples and lineage needs | Initial DeepSeek/Markdown comparison exists; expand empirically |
| 7 | Runtime boundary | Minimum OE₁ orchestration capabilities justified by the preceding comparisons | Remains open; no runtime package or schema selected |

The comparative capability matrix is the immediate deliverable. It must distinguish direct observations, implemented operations, derived structures, interpretive reconstructions, candidate shared capabilities and untested requirements. A capability is not considered common merely because two terrains can be described using the same broad word; its semantics, evidence and failure modes must also be compared.

The matrix should record, where applicable: source identity/revision; native units and ordering; native topology; source-relative locators; preservation fidelity; derived structure; alternative/competing reconstructions; observer position; provenance and method/version; revision/supersession history; uncertainty/absence; inquiry selection; projection; and recovery/audit affordances.

## 10. Next bounded action

1. Build the comparative capability matrix from the existing DeepSeek adapter/specimen, Tree Reconstruction Lab session, and the two independent Markdown perturbations. Keep the source-native DeepSeek graph distinct from any tree/reconstruction discussed or produced in the session.
2. Inspect the Tree Reconstruction Lab session's actual reconstruction as an independently addressable analytical artifact. Record its relationship to the conversation evidence without treating it as the provider's native graph or as the sole/canonical reconstruction.
3. Map the two Markdown segmentation approaches separately, retaining their source identity, revision-bound locators, extraction/segmentation method and differences.
4. Add an explicit lineage analysis across source, reconstruction, observer interpretation, inquiry context and projection revisions. Identify what can be evidenced now and what remains a candidate requirement.
5. Inspect an actual scientific paper and define a bounded cross-section argument/evidence reconstruction task.
6. Inspect an actual ChatGPT export when available.
7. Only after the comparison, identify shared custody/lineage capabilities and the minimum runtime orchestration boundary. Return to the Tree Reconstruction Lab inquiry/projection experiment after its input reconstruction and lineage are clear.

Do not create a universal intermediary schema, runtime package, Obsidian layout or new component split during this investigation. No operator input is currently required for the bounded documentary and specimen-inspection actions.