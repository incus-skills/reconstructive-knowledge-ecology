# Continuation trace — 2026-12-21 DeepSeek branching and format generations

## Observer position

- Repository: incus-skills/reconstructive-knowledge-ecology
- Branch: investigation/candidate-affordance-reconnaissance
- OI-01 remains active.
- Three v3 Library specimens have been inspected; no importer has been built or run.
- This trace follows the initial export-level specimen trace and supersedes its next-action assumption that per-session JSON still needs to be supplied.

## Ingress and repository state

Mandatory ingress was revisited: AGENTS.md, README.md, docs/ingress/README.md, PROJECT-STATE.md, PROGRESS.md, continuation index and latest trace, outstanding investigations and the DeepSeek specimen inventory. The actual remote branch was checked before changes. Changes were made through the GitHub connector; no local checkout, test suite or runtime import was run.

## New specimen evidence

Three Library session JSON files were inspected programmatically:
- Kairos v1.0 — 32 messages, approximately 328 KB.
- Directed Theory of Mind Concept Refinement — 200 messages, approximately 1,103 KB.
- Docker Meta-stack — 858 messages, approximately 3,045 KB.

Across these examples, messages carry IDs, parent_id, role, status, timestamps and ordered fragments; current_message_id resolves to a message in each. Parent references resolve within each sample. The largest sample has seven non-sequential parent links and three parents with multiple children (maximum six children). Observed fragment types include REQUEST, RESPONSE, READ_LINK, CONTENT_RISK and TOOL_SEARCH. Counts are sample-specific, not provider-wide guarantees.

The user reports the full export session-file range as approximately 6 KB to 3,964 KB. The three Library examples are not the endpoints of that range.

## External findings supplied by operator

The operator's external research identifies regeneration (sibling assistant responses to the same user prompt) and prompt editing (new user-message branch from an earlier point) as the two operations that create branches. It identifies current_message_id as the active branch leaf. These semantics fit the observed non-linear relationships but remain to be checked against primary exporter source or direct branch-case evidence.

The operator also identifies a classic export generation with conversations.json, mapping nodes, current_node and legacy content/reasoning_content fields, distinct from v3's manifest/index/session files and parent_id message array. Older fragment vocabulary includes REQUEST, THINK, RESPONSE, SEARCH and FILE. Preserve these as externally reported until a classic specimen and primary documentation are examined.

Fragment array order is authoritative. Do not reorder fragments by type, timestamp or inferred phase. Preserve unknown types as opaque typed payloads. Keep source-preserved THINK distinct from visible rendering and downstream model-context eligibility.

## Architectural implication

A format-neutral internal reconstruction model with generation-specific adapters is the provisional direction, not an approved contract. Preserve source-native message graph, active-path selector, branch alternatives, ordered typed fragments, payloads, attachment references and provenance. Any normalised topology or Markdown view is a derived projection; it must not replace source-native records.

A candidate pair of derived views is:
- Current path: readable active-branch projection.
- Full topology index: all branch alternatives with explicit navigation and branch differences.

Obsidian wikilinks may expose navigation affordances, but graph view is not the canonical topology or source of parent/child truth.

## External landscape

Search surfaced BallPure's format reference, AndVoido's v3 exporter, Tsunamistr's viewer, and secondary implementation notes at dsh-remote. A Reddit announcement surfaced selsie's tree-aware migrator. AglavraOwl's gist and jingxuliao/deepseek-export-kit were named by the operator but not independently located in this pass. These are candidates for independent perturbation, not selected dependencies or authoritative contracts. Details and links are in the [branching, fragments and format generations investigation](../investigations/2026-12-21-deepseek-branching-fragments-and-format-generations.md).

## Next bounded actions

1. Inspect the exact parent/child records at branch points in the 858-message specimen and validate regeneration/edit classification and current-path traversal.
2. Inspect attachment references and compare them with ZIP members and hashes.
3. Acquire a classic-generation export specimen and inspect mapping/current_node/content/reasoning_content directly.
4. Inspect candidate implementations and tests as independent perturbations, recording affordances, omissions and provenance.
5. Only then specify internal model, adapters, projections and reversible import pilot.

## Repository changes

Added the branching/fragment/format-generation investigation; updated PROJECT-STATE.md, PROGRESS.md, OI-01 in the adaptive register, the initial inventory and continuation ingress. The latest continuation trace is this document. No parser, import, runtime or tests are claimed.
