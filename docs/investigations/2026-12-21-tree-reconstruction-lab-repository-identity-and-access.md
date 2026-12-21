# Tree Reconstruction Lab repository identity and access boundary

## Status

- **Investigation:** OI-02, cross-terrain architecture and OE-owned DSH-free runtime.
- **Status:** Historical repository snapshot inspected and matched by commit identity to the session's recorded Forgejo origin/master state; current live Forgejo HEAD and uncommitted worktree remain unverified.
- **Purpose:** Separate the in-session reconstruction of Tree from the actual Tree Reconstruction Lab repository artefacts and from the DeepSeek provider-native message graph.
- A matching GitHub-hosted snapshot has now been inspected. No repository files were modified. The live Forgejo HEAD after the recorded snapshot and any uncommitted worktree remain unverified.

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

This is an access limitation of the current environment. It does **not** establish that the Forgejo repository is private, deleted, unavailable to the operator, or currently offline.

### Accessible GitHub snapshot and historical commit match

The private GitHub repository `incus-skills/tree-reconstruction-lab`, branch `master`, was located and inspected. Its HEAD is `75706b27722f2e87af18d39c3687327030c01e6`. The DeepSeek session's message 509 records `75706b2 (HEAD -> master, origin/master)` and the same seven-commit history. Message 501 records that `origin` had been set to the Forgejo URL above. The GitHub snapshot therefore matches the exact commit state recorded as the historical Forgejo-tracking branch at 2026-10-08 11:50 UTC. This is a commit-identity match, not proof that GitHub is a live mirror or that Forgejo still has this HEAD.

The inspected tree has 94 entries: 81 blobs (80 Markdown files and one `.gitignore`) and 13 tree entries. The root tree SHA is `f060af818a85baaea2089dfd56c478874affcb2c`. The seven-commit history and selected document identities/findings are recorded in [the repository snapshot inspection](2026-12-21-tree-reconstruction-lab-repository-snapshot-inspection.md).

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

## 5. Remaining acquisition boundary

The historical snapshot required for the first repository comparison is now available through the GitHub copy and matches the session's recorded Forgejo-tracking commit. A Git bundle is no longer required to inspect that historical state.

A Git bundle or current repository snapshot is still required to establish:
- the live Forgejo HEAD after the recorded 2026-10-08 state;
- any later branches/tags or commits not present in the matching GitHub copy;
- uncommitted working-tree changes;
- whether the local repository contains material not pushed to either remote.

If those later states matter, obtain them separately; do not infer them from the historical snapshot.

## 6. Inspection sequence and findings

The historical snapshot inspection is recorded in [Tree Reconstruction Lab repository snapshot inspection](2026-12-21-tree-reconstruction-lab-repository-snapshot-inspection.md). The targeted inspection covered the root/lab READMEs, tree inventory and commit history, provenance, baseline and layered terrains, Tree diagrams/topology/ecology/layers, methodology, experiments, ingresses, references and the single observer log.

The key comparison findings are:

1. Tree of Life source artifact, operational Tree candidate graphs and the later Tree navigation discipline are distinct.
2. The repository contains 10-node/22-edge, 11-node/22-channel and 14-state/24-link models; their relationship is unresolved.
3. Traversal is contested: one document prescribes routes, another prohibits prescribed sequence, and the TOL alignment dialogue says traversal may be an observer projection pending observed failures.
4. The generative-seed model and observer-dependent seed/environment partition are present; the later recursive declaration stack is in the conversation but not in a later repository commit.
5. Historical overlays are preserved as semantic compression layers; the user's later superposition correction and operational-language layer must remain traceable.
6. “Completed/confirmed” experiment labels are not backed by sufficient source locators or preserved test records in the snapshot.
7. The repository snapshot's last commit predates later in-session formulations at messages 540 and 542.

This was a targeted content inspection backed by a complete tree inventory, not a line-by-line review of all 80 Markdown files. No repository files were modified.

## Non-decisions

- No claim that the current live Forgejo HEAD has been inspected.
- No claim about uncommitted local changes or other refs.
- No assertion that the GitHub copy is a live mirror; only its exact match to the historical commit recorded as `origin/master` is established.
- No assumption that repository diagrams are canonical representations of all in-session Tree concepts.
- No merging of the provider-native conversation graph, in-session reconstruction, Tree of Life baseline, operational candidate graphs, MFHIS discipline reference and repository corpus into one reconstruction.
