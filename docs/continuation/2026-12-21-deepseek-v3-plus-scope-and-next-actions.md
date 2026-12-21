# Continuation trace — 2026-12-21 DeepSeek v3+ scope and next actions

## Observer position

- Repository: incus-skills/reconstructive-knowledge-ecology
- Working branch: investigation/candidate-affordance-reconnaissance
- OI-01 remains active. A standalone v3 source reader and separate structural reconstruction operation have been implemented and tested; no Markdown/Obsidian target importer has been implemented.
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


## Execution update — 2026-12-21

### Repository reconciliation

The working branch was verified as `investigation/candidate-affordance-reconnaissance`. A branch comparison against `main` showed divergence: the working branch had 106 commits not in main and was missing 20 commits from main at the comparison point. The working branch HEAD at ingress was `f137cbd3c26eeb01620bb0559cdc316dcdfd1454`; merge base was `bb9bd852bdfd65adb37d7daf26473ad3a68c28cb`. No merge or rebase was performed. Relevant A/B/C cognitive-structure distinctions from the newer main-line guidance have been reconciled into the working branch's ingress/core guidance without merging unrelated history.

### Action A — branch reconstruction

Completed against the 858-message Docker Meta-stack specimen. See [DeepSeek 858-message branch reconstruction and implementation perturbations](../investigations/2026-12-21-deepseek-858-branch-reconstruction-and-implementation-perturbations.md).

- Exactly three multi-child parents were found: 144, 164 and 300.
- All three have ASSISTANT parents and USER-only children. Inspection of the exact records and content supports prompt-editing classification at each point.
- No sibling ASSISTANT responses (regeneration) were observed in this specimen.
- Starting at `current_message_id=858` and following parent references yields a 662-message path to root 1.
- 196 messages are off-path alternatives and remain connected to the root.
- All 858 IDs are unique; one root; no missing parent references, cycles or disconnected records.
- Source array order remains distinct from the derived parent traversal order.

### Action B — archive and attachment completeness

Blocked by missing source artifact. The accessible Library has the three per-session JSON files under `/deepseek/chat_sessions/`, but no original DeepSeek ZIP. The 858-message JSON has 916 fragments and no FILE fragment, fragment-level `files[]` array or `export_path` reference. This is session-level evidence only; no archive completeness conclusion is possible. ZIP member inventory, reference-to-member comparison, hashes and duplicate/unreferenced payload checks have not been performed.

### Action C — candidate implementation perturbations

Initial source review is recorded in the linked investigation:

- `jingxuliao/deepseek-export-kit`: v3-aware archive inspector and Markdown/TXT projection; graph/current-path/all-branch affordances; CRC and attachment-path checks. It also supports classic (out of scope), has fallback/repair behaviours that must not be copied silently, and its Markdown projection drops unsupported typed fragments.
- `selsie/DeepSeek-Chat-Archive-Migrator`: iterative graph traversal, all-node target mapping, active pointer mapping and attachment staging; however, it sorts by timestamps/IDs and flattens typed fragments into target text, with attachment payloads outside the JSON ZIP.
- `AndVoido/dsh-deepseek-exporter`: DSH-to-DeepSeek-v3 writer, not an importer. It emits a sequential chain, not source branching; its FILE and tool conversion rules are useful as a writer-side perturbation only.
- `Tsunamistr/deepseek-viewer` is a classic mapping-tree viewer, not a v3+ candidate.

Source inspection is preliminary. No candidate tests were run and no dependency or schema was selected. The repository's skills directory contains only the provenance/category README; no local SKILL.md was found in this pass.

### Current next action

Obtain the original DeepSeek export ZIP. Continue candidate source/test inspection in parallel, then reconcile archive evidence with the per-session specimens. Do not repeat the completed 858-message graph reconstruction. Do not define the importer boundary until the archive and candidate evidence are adequate.


### Repository update references

The investigation record and ingress/state updates were committed on the working branch in this sequence:

- 858-message reconstruction and candidate perturbation record: `5521fdaae9a6570bc9d72af54647f708d24b28ae`
- Agent guidance A/B/C distinctions: `2235d6848682d555cafeca71f3ae4d9414594f23`
- README textual/cognitive structure: `a059fdb8ba6d072f349dced38824b061ad046571`
- Architectural ingress: `f5986f82233aee2be492f6ab96bcc8ba9cba17d2`
- Operational ingress: `4e279ec61c2e4996bbbefeb0106540b37cae5498`
- Project state: `fd9f04a4bd236cf34e56711327141b7c088349e9`
- Progress: `296cd5a6f27dd474881479c699f9b5cca28c7ed5`
- OI-01 register: `032a040189a42bd137c7179a822ac02b98779e82`
- This continuation trace's prior execution update: `5a867d48290c8f6962cc2210ed6afa57258d9d1b`
- Continuation ingress index: `bca60b4be50eba4cc1cf97d4f948fb6378076d94`

The working branch was re-compared with `main` after these updates. It remains divergent; no merge or rebase was performed. The latest branch head was verified as part of session completion and is reported in the handoff response.


## Execution update — archive received and audited (2026-12-21)

### Action B — archive/member/attachment audit

The operator added `/var/tmp/deepseek/deepseek_data-2026-11-25.zip` to the Library as `/deepseek/deepseek_data-2026-11-25.zip`. The original ZIP was materialised read-only for inspection. Full results are recorded in [DeepSeek v3 archive audit and candidate test review](../investigations/2026-12-21-deepseek-v3-archive-audit-and-candidate-test-review.md).

- ZIP size: 9,901,753 bytes; SHA-256: `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df`.
- 54 members: manifest, user metadata, session index and 51 session JSON files. Manifest declares v3.
- CRC validation passed; no duplicate member names.
- All 51 index IDs match exactly one session file and each session's own ID; all index message counts match.
- 7,714 messages and 8,035 fragments across the archive. All IDs are unique per session; every session has one root; all parents resolve; all messages are root-reachable; no cycles or disconnected records.
- All 51 current-message pointers resolve to leaves. Across the archive, the active paths contain 7,302 messages and 412 connected off-path messages.
- 18 multi-child parents occur in 9 sessions. Every parent is ASSISTANT and all children are USER; 17 parents have two children and one has six. No sibling ASSISTANT responses occur. Treat this as a structural pattern of user-originated branching; distinguish revised prompts from distinct continuations by inspecting content, and do not infer regeneration from child count.
- Four messages are marked INCOMPLETE; all remain source records.
- The only observed fragment types are REQUEST (3,857), RESPONSE (3,857), TOOL_SEARCH (147), CONTENT_RISK (114) and READ_LINK (60). Ordered fragment payloads are structured and must remain source-addressable.
- No FILE fragments, explicit attachment paths or binary attachment members occur in this archive. This is a bounded finding for this export, not a provider-wide invariant.
- The three previously inspected Library JSON specimens are byte-for-byte identical to their archive members.

The earlier statement that archive inspection was blocked is retained as a historical state at the time of that handoff; it is superseded by this completed audit.

### Action C — candidate test inventory

The recursive tree for `jingxuliao/deepseek-export-kit` exposes `tests/test_kit.py` and five synthetic fixtures. The test module contains 12 unittest cases covering ZIP/JSON parsing, dates, error handling, export modes, non-UTF8 paths, attachments, branch fallback, cycles, unsafe filenames and CRC. Its expectations that invalid pointers fall back to a leaf and cycles are cut conflict with the project's no-silent-repair boundary. It does not establish lossless typed-fragment round-trip, source-array-order preservation or complete duplicate/unreferenced attachment auditing.

The inspected default-branch trees for `selsie/DeepSeek-Chat-Archive-Migrator` and `AndVoido/dsh-deepseek-exporter` expose no visible test directory or test module. Their source-level affordances and limitations remain as recorded in the earlier investigation. No candidate code or test suite was executed; no dependency was selected.

### Current next action

Complete the comparative candidate source/test assessment, then derive the smallest evidence-grounded v3 source adapter and preserved representation. Build acceptance cases from the actual 51-session archive before any reversible Obsidian projection. No importer, runtime import, idempotence test or recovery test has been performed.


### Action D — source-adapter boundary requirements

The actual archive and candidate review now support a source-preservation boundary requirements record: [DeepSeek v3 source-adapter boundary requirements](../investigations/2026-12-21-deepseek-v3-source-adapter-boundary-requirements.md).

The requirements distinguish original archive bytes, package/index/session records, source message order, parent graph, current pointer, ordered typed fragments, attachments, validation/anomalies, derived projections and human-readable Obsidian output. They preserve all observed session/message fields and require opaque retention of unrecognised fragment payloads where safely possible. They explicitly prohibit silent graph repair, pointer fallback, fragment flattening as the only source representation, or treating the attachment-free specimen as a provider-wide invariant.

This is not an approved internal schema or implementation. Inspection of the working repository tree confirms it is currently documentation-only: there is no source package, project runtime metadata or test scaffold. No arbitrary code location has been introduced.

### Current next action

Turn the source-grounded acceptance corpus into executable tests in an explicitly chosen implementation location/runtime, then implement and test a source-only v3 adapter before designing the Obsidian projection. No importer code or test harness has been added; no import, idempotence or recovery test has been performed.


## Execution update — source adapter implemented and DSH-free runtime investigation opened (2026-12-21)

### Repository/runtime boundary investigation

The working branch was inspected recursively before code was added. Its 50 tracked paths were project documentation, ingress, investigations/continuations, skills provenance notes and historical perturbations; there was no source package, runtime metadata, dependency manifest, build configuration, test scaffold or CI workflow. The newer `main` tree was also inspected (23 paths, documentation-oriented, no competing runtime convention). No existing package boundary could responsibly be reused.

A bounded standalone Python package was therefore placed at `implementations/deepseek-v3-adapter/`, rather than creating a repository-wide core package. It uses Python 3.11+ language/library features and only the standard library. Runtime verification was performed with Python 3.13.5; Python 3.11 itself remains untested. There is no build backend or install step: the package is run from `src/` using `PYTHONPATH`. This is a provisional pilot boundary, not a final runtime or component decomposition.

### Source fidelity and structural reconstruction

The package exposes distinct operations:

- `read_archive(path)` validates ZIP integrity, required package members, explicit v3 manifest, index/session correspondence and message counts. It returns source records and source ordering without building the message graph.
- `reconstruct_structure(source)` separately derives graph/path and fragment inventory, preserving source records and ordering.
- `inspect_archive(path)` composes the two operations.
- `python -m deepseek_v3_adapter <archive.zip>` emits aggregate metadata only; it does not print user metadata or conversation contents.

The source ZIP is read-only and remains the byte-level authority. Archive hash/size and per-member identity/CRC/SHA-256 are recorded. Session records follow the source index order; each session's message array and each message's fragment array remain in source order. Child ordering follows source-array order. Unknown fields and fragment payloads remain in the parsed records; unknown fragment types are reported without invented semantics. The four INCOMPLETE records remain available.

Structural errors are explicit. Missing/invalid current pointers and non-leaf pointers fail; there is no fallback. Duplicate IDs, unresolved parents, cycles, invalid root/disconnection, unsupported versions, duplicate ZIP members, unsafe paths, CRC failures and index/count mismatches are rejected. No branch-operation label is inferred.

Implementation and acceptance details are recorded in [DeepSeek v3 adapter implementation and acceptance](../investigations/2026-12-21-deepseek-v3-adapter-implementation-and-acceptance.md).

### Executable acceptance result

**19 tests passed** on Python 3.13.5 with the retained original ZIP supplied through `DEEPSEEK_V3_FIXTURE`. The fixed expected-value fixture pins SHA-256 `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df` and 9,901,753 bytes. The real archive test verifies 54 members, 51 sessions, 7,714 messages, 7,302 active-path messages, 412 off-path messages, 18 branch points, four INCOMPLETE messages and all five fragment counts. Synthetic tests cover source/graph separation, source/index/message/fragment ordering, observed session/message field inventory, opaque fields/types, exact raw member retrieval and mutation detection, pointer failures, graph anomalies, index mismatch, ZIP duplicate/path/CRC faults, extra-member inventory and deterministic read-only inspection. `compileall` also passed.

This establishes source fidelity and structural reconstruction for the supplied v3 specimen. It does **not** establish projection fidelity, target import idempotence or recovery. No Obsidian or Markdown output has been generated.

### Parallel DSH-free runtime investigation

The operator's DSH-free objective is now a parallel investigation, recorded in [DSH-free runtime boundary and source-adapter separation](../investigations/2026-12-21-dsh-free-runtime-boundary-and-source-adapter-separation.md). The first cross-source pass now compares DeepSeek v3 with the revision-bound Markdown documentary specimen in [Cross-source affordance comparison](../investigations/2026-12-21-cross-source-affordance-comparison-deepseek-v3-and-markdown.md). The DeepSeek adapter is a source-specific first component, not the eventual runtime or universal graph ontology. A common runtime contract must be derived from more than one structurally distinct source terrain; do not force flattened transcripts, scientific literature, human-authored material or reconstructed ecologies into DeepSeek's parent graph.

### Current next actions

1. Continue OI-01 by specifying the projection as an independent consumer. Require explicit preserved/transformed/inferred/omitted/unsupported reporting, deterministic Markdown regeneration, reversible target writes, re-import, target-side idempotence and recovery.
2. Continue OI-02 from the DeepSeek/Markdown comparison by inspecting an actual ChatGPT export or scientific-document specimen when available; do not infer its structure from either existing format.
3. Add CI/Python 3.11 verification only after deciding a repository-level runtime policy. No CI convention existed at ingress.

The source adapter is a tested first component, not a completed Obsidian importer and not the DSH-free runtime.


## Execution update — portable source importer completed (2026-12-21)

The initial source reader and graph reconstruction are now complemented by `import_bundle(source, destination)`. It creates a portable directory containing:

- `source.zip`: exact byte-for-byte copy of the original export;
- `bundle.json`: bundle/adapter version, source identity and ordered per-member size/CRC/SHA-256 inventory;
- `structure.json`: source-index order, message order, roots, parent/child relationships, branch points, current pointers, active/off-path paths and fragment inventory.

The bundle does not replace or flatten message/fragment payloads; those remain in `source.zip`. The derived structure is a separate artifact tied to the archive SHA-256. The bundle writer is additive: an existing same-source verified bundle returns `unchanged`; a different or damaged destination is rejected rather than overwritten. Writes are staged beside the destination and committed by same-filesystem directory rename. Failed staging is rolled back, and adapter-marked abandoned staging directories for the same destination are cleaned on retry. The writer assumes one writer per destination; concurrent import coordination is not implemented.

**28 tests passed** on Python 3.13.5 with the retained original archive supplied. Nine bundle tests cover bundle shape, exact source copy, member inventory, deterministic re-import, different-source conflict, damaged-bundle rejection, staging rollback/retry, stale-stage recovery and real-archive bundle acceptance. The existing 19 source/graph tests remain passing. The CLI was exercised twice against the real archive: first result `created`, second result `unchanged`; the copied source ZIP hash matched the original.

This completes a reproducible, tested DeepSeek v3 source importer into a portable bundle, independent of DSH and Obsidian. It does not implement a Markdown/Obsidian projection, attachment interpretation, a multi-source runtime or continuing agent context provision.

### Updated next actions

1. Keep the source importer stable and separately tested.
2. Specify a projection contract as an independent consumer, with preserved/transformed/inferred/omitted/unsupported reporting and deterministic regeneration.
3. Continue the DSH-free runtime investigation using the DeepSeek and Markdown terrain comparison; inspect an actual ChatGPT export or scientific-document specimen before proposing a shared runtime interface.
4. Add Python 3.11/CI verification only after establishing repository-level runtime policy.


## Execution update — provisional projection contract recorded (2026-12-21)

### Repository ingress reconciliation

The live branch reference was checked through the GitHub commit endpoint. It resolves to `30fd2d823ff235812b4ee850dc0f1d8e6f609a61`. The live `main` ref resolves to `37986b6403ababe5b63a28e3464c209cc6153986`; GitHub comparison reports 219 commits ahead, 20 behind, with merge base `bb9bd852bdfd65adb37d7daf26473ad3a68c28cb`. The branch remains divergent. No merge or rebase was performed.

The 28-test implementation state is present at the verified HEAD. The latest branch commit updates the continuation's older 27-test statement to 28 and adds bundle determinism coverage. The current `PROGRESS.md` already records 28 tests; the stale 27-test paragraph was in the prior continuation wording and has been corrected. This is a documentation reconciliation, not a fresh test execution in this action.

### Projection contract

A provisional target-independent contract is now recorded in [projection fidelity contract](../investigations/2026-12-21-projection-fidelity-contract.md). It treats preservation, reconstruction and projection as separate responsibilities and defines projection as a consumer of the first two layers, never their replacement.

The contract covers source/reconstruction input identity, explicit selection, transformation lineage, relationship preservation, disclosure categories (preserved, transformed, inferred, omitted and unsupported), deterministic regeneration, revision binding, reversible writes and recovery. It explicitly distinguishes:

- mechanical projection fidelity: whether the projection can be regenerated from pinned inputs with complete disclosure and no source mutation;
- reconstructive usefulness: whether a human or independent agent can use the projection and its locators to continue, challenge or redirect inquiry.

Passing the first does not establish the second. Claim-level evidence attribution remains distinct from document-level citation or source linking.

### Existing Markdown evidence boundary

The two historical LLM Wiki proposals remain separately preserved at `sources/perturbations/2026-12-16/MFHIS_llmwiki.md` and `MFHIS_llmwiki2.md`. The existing Markdown evidence-segmentation pilot records separate revision-bound segmentation for each proposal; their heading structures, source locators and conceptual differences must remain distinct. The prior segmentation pilot is evidence for source-relative segmentation, not a projection contract. The transformation/evidence-segmentation investigation's warning that extraction/synthesis does not establish claim-level attribution is carried forward.

### Next bounded action

Construct a small representative DeepSeek v3 Markdown projection from the preserved source bundle and separate reconstruction result. Include a branch point, active/off-path alternatives, ordered typed fragments and an incomplete record where available. Produce a disclosure/lineage sidecar without prematurely selecting its format. Test deterministic regeneration, target re-import/idempotence, conflict and interrupted-write recovery, then separately assess whether an independent observer can resume a bounded inquiry and identify limitations.

No Obsidian-specific architecture, universal graph model, source immutability policy or concurrent-writer protocol has been selected.
