# Comparative capability matrix and reconstruction lineage

## Status and purpose

- **Status:** Initial evidence map based on the DeepSeek v3 adapter/archive and independent Markdown perturbations; incomplete and explicitly provisional. No external project repository is in scope.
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
| Secondary DeepSeek session (540 messages) | Provider-native message graph, two multi-child parents, current-message pointer, ordered typed fragments and one INCOMPLETE record | Structural edge-case specimen only; topic content is not reconstructed for importer design | Exact session/message/fragment locators remain available in the source export | Tests retention of branch alternatives and INCOMPLETE status without semantic project analysis |
| PERT-LLMWIKI-01 Markdown | One revision-bound Markdown file; document order, headings, paragraphs, tables, lists, fences | A source-structured observational/reconstructive environment; accepts context loss and rejects being a preservation, continuity or handoff system. Tree is described as a structural field preserving branches, alternatives and re-entry; OE is observational examination of recurrence/necessity; EOP is assigned a programming-context role; LPL remains provisional. | Pilot uses section-sized heading-path + line-range segments; it does not claim semantic atomicity. The proposal itself describes interactional reconstruction and source-specific segmentation, but its claims remain source-authored proposals. | Git blob SHA and captured SHA-256 recorded separately; heading path and line range; finer block locator where needed | Emphasizes interactional development and observer reorientation, while explicitly accepting context loss. Its EOP assignment is not independently established. | Segmentation is a source-location operation; argument reconstruction remains separate. Its content must not be treated as an earlier or canonical version of PERT-02 |
| PERT-LLMWIKI-02 Markdown | Separate 815-line Markdown source; its own document order and hierarchy | A persistent, reconstructable observational environment. Tree is an observer-dependent, terrain-dependent, revisable and multiple projection/traversal instrument; OE is treated as terrain; EOP is explicitly left unresolved; LPL is an emergent compression; provenance, TLR lineage and RSR sufficiency are distinguished. | Pilot uses its own section-sized heading-path + line-range segments; it is not a distinct parser/segmentation algorithm. The proposal adds explicit record families, RECONSTRUCT/REORIENT operations, append-only event-history proposal and non-linear stabilisation states. | Separate Git blob SHA and captured SHA-256; revision-bound heading/line locator | Emphasizes persistence, cold-start reconstruction, multiple projections, explicit change history and non-silent competing interpretations. Upload timestamps do not establish authorial revision lineage; do not assume PERT-02 supersedes PERT-01. | Preserve as an independent perturbation, not a merged or sequentially canonical proposal |
| Scientific paper — PLOS Biology 2024, Viswanathan et al. | Publisher-served 23-page PDF; DOI 10.1371/journal.pbio.3002520; publication metadata, page order and section hierarchy inspected. Seven main figures, three supporting figures described, equations, methods, references and Figshare data/code DOI identified. Exact PDF bytes not locally acquired or hashed. | PDF page/section order; Results/Methods/Discussion hierarchy; figure/panel and caption structure; equations; supplementary objects; bibliographic references | First claim-to-evidence route mapped across task design, Results/Figs 1–7, Methods and Discussion. Full claim assessment and visual-panel inspection remain pending. | DOI/article URL and printed page + section/figure anchors; extraction line offsets are tool-specific and provisional; no exact page-region coordinates or PDF digest yet | Must separate author claim, visual evidence, caption, method constraints, statistical qualification, Discussion interpretation and observer assessment; data deposit is linked but not acquired | Materially distinct documentary terrain identified and structurally inspected. See [OI-02 scientific-paper first inspection](../continuation/2026-12-22-oi-02-scientific-paper-terrain-first-inspection.md). No claim of cross-terrain conformance or common schema |
| ChatGPT export | **No actual export specimen inspected.** Current Library search did not surface a ChatGPT data export. | No source-native affordances asserted | No reconstruction contract inferred | Must establish export identity, revision and source-relative locators from actual export | Branch/current-path/content semantics remain unknown until inspected | Do not assume DeepSeek mapping or graph equivalence; specimen remains a dependency |

### DeepSeek conversation-session qualification

The 540-message session titled “Tree Reconstruction Lab” is one conversation record in the DeepSeek ZIP. It is retained only as a provider-export structural edge case for its two branch points and one INCOMPLETE message. Its topical reconstruction and separate repository are not part of this importer investigation. Do not inspect, amend or depend on that repository.

Keep provider-native message identity, parent links, active pointer and ordered fragments distinct from any later semantic interpretation. The 858-message Docker Meta-stack session remains the primary branching specimen for the projection pilot.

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
- No Markdown projection implementation yet.
- No claim that the scientific-paper or ChatGPT terrain has been inspected.




## 7. Scientific-paper terrain — first inspection (2026-12-22)

The earlier Library availability gap is narrowed by a publisher-hosted open-access specimen: Viswanathan, Stein and Nieder, “Sequential neuronal processing of number values, abstract decision, and action in the primate prefrontal cortex”, *PLOS Biology* 22(2), e3002520 (2024), DOI [10.1371/journal.pbio.3002520](https://doi.org/10.1371/journal.pbio.3002520). The 23-page PDF was inspected through the document-reading path. Its observed structures include seven main figures with panels/captions, three supporting figures, section hierarchy, equations, detailed methods, data-availability statement, author contributions and DOI-linked references.

A bounded argument/evidence path is now identifiable: competing hypotheses in the Introduction; a sequential task with reversed late rule cues; behaviour and neural recording; single-neuron and population results; subspace and held-out-number generalisation analyses; then Discussion interpretation and unresolved mechanism. Methods parameters and controls constrain the claim. A figure caption, figure panel, result paragraph and method are distinct evidence objects with cross-section relations; they cannot be safely flattened into one section chunk.

This is a **partial terrain-identification and structural-inspection pass**, not yet a completed claim/evidence reconstruction. The PDF was not locally downloaded or hashed; the extracted visual descriptions are derived reading aids, not original panel images. Exact PDF page-region locators, figure pixels, underlying Figshare data and supporting-information files remain uninspected. See [the OI-02 first-inspection trace](../continuation/2026-12-22-oi-02-scientific-paper-terrain-first-inspection.md).

The paper strengthens the case for testing task-level cross-terrain affordances—source identity/revision, source-relative location, evidence-object relations, method/qualification lineage and observer interpretation—without equating PDF hierarchy with message ancestry or presuming a common graph/schema.


## 8. OI-02 paper claim/evidence trace — 2026-12-22

The PLOS Biology specimen now has a bounded claim/evidence reconstruction, rather than only a structural inspection. The central abstract-decision claim is traced across Introduction hypotheses; task timing and inverted response-rule design; single-unit PEV and population decoding (Figs 2–5); PCA number/decision subspaces (Fig 6); sequence-versus-decision and leave-one-numerosity-out tests (Fig 7); Methods and Discussion qualifications.

This exercise exposes several terrain-specific requirements:

- A claim can depend on non-contiguous and non-hierarchical evidence objects: task schematic, result paragraph, figure panel, methods procedure, statistical test and interpretive qualification.
- Evidence provenance must include analysis population construction. Here, the 537- and 368-neuron populations are pseudo-populations assembled from recordings across separate sessions, not simultaneously recorded populations.
- A "held-out" test needs its withheld domain stated. Here, each of three numerosities (1, 3, 9) is withheld in turn; this is not evidence for unrestricted generalisation to arbitrary numbers.
- A dimensionality claim needs its construction stated. Here, the reported three-PC analysis uses condition-mean vectors and accounts for an average 65% of variance in those means; the authors did not test a stable subspace.
- Author-authored cross-references, methods dependencies and observer-inferred claim-support links must remain distinct.

The PDF text, captions and extracted visual descriptions were available; original high-resolution panels, Figshare files and a local byte-identified PDF were not acquired. This is a bounded first reconstruction, not raw-data reanalysis, replication or full cross-terrain conformance. Full trace: [OI-02 scientific-paper terrain first inspection](../continuation/2026-12-22-oi-02-scientific-paper-terrain-first-inspection.md#9-central-abstract-decision-claim-claimevidence-trace-2026-12-22).
