# Cross-source affordance comparison — DeepSeek v3 export and Markdown document

## Status and purpose

- **Status:** First comparative source-terrain pass completed; no universal adapter/runtime schema selected.
- **Purpose:** Compare one provider-native conversation archive with one ordinary Markdown documentary source to identify which capabilities may be shared and which must remain source-specific.
- **DeepSeek specimen:** `deepseek_data-2026-11-25.zip`, v3, SHA-256 `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df`.
- **Markdown specimen:** `sources/perturbations/2026-12-16/MFHIS_llmwiki.md`, SHA-256 `d09702c44adcd813b826de94e1e2689ac3ee389beff7f41e54ac6ab6a7c2c730`, 61,893 bytes, 1,406 lines.
- **Markdown lineage:** This is PERT-LLMWIKI-01, one of two separately preserved Markdown proposals already used in the [Markdown evidence-segmentation pilot](2026-12-16-markdown-evidence-segmentation-pilot.md). The pilot's revision-bound heading/line locator hypothesis is retained, not replaced.

## 1. Direct observations — DeepSeek v3

The ZIP contains a v3 manifest, user metadata, a session index and 51 per-session JSON records. The archive audit establishes 7,714 messages and 8,035 ordered typed fragments. Messages expose integer IDs and parent IDs, role/status, timestamps, flags, token usage and fragment arrays. Each session has a source-selected current-message pointer. The 51 message graphs are connected and acyclic in this specimen; all 51 current pointers resolve to leaves.

The 18 observed branch points are source-native multi-child parent relationships. All have ASSISTANT parents and USER-only children in this export. The 412 messages outside the selected active paths remain part of the source graph. The four INCOMPLETE messages remain source records.

The source adapter now preserves the original ZIP identity and member inventory, reads source records in session-index/message-array order, exposes exact raw member bytes, and separately derives graph/path/fragment views. Its branch graph is a provider-native affordance, not a universal source ontology.

## 2. Direct observations — Markdown documentary source

The separately preserved Markdown file has:

- 61,893 bytes and 1,406 lines.
- 105 ATX headings: one level-1, 23 level-2 and 81 level-3 headings.
- 11 Markdown tables.
- 299 list items.
- Seven fenced code blocks, all without an explicit language label.
- Four fenced blocks whose content begins with Mermaid `flowchart` syntax; the remaining fenced blocks contain a plain-text conceptual flow and two other structured text examples.
- No Markdown link destinations were detected by the simple link-pattern inventory. This is a mechanical count, not a claim that the document has no textual references or relationships.

The document is a proposal with sections, nested headings, prose, tables, lists, embedded diagrams and provisional record/architecture examples. Its heading hierarchy and document order are explicit. It does not expose message IDs, parent pointers, branch selection or an active-message pointer. Its internal diagrams contain candidate relationships authored as part of the document; those arrows are source content and must not automatically be promoted to independently verified OE relationships.

The document's conceptual claims remain claims within a preserved proposal. Segmentation can establish where a claim appears, not whether the claim is true.

## 3. Structural comparison

| Concern | DeepSeek v3 export | Markdown document |
|---|---|---|
| Source unit | Session JSON member | Whole Markdown file and bounded source ranges |
| Identity | Session ID, message ID, fragment position/type | Logical source/revision plus heading path and line/block range |
| Native ordering | Session index, message array, fragment array | Document order, heading order, block order |
| Explicit topology | `parent_id`, children and `current_message_id` | Heading nesting; diagram relations embedded in fenced blocks |
| Alternatives | Off-active-path message branches | Competing arguments or alternatives may be expressed in prose/tables/diagrams, not as a machine-native branch graph |
| Typed payloads | REQUEST, RESPONSE, TOOL_SEARCH, CONTENT_RISK, READ_LINK | Prose, tables, lists, code fences and diagram text |
| Temporal information | Message/session timestamps and status | No equivalent conversation-event timeline established by this specimen |
| Reconstruction risk | Flattening the parent graph or fragment order | Treating section adjacency, headings or diagram arrows as verified semantic edges |
| Useful locator | Session ID + message ID + fragment index/type | Revision-bound heading path + line range, with finer block locator where needed |

These structures are not interchangeable. A Markdown heading tree is not a conversation parent graph. A source-authored Mermaid diagram is not a reconstructed OE topology. Conversely, DeepSeek's parent links do not express all the argumentative and documentary structure carried by a Markdown proposal.

## 4. Candidate shared capabilities

The comparison supports investigating shared capabilities for:

1. **Artifact identity:** stable source identity distinct from filename/path and exact captured revision identity.
2. **Byte integrity:** source hash/size and access to original bytes.
3. **Source-relative location:** locators that resolve against the exact revision.
4. **Ordering preservation:** retain source-native order without substituting chronological or lexical sorting.
5. **Raw/derived separation:** keep original source records distinct from parsed indexes, structural reconstruction, observations and synthesis.
6. **Transformation provenance:** identify parser/segmenter version, parameters and output identity where transformation occurs.
7. **Coverage and limitation reporting:** make absent, inaccessible, malformed, ambiguous and unsupported material visible.
8. **Observer position:** record who/what performed a later reconstruction and what source/context was available.

These are candidate shared affordances, not a proposed universal data schema.

## 5. Responsibilities that remain terrain-specific

- DeepSeek needs a v3 package reader, session-index reconciliation, message graph validation, active-path derivation and typed-fragment retention.
- Markdown needs revision-bound heading ancestry, line/block locators, table/list/fence boundaries and preservation of embedded diagram source.
- A future ChatGPT export adapter must be derived from an actual ChatGPT specimen. No ChatGPT export specimen was located in this Library search pass; no ChatGPT serialization assumptions are made here.
- Scientific literature may require PDF page/region locators, section structure, figures, tables, citations and extraction/OCR lineage. No PDF specimen surfaced in the scoped Library search; this terrain remains open.
- Human-authored and previously reconstructed material may require authorship, editorial history, observer position and inference lineage that neither of these two formats fully exposes.

## 6. Runtime implications

The evidence favours a narrow common boundary around artifact identity, source-relative locators, provenance, transformation lineage and diagnostics, with source-specific adapters retaining each format's native structure.

It does **not** yet justify:
- a universal parent/child graph;
- a mandatory Markdown intermediate;
- a common message/document record;
- a single canonical evidence-segment granularity;
- a universal ontology for claims, relations or cognitive trajectories.

The DSH-free runtime should orchestrate source-specific affordances and reconstruction operations without pretending the underlying terrains have identical structure.

## 7. Next bounded actions

1. Keep the DeepSeek v3 source adapter and structural reconstruction contracts independently tested; do not couple them to Markdown or Obsidian.
2. Extend the Markdown locator pilot only where an actual downstream task requires finer granularity than heading/line ranges; preserve original Markdown bytes and diagram blocks.
3. Obtain or identify an actual ChatGPT export specimen before designing its adapter. If none is available, use a structurally distinct documentary source (for example a scientific paper) for the next source-specific inspection.
4. After at least one further terrain is inspected, compare which common capabilities have survived a second perturbation and only then propose a minimal cross-source runtime interface.

This comparison is an evidence-bearing design perturbation, not a selected architecture or implementation contract.


## 2026-12-22 feedback from the Docker Meta-stack projection

DeepSeek parent IDs, message-array positions, current-message pointer and typed fragments remain terrain-specific. Potentially shared affordances are task outcomes: resolve items against exact revisions; preserve native order distinct from presentation order; discover alternatives without canonicalising one; expand branches into descendants; traverse backward/forward/laterally while preserving relationship origin and epistemic status; recover omitted evidence while disclosing its absence from current context; reconstruct who made an interpretation and from which task/context; assess contributions without treating ancestry or similarity as agreement.

Parent 300 is a counterexample to a universal parent/child ontology: parentage is source-native ancestry, but children 301/483 have weak or unresolved semantic continuity with its immediate response. Markdown headings/links cannot repair that ambiguity. The omitted tool-search fragment shows lineage can support recovery without making evidence available in the present context. OI-02 remains queued for another materially distinct terrain; test task-level guarantees, not common message/node/edge records. A shared runtime boundary remains premature.
