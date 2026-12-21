# DeepSeek branching, fragment and export-generation investigation

## Status and evidence classes

- **Investigation:** OI-01, DeepSeek export acquisition and Obsidian-vault import pilot.
- **Status:** Three v3 Library specimens structurally inspected; external format-generation and branch semantics materially sharpened. Classic-generation specimen has not yet been inspected directly.
- **Direct specimen evidence:** Three user-provided Library session JSON files, inspected programmatically in this session. Specimens: Kairos v1.0 (32 messages; approximately 328 KB), Directed Theory of Mind Concept Refinement (200 messages; approximately 1,103 KB), Docker Meta-stack (858 messages; approximately 3,045 KB). The user reports a wider export file-size range of approximately 6 KB–3,964 KB; these three specimen sizes are not claimed to represent the range endpoints.
- **Operator-supplied external findings:** The user reports that branching semantics are regeneration and prompt editing; current_message_id is the active branch leaf; classic export uses conversations.json and a mapping tree; older fragment vocabulary includes REQUEST, THINK, RESPONSE, SEARCH and FILE; newer v3 specimens add READ_LINK, TOOL_SEARCH and CONTENT_RISK; array order is authoritative. These findings are recorded as externally researched claims pending source-by-source verification against primary exporter documentation or code.
- **External landscape reconnaissance:** Search surfaced format references and candidate implementations, including a legacy/v3 format comparison, a v3 exporter and a tree-aware archive migrator. The specifically named AglavraOwl gist and jingxuliao/deepseek-export-kit have not yet been independently located and inspected.
- **No importer has been implemented or tested.**

## Direct observations from the three v3 specimens

All three session records expose a common envelope including session identity/title, current-message reference, timestamps and a messages array. Messages contain IDs, parent_id, role, status, feature/usage metadata, timestamps and ordered fragments.

Across the specimens:
- message counts: 32, 200 and 858;
- roles: USER and ASSISTANT, alternating in these three samples;
- one root message per sample has null parent_id;
- all non-null parent references resolved within their respective message arrays;
- message IDs were unique within each sample;
- current_message_id resolved to an existing message in each sample;
- fragment types observed: REQUEST, RESPONSE, READ_LINK, CONTENT_RISK and TOOL_SEARCH;
- multiple fragments occurred in the 200- and 858-message samples, with a maximum of 56 messages with multiple fragments in the largest specimen;
- the largest specimen had seven parent links that did not point to the immediately preceding array entry and three parent nodes with multiple children (maximum observed child count six).

These counts describe only these three files. They do not establish provider-wide invariants or the full distribution of event types.

## Branch semantics and active path

The operator's external research identifies two branch-producing operations:
1. **Regeneration:** sibling assistant responses under the same user prompt.
2. **Prompt editing:** a new user-message branch from an earlier point.

A node with multiple children is a branch point, but child multiplicity alone does not identify the operation; branch role/position and surrounding structure must be inspected. Preserve the graph and source message identities. Do not overwrite sibling alternatives.

The operator reports that current_message_id identifies the leaf of the branch currently displayed by the DeepSeek UI. Treat this as the active-path selector, not a cursor, timestamp proxy or latest-message heuristic. Derive the active path by following parent references from the selected leaf to the root, with cycle/missing-parent checks. Preserve all off-path branches separately. The exact claim is externally reported and still requires independent verification.

## Fragment semantics and ordering

Observed v3 fragment types in these samples:
- REQUEST
- RESPONSE
- READ_LINK
- TOOL_SEARCH
- CONTENT_RISK

Operator-supplied external research additionally identifies older/newer vocabulary including THINK, SEARCH and FILE. Unknown fragment types must remain preservable as opaque typed records rather than being discarded or coerced to text.

**Array order is authoritative.** Do not sort fragments by type, timestamp, inferred semantic phase or convenience. Reasoning, search, link and response fragments may interleave differently depending on the interaction. Preserve exact fragment order and original payload fields. A projection may choose what to render, but must not mutate or replace the source sequence.

Keep at least three distinct concepts:
- source-preserved fragment, including THINK where present;
- user-facing rendered content;
- content eligible for a particular downstream model context.

Preservation does not imply automatic disclosure or inclusion in downstream context. THINK must not be silently merged into visible response text or automatically forwarded to another model.

## Export-generation boundary

### Explicit support policy

The operator does not have access to older DeepSeek exports. Therefore the importer scope is **DeepSeek v3 and later**. Classic exports are explicitly out of scope; no legacy specimen acquisition or classic adapter is required for this project. This is a deliberate scope boundary, not a claim that classic exports are structurally unimportant.

A future DeepSeek v4 (or later generation) may require a new source adapter, changes to the internal reconstruction model, or both. Compatibility must be assessed against actual exported specimens and documented differences rather than assuming forward compatibility. Unknown versions must be identified and rejected or quarantined without silently treating them as v3. Preserve the original export package and report unsupported structures.



Two export generations are reported for historical context. Only v3 and later are in scope for the importer:

| Concern | Classic generation | v3 generation |
|---|---|---|
| Top-level packaging | conversations.json array | manifest.json, chat_session_index.json, chat_sessions/<id>.json |
| Message topology | mapping dictionary with explicit node parent/children | messages[] with parent_id |
| Active branch reference | current_node | current_message_id |
| Content location | message.content and legacy reasoning_content, with documented fragment variants | Ordered fragments[] |
| Attachment representation | Requires direct specimen inspection | Requires archive and attachment inspection |

This table combines operator-supplied external findings with v3 specimen evidence. Classic details have not been directly verified against an acquired classic export in this investigation.

### Provisional compatibility direction

Prefer a **format-neutral internal reconstruction model with version-specific source adapters**, subject to v3+ evolution and implementation feasibility review. Classic support is explicitly excluded; no classic specimen is expected or required.

The internal representation should preserve:
- source export generation and original source record;
- session and message identities;
- source-native parent/child relations and active-branch pointer;
- all branch alternatives;
- message order and timestamps without conflating order with parentage;
- ordered typed fragments and opaque payloads;
- attachments/references and missing-payload status;
- explicit normalisation decisions and loss/uncertainty reports.

Normalisation is a derived representation, not a replacement for source-native data. Where classic and v3 semantics cannot be mapped without loss, retain generation-specific fields and disclose the gap.

## Candidate implementations and external references

Search surfaced:
- [BallPure AI — DeepSeek conversations.json export format](https://ballpure.com/ai-models/en/deepseek-conversations-json-spec): secondary format reference describing classic mapping and v3 split-file layouts. Useful as a lead, not authoritative evidence.
- [AndVoido/dsh-deepseek-exporter](https://github.com/AndVoido/dsh-deepseek-exporter): candidate v3 exporter with an explicit output layout and fragment examples. Inspect source and tests before relying on its claims.
- [selsie/DeepSeek-Chat-Archive-Migrator](https://www.reddit.com/r/DeepSeek/comments/1y60qv9/github_selsiedeepseekchatarchivemigrator_deepseek/): candidate tree-aware archive migrator described as following parent_id and preserving local attachment paths. The search result is a Reddit announcement linking to the repository; locate and inspect the source repository before treating implementation claims as verified.
- [Tsunamistr/deepseek-viewer](https://github.com/Tsunamistr/deepseek-viewer): candidate viewer describing legacy mapping and newer parent_id formats.
- [DeepSeek export/import implementation notes](https://www.dsh-remote.com/notes/implemented/feature/2026-11-11-deepseek-chat-export-import): secondary implementation notes that may help identify attachment and fragment edge cases; verify claims against actual code/specimens.
- AglavraOwl branching-export-to-Obsidian gist and jingxuliao/deepseek-export-kit were identified by the operator as relevant candidates, but were not located/inspected in this search pass. Do not claim they have been reviewed.

These projects are design perturbations and reference implementations, not templates or selected dependencies. Examine their affordances, omissions, source preservation, branch traversal, attachment handling, performance and derived Markdown projections as evidence for our own interface contracts.

## Derived projections: candidate minimal pair

The operator's research suggests two useful projections:
- **Current path:** a readable linear projection following the active branch leaf to root.
- **Full topology index:** an outline of all branches with branch differences and links between variants.

This is a candidate presentation affordance, not the canonical information model. Obsidian wikilinks may make branch navigation visible in the vault, but graph view is not a substitute for explicit parent/child and active-path records. Preserve provenance and source IDs behind every projection.

## Next bounded actions

1. Inspect one or more branch points in the 858-message specimen, including the exact parent and child messages, to validate regeneration versus prompt-editing patterns and the active path.
2. Inspect all fragment types and representative payloads, especially attachment references, tool/search/link records and any unknown types. Keep array order.
3. Inspect the ZIP archive and compare its attachment members with references in session JSON; establish what bytes are actually present and how paths resolve.
5. Inspect candidate implementations' source/tests, beginning with the closest tree-aware v3 and classic/v3 adapters. Record each as an independent perturbation with provenance.
5. Define the minimal v3+ internal model, version-adapter boundary, projection contract and reversible import pilot. Keep a version-detection seam for a possible v4.

## Scope and supersession

This investigation supersedes only the earlier assumption that the v3 message schema and branch semantics were still wholly unknown. The export-level inventory remains valid. The earlier need to inspect per-session JSON is complete for the three supplied examples; archive/attachment completeness, v3+ importer design and runtime import remain outstanding. Classic-format validation is out of scope by operator decision; reassess only if scope changes. Keep OI-01 open.
