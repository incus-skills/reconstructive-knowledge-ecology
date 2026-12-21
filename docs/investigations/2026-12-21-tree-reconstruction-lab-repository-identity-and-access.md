# Tree Reconstruction Lab repository identity and access boundary

## Status

- **Investigation:** OI-02, cross-terrain architecture and OE-owned DSH-free runtime.
- **Status:** Repository identity recovered from the DeepSeek Tree Reconstruction Lab session; repository contents not yet accessible from this execution environment.
- **Purpose:** Separate the in-session reconstruction of Tree from the actual Tree Reconstruction Lab repository artefacts and from the DeepSeek provider-native message graph.
- **No repository files have been inspected or modified.** No current remote HEAD, branch history, file inventory or worktree status has been verified.

## 1. Repository identity recovered from the session

The 540-message DeepSeek session `Tree Reconstruction Lab` has ID:

`57fc2195-285e-47fa-8625-75f34431d72c`

The user supplied terminal output in message 501 showing:

```text
git remote add origin https://git.ring-zero.co.uk/operational-ecology/tree-reconstruction-lab.git
git push -u origin master
...
To https://git.ring-zero.co.uk/operational-ecology/tree-reconstruction-lab.git
 * [new branch] master -> master
branch 'master' set up to track 'origin/master'.
```

The same terminal output reports 132 Git objects transferred, 30 deltas and 188.54 KiB written. In message 503 the user confirms `master` as the positive branch choice and says the README Mermaid diagrams render; they also say `emit_*` is excluded and local PDFs are not intended for the repository.

This establishes the remote URL and that a push to `master` succeeded at that point in the session. It does **not** establish the current remote HEAD or the complete current repository contents.

Remote locator:

[Tree Reconstruction Lab — Forgejo](https://git.ring-zero.co.uk/operational-ecology/tree-reconstruction-lab)

Git URL:

`https://git.ring-zero.co.uk/operational-ecology/tree-reconstruction-lab.git`

## 2. Access attempts and limitation

The repository was not included as files in the DeepSeek export ZIP. The ZIP contains the conversation, source-message graph and textual Git-operation transcript, not the Tree Reconstruction Lab working tree or its Git object database.

This execution environment cannot currently access the Forgejo host:
- Browser retrieval of the repository and raw README paths returned an inaccessible-host error.
- Read-only `git ls-remote` against the HTTPS remote failed with DNS resolution error: `Could not resolve host: git.ring-zero.co.uk`.
- No Forgejo/Gitea connector action is available in the connected tool set.

This is an access limitation of the current environment. It does **not** establish that the repository is private, deleted, unavailable to the operator, or currently offline.

## 3. Distinguish the available evidence

Three related but non-identical evidence objects must remain separate.

### A. DeepSeek provider-native graph

The session JSON preserves the 540-message source graph, including:
- message IDs and parent relationships;
- two multi-child branch points (378 and 482);
- `current_message_id=542`;
- ordered typed fragments;
- message 250 with status `INCOMPLETE`.

This structure describes the conversation's provider-native history. It is not the Tree itself and is not the repository.

### B. In-session Tree reconstruction

The conversation preserves a developing reconstruction, with corrections and reorientation retained rather than flattened into one final statement. Selected points include:

- **Message 448:** an early formulation presents MFHIS as observer discipline, Tree as reconstructed instrument and OE as terrain. It describes the Tree as structural/topological grammar.
- **Message 449 (user correction):** separates OE as terrain, MFHIS as observational discipline and Tree as reconstructed instrument; distinguishes the polymetis/polymechanos/polytropos traversal grammar from the Tree itself.
- **Message 460:** describes Tree as a structural navigation discipline exposing adjacency, reachability and branching possibilities; its output is a navigable structural representation, and it must not be identified with the topology itself.
- **Message 540:** develops the recursive seed as a generative preservation object that reactivates a system under changed conditions, with seed/environment coupling and a declaration stack.
- **Message 542:** gives the session's later restatement: OE is the shared field; MFHIS is observational; Tree is structural navigation; Calendar is temporal availability; Tree × Calendar is conditioned structural re-entry; EOP is the programming context in which the disciplines operate.

Earlier formulations and later qualifications remain part of the in-session reconstruction history. Message 542 is a later restatement, not authority to erase the changes by which the position developed.

### C. Tree Reconstruction Lab repository artefacts

The remote repository is a separate source. Its README, Markdown files, Mermaid diagrams, methodology, experiments, provenance record, .gitignore and commit history must be inspected directly.

The session's transcript and directory/Git-operation references do not constitute those files. Do not reconstruct missing repository artefacts from the conversation's descriptions and then claim to have inspected them.

## 4. Related accessible reference — not a substitute

A separate public source is accessible in [incus-skills/MFHIS](https://github.com/incus-skills/MFHIS):

`MFHIS-perational-ecology-lab/MFHIS/tree-reconstruction/TRL-100_TREE_RECONSTRUCTION_DISCIPLINE.md`

- Current observed blob SHA: `9467d6f4aec4973cb4f9568ce3d550bda298204e`.
- Its concise definition describes Tree projections as traversal instruments, compression operators and observer aids—not ontology.
- It lists reconstruction, understanding and transition design as responsibilities.
- It states that Tree projections are observer-dependent, terrain-dependent, revisable and multiple.

This is an accessible methodological reference in the MFHIS repository. It is **not** the separate `operational-ecology/tree-reconstruction-lab` repository and cannot stand in for its implementation artefacts or history.

## 5. Acquisition needed to continue

The next step requires the actual Tree Reconstruction Lab repository snapshot. A Git bundle is preferred because this investigation concerns reconstruction lineage and the bundle preserves reachable commits and refs:

```bash
git bundle create tree-reconstruction-lab.bundle --all
```

Upload that bundle to the Library or conversation. If the repository has relevant uncommitted changes, include a separate working-tree snapshot because `git bundle` does not include uncommitted files.

A source ZIP without `.git` is sufficient for a current file inventory, but not for reconstructing commit history, branches or file-level revision lineage.

## 6. Inspection sequence once available

1. Establish bundle/archive integrity and inventory refs, commits and paths.
2. Inspect root README and its two Mermaid diagrams; preserve canonical Mermaid source.
3. Inspect `tree_reconstruction_lab/`, `docs/provenance/`, methodology, experiments, diagrams and any intended-structure references.
4. Reconstruct file and commit lineage, including the cleanup/removal operations mentioned in the conversation. Distinguish historical files from current tree.
5. Compare repository artefacts with the in-session reconstruction, retaining mismatches, corrections and unresolved differences.
6. Compare both separately with the DeepSeek provider-native graph. Do not treat repository structure, analytical Tree representation and conversation topology as equivalent graphs.
7. Update the empirical capability matrix with source references and evidence classes. Do not derive a universal schema or runtime interface from this one lab.

## Non-decisions

- No claim that the current Forgejo repository has been inspected.
- No assertion about its current HEAD, branch protection, visibility, completeness or uncommitted state.
- No assumption that the repository README's diagrams are canonical representations of all in-session Tree concepts.
- No merging of the in-session reconstruction, MFHIS discipline reference and actual lab repository into one reconstruction.
