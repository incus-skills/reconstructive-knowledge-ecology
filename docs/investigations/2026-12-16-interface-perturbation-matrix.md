# Interface perturbation matrix — 2026-12-16

## Record identity and status

- **Record type:** interface-level reconstruction from two historical source perturbations.
- **Status:** candidate requirements and questions; no interface contracts adopted.
- **Inputs:** PERT-LLMWIKI-01 and PERT-LLMWIKI-02, registered separately in [the prior-proposal perturbation investigation](2026-12-16-prior-llmwiki-proposals-as-independent-perturbations.md).
- **Observer position:** current project OE₁ is the design ecology. Its design resides in interfaces, relationships and contracts; components provide affordances. OE₂ is the information ecology produced through OE₁'s operation.
- **Purpose:** translate the proposals into questions about what OE₁ must make possible and what OE₂ may need to represent, without importing either proposal's ontology or choosing components.

## Reading rule

The matrix does not treat either proposal as a specification. A capability is retained as a candidate only where it can be expressed as an interface concern, an OE₂ representation need, or a methodological constraint. Component names, page families, directory layouts and workflows remain provisional.

## Interface perturbation matrix

| Candidate interface concern | OE₁ design ecology: interface/contract question | OE₂ information ecology: representation/reconstruction need | Methodological constraint | Perturbation origin and tension |
|---|---|---|---|---|
| Source access and acquisition | What contract allows a source-bearing component to expose a source locator, captured representation, available structure and acquisition limitations? | Preserve source identity, acquired representation, source segments and source-specific structure. | Do not conflate source bytes, extracted text, normalized representation and interpretation. | Both; PERT-02 explicitly says preserve source first. Does not settle current source immutability policy. |
| Source-format affordance declaration | How must an adapter declare what it exposes, transforms, omits or flattens? | Retain format-specific features such as conversation branches, turn order, document structure, repository history or provider metadata. | Do not silently treat a flattened representation as equivalent to the original source structure. | PERT-01 is stronger on source-specific inspection and chunking; PERT-02 supplies the source/provenance separation. |
| Observer-position context | Which interfaces expose the relevant observer position, available material, task and limits at the time of an operation? | Reconstruction records need to retain what was visible, unavailable and consequential from that position. | Observer position is not a generic user profile; record only context that materially affects the observation/reconstruction. | Both; especially explicit in PERT-02. |
| Evidence/observation/interpretation separation | What contracts prevent a source adapter, reconstruction component and knowledge surface from silently substituting one another's outputs? | Distinguish source statement, direct observation, inference, interpretation, synthesis and unresolved matter. | No promotion of interpretation to source evidence; preserve competing readings. | Both; PERT-02's record model is more explicit. |
| Segmentation and reconstruction | What interface returns segments with stable source-relative location and adjacency/branch relationships? | Reconstruct interactional development, not only final content; support forward, reverse, overlapping and targeted inspection where the source affords it. | A segment is not an independent truth-bearing unit; preserve its position and context. | PERT-01 gives the richer chunking and interactional trajectory perturbation. |
| Projection creation and comparison | What contract allows a view/projection to declare its terrain, purpose, observer position, source records, included/omitted distinctions, rules and limitations? | Multiple projections can coexist and disagree without replacing source or underlying records. | Projection is not terrain, evidence or canonical ontology. | PERT-02 is stronger: Tree is a revisable, observer-dependent projection/traversal mechanism. PERT-01's “Tree as structural field” remains a distinct framing. |
| Situated occurrence and collection | What interface distinguishes an occurrence record from a collection that groups occurrences? | Preserve individual contexts while allowing candidate recurrence/comparison across them. | Recurrence does not prove identity, equivalence or operational necessity. | PERT-01 frames loci as situated occurrences; PERT-02 frames loci as observational collections. Preserve both levels as a question, not a forced choice. |
| Recurrence, pressure and necessity | Which interfaces expose conditions, variation, pressure and counter-evidence rather than just frequency or similarity? | Compare occurrences with their context, differences, pressures and evidence; retain candidate necessity as provisional. | Frequency of mention is not proof of operational necessity. | Both; PERT-01's OE framing differs from PERT-02's OE-as-terrain framing. Neither defines current OE₁. |
| Provenance, lineage and sufficiency | What relationship contracts connect source, transformation, reconstruction, later synthesis and context without collapsing their authorities? | Preserve provenance (where material came from), TLR lineage (why a stabilisation became possible) and RSR sufficiency (what must remain to reconstruct). | A source link is not a substitute for lineage or reconstructive sufficiency. | PERT-02 makes this distinction explicit; PERT-01 contributes source segment and transformation provenance. |
| Perturbation and change history | Which interfaces expose a change event with actor, observer position, affected records, reason, evidence and authorisation? | Preserve the state before/after perturbation, contradictions, alternative interpretations and later stabilisation without erasing prior states. | Stabilisation is not finality; a previously stabilised record can become contested. | PERT-02 explicitly proposes perturbation/contradiction/stabilisation events and non-linear statuses. |
| Reorientation | What contract enables a new observer to retrieve the prior reconstruction, its evidence, omissions and limitations, then record a distinct new position? | Preserve the earlier reconstruction and the later observer's independent verification, divergence and new observations. | Reorientation is not seamless continuity or inheritance of another observer's state. | Both. PERT-01 explicitly accepts context loss; PERT-02 stresses reconstructability. |
| Retrieval and navigation | Which query interfaces expose search by source, segment, distinction, locus, pressure, reconstruction and observer position? | Allow traversal across multiple views/indexes while retaining links to underlying records. | Indexes and retrieval results are navigation surfaces, not authorities. Retrieval frequency does not establish importance or truth. | PERT-01 lists rich retrieval dimensions; PERT-02 proposes multiple navigation indexes. |
| Validation and lint | Which components can report structural, provenance, temporal and semantic integrity without silently mutating contested content? | Expose broken references, missing provenance, unsupported relations, source drift, projection omissions and reconstruction gaps. | Separate syntax/structural validity from semantic adequacy; lint proposes, it does not decide truth. | Both; PERT-01 has broader lint families, PERT-02 more explicit projection and reconstruction validation. |
| Agent context boundary | What contract lets an operational memory provider expose selected context and provenance links without becoming source or knowledge authority? | Context projections may refer to source/reconstruction/knowledge identities, while remaining distinct from them. | Operational memory is not the source archive, knowledge base or complete historical record. | PERT-01 rejects memory preservation as the project's goal; this must be read alongside current agent-context requirements and not used to erase operational context's limited role. |
| Diagram/representation validation | What interface requires a diagram or other projection to declare its intended structure and provenance before validation? | A rendered view must be compared with an independently established intended structure. | Rendering/syntax success does not establish semantic correctness. | Both cite Canonical Diagram Policy 2.2; current repository policy remains authoritative. |

## Candidate interface boundaries

The matrix suggests several possible boundaries for later contract work. These are not component assignments.

1. **Acquisition boundary:** source-bearing component ↔ source identity/acquisition record.
2. **Evidence boundary:** source representation ↔ segment/extraction ↔ observation.
3. **Reconstruction boundary:** observation/evidence ↔ reconstruction and interpretation.
4. **Projection boundary:** reconstructed/observed records ↔ observer-dependent views.
5. **Comparison boundary:** multiple projections/occurrences ↔ comparison and perturbation records.
6. **Reorientation boundary:** prior reconstruction ↔ new observer position and independent re-examination.
7. **Operational-context boundary:** selected source/knowledge references ↔ agent-context provider.
8. **Validation boundary:** records and projections ↔ structural/semantic validation reports.

A component may participate in more than one boundary, and a boundary may be realised by more than one component. The contracts, not component labels, define the design.

## Terminology and level controls

### OE

Neither prior proposal's use of “OE” is adopted as the current project definition.

- OE₁: design ecology, constituted through interfaces, relationships and contracts.
- OE₂: information ecology produced through OE₁ operation.
- The older proposals discuss observational environments, operational ecologies and terrains. These may inform how OE₂ is represented, but cannot be collapsed into OE₁.

### MFHIS

MFHIS remains a methodological source terrain and observational discipline where applicable. It does not become the architecture of OE₁.

### Tree

Tree-related affordances may inform projection, traversal and comparison interfaces. Neither “structural field” nor “projection system” is adopted as the current OE architecture.

### EOP

EOP remains unresolved. PERT-01's programming-context placement conflicts with PERT-02's explicit refusal to expand or assign a canonical role. No EOP interface contract is proposed until its source meaning and applicability are reconstructed.

### LPL and loci

LPL may be examined as provisional observational material or candidate compression. The two proposals differ in emphasis. Loci may refer to situated occurrences and/or collections of occurrences; their relationship remains unresolved. Do not create a canonical record taxonomy from these terms.

## Provisional findings

- The strongest perturbation is not “build an LLM Wiki”; it is the need for explicit boundaries between source access, evidence, observation, reconstruction, projection, reorientation and operational context.
- Source-format affordances need to be declared by adapters rather than hidden by normalization.
- Projections need to declare observer position, terrain, purpose, included material, omissions and limitations.
- Provenance, developmental lineage and reconstructive sufficiency should not be collapsed into a single citation list.
- Reorientation requires preserving prior work without asserting continuity of observer state.
- The occurrence/collection distinction for loci and the canonical role of EOP remain unresolved.
- No source immutability policy is established by this matrix.
- No software component, storage substrate, page model, directory structure or provider is selected.

## Next bounded action

Select one interface boundary at a time and reconstruct its existing affordances from the current candidate components. Begin with the acquisition/evidence boundary because it is a prerequisite for provenance and later reconstruction. Keep the source immutability decision separate: specify what information the interface must expose without yet authorising overwrite, retention or deletion behaviour.
