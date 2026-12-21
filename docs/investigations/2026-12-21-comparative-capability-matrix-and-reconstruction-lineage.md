# Comparative capability matrix and reconstruction lineage

## Status and purpose

- **Status:** Initial evidence map with a targeted Tree Reconstruction Lab repository snapshot inspection; incomplete and explicitly provisional.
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
| Tree Reconstruction Lab session | DeepSeek session with 540 messages; source order distinct from parent traversal and active path | Two multi-child parents (378, 482), active pointer 542, typed fragments and INCOMPLETE message 250 | Evolving reconstruction: message 448 early MFHIS/Tree/OE framing; user correction at 449; message 460 Tree structural navigation; message 464 Tree as navigable representation of relations/reachability, not terrain/topology/traversal; message 471 historic overlays retained in superposition and operational language added as another semantic compression; message 540 recursive seed/declaration stack; message 542 MFHIS/Tree/Calendar/EOP restatement | Message/fragment locators 443–480, 460, 464, 471, 540, 542. At parent 378 child 385 active and 379 off-path; at parent 482 child 485 active and 483 off-path | Preserves corrections, alternative formulations, observer reorientation and branch alternatives; later statements do not erase earlier positions | Provider-native conversation graph, in-session reconstruction and repository corpus are separate revision surfaces; compare them without selecting a canonical one |
| Tree Reconstruction Lab repository snapshot | Historical snapshot matched to the session's recorded Forgejo `origin/master` at `75706b27722f2e87af18d39c3687327030c01e6` (2026-10-08 11:50 UTC); 94 tree entries, 80 Markdown files and one `.gitignore`; seven commits | Contains Tree of Life and Transformer baseline terrains, parallel layer records, multiple operational Tree graph candidates, cross-cultural projections, dialogue/probe artifacts, test protocols, seed model, methodology and one observer log | A multi-artifact reconstruction corpus, not one terrain or canonical graph. Distinct models include 10 nodes/22 edges, 11 nodes/22 channels, and 14 state nodes/24 link statements; Tree discipline is separately defined in session messages 460/464/542 | Exact HEAD/tree SHA, commit history, file blob SHAs and repository-relative paths are recorded in the [snapshot inspection](2026-12-21-tree-reconstruction-lab-repository-snapshot-inspection.md) | Competing topology counts, Da'at roles, traversal status and cross-cultural claims remain unresolved; current Forgejo HEAD and uncommitted worktree are unknown | Historical snapshot inspected; do not treat the corpus as a single source terrain or merge its reconstructions |
| PERT-LLMWIKI-01 Markdown | One revision-bound Markdown file; document order, headings, paragraphs, tables, lists, fences | A source-structured observational/reconstructive environment; accepts context loss and rejects being a preservation, continuity or handoff system. Tree is described as a structural field preserving branches, alternatives and re-entry; OE is observational examination of recurrence/necessity; EOP is assigned a programming-context role; LPL remains provisional. | Pilot uses section-sized heading-path + line-range segments; it does not claim semantic atomicity. The proposal itself describes interactional reconstruction and source-specific segmentation, but its claims remain source-authored proposals. | Git blob SHA and captured SHA-256 recorded separately; heading path and line range; finer block locator where needed | Emphasizes interactional development and observer reorientation, while explicitly accepting context loss. Its EOP assignment is not independently established. | Segmentation is a source-location operation; argument reconstruction remains separate. Its content must not be treated as an earlier or canonical version of PERT-02 |
| PERT-LLMWIKI-02 Markdown | Separate 815-line Markdown source; its own document order and hierarchy | A persistent, reconstructable observational environment. Tree is an observer-dependent, terrain-dependent, revisable and multiple projection/traversal instrument; OE is treated as terrain; EOP is explicitly left unresolved; LPL is an emergent compression; provenance, TLR lineage and RSR sufficiency are distinguished. | Pilot uses its own section-sized heading-path + line-range segments; it is not a distinct parser/segmentation algorithm. The proposal adds explicit record families, RECONSTRUCT/REORIENT operations, append-only event-history proposal and non-linear stabilisation states. | Separate Git blob SHA and captured SHA-256; revision-bound heading/line locator | Emphasizes persistence, cold-start reconstruction, multiple projections, explicit change history and non-silent competing interpretations. Upload timestamps do not establish authorial revision lineage; do not assume PERT-02 supersedes PERT-01. | Preserve as an independent perturbation, not a merged or sequentially canonical proposal |
| Scientific paper | **Not yet inspected.** Current Library check found no PDF files; semantic search returned conversation records rather than an identifiable research article. | Expected document hierarchy, figures/tables/equations/citations only as a specimen-dependent observation; do not predeclare extraction success | Need a bounded argument/evidence reconstruction spanning sections and at least one non-prose evidence object or qualification | Page/region, section and figure/table locators to be established from actual specimen and extraction method | Must distinguish author claims, reported observations, methodological limits and observer reconstruction | No suitable specimen surfaced in the available Library search; this is a scoped availability finding, not a claim that no paper exists elsewhere. CTSC is shared investigative capability, not a paper parser |
| ChatGPT export | **No actual export specimen inspected.** Current Library search did not surface a ChatGPT data export. | No source-native affordances asserted | No reconstruction contract inferred | Must establish export identity, revision and source-relative locators from actual export | Branch/current-path/content semantics remain unknown until inspected | Do not assume DeepSeek mapping or graph equivalence; specimen remains a dependency |

### Tree Reconstruction Lab corpus qualification

The Tree Reconstruction Lab is both a 540-message DeepSeek conversation specimen and a separate documentary repository corpus. The accessible GitHub snapshot at `75706b27722f2e87af18d39c3687327030c01e6` exactly matches the seven-commit `origin/master` state recorded by the session at message 509. The live Forgejo HEAD remains unverified. See [the repository snapshot inspection](2026-12-21-tree-reconstruction-lab-repository-snapshot-inspection.md) for the complete tree inventory, selected blob identities, findings and access boundary.

Keep four evidence objects separate:

- **Provider graph:** source-native message identity, parent links, active pointer and ordered fragments.
- **In-session reconstruction:** the evolving Tree formulation, its corrections, seed model and later discipline distinctions.
- **Repository corpus:** baseline Tree of Life and Transformer terrains, layer variants, operational graph candidates, cross-cultural projections, dialogue artifacts, protocols, methodology and provenance.
- **Later observer reconstruction:** any new interpretation of those sources, independently attributed and versioned.

The repository is not one terrain and not one canonical Tree. The Tree of Life baseline, operational graph candidates and Tree navigation discipline are different objects. Their relations remain open. See the initial [artifact and reconstruction lineage map](2026-12-21-tree-reconstruction-lab-artifact-lineage.md) for the repository/commit chronology, superposed layer records and unresolved graph relationships.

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

1. Build an artifact-level lineage map across the repository's Tree of Life baseline, layer variants, operational topology candidates, cross-cultural projections, test protocols and the session's later Tree discipline formulation (messages 443–480, 460, 464, 471, 540 and 542).
2. Compare the DeepSeek provider graph, in-session reconstruction and repository artifacts without treating any as canonical. Preserve the 10/22, 11/22 and 14/24 models separately until their relationship is evidenced.
3. Reconcile “completed/confirmed” cross-cultural mapping claims with actual primary-source passages, locators and test records; preserve unsupported claims as authored hypotheses rather than silently deleting them.
4. For PERT-LLMWIKI-01 and PERT-LLMWIKI-02, retain their conceptual differences and separate source locators. The current pilot applies one common heading-path/line-range locator strategy to both.
5. Inspect a real scientific paper and define a bounded cross-section argument/evidence reconstruction task.
6. Inspect an actual ChatGPT export when available; do not infer its semantics from DeepSeek.
7. Revisit candidate shared capabilities and the runtime boundary only after the cross-terrain matrix exposes counterexamples and recurring requirements.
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
