# Continuation trace — 2026-12-21 DeepSeek v3+ scope and next actions

## Observer position

- Repository: incus-skills/reconstructive-knowledge-ecology
- Working branch: investigation/candidate-affordance-reconnaissance
- OI-01 remains active; no importer has been implemented or tested.
- The v3 message schema has been inspected in three Library specimens (32, 200 and 858 messages).
- The operator has explicitly bounded importer compatibility to DeepSeek v3 and later. Classic/older exports are out of scope because the operator does not have access to them.
- A future v4 may require a new adapter, internal-model changes, or both. This is an open compatibility question, not a reason to delay v3 work.

## Ingress and state reconciliation

Read AGENTS.md, README.md, docs/ingress/README.md, PROJECT-STATE.md, PROGRESS.md, continuation index, latest DeepSeek continuation, outstanding-investigations register and the DeepSeek branching/fragment investigation.

This ingress exposed stale statements in PROJECT-STATE.md and PROGRESS.md that still described per-session schema inspection as outstanding and pointed to the 2026-12-17 trace as latest. The current trace and state files are being reconciled. The earlier 2026-12-21 trace also retained a classic-specimen action after the operator had explicitly ruled out access to older exports; this trace supersedes that action.

The remote working branch was identified from the previous handoff and used for reads/updates. Recent commit history was queried. This was remote documentation work only; no local checkout, shell inspection, runtime execution, test or importer validation was performed in this session.

## Compatibility decision

**Supported importer scope: DeepSeek v3 and later.**

- v3 is the initial implementation target.
- Classic/older exports are explicitly unsupported and are not an active investigation.
- Future v4+ exports require an evidence-based compatibility assessment when available.
- Do not assume forward compatibility from a version number.
- Detect format/version explicitly. Unknown or unsupported structures must be rejected or quarantined with a clear report; never silently parse as v3.
- Preserve the original export package and report unsupported records/payloads.
- Keep source-generation-specific details at the adapter boundary where possible, while allowing a future generation to demonstrate that the internal reconstruction model also needs revision.

This scope decision does not assert that a format-neutral internal model or adapter design has been approved.

## Current evidence and unresolved points

Direct v3 specimen observations are recorded in [DeepSeek branching, fragment and export-generation investigation](../investigations/2026-12-21-deepseek-branching-fragments-and-format-generations.md). The three samples expose message IDs, parent_id, roles, status, timestamps, ordered fragments and current_message_id. In the 858-message sample there are non-sequential parent links and multi-child parents.

The operator's external research classifies branch operations as regeneration and prompt editing and identifies current_message_id as the active branch leaf. These remain claims to verify against exact branch-point records and traversal, not invariants to infer from child counts alone.

Attachment references, ZIP membership, hash correspondence and missing-payload behaviour remain uninspected. Candidate reference implementations have not yet been inspected deeply enough to inform a contract.

## Next bounded actions — clean-session execution order

1. **Branch reconstruction:** inspect exact parent/child records for every multi-child parent in the 858-message specimen. Classify each branch only where surrounding message roles and ancestry support regeneration or prompt editing. Independently derive the path from current_message_id to the root; check cycles, missing parents, disconnected nodes and off-path alternatives. Preserve source array order separately from graph traversal order.
2. **Archive and attachments:** inspect the export ZIP member list; locate attachment references in the session records; compare referenced paths with archive members and hashes. Record missing, duplicate, unreferenced and ambiguous payloads. Do not infer attachment completeness from filenames alone.
3. **Candidate implementation perturbations:** inspect source and tests of the most relevant v3-capable exporters/viewers/migrators. Compare affordances and omissions for version detection, graph preservation, fragment order, opaque payloads, attachments, active path, derived Markdown and loss reporting. Do not select a dependency or copy a schema by default.
4. **Derive the v3+ importer boundary:** only after the above, define the smallest source adapter and preserved internal representation supported by evidence; identify what belongs to source records versus derived projections.
5. **Reversible pilot:** implement/test against the actual export and a declared test corpus; report preserved, transformed, inferred, omitted and unsupported data. Keep import idempotence and rollback/re-import behaviour explicit.

No additional operator input is currently required for action 1 if the 858-message specimen remains available in the Library. If that artifact cannot be accessed in the clean session, report the blocker and request only that specimen; do not substitute invented records.

## Project-wide architectural constraints

OE₁ remains the design ecology of interfaces, relationships and contracts; components provide affordances. OE₂ is the information ecology produced through operation, with its own topology, load-bearing structure and cognitive trajectory. Do not equate Obsidian graph view with the canonical topology, nor a current-path projection with the complete source graph.

The collection exceeds any one context window. Retrieval results are entry points; task-specific context is reconstructed by backward, forward and lateral traversal under a context budget, with provenance, observer position, omissions and unresolved gaps retained. Candidate additions are assessed against existing topology and may be included wholly, partially, provisionally or withheld at contribution level. These are architectural positions, not an approved graph schema.

## Handoff boundary

The clean session should begin by repeating repository ingress and verifying branch/head. Then execute action 1 above. Do not restart the overall architecture investigation or revisit classic export support unless the operator changes scope.
