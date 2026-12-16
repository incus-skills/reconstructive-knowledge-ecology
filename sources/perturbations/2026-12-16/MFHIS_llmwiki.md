# **Proposal: LLMWiki as an observational and reconstructive surface for MFHIS, The Tree and Operational Ecology**

The central adaptation I propose is to treat LLMWiki not as a conventional knowledge wiki that accumulates and preserves authoritative knowledge, but as a **source-structured environment for observing, examining and reconstructing the development of interaction across observer positions**.

That changes the purpose of the system.

A conventional wiki tends to turn source material into stable pages: concepts, topics, summaries, relationships and references. The adaptation proposed here would instead make those pages, links, records and views provisional surfaces through which an observer can examine how distinctions emerged, changed, became connected, encountered resistance and were subsequently reconstructed.

The system should not try to make MFHIS, The Tree, OE, EOP, LPL and loci into one unified ontology. They have different roles and levels of establishment. The proposal keeps those distinctions visible.

I have used the LLMWiki concept as it appears in the available prior project context: an LLMWiki-style knowledge base is one possible source representation for session-thread mining, alongside transcripts, exports, archives, memory providers and agent-accessible tools. The adaptation below preserves the associated constraint that this work is not intended to become preservation, continuity or handoff. It accepts context loss and uses reconstruction to support renewed engagement from another observer position.

The diagram-policy source was retrieved directly from the repository. The proposal therefore adopts its current revision 2.2, rather than relying on older diagram-policy references in previous experimental material.

## **1. Executive summary**

### **1.1 Purpose**

Adapt the LLMWiki concept into a reconstructive environment that supports:

- Observation of interactional development across conversations, sessions, documents and other source forms.
- Reconstruction of how distinctions, relations, gradients, pressures and topologies emerge.
- Exploration of alternative interpretations without prematurely collapsing them into a canonical account.
- Identification of recurring operational necessity and the conditions under which it becomes visible.
- Examination of loci as situated occurrences of structure, pressure or emergence.
- Reorientation and renewed engagement from a new observer position.
- Progressive development of records that remain traceable to their originating evidence.

The proposed environment is not intended to become:

- A definitive knowledge base of MFHIS.
- A central ontology that determines what all concepts mean.
- A memory-preservation system.
- A conversation-summary archive.
- A handoff mechanism that attempts to reproduce the originating observer's complete state.
- A conventional graph database in which every discovered relation becomes a permanent edge.
- A system that treats frequency of mention as evidence of operational necessity.

### **1.2 Central proposition**

> LLMWiki becomes a source-structured observational environment in which material can be traversed, segmented, examined and reconstructed from new observer positions, while the resulting records preserve provenance, distinctions, uncertainty and the conditions under which an interpretation became possible.

The important distinction is between retaining information and retaining the conditions required to reconstruct something from information.

The system does not need to preserve the complete originating interaction. It needs to make visible what can still be reconstructed, what has been lost, what has been transformed and what remains uncertain.

### **1.3 Architectural relationship**

The proposal uses the following conceptual division:

| Element      | Role in the proposed environment                                                                                   |
| ------------ | ------------------------------------------------------------------------------------------------------------------ |
| **MFHIS**    | Observational discipline and reconstruction gait                                                                   |
| **The Tree** | Structural field preserving branching, alternatives, relationships and paths of re-entry                           |
| **OE**       | Observational examination of recurring structures, pressures and operational conditions                            |
| **EOP**      | Programming context in which operational patterns and their conditions can be examined                             |
| **LPL**      | Provisional material or observational lens; not promoted to an established project or canonical ontology           |
| **Loci**     | Situated locations or occurrences at which distinctions, pressures, relations or transformations become observable |
| **LLMWiki**  | Source-facing and observer-facing environment for accessing, examining and recording these activities              |

These are not interchangeable components. Nor should they necessarily become separate software modules. Their distinctions should first be preserved at the level of method and record structure.

## **2. The conceptual shift: from knowledge accumulation to reconstructive engagement**

### **2.1 Conventional LLMWiki model**

The conventional wiki pattern can be represented as:

```
Source material
      ↓
Extraction
      ↓
Topics and concepts
      ↓
Pages and links
      ↓
Knowledge base
      ↓
Retrieval and generation
```

This is useful for finding and assembling information. It also introduces a risk: the transformation from source material into pages can make a reconstructed interpretation appear to be the original structure.

For example:

- A conversation contains a distinction emerging over several turns.
- The distinction is extracted as a concept.
- The concept becomes a page.
- The page is subsequently retrieved without its original interactional conditions.
- A later observer encounters the page as if it were an established definition.

The result may be useful, but it is not equivalent to the originating interaction.

The proposal therefore does not reject pages, concepts, links or indexes. It changes their status.

A page becomes a **record of an observational construction**, rather than an assumed container of the original truth.

### **2.2 Proposed reconstructive model**

The proposed model separates source access, reconstruction and renewed engagement:

```
flowchart TD
    S["Source material"] --> A["Source access and inspection"]
    A --> E["Evidence and structural extraction"]
    E --> O["Observation from a stated position"]
    O --> R["Reconstruction"]
    R --> I["Interpretation and candidate distinctions"]
    I --> N["New interpretive environment"]
    N --> Q{"Further engagement required?"}
    Q -->|Yes| P["Reorientation"]
    P --> O
    Q -->|No| C["Provisional record"]
    C -.->|May inform later observation| O
```

This is a process diagram, not a claim that all reconstruction proceeds in a single linear sequence. The return edge is essential: a provisional record can become the starting point for another observer's examination.

The system should make it possible to return to source evidence, revisit an interpretation, introduce a competing interpretation or reconstruct the material from a different position.

### **2.3 What is being retained?**

The proposal distinguishes three things:

1. **Source material** — what was actually available to the observer.
2. **Reconstruction** — what an observer could establish from that material.
3. **Reorientation** — how a subsequent observer engages with the reconstruction and source material from a different position.

These should not be merged into one document.

A reconstruction may be valuable without being complete. A later interpretation may differ without invalidating the earlier reconstruction. An imported record may be useful without preserving the originating observer's context.

## **3. MFHIS: the governing observational discipline**

MFHIS should govern how the environment is used, not become a set of rigid page templates that every observation must satisfy.

The reconstruction gait provides the primary discipline:

**Observer Position → Observation → Distinction → Relation → Gradient → Topology → Pressure → Reconstruction → Reorientation**

The environment should support each part of this gait while avoiding the assumption that every observation must produce a completed sequence of artifacts.

### **3.1 Observer position**

Every reconstruction is situated.

A record should be able to state:

- Who or what performed the observation.
- Which source or source segment was available.
- Which prior material was visible.
- What task or question motivated the observation.
- Which interpretation space was being used.
- What was not available to the observer.

This matters because two observers can encounter the same source material and reconstruct different structures.

The difference is not automatically an error. It is something to examine.

### **3.2 Observation**

The system should distinguish what is directly visible in the source from what an observer infers.

For example:

| Record type              | Example                                                                               |
| ------------------------ | ------------------------------------------------------------------------------------- |
| Source observation       | A distinction is explicitly made between continuation and re-entry.                   |
| Structural observation   | The distinction recurs in several separate sections.                                  |
| Interpretive observation | The recurrence may indicate a stable operational requirement.                         |
| Unresolved observation   | The material does not establish whether the distinction applies outside this context. |

This separation should be retained in the data model and user interface.

### **3.3 Distinction**

A distinction should be recorded as a candidate structure, not immediately converted into a definitive concept.

The system should support:

- The exact wording used in the source.
- The observer's reformulation.
- The contrast being made.
- The context in which it became visible.
- Alternative interpretations.
- Whether it is explicit, inferred or unresolved.

It should also be possible for a distinction to change over time without silently rewriting the earlier record.

### **3.4 Relation**

Relations should be represented as explicit observations.

The system must not assume that two concepts are related simply because:

- They appear in the same conversation.
- They link to the same page.
- They share terminology.
- They are repeatedly retrieved together.

Relations should carry provenance and, where appropriate, a description of their evidential basis.

### **3.5 Gradient**

A gradient records a difference in degree, intensity, direction or distribution.

Examples might include:

- A distinction becoming more explicit across a conversation.
- A pressure becoming increasingly dominant.
- A concept moving from speculative to operationally necessary.
- A structure becoming more constrained.
- A divergence between two interpretations increasing.

A gradient should not automatically be converted into a numerical score. The system should support qualitative descriptions first, with quantitative representations only where a meaningful measure has been established.

### **3.6 Topology**

Topology concerns the structure of relationships, alternatives, boundaries and possible paths.

The Tree is especially relevant here.

The system should allow an observer to examine:

- Which distinctions depend on others.
- Which interpretations branch from a shared observation.
- Which paths remain open.
- Which boundaries separate interpretive spaces.
- Which structures can be revisited independently.
- Where a reconstruction requires information that is no longer available.

The Tree should not be reduced to a hierarchical topic taxonomy.

### **3.7 Pressure**

Pressure concerns what constrains, resists or makes a particular reconstruction necessary.

A pressure may arise from:

- An unresolved contradiction.
- A repeated operational difficulty.
- An unavailable source.
- A failed interpretation.
- A boundary that cannot be crossed without additional evidence.
- A distinction that becomes necessary under a new condition.

The system should record the source of pressure and the way it affects the reconstruction, rather than assigning every pressure a universal category.

### **3.8 Reconstruction and reorientation**

A reconstruction should state:

- What was reconstructed.
- From which evidence.
- From which observer position.
- Which distinctions were necessary.
- Which relations were supported.
- What was lost or transformed.
- What remains unresolved.
- What new engagement became possible.

Reorientation then allows the next observer to begin from this record without pretending to inherit the original observer's complete context.

## **4. The Tree: preserving alternatives and reconstructive paths**

The Tree should provide the structural environment in which reconstructions can coexist and be revisited.

It should not simply be a hierarchical knowledge graph.

### **4.1 Why a conventional hierarchy is insufficient**

A hierarchy generally implies:

- A parent-child relationship.
- A stable classification.
- A relatively clear containment relationship.
- A preferred path through the structure.

But the material under examination may contain:

- Competing interpretations.
- Partial reconstructions.
- Non-hierarchical relations.
- Shared origins with divergent developments.
- Recurrent patterns that cross topic boundaries.
- Structures that become visible only from a different observer position.

The Tree should therefore preserve branching and relational complexity without forcing premature classification.

### **4.2 Proposed structural entities**

The following are proposed record types, not claims that these are already established MFHIS ontological categories.

| Entity         | Function                                                                                            |
| -------------- | --------------------------------------------------------------------------------------------------- |
| Source         | Identifies originating material                                                                     |
| Source segment | Identifies a bounded portion of source material                                                     |
| Observation    | Records what was visible from a position                                                            |
| Distinction    | Records a candidate or established contrast                                                         |
| Relation       | Records a relationship between observations or distinctions                                         |
| Gradient       | Records a change in degree, direction or distribution                                               |
| Topology       | Records a structural arrangement or set of paths                                                    |
| Pressure       | Records a constraint, resistance or source of necessity                                             |
| Reconstruction | Records an observer's reconstruction from evidence                                                  |
| Reorientation  | Records a subsequent engagement from a different position                                           |
| Locus          | Records a situated occurrence under examination                                                     |
| EOP record     | Records relevant programming context and operational conditions                                     |
| LPL record     | Holds provisional material or observations associated with LPL, without imposing a canonical status |

The relationships among these records should remain explicit and provenance-aware.

### **4.3 Branching and divergence**

A reconstruction should be able to produce more than one candidate interpretation.

For example:

```
flowchart TD
    S["Source segment"] --> O["Observation"]
    O --> D["Candidate distinction"]
    D --> A["Interpretation A"]
    D --> B["Interpretation B"]
    A --> R1["Reconstruction A"]
    B --> R2["Reconstruction B"]
    R1 -.->|Compared with| R2
    R1 --> N["New observer engagement"]
    R2 --> N
```

This diagram illustrates one concern: branching from a shared observation into competing interpretations.

It does not assert that one interpretation must eventually win. The system should preserve the evidence and differences that make each interpretation possible.

### **4.4 No forced canonicalization**

The Tree should allow:

- Multiple reconstructions of the same source.
- Different observer positions.
- Competing interpretations.
- Unresolved relations.
- Records that are superseded for a particular use but remain historically relevant.
- Re-entry into earlier source material.

A record can be marked as provisional, challenged, superseded or unresolved without being deleted or rewritten as though it had never existed.

## **5. OE: Operational Ecology as an observational field**

OE should govern the examination of recurring structures in the environment.

It should not be implemented as a fixed taxonomy of operational patterns.

### **5.1 What OE contributes**

OE asks questions such as:

- What structure recurs?
- Under which conditions does it recur?
- What pressures make it necessary?
- What relationships does it depend on?
- What changes when the observer position changes?
- Which aspects of the apparent pattern are source-specific?
- What would be required to reconstruct it elsewhere?

This is different from simply collecting repeated topics or frequently mentioned concepts.

### **5.2 Recurrence is not necessity**

A pattern may recur because:

- The same subject is discussed repeatedly.
- The same vocabulary is reused.
- A particular source structure causes repetition.
- A genuine operational constraint repeatedly manifests.
- The observer repeatedly approaches the material from the same position.

These possibilities must remain distinguishable.

A recurrence record should therefore preserve the conditions of each occurrence.

| Field             | Purpose                                            |
| ----------------- | -------------------------------------------------- |
| Occurrence        | Identifies the observed instance                   |
| Source            | Identifies where it appeared                       |
| Observer position | Identifies the position from which it was observed |
| Context           | Describes the conditions of occurrence             |
| Candidate pattern | States what appears to recur                       |
| Variation         | Records differences between occurrences            |
| Pressure          | Records the constraint or resistance involved      |
| Evidence          | Links to the supporting source segments            |
| Interpretation    | Records the observer's current interpretation      |
| Uncertainty       | Records what is not established                    |

### **5.3 Operational necessity**

A recurring pattern may eventually reveal an operational necessity.

However, the environment should not promote a candidate pattern to necessity solely because it has been observed several times.

The record should retain the question:

> What makes this structure necessary under these conditions?

This allows OE to remain observational rather than becoming a prescriptive framework.

### **5.4 OE records as evolving observations**

An OE record should be able to evolve as new occurrences are examined.

It should not overwrite its earlier state. The system should retain:

- The original observations.
- The conditions of each occurrence.
- The interpretation at each point.
- The evidence that supported a change.
- The alternative explanations considered.
- The reason a particular operational necessity became visible, if it did.

This is particularly important when a later observer discovers that what previously appeared to be a general pattern was actually specific to one environment or observer position.

## **6. EOP: programming context and operational conditions**

EOP should be incorporated as a programming-context surface through which operational structures can be examined.

The proposal does not assume that EOP is a universal programming ontology or that every programming-related observation must be assigned to a predefined EOP category.

Its role is to make programming context available for observational reconstruction.

### **6.1 Relevant material**

The environment should be capable of associating observations with:

- Programming languages and runtime environments.
- Execution models.
- Interfaces and protocols.
- Tool behaviour.
- Build and deployment conditions.
- Configuration and dependency relationships.
- Operational constraints.
- Failure and recovery behaviour.
- Human and agent participation.
- Changes in the conditions under which a program operates.

These are candidate areas of evidence, not a mandatory classification list.

### **6.2 Programming context is not equivalent to operational structure**

For example, a conversation might repeatedly mention a build system. That does not establish that the build system is the locus of an operational necessity.

The relevant question is whether the build system's behaviour, constraints or relationships explain a recurring operational structure.

The system should preserve the distinction between:

- The programming context in which something occurred.
- The observed operational pattern.
- The conditions that made the pattern necessary.
- The observer's interpretation of the relationship.

### **6.3 EOP and OE**

OE supplies the broader observational discipline. EOP supplies a relevant programming context in which particular operational structures can be observed.

The system should permit an EOP-related observation to contribute to an OE reconstruction without assuming that all OE observations are programming observations.

## **7. LPL: preserve its provisional status**

LPL should be represented carefully.

The available prior context does not establish LPL as a mature project or a settled conceptual system. The associated Beal material was explicitly to remain session evidence, rather than becoming a canonical ontology or prescribed development direction.

The proposal therefore does not assign LPL a fixed meaning or make it a mandatory component of the architecture.

### **7.1 Proposed treatment**

LPL can be accommodated as a provisional observational surface.

Its records should preserve:

- The original material.
- The context in which the material arose.
- The observer position.
- The distinctions that were visible.
- The interpretations proposed.
- Any relationship to other records.
- The unresolved questions.
- The fact that the material has not been promoted to an established project or ontology.

### **7.2 Avoid premature institutionalization**

The system should not create:

- A definitive LPL concept page.
- A mandatory LPL workflow.
- A fixed set of LPL categories.
- An assumed relationship between LPL and every other MFHIS component.

Instead, it should allow LPL-related material to be examined when it is relevant and preserve its status as provisional evidence.

This is important because the wiki itself can create an appearance of conceptual maturity simply by giving something a dedicated page and a stable URL.

The existence of a page must not be mistaken for the establishment of the thing it describes.

## **8. Loci: situated occurrences rather than generic topic pages**

Loci should be a significant part of the adaptation.

A locus should not simply be another name for a topic, concept or category.

The proposal treats a locus as a **situated occurrence or location at which a structure, distinction, relation, gradient or pressure becomes observable**.

This is a working formulation for the proposal, not a claim that every aspect of locus theory has already been settled.

### **8.1 Why loci matter**

A conventional wiki often organises information by topic:

- Memory
- State
- Routing
- Programming
- Reconstruction
- Tool use

But a topic does not explain where or under what conditions something became visible.

A locus provides a way to retain that context.

For example, the same distinction might appear in:

- A particular interaction.
- A programming failure.
- A tool-routing decision.
- A reconstruction exercise.
- A change in observer position.
- A recurring operational conflict.

These may be related, but they are not automatically the same occurrence.

### **8.2 Proposed locus record**

| Field                       | Purpose                                                                           |
| --------------------------- | --------------------------------------------------------------------------------- |
| Locus ID                    | Stable identifier for the record                                                  |
| Source location             | Where the occurrence was observed                                                 |
| Observer position           | Position from which it became visible                                             |
| Context                     | Conditions surrounding the occurrence                                             |
| Observed structure          | What was directly observed                                                        |
| Candidate distinction       | Which distinction became visible                                                  |
| Relations                   | Other observations or loci to which it relates                                    |
| Gradient                    | Any observed change or variation                                                  |
| Pressure                    | Constraints or resistance associated with it                                      |
| Reconstruction              | The current reconstruction of the occurrence                                      |
| Alternative interpretations | Competing accounts                                                                |
| Evidence                    | Source segments and provenance                                                    |
| Status                      | Provisional, examined, contested, unresolved or otherwise appropriately described |

The exact status vocabulary should emerge from use rather than be fixed prematurely.

### **8.3 Loci and recurrence**

Multiple loci may contribute evidence for a recurring pattern.

But a recurring pattern should not erase the individual loci from which it was reconstructed.

The relationship is:

```
flowchart TD
    L1["Locus 1"] --> O1["Observation 1"]
    L2["Locus 2"] --> O2["Observation 2"]
    L3["Locus 3"] --> O3["Observation 3"]
    O1 -.-> P["Candidate recurring pattern"]
    O2 -.-> P
    O3 -.-> P
    P --> R["OE reconstruction"]
    R -.->|Must remain traceable to| L1
    R -.->|Must remain traceable to| L2
    R -.->|Must remain traceable to| L3
```

The diagram expresses one concern: how a candidate recurring pattern is reconstructed from multiple situated occurrences.

It does not imply that three occurrences are sufficient to establish necessity.

### **8.4 Loci should not become tags**

A locus may be indexed, searched or linked. But its primary value is not that it supplies another label.

It preserves the conditions under which an observation occurred.

This helps prevent the system from collapsing all instances of a concept into one apparently context-free page.

## **9. Source ingestion and reconstruction**

The system should be source-access agnostic but source-structure aware.

An LLMWiki-style implementation should not require every source to be converted into one common document format before examination.

Potential source forms include:

- Linear conversation transcripts.
- ChatGPT conversation-tree exports.
- Session archives.
- Markdown notes and documents.
- Structured agent logs.
- Hermes memory-provider records.
- Obsidian or LLMWiki-style collections.
- Repository histories.
- Tool-accessible external systems.

The ingestion process should adapt to the source.

### **9.1 Source-specific inspection**

A linear transcript, a branching conversation export and a wiki page do not expose the same structure.

The system must record what the source format makes visible and what it hides.

| Source form              | Potentially visible structure                               | Important limitation                                            |
| ------------------------ | ----------------------------------------------------------- | --------------------------------------------------------------- |
| Linear transcript        | Turn order, speaker changes, explicit text                  | May omit branching and hidden context                           |
| Conversation-tree export | Branches, alternative responses, parent-child relationships | May not expose every runtime or UI detail                       |
| Markdown documents       | Sections, links, textual structure                          | May flatten the interaction that produced them                  |
| Repository history       | File changes, commits, branches and authorship              | Does not necessarily explain the reasoning behind changes       |
| Agent memory provider    | Retrieved memory records and their metadata                 | May expose transformed or selected representations              |
| LLMWiki collection       | Pages, links, revisions and cross-references                | May present reconstructed content as if it were original source |

### **9.2 Ingestion flow**

```
flowchart TD
    S["Source supplied"] --> I["Identify source form"]
    I --> V["Inspect available structure"]
    V --> P["Record provenance and limitations"]
    P --> C["Segment source"]
    C --> E["Extract source-grounded observations"]
    E --> R["Reconstruct from current observer position"]
    R --> Q{"Evidence sufficient for current question?"}
    Q -->|No| X["Record unresolved questions"]
    X --> C
    Q -->|Yes| O["Create provisional observational record"]
    O --> N["Make available for renewed engagement"]
```

### **9.3 Chunking strategy**

Chunking should support reconstruction of interactional development rather than document-level summarization.

The system should allow:

- Forward chunking to examine development from the beginning.
- Reverse chunking to examine how a later structure depends on earlier material.
- Overlapping chunks to retain transitions across boundaries.
- Targeted extraction around a distinction or pressure.
- Comparison of separate branches or interpretations.
- Re-examination of the source at a different granularity.

The chunk should not be treated as an independent truth-bearing unit.

Its position in the source and relationship to adjacent material must remain recoverable.

### **9.4 Session-level reconstruction**

For conversation-based sources, the system should be able to reconstruct:

- What was initially being explored.
- What became visible.
- Which distinctions were introduced.
- Which distinctions changed.
- Where an interpretation encountered resistance.
- Which alternative interpretations emerged.
- What the interaction made possible next.

This is different from producing a summary of the final outcome.

The target is the development of the interaction, not merely its final content.

## **10. Records and page model**

The wiki should have multiple kinds of pages and records, with explicit differences in authority and evidential status.

### **10.1 Proposed page families**

| Page family            | Function                                               | Status                  |
| ---------------------- | ------------------------------------------------------ | ----------------------- |
| Source pages           | Identify source material and its structure             | Evidence-facing         |
| Source-segment records | Identify bounded passages or interaction segments      | Evidence-facing         |
| Observation records    | Record what became visible from a position             | Observational           |
| Distinction records    | Track candidate and established distinctions           | Provisional or examined |
| Relation records       | Record observed relationships                          | Provisional or examined |
| Gradient records       | Record change and variation                            | Observational           |
| Topology records       | Describe structural arrangements and paths             | Reconstructive          |
| Pressure records       | Record constraints and resistance                      | Observational           |
| Reconstruction records | Record an interpretation and its evidential basis      | Interpretive            |
| Locus records          | Preserve situated occurrences                          | Observational           |
| OE records             | Examine recurring structures and operational necessity | Reconstructive          |
| EOP records            | Connect observations to programming context            | Contextual              |
| LPL records            | Hold provisional LPL-related material                  | Provisional             |
| Reorientation records  | Record renewed engagement from another position        | Reconstructive          |
| Index pages            | Help locate records                                    | Navigational            |

The page families should not become a compulsory sequence. An observation may remain an observation without generating a distinction page, a topology page or an OE record.

### **10.2 Records should carry provenance**

A record should identify:

- Its source.
- Its source revision or version where available.
- Its source location.
- The observer position.
- The time of observation.
- The method of extraction or reconstruction.
- Any transformations applied.
- Its current evidential and interpretive status.

A hash can establish content identity. It cannot establish semantic correctness.

### **10.3 Explicit evidence and interpretation fields**

A useful record pattern is:

| Field                      | Content                                           |
| -------------------------- | ------------------------------------------------- |
| Source evidence            | What the source actually contains                 |
| Direct observation         | What is visible without additional interpretation |
| Reconstruction             | What the observer has reconstructed               |
| Candidate interpretation   | What the observer thinks the structure may mean   |
| Alternative interpretation | What else could account for it                    |
| Evidence limits            | What cannot be established                        |
| Reorientation prompt       | What a later observer might examine               |

This prevents the system from presenting an interpretation as a source fact.

## **11. The user experience**

The environment should not be dominated by a conventional wiki page hierarchy.

It should support several complementary ways of entering and examining material.

### **11.1 Source-first view**

The source-first view allows an observer to begin with the original material.

It should provide:

- Source navigation.
- Turn or segment selection.
- Branch and revision inspection where available.
- Provenance information.
- Extraction and reconstruction records associated with the source.
- A way to compare a reconstruction against the source.

The source should remain independently accessible.

### **11.2 Reconstruction view**

This view presents a reconstruction as a distinct object.

It should show:

- The observer position.
- The evidence used.
- The distinctions identified.
- The relationships reconstructed.
- The gradients and pressures observed.
- Alternative interpretations.
- Unresolved questions.
- The limits of the reconstruction.

The view should not make the reconstruction appear to be the original source.

### **11.3 Tree view**

The Tree view allows exploration of:

- Branches.
- Alternatives.
- Dependencies.
- Relationships.
- Loci.
- Re-entry paths.
- Competing reconstructions.

It should be possible to traverse the structure without assuming that the most frequently visited branch is the most authoritative.

### **11.4 OE view**

The OE view should support examination of recurring patterns across sources and loci.

It should show:

- Individual occurrences.
- Shared and divergent characteristics.
- Conditions of recurrence.
- Candidate operational necessities.
- Contradictory evidence.
- Changes in interpretation over time.

It should not automatically generate a single consolidated account.

### **11.5 Reorientation view**

This is a particularly important part of the adaptation.

A later observer should be able to start from a reconstruction, inspect its evidence and limitations, and establish a new position.

The view should explicitly distinguish:

- What the previous observer saw.
- What the previous observer reconstructed.
- What the current observer can independently verify.
- What the current observer interprets differently.
- What new evidence or pressure has become visible.

The system should not require the later observer to agree with the previous reconstruction.

## **12. Retrieval and search**

Retrieval should support multiple forms of enquiry.

### **12.1 Search by source**

Find:

- Conversations.
- Documents.
- Segments.
- Revisions.
- Branches.
- Evidence supporting a particular record.

### **12.2 Search by distinction**

Find occurrences of a distinction and examine how its use or meaning changes across contexts.

This should not assume that identical wording means identical structure.

### **12.3 Search by locus**

Find situated occurrences and compare their conditions.

This should support both exact lookup and broader exploration.

### **12.4 Search by pressure**

Find observations associated with a particular constraint, resistance or unresolved conflict.

This may reveal recurring operational necessity, but retrieval frequency must not be mistaken for proof.

### **12.5 Search by reconstruction**

Find prior reconstructions, alternative interpretations and unresolved questions.

The system should make it easy to inspect the source behind a reconstruction rather than retrieving only its final prose.

### **12.6 Search by observer position**

Where sufficient metadata exists, allow an observer to examine how a particular distinction or structure appeared from different positions.

This is a potentially valuable capability, but it should be implemented only to the extent that observer-position information is actually available and recordable.

## **13. Diagram policy**

The proposal adopts the canonical diagram policy in:

The retrieved policy is revision **2.2**. Its normative authority is in `POLICY.md`; `SKILL.md` provides the procedure for applying it.

The following requirements apply to the proposed environment's project artifacts and documentation.

### **13.1 Mermaid only**

All diagrams use Mermaid source.

ASCII diagrams, Unicode box drawing and indentation-based pseudo-diagrams are prohibited.

Where Mermaid cannot adequately express a structure, use a table and explain the limitation in prose.

### **13.2 Select notation by semantic type**

Use:

- `flowchart` for processes, reconstruction workflows, decision paths, dependencies and control-flow topology.
- `stateDiagram-v2` for state machines and lifecycle models where behaviour depends on the current state.

Where both process flow and state-dependent behaviour matter, create separate complementary diagrams and cross-reference them.

### **13.3 Edge semantics**

Use the policy's consistent edge conventions:

| Syntax | Meaning                                |
| ------ | -------------------------------------- |
| `-->`  | Flow or transition                     |
| `-.-`  | Observational or relational connection |
| `-.->` | Directional observational connection   |

Label edges where the relationship would otherwise be ambiguous.

This distinction is particularly important for MFHIS: an observational relation should not accidentally be rendered as a causal or procedural transition.

### **13.4 Explicit decisions and cycles**

Decision nodes must use Mermaid decision syntax, with explicitly labelled outcomes.

Cycles and feedback must be represented as explicit edges.

This is essential for reconstruction and reorientation, which should not be flattened into one-way workflows.

### **13.5 Node-local properties and boundaries**

Put a node's properties in its label. Put extended commentary in surrounding prose.

Use labelled subgraphs for meaningful phases, scopes and boundaries.

### **13.6 Semantic styling**

Styling must encode meaning rather than decoration.

- Red fill is reserved for error paths.
- Grey fill is reserved for terminal states.
- Green fill is reserved for primary output.

Meaning must remain intelligible without colour.

### **13.7 One concern per diagram**

Each diagram should address one concern.

Diagrams exceeding approximately 15 nodes should be reviewed for possible splitting. Split only when the relationships needed to understand each concern remain intact.

The policy includes a scoped exception for a normative routing graph that must express a complete task-to-action path. That exception should not be generalized to unrelated MFHIS, OE or Tree diagrams.

### **13.8 Intended-structure references**

The policy requires an intended-structure reference established independently of the diagram under test.

For important diagrams, record:

- Stable reference ID.
- Concern and authoritative source.
- Source revision.
- Required nodes and edges.
- Edge types and labels.
- Required cycles and boundaries.
- Invariants and terminal states.
- Uncertainty and competing interpretations.
- Provenance of the intended structure.

A diagram should not be used as its own sole semantic authority.

### **13.9 Syntax and semantic validation**

Syntax validation and semantic validation must be reported separately.

Successful rendering does not establish semantic correctness.

The acceptance report should identify missing, extra, renamed, redirected or relabelled structures, as well as unresolved ambiguity and any changes requiring authorization.

This is particularly important for The Tree: the visual graph is a representation of a reconstructed structure, not proof that the structure is correct.

## **14. Technical architecture**

The proposal should begin with a relatively small system rather than a comprehensive knowledge graph platform.

The architecture can be divided into six concerns.

### **14.1 Source adapters**

Source adapters provide access to different material formats.

Examples:

- Markdown and text files.
- Conversation exports.
- Conversation-tree formats.
- Repository histories.
- Structured agent logs.
- Memory-provider interfaces.
- LLMWiki-compatible page collections.

Each adapter should declare what structure it exposes and what transformations it performs.

### **14.2 Evidence and provenance layer**

This layer records source identity, segments, revisions and transformations.

It should retain the difference between:

- Original source.
- Imported source.
- Extracted segment.
- Normalized representation.
- Reconstructed interpretation.

It should never imply that an imported or normalized representation is identical to the original.

### **14.3 Reconstruction layer**

This layer supports:

- Chunking.
- Forward and reverse inspection.
- Evidence extraction.
- Distinction identification.
- Relation and gradient observation.
- Topology examination.
- Pressure identification.
- Alternative interpretations.
- Reconstruction records.

The reconstruction method should be independent of any one source adapter.

### **14.4 Structural record layer**

This layer stores observations, distinctions, relations, loci, reconstructions and other records.

The records should be versioned and linked through explicit, provenance-aware relationships.

A graph database may eventually be useful, but the proposal does not require one at the outset. Markdown and structured metadata may be sufficient for the first implementation.

### **14.5 Presentation layer**

The interface should provide source, reconstruction, Tree, OE and reorientation views.

These are different views of related records, not separate authoritative copies of the same information.

### **14.6 Validation layer**

Validation should check:

- Source references resolve.
- Provenance is retained.
- Record relationships are structurally valid.
- Mermaid diagrams conform to the diagram policy.
- Intended-structure references exist where required.
- Changes to records are versioned.
- Interpretations are not silently substituted for source evidence.

Validation should not automatically decide whether an interpretation is true.

## **15. Proposed implementation structure**

The following is an initial repository layout proposal. It is not intended as a mandatory ontology or final directory hierarchy.

```
llmwiki-mfhis/
├── README.md
├── SKILL.md
├── policy/
│   ├── source-provenance.md
│   ├── reconstruction-records.md
│   └── diagram-policy-reference.md
├── sources/
│   ├── adapters/
│   ├── manifests/
│   └── imported/
├── evidence/
│   ├── segments/
│   ├── extraction-records/
│   └── provenance/
├── observations/
│   ├── records/
│   └── observer-positions/
├── tree/
│   ├── records/
│   ├── relationships/
│   └── views/
├── oe/
│   ├── observations/
│   ├── recurrence-records/
│   └── reconstructions/
├── eop/
│   ├── programming-context/
│   ├── operational-observations/
│   └── loci/
├── lpl/
│   └── provisional-material/
├── loci/
│   ├── records/
│   └── comparisons/
├── reconstructions/
│   ├── records/
│   ├── alternatives/
│   └── reorientations/
├── diagrams/
│   ├── source/
│   └── intended-structures/
├── validation/
│   ├── reports/
│   └── scripts/
└── index/
    ├── source-index.md
    ├── distinction-index.md
    └── locus-index.md
```

The separation between `eop/loci/` and `loci/` is deliberately provisional. It may prove unnecessary or may encode a meaningful distinction between EOP-specific loci and loci that are examined across the broader observational environment. That should be established through use, not assumed from the directory structure.

Likewise, `lpl/` is deliberately a provisional holding area rather than an established subsystem.

## **16. Data model and example records**

The system needs a machine-readable representation of its records, but the schema should not force every record to contain every possible field.

A minimal example of a reconstruction record:

```
{
  "record_id": "reconstruction-0001",
  "record_type": "reconstruction",
  "status": "provisional",
  "observer_position": {
    "observer_id": "observer-0001",
    "context": "New interpretive engagement"
  },
  "sources": [
    {
      "source_id": "source-0001",
      "segment_ids": [
        "segment-0004",
        "segment-0005"
      ]
    }
  ],
  "observations": [
    "observation-0001",
    "observation-0002"
  ],
  "candidate_distinctions": [
    "distinction-0001"
  ],
  "relations": [],
  "gradients": [],
  "pressures": [],
  "loci": [
    "locus-0001"
  ],
  "reconstruction": {
    "description": "A provisional account of the observed structure.",
    "evidence_basis": "Source-grounded observations from the identified segments.",
    "limitations": [
      "The source does not establish whether this structure generalizes."
    ]
  },
  "alternative_interpretations": [],
  "unresolved_questions": [
    "Does the observed distinction recur under a different observer position?"
  ],
  "created_at": "2026-11-26T00:00:00Z"
}
```

This example demonstrates the separation of source, observation and reconstruction. It does not establish the final schema.

A source record should not contain an observer's reconstructed meaning as though it were a property of the source itself.

## **17. Governance and authority**

A system of this kind needs explicit authority boundaries because the wiki's own organization can create apparent authority.

### **17.1 Source authority**

Source material establishes what was present in the source.

It does not automatically establish the correctness of an interpretation.

### **17.2 Observational authority**

An observation record establishes what an observer reports seeing and from which position.

It does not automatically establish a universal pattern.

### **17.3 Reconstructive authority**

A reconstruction establishes an account supported by its stated evidence and reasoning.

It remains open to challenge, alternative reconstruction and reorientation.

### **17.4 Methodological authority**

MFHIS and the relevant OE disciplines govern how observations and reconstructions are approached.

The system should apply these disciplines without turning them into a rigid checklist that substitutes for observation.

### **17.5 Provisional material**

EOP, LPL and loci should retain their distinct levels of establishment.

In particular:

- EOP should be treated as programming context and a field of operational observation.
- LPL should remain provisional until its status is established through further work.
- Loci should retain situated evidence rather than becoming generic topic labels.

### **17.6 Change governance**

Changes to records should preserve history.

The system should distinguish:

- Correction of an extraction error.
- Revision of an interpretation.
- Addition of new evidence.
- Reclassification of a record.
- A change in observer position.
- An authorized change to the governing method.

These are different events and should not all appear as ordinary page edits.

## **18. Evaluation strategy**

The adaptation should be developed incrementally and evaluated through actual reconstruction work.

The first evaluation should not ask whether the system can produce an attractive knowledge graph. It should ask whether the environment makes reconstruction more transparent, traceable and open to renewed engagement.

### **Phase 1 — Source and provenance**

Test whether the system can ingest different source forms while accurately recording:

- Source identity.
- Source structure.
- Available metadata.
- Transformations.
- Missing context.
- Provenance limitations.

Success means that the system does not present an imported or transformed representation as the original source.

### **Phase 2 — Interactional reconstruction**

Use selected conversation sources.

Test whether the system can reconstruct:

- The development of distinctions.
- Changes in interpretation.
- Branching alternatives.
- Pressure and resistance.
- The emergence of operational necessity.
- The limits of the available evidence.

Compare reconstruction records with the originating source.

Do not score the system solely on summary quality.

### **Phase 3 — Tree and loci**

Test whether the system can represent:

- Multiple interpretations.
- Shared source origins.
- Divergent reconstructions.
- Situated occurrences.
- Recurrence across loci.
- Alternative paths of re-entry.

The evaluation should identify where a hierarchical or graph representation loses important structure.

### **Phase 4 — OE and EOP**

Use programming-related material to examine whether recurring operational structures can be reconstructed without confusing:

- Topic recurrence.
- Terminology reuse.
- Source-specific patterns.
- Genuine operational constraints.

The evaluation should also test whether the programming context can inform OE without turning OE into a programming-only discipline.

### **Phase 5 — Reorientation**

Give a new observer access to a reconstruction and its evidence.

Ask them to:

- Identify what is source-grounded.
- Identify what was reconstructed.
- Examine the observer position.
- Find unresolved questions.
- Develop an alternative interpretation.
- Reconstruct the material from their own position.

The key outcome is not agreement with the original reconstruction. It is whether the environment enables a new, evidence-grounded engagement without pretending to preserve the originating context.

### **Phase 6 — Iterative refinement**

Use the results to revise:

- Source adapters.
- Chunking methods.
- Record structures.
- Tree relationships.
- Locus representation.
- Retrieval mechanisms.
- Reconstruction views.

Do not treat the initial schema as fixed merely because the software implementation has been completed.

## **19. Risks and failure modes**

| Risk                       | How it arises                                                      | Mitigation                                                              |
| -------------------------- | ------------------------------------------------------------------ | ----------------------------------------------------------------------- |
| Summary collapse           | Interactional development becomes a final summary                  | Preserve turn/segment evidence and reconstruction records separately    |
| Provenance loss            | Imported material loses source identity                            | Record source revisions, transformations and limitations                |
| Observer-position erasure  | A reconstruction appears observer-independent                      | Require observer-position information where available                   |
| Semantic gravitation       | Repeated terminology becomes a presumed ontology                   | Preserve candidate distinctions and competing interpretations           |
| Premature canonicalization | Pages make provisional ideas appear established                    | Explicit status and authority fields                                    |
| Hierarchical flattening    | The Tree becomes a topic taxonomy                                  | Preserve branching and non-hierarchical relationships                   |
| Recurrence inflation       | Repeated mentions are treated as necessity                         | Record the conditions and differences of each occurrence                |
| Locus reduction            | Loci become generic tags                                           | Preserve situated context and source evidence                           |
| EOP overreach              | Programming examples are forced into a universal scheme            | Treat EOP as programming context, not a mandatory classification        |
| LPL institutionalization   | Provisional material is given false project authority              | Keep LPL provisional and evidence-facing                                |
| Diagram overreach          | Graphs imply relations not supported by evidence                   | Apply policy revision 2.2 and independent intended-structure validation |
| Retrieval substitution     | A retrieved page replaces inspection of the source                 | Keep source access and reconstruction views linked                      |
| False continuity           | A record is treated as a faithful handoff of the original observer | State context loss and support reorientation                            |

## **20. What should not be built yet**

The proposal deliberately excludes several potentially attractive developments from the initial implementation.

### **20.1 A universal MFHIS ontology**

The system should not encode every MFHIS term as a fixed class with mandatory relationships.

The discipline should guide observation. Its use should not be confused with proof that the resulting conceptual structure is complete.

### **20.2 An automated operational-necessity classifier**

A classifier might eventually help identify candidate recurrence or pressure.

It should not decide that something is operationally necessary merely from frequency, co-occurrence or language similarity.

### **20.3 A fully federated graph**

A federated graph across all domains may become useful, but it would introduce questions of conflicting routes, relationship composition and graph consistency.

The initial implementation should establish the value and limits of local records and relationships first.

### **20.4 A universal memory or continuity mechanism**

The proposal does not aim to recreate the complete context of an earlier session.

A later observer should be able to reconstruct and reorient, not merely continue as though no observer change had occurred.

### **20.5 A mandatory workflow for every observation**

Not every source segment needs a full MFHIS reconstruction.

The system should support proportionate examination. An observation can remain small, partial or unresolved.

## **21. Recommended development sequence**

The implementation should proceed in a sequence that tests the source and reconstruction model before investing in complex graph infrastructure.

| Stage                     | Work                                                          | Evidence required to proceed                            |
| ------------------------- | ------------------------------------------------------------- | ------------------------------------------------------- |
| 0. Source audit           | Identify actual LLMWiki concept and available source formats  | Source description, provenance and capability limits    |
| 1. Minimal source layer   | Import and inspect a small set of sources                     | Reproducible source and segment references              |
| 2. Reconstruction records | Implement observation, distinction and reconstruction records | Source-grounded records with explicit observer position |
| 3. Tree representation    | Support branching and alternative reconstructions             | No forced hierarchy or silent merging                   |
| 4. Loci                   | Record situated occurrences and compare them                  | Context and provenance remain attached                  |
| 5. OE                     | Examine recurrence, pressure and operational necessity        | Recurrence distinguished from necessity                 |
| 6. EOP context            | Apply the method to programming-related sources               | Programming context remains distinct from broader OE    |
| 7. LPL material           | Accommodate provisional records when relevant                 | No unsupported canonicalization                         |
| 8. Reorientation          | Support renewed engagement by another observer                | New reconstruction can be traced to evidence            |
| 9. Broader integration    | Refine adapters, indexes and views                            | Demonstrated need from actual use                       |

The first implementation should be deliberately modest: source access, evidence segmentation, observation records, reconstruction records and provenance.

The Tree, OE, EOP and loci should then be developed through actual reconstruction work rather than imposed as a finished schema.

## **22. Proposed initial deliverables**

The first useful release should contain:

1. A source-access and provenance specification.
2. A minimal source adapter for the actual LLMWiki source format.
3. A reconstruction-record format.
4. A distinction and observation record format.
5. A minimal Tree representation supporting branches and alternatives.
6. A locus record format.
7. A small source-to-reconstruction workflow.
8. Mermaid diagrams for the process and any genuinely state-dependent lifecycle.
9. A semantic validation procedure using an independent intended-structure reference.
10. A documented set of limitations and unresolved design questions.

It should not yet contain a complete MFHIS ontology, a mature EOP taxonomy, or a canonical LPL model.

## **23. Final architectural statement**

The proposal is to adapt LLMWiki into a **reconstructive observational environment**, not a conventional knowledge-preservation system.

MFHIS supplies the observational and reconstructive discipline. The Tree provides a way to retain branching structures, alternatives and paths of re-entry. OE provides the field in which recurring structures, pressures and operational necessities can be examined. EOP provides programming context for relevant observations. LPL remains provisional. Loci retain the situated occurrences through which structures become visible.

The environment connects these activities without collapsing their differences.

Its primary purpose is not to store everything that was known, nor to produce a definitive account of what happened.

It is to support a new observer in examining what was available, reconstructing what can be established, recognizing what has been transformed or lost, and discovering what becomes visible from a renewed position.

> **The wiki is not the knowledge. The graph is not the topology. The reconstruction is not the source. The record is a surface through which another observer can re-enter the material and reconstruct it anew.**

That is the governing distinction for the adaptation.