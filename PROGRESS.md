# Progress

## Initial establishment and source investigations

- [x] Repository identity and purpose recorded.
- [x] Recursive OE₁/OE₂ distinction recorded.
- [x] Mandatory ingress and agent guidance established.
- [x] Candidate components recorded without assigning final responsibilities.
- [x] Submodule admission deferred pending evidence.
- [x] Initial position-specific ingress surfaces established.
- [x] Preliminary source-level candidate reconnaissance recorded.
- [x] Investigate the Obsidian–LLM Wiki file and source-authority boundary (documentary pass).
- [x] Investigate Hermes memory-provider host boundary and one provider implementation (documentary pass only).
- [x] Derive provisional requirements and interface boundary for non-authoritative agent context.
- [x] Preliminary comparison of seven Hermes memory-provider catalogue entries.
- [x] Inspect OpenViking resource-reference and CortexLayer page-link semantics at pinned commits.
- [x] Reconstruct source-to-context lineage and provisional source identity/acquisition semantics.
- [x] Compare Obsidian, LLM Wiki raw and Git/Git LFS persistence affordances.
- [x] Reconstruct candidate source authority and mutation boundaries.
- [x] Retrieve and register both prior LLM Wiki proposals as separate perturbations.
- [x] Translate the two historical perturbations into an OE₁/OE₂ interface-perturbation matrix.
- [x] Reconstruct candidate acquisition/evidence interface boundary.
- [x] Reconstruct transformation/evidence-segmentation boundary.
- [x] Establish Markdown evidence-segmentation pilot using two independent historical perturbations.
- [x] Conduct preliminary alternative approach reconnaissance across LLM-Wiki/Obsidian/Hermes projects and skills.
- [x] Record candidate interface implications and preserve non-decisions.

## Current architecture investigations

- [x] Clarify OE₁ design ecology / OE₂ information ecology distinction: design is in interfaces, relationships and contracts; components provide affordances.
- [x] Record retrieval as entry-point identification rather than context delivery.
- [x] Record purpose-relative backward, forward and lateral traversal as the candidate context-construction model.
- [x] Record that context-window capacity limits the assembled projection, not the underlying ecology.
- [x] Record candidate additions as topology-assessed contributions with whole/partial/provisional/withheld integration possibilities.
- [ ] Specify and test retrieval, traversal, context assembly and reconstructive-sufficiency criteria.
- [ ] Specify and test candidate-addition assessment and controlled topology integration.
- [ ] Build comparative interface/contract matrix and inspect selected mechanisms against implementation/tests.

## Practical implementation investigations

- [x] **OI-01a:** Record the user-supplied DeepSeek export-level specimen layout (version-3 manifest, session index and per-session file tree); document privacy and shell-output caveats.
- [x] **OI-01b:** Inspect three actual v3 per-session JSON specimens (32, 200 and 858 messages); record message graph, current-message pointer and ordered typed fragments.
- [x] **OI-01c (branch portion):** Inspect every multi-child parent and its actual parent/child records in the 858-message specimen; derive the active path from `current_message_id`; verify graph integrity and preserve off-path alternatives. Interpretation corrected: parents 144 and 164 are prompt-editing/reframing; parent 300 is divergent continuation with weak or unresolved semantic relation to its immediate parent response.
- [x] **OI-01c (archive portion):** Inspect the original v3 ZIP, member inventory, manifest/index correspondence, session IDs/counts, CRC, attachment references and payload members. 54 members; 51 indexed sessions; all index/session correspondences and graph invariants pass; no duplicate members, FILE fragments, explicit attachment paths or binary payload members. See [v3 archive audit](docs/investigations/2026-12-21-deepseek-v3-archive-audit-and-candidate-test-review.md).
- [x] **OI-01d (adapter boundary requirements):** Derive and record source-preservation, graph, fragment, attachment, error, compatibility and acceptance-corpus requirements from the actual archive. This is a requirements record, not an approved schema or implementation: [v3 source-adapter boundary requirements](docs/investigations/2026-12-21-deepseek-v3-source-adapter-boundary-requirements.md).
- [ ] **OI-01c (candidate portion; non-blocking):** Revisit candidate source/test review only if the projection pilot exposes a concrete requirement not covered by the existing adapter and acceptance suite. Do not delay the Docker Meta-stack projection for further candidate reconnaissance. The existing candidate review found pointer-fallback and cycle-cutting expectations that conflict with the preservation boundary; no candidate code or tests were executed. Classic export support remains out of scope.
- [x] **OI-01e:** Establish an isolated Python source package after repository-tree investigation; implement read-only v3 package reading and a separately callable graph/fragment reconstruction operation. See [adapter implementation and acceptance](docs/investigations/2026-12-21-deepseek-v3-adapter-implementation-and-acceptance.md).
- [x] **OI-01f:** Add synthetic malformed-archive/graph tests and a fixed external-archive acceptance test keyed by SHA-256. 28 tests pass on Python 3.13.5 with the real archive supplied.
- [x] **OI-01g:** Implement a portable, non-destructive source-bundle importer: exact source ZIP copy, ordered member inventory, separate derived structure, same-source idempotence, no-overwrite conflict, staging rollback and stale-stage recovery. See [adapter implementation and acceptance](docs/investigations/2026-12-21-deepseek-v3-adapter-implementation-and-acceptance.md).
- [x] **OI-01 projection contract:** Record a provisional, target-independent projection fidelity contract, keeping preservation, reconstruction and projection separate and distinguishing mechanical regeneration fidelity from reconstructive usefulness. See [projection fidelity contract](docs/investigations/2026-12-21-projection-fidelity-contract.md).
- [x] **OI-01 projection specimen selection:** Use the 858-message Docker Meta-stack session as the primary branching specimen (three branch points; 662 active-path and 196 off-path messages). Retain the 540-message session titled “Tree Reconstruction Lab” only as a secondary provider-export edge case for its INCOMPLETE record and two branch points; its topic and separate repository are out of scope. The corrected semantic classification is recorded in [specimen selection](docs/investigations/2026-12-21-deepseek-projection-specimen-selection.md).
- [x] **OI-01 adapter-output/locator schema inspection:** Inspect the committed `bundle.py` serializer and `reader.py` reconstruction fields. `structure.json` carries ordered message IDs and graph/path relations but not explicit per-message numeric array positions or per-message fragment locators; these are deterministically derivable from `source_message_order` and the preserved source member's ordered `messages[].fragments[]` arrays. The local projection draft's 13 messages/14 fragments, positions, ancestry, path indices and canonical fragment digests validate against the mounted source. The implemented `import_bundle()` and its real-archive test were inspected: the test creates, verifies and re-imports the three-file bundle inside `TemporaryDirectory`, so its output is transient and removed at test exit. No persisted bundle instance is evidenced by the available Library/session references. See [adapter output and locator inspection](docs/investigations/2026-12-21-deepseek-adapter-output-and-locator-inspection.md).
- [x] **OI-02 architecture clarification:** Relate Session Thread Mining, Cross-Terrain Structural Chunking, provider-native adapters, documentary reconstruction, preservation envelope, inquiry/context construction, projection and the DSH-free runtime without selecting a universal schema. See [source terrains, reconstruction methods and intermediary architecture](docs/investigations/2026-12-21-source-terrains-reconstruction-and-intermediary-architecture.md).
- [x] **OI-02 reconstruction plurality and lineage clarification:** Require multiple independently addressable reconstructions per source/revision and preserve source, reconstruction, observer interpretation, inquiry-context and projection revisions independently; supersession does not erase prior states.
- [x] **OI-02 initial comparative capability matrix:** Map the DeepSeek v3 adapter/archive and two independent Markdown perturbations; distinguish provider-native graph, derived reconstruction, source segmentation and uninspected terrains. The 540-message session titled “Tree Reconstruction Lab” is a structural edge-case only, not a separate project investigation. See [comparative capability matrix and reconstruction lineage](docs/investigations/2026-12-21-comparative-capability-matrix-and-reconstruction-lineage.md).
- [x] **OI-02 secondary session structural check:** Inspect the 540-message session only for provider-native message graph, branch alternatives, fragment order and INCOMPLETE handling. Its topical content and separate repository are out of scope.
- [x] **OI-02a:** Open parallel DSH-free runtime-boundary investigation; keep source-specific adapters distinct from the eventual cross-source runtime. See [DSH-free runtime boundary](docs/investigations/2026-12-21-dsh-free-runtime-boundary-and-source-adapter-separation.md).
- [x] **OI-02b:** Complete first DeepSeek v3 / Markdown source-terrain comparison using the existing revision-bound Markdown pilot specimen. Shared candidate capabilities and terrain-specific structures are recorded in [cross-source affordance comparison](docs/investigations/2026-12-21-cross-source-affordance-comparison-deepseek-v3-and-markdown.md).
- [ ] **OI-02:** After the OI-01 projection pilot, complete empirical comparison of both Markdown segmentation approaches, an actual scientific paper and an actual ChatGPT export when available; then derive/test the OE-owned DSH-free runtime from multiple terrains. Do not define a common interface or runtime before the matrix exposes recurring capabilities and counterexamples.
- [ ] **OI-06:** Use an actual structurally distinct source format for a second source-format pilot; a DeepSeek export may serve if its inspected structure supports it.

## Governance and unresolved work

- [ ] Confirm captured-source immutability rule with operator.
- [ ] Refine source identity/registry and mutation contract after that decision.
- [ ] Validate candidate interfaces and relationships.
- [ ] Establish evidence and reconstruction requirements for OE₂.
- [ ] Evaluate whether any candidate warrants a submodule.

## Current stopping point

The supplied DeepSeek v3 archive remains the fixed external acceptance fixture (SHA-256 `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df`). The standalone package under `implementations/deepseek-v3-adapter/` separates source reading from graph/fragment reconstruction and creates a portable bundle with exact `source.zip`, ordered `bundle.json` member inventory and derived `structure.json`. The adapter implementation-and-acceptance record reports 28 passing tests on Python 3.13.5 with the real archive supplied. This action did not rerun the suite. Tests cover source fidelity, graph reconstruction, exact member retrieval, bundle idempotence/no-overwrite, staging rollback and recovery. See the [implementation and acceptance record](docs/investigations/2026-12-21-deepseek-v3-adapter-implementation-and-acceptance.md).

No Markdown projection, attachment interpretation, multi-source registry or context runtime is implemented. Portable bundle idempotence and staging recovery are tested; projection-level idempotence and recovery remain open. The DSH-free runtime boundary is a parallel investigation; no general runtime or universal cross-source schema is selected. The next operation is to locate and inspect the already-created portable bundle read-only, verifying its actual `bundle.json` and `structure.json` bytes, manifest digests, ordered member inventory and source binding. The adapter serializer and source-relative locator derivation have been inspected; the local projection draft validates against the mounted source, but its provenance text needs refreshing. Do not regenerate or mutate the bundle, modify the adapter, or rerun its tests. After the existing bundle is verified, bind the projection/lineage sidecar to those observed identities, then continue deterministic regeneration, target idempotence, conflict and recovery checks. Assess reconstructive usefulness independently. Only after this pilot should OI-02 resume the two Markdown perturbations, a real scientific paper and a ChatGPT export when available. Derive shared capabilities and the DSH-free runtime boundary from that evidence, not from a separate project's subject matter.


The current architectural position and active/queued work are recorded in [the adaptive outstanding investigations register](docs/investigations/2026-12-17-outstanding-investigations.md). The register may be revised as prior investigations change the scope of later entries; superseded entries retain provenance and a link to their successor or disposition.

No software has been installed, no runtime integration or interoperability test has been performed, no interface contract has been approved and no submodule has been created. The new topology/context positions are architectural investigation requirements, not implemented behaviour.

See [the latest continuation trace](docs/continuation/2026-12-21-deepseek-import-scope-correction-and-projection-resumption.md).
