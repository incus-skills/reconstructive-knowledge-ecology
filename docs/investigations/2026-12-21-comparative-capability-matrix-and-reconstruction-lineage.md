# Comparative capability matrix and reconstruction lineage

## Status and purpose

- **Status:** Initial evidence map; incomplete and explicitly provisional.
- **Investigation:** OI-02 — cross-terrain architecture and OE-owned DSH-free runtime.
- **Purpose:** Compare existing source adapters, specimens and reconstruction/segmentation approaches before proposing common interfaces. This is an empirical inventory, not an intermediary schema, ontology or component design.
- **Governing correction:** One source/revision may support multiple competing or complementary reconstructions. Reconstruction history is preserved independently from source, observer interpretation, inquiry-context and projection histories.

## 1. Comparison discipline

Keep these evidence classes distinct in every row:

1. **Source-native evidence:** bytes, records, ordering, links, typed payloads and metadata actually supplied by the source.
2. **Adapter preservation:** what the source-specific reader retains and how it exposes exact source material.
3. **Derived source structure:** mechanically validated or calculated structure, such as a parent index or heading locator.
4. **Analytical reconstruction:** load-bearing relationships inferred or reconstructed for a purpose, with evidence and observer position.
5. **Projection:** a target-specific rendering of selected material.

The same named concept may have different semantics in different terrains. For example, a provider parent pointer, Markdown heading ancestry and an argument dependency are not interchangeable edges.

## 2. Initial capability matrix

| Terrain/artifact | Native units and ordering | Native structure / preserved affordances | Derived or reconstructed structure | Locators and provenance | Alternatives, observer position and uncertainty | Current boundary / gap |
|---|---|---|---|---|---|---|
| DeepSeek v3 archive | ZIP members; manifest, user metadata, session index, per-session JSON; message-array and fragment-array order | Session/message IDs, `parent_id`, `current_message_id`, status, typed ordered fragments; original ZIP retained | Adapter derives validated parent/child indexes, roots, branch points, active path, off-path records and fragment inventory | Archive and member SHA-256; member inventory; session ID/message ID/fragment position; adapter ID/version in bundle | Branch alternatives and INCOMPLETE records remain visible; adapter does not infer branch intent or observer cognition | Source preservation and structural derivation implemented; no conversation-specific analytical reconstruction or inquiry construction in adapter |
| Tree Reconstruction Lab session | DeepSeek session with 540 messages; source order distinct from parent traversal and active path | Two multi-child parents (378, 482), active pointer 542, typed fragments and INCOMPLETE message 250 | The session is the selected specimen for examining a tree/reconstruction expressed in conversation. Its reconstruction must be extracted and assessed separately from adapter-derived provider topology | Provider locators available by session/message/fragment; analytical artifact identity and method lineage not yet recorded | Need inspect what the tree representation preserves, derives, interprets, omits and how alternatives/observer position are represented | Not a separate provider format. Do not conflate the in-session reconstruction with the native DeepSeek graph or assume the reconstruction is already independently versioned |
| PERT-LLMWIKI-01 Markdown | One revision-bound Markdown file; document order, headings, paragraphs, tables, lists, fences | A source-structured observational/reconstructive environment; accepts context loss and rejects being a preservation, continuity or handoff system. Tree is described as a structural field preserving branches, alternatives and re-entry; OE is observational examination of recurrence/necessity; EOP is assigned a programming-context role; LPL remains provisional. | Pilot uses section-sized heading-path + line-range segments; it does not claim semantic atomicity. The proposal itself describes interactional reconstruction and source-specific segmentation, but its claims remain source-authored proposals. | Git blob SHA and captured SHA-256 recorded separately; heading path and line range; finer block locator where needed | Emphasizes interactional development and observer reorientation, while explicitly accepting context loss. Its EOP assignment is not independently established. | Segmentation is a source-location operation; argument reconstruction remains separate. Its content must not be treated as an earlier or canonical version of PERT-02 |
| PERT-LLMWIKI-02 Markdown | Separate 815-line Markdown source; its own document order and hierarchy | A persistent, reconstructable observational environment. Tree is an observer-dependent, terrain-dependent, revisable and multiple projection/traversal instrument; OE is treated as terrain; EOP is explicitly left unresolved; LPL is an emergent compression; provenance, TLR lineage and RSR sufficiency are distinguished. | Pilot uses its own section-sized heading-path + line-range segments; it is not a distinct parser/segmentation algorithm. The proposal adds explicit record families, RECONSTRUCT/REORIENT operations, append-only event-history proposal and non-linear stabilisation states. | Separate Git blob SHA and captured SHA-256; revision-bound heading/line locator | Emphasizes persistence, cold-start reconstruction, multiple projections, explicit change history and non-silent competing interpretations. Upload timestamps do not establish authorial revision lineage; do not assume PERT-02 supersedes PERT-01. | Preserve as an independent perturbation, not a merged or sequentially canonical proposal |
| Scientific paper | **Not yet inspected.** Current Library check found no PDF files; semantic search returned conversation records rather than an identifiable research article. | Expected document hierarchy, figures/tables/equations/citations only as a specimen-dependent observation; do not predeclare extraction success | Need a bounded argument/evidence reconstruction spanning sections and at least one non-prose evidence object or qualification | Page/region, section and figure/table locators to be established from actual specimen and extraction method | Must distinguish author claims, reported observations, methodological limits and observer reconstruction | No suitable specimen surfaced in the available Library search; this is a scoped availability finding, not a claim that no paper exists elsewhere. CTSC is shared investigative capability, not a paper parser |
| ChatGPT export | **No actual export specimen inspected.** Current Library search did not surface a ChatGPT data export. | No source-native affordances asserted | No reconstruction contract inferred | Must establish export identity, revision and source-relative locators from actual export | Branch/current-path/content semantics remain unknown until inspected | Do not assume DeepSeek mapping or graph equivalence; specimen remains a dependency |

### Important Tree Reconstruction Lab qualification

“Tree Reconstruction Lab” is the title of a DeepSeek conversation specimen, not evidence of a new provider serialization. Inspection of the session establishes that the in-session Tree is discussed as a navigable structural representation of relations and reachability. Its role is corrected through the session: an early formulation calls it a reconstructed instrument; later work positions it as a structural navigation discipline orthogonal to MFHIS and Calendar, coupled with them through the shared OE field. The final restatement at message 542 gives the current session position, but earlier formulations and corrections remain part of its reconstruction history.

The accessible ZIP does **not** contain the actual `tree-reconstruction-lab` repository. It contains the conversation's directory listing and later Git-operation transcript. The repository's Markdown, diagrams and provenance records therefore remain to be inspected as separate artifacts. Address these three things separately:

- **Provider graph:** source-native message identity, parent links, active pointer and ordered fragments.
- **In-session Tree reconstruction:** the evolving analytical account, including definitions, corrections, seed model, traversal/re-entry experiment and its provenance.
- **Tree Reconstruction Lab repository artifacts:** the actual Markdown, Mermaid diagrams, methodology, experiments and history; only the directory listing and selected textual descriptions are present in this conversation archive.
- **Later observer reconstruction:** any subsequent interpretation of those sources, independently attributed and not silently merged with either.

### Markdown segmentation qualification

The two LLM Wiki documents are **two independent Markdown source perturbations**, not two proven segmentation algorithms. The existing pilot applies the same first-level locator strategy to each: revision-bound heading path plus line range, with finer block/paragraph locators identified as a possible need. Their important difference is in the conceptual structures and proposed operating models they express. Do not report this as a comparison of two different segmentation implementations unless separate algorithms or outputs are produced and inspected.

## 3. Candidate shared capabilities — not yet interfaces

The current evidence supports testing the recurrence and semantics of these capabilities:

| Candidate capability | Evidence already present | Cross-terrain question still open |
|---|---|---|
| Source identity and exact revision | DeepSeek archive digest; Markdown Git blob and captured-byte digests | What identity/revision distinction works for mutable, exported and composite sources? |
| Source-relative location | DeepSeek member/message/fragment positions; Markdown heading/line locators | How are locators resolved, validated and retained across source revisions? |
| Ordering preservation | DeepSeek session/message/fragment order; Markdown document/block order | Which orders are source-native, derived, or presentation-only in each terrain? |
| Raw/derived separation | DeepSeek source records vs graph index; Markdown source bytes vs segmentation | What is the minimal common lineage link without common payload schema? |
| Transformation provenance | DeepSeek adapter version and bundle metadata; Markdown segmentation proposal | Which parameters, tools, versions and observer actions materially affect reproducibility? |
| Coverage and limitation reporting | DeepSeek validation errors/unknown fragment types; Markdown locator granularity limits | How are absent, opaque, incomplete, ambiguous and unsupported features reported consistently without flattening semantics? |
| Multiple reconstructions per source | LLM Wiki perturbations explicitly propose multiple projections and append-only history; project architecture now requires plural reconstructions | How are competing/complementary reconstructions identified, compared and superseded without canonical collapse? |
| Observer/interpretation lineage | Session Thread Mining requirements and the two Markdown proposals' distinct observer-oriented proposals | What evidence/context and observer position must accompany each interpretive revision? |
| Inquiry-context lineage | Existing retrieval/context requirements | How are selection, traversal, sufficiency and omissions tied to exact input revisions? |
| Projection lineage | Provisional projection fidelity contract | How are target, transformation, omissions, regeneration and target-side recovery tied to the inquiry revision? |

A capability is genuinely shared only if its meaning and operational tests survive more than one terrain. Similar field names are insufficient.

## 4. Reconstruction lineage: independent revision domains

The ecology must retain the history of its own reconstruction. These revision domains are related but independently mutable:

| Domain | Revision event | Minimum lineage questions |
|---|---|---|
| Source | New acquisition or changed source bytes/state | Which logical source? Which exact revision? How acquired and verified? |
| Reconstruction | New or revised structural reconstruction | Which source/reconstruction revisions were inputs? Which method/version? Which evidence and derivation? |
| Observer interpretation | New interpretation, challenge or changed assessment | Who/what observed? From which position and available context? Why did the interpretation change? |
| Inquiry context | New task-specific selection or traversal | Which task, seed/observation point, inputs, alternatives and omissions? Why was this context sufficient? |
| Projection | New target rendering or regenerated output | Which inquiry/reconstruction revision? Which target and transformation? What was preserved, changed, inferred or omitted? |

The following relationships must remain expressible without assuming a particular storage mechanism:

- A source revision can have multiple reconstruction revisions.
- A reconstruction may depend on multiple source revisions and/or prior reconstructions.
- Reconstructions may be complementary, competing, differently scoped or independently produced.
- An observer interpretation may challenge a reconstruction without altering it.
- A new source revision may alter one reconstruction while leaving others valid for their original scope.
- An inquiry context may combine several reconstructions and preserve disagreement.
- A projection may be revised without changing its underlying reconstruction or inquiry.
- Supersession records a disposition and rationale; it does not erase the superseded state.

A later observer should be able to recover what changed, why, on what evidence, by which method and observer, and what earlier state remains usable. This is a lineage requirement, not an endorsement of append-only storage, event sourcing or a particular version-control design.

## 5. Questions for the next empirical passes

1. In Tree Reconstruction Lab, identify the exact in-session tree/reconstruction artifacts and their message/fragment evidence. Is the tree a source-authored proposal, an observer reconstruction, a projection, or a changing combination?
2. Compare the DeepSeek adapter's mechanically derived graph with the in-session reconstruction without treating either as canonical.
3. For PERT-LLMWIKI-01 and PERT-LLMWIKI-02, compare their distinct conceptual structures and source claims while retaining separate section locators and revision lineage. The current pilot applies one common heading-path/line-range locator strategy to both; do not imply two distinct segmentation algorithms without evidence.
4. Inspect a real scientific paper. Choose a bounded claim whose support depends on material across sections, figures/tables, method and qualification; record both source locators and reconstructed dependencies.
5. Inspect an actual ChatGPT export when available. Do not fill the gap with assumptions from DeepSeek.
6. Revisit each candidate shared capability and record counterexamples, terrain-specific semantics and testable acceptance conditions.
7. Derive the runtime boundary only after the matrix exposes recurring operational needs and incompatible assumptions.

## 6. Non-decisions

- No universal source ontology, canonical graph or intermediary schema.
- No single canonical reconstruction per source.
- No common analytical chunk unit.
- No selected event-log, append-only, version-control or persistence mechanism.
- No DSH, Obsidian or Markdown runtime dependency.
- No Tree Reconstruction Lab Markdown projection implementation yet.
- No claim that the scientific-paper or ChatGPT terrain has been inspected.


## Tree Reconstruction Lab repository identity and access update — 2026-12-21

The actual lab repository remote has been recovered from the user-supplied terminal output in message 501 of DeepSeek session `57fc2195-285e-47fa-8625-75f34431d72c`:

`https://git.ring-zero.co.uk/operational-ecology/tree-reconstruction-lab.git`

That output shows a successful push to `master` and tracking of `origin/master`. It does not establish current remote HEAD or current contents. The repository ZIP is not in the DeepSeek export. The current execution environment cannot resolve the Forgejo hostname, and no Forgejo connector is available. See [repository identity and access boundary](2026-12-21-tree-reconstruction-lab-repository-identity-and-access.md).

A related, separate reference is accessible in [incus-skills/MFHIS — TRL-100_TREE_RECONSTRUCTION_DISCIPLINE.md](https://github.com/incus-skills/MFHIS/blob/master/MFHIS-perational-ecology-lab/MFHIS/tree-reconstruction/TRL-100_TREE_RECONSTRUCTION_DISCIPLINE.md), blob SHA `9467d6f4aec4973cb4f9568ce3d550bda298204e`. It describes Tree projections as observer/terrain-dependent, revisable, multiple traversal/compression instruments, not ontology. This concise methodology reference does not substitute for the actual lab repository.

The actual repository inspection is now **blocked pending a repository snapshot or Git bundle** from the operator. Prefer a bundle containing refs/history; request a separate worktree snapshot if uncommitted files matter. Do not treat the session text, file listing, or MFHIS reference as if the repository itself had been inspected.
