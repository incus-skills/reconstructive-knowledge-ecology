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
- [x] **OI-01c (branch portion):** Inspect every multi-child parent and its actual parent/child records in the 858-message specimen; classify all three observed branch points as prompt editing; derive the active path from `current_message_id`; verify graph integrity and preserve off-path alternatives.
- [ ] **OI-01c (archive portion):** Inspect original export ZIP members, attachment references, hashes, missing/duplicate/unreferenced payloads. Blocked because the ZIP is not present in the accessible Library; the supplied 858-message JSON has no FILE fragments or attachment references.
- [ ] **OI-01c (candidate portion):** Complete v3+ candidate source/test review. Initial source review of jingxuliao/deepseek-export-kit, selsie/DeepSeek-Chat-Archive-Migrator and AndVoido/dsh-deepseek-exporter is recorded. No candidate tests were run. Classic export support is explicitly out of scope.
- [ ] **OI-02:** Begin an OE-owned DSH-free project implementation; do not simply port or depend on dsh-obsidian-second-brain.
- [ ] **OI-06:** Use an actual structurally distinct source format for a second source-format pilot; a DeepSeek export may serve if its inspected structure supports it.
- [ ] Establish an initial test corpus and source-grounded acceptance cases for import and reconstruction.

## Governance and unresolved work

- [ ] Confirm captured-source immutability rule with operator.
- [ ] Refine source identity/registry and mutation contract after that decision.
- [ ] Validate candidate interfaces and relationships.
- [ ] Establish evidence and reconstruction requirements for OE₂.
- [ ] Evaluate whether any candidate warrants a submodule.

## Current stopping point

A real DeepSeek v3 export and three per-session Library specimens have been inspected. The 858-message specimen's three multi-child parents were all inspected; each has an ASSISTANT parent and only USER children, supporting prompt-editing classification. No regeneration branch was observed in this specimen. Following `current_message_id=858` yields 662 messages; 196 off-path alternatives remain connected to the root. There are no missing parents, duplicate IDs, cycles or disconnected records. The source array order remains separate from graph traversal order. The JSON contains no FILE fragments or attachment paths, but archive completeness cannot be established without the original ZIP. Initial candidate source reviews are recorded in [the 858-message reconstruction and implementation perturbation investigation](docs/investigations/2026-12-21-deepseek-858-branch-reconstruction-and-implementation-perturbations.md). No importer, runtime pilot or candidate tests have been run. Next: obtain the original ZIP and continue candidate test/source inspection.


The current architectural position and active/queued work are recorded in [the adaptive outstanding investigations register](docs/investigations/2026-12-17-outstanding-investigations.md). The register may be revised as prior investigations change the scope of later entries; superseded entries retain provenance and a link to their successor or disposition.

No software has been installed, no runtime integration or interoperability test has been performed, no interface contract has been approved and no submodule has been created. The new topology/context positions are architectural investigation requirements, not implemented behaviour.

See [the latest continuation trace](docs/continuation/2026-12-21-deepseek-v3-plus-scope-and-next-actions.md).