# TCR-05 — point-in-time context selection and budget/omission exercise

**Date:** 2026-12-22  
**Branch:** investigation/candidate-affordance-reconnaissance  
**Starting HEAD:** 472d5a84e514685bbf0cc22f34139ce6112c2af1

## Task and reconstructive sufficiency target

Task: assess whether the existing Forgejo stack should be registered in Komodo as “Files on Server” or “Git Repo”, using the information available when the user asked the question at message 483 and evaluating the response at message 484.

This is a point-in-time reconstruction. Message 483 is the task seed. The context cutoff is message 484, the first response to that seed. Later messages must not silently leak into the decision-time context.

Two sufficiency levels are distinguished:

1. **Intent reconstruction:** recover the user's stated deployment direction and relevant antecedent discussion.
2. **Response assessment:** additionally recover the search payload and answer at 484, so the answer can be checked against the preceding context.

Neither level establishes the actual current filesystem state or live Komodo configuration.

## Source identity and operation trace

- Source: Docker Meta-stack session fd900b12-c0ae-4bd4-9155-cdc3fb1faa08
- Exact source file: chat_sessions/fd900b12-c0ae-4bd4-9155-cdc3fb1faa08.json
- Size: 3,045,152 bytes
- SHA-256: 94b453b2c754c204ad3cb634939dac161d18c3af04451d67af6fe71dff96fc09
- Message count: 858
- Current message: 858
- Active path: 662 messages, derived by following source-native parent links from the current message.
- Retrieval query: “Komodo Files on Server versus Git Repo existing Forgejo repository Clone Path stack deployment”
- Search surface: conversation and Library; source result version: 1.
- Search top_k perturbations: 3, 10 and 20.

The top_k runs returned 3, 10 and 20 search result snippets respectively, containing approximately 1,041, 2,992 and 5,690 whitespace-delimited words across snippets. The results included overlapping content and later messages (including 533–536 and 485–486). These are retrieval-result volumes, not unique context sizes, and top_k is not a context-window budget. Increasing it did not itself establish sufficiency; it widened retrieval and exposed temporal leakage that selection must handle.

## Explicit selection policy

The controlled context assembly was performed against the exact source record, rather than treating search ranking as the selection policy.

- Preserve the task seed (483) unconditionally.
- Include the complete direct antecedent chain (479–482) as one atomic group, retaining its source-native sequence.
- Include the earlier source-authority context (447 plus a bounded excerpt from 474) as one group. Message 447 is the user's report that the remote Forgejo repository exists and has an initial commit. The 474 excerpt supplies the Git-oriented stack-registration plan, Forgejo repository URL and stated prerequisites. The excerpt is limited to source lines 1–17 and 47–57; credential and unrelated stack configuration material is not carried forward.
- Include message 484's TOOL_SEARCH and RESPONSE fragments together as one group when the task is to assess the response, not merely reconstruct user intent.
- Preserve parent locators separately from selected content. In particular, 483 retains source-native parent 300; 479–482 remain their own chain; 474's parent is 473; and 447's parent is 446.
- Use a point-in-time cutoff at 484. Later messages 485–486 and 533–536, which search surfaced, are excluded from this decision-time reconstruction. They may support a separate retrospective task, but not be silently imported as if they were available when 483 was asked.
- Exclude messages 475–478 from this bounded task context. They concern intervening setup/credential material, not the source-mode distinction. Their exclusion is disclosed, not treated as source absence.

Selection is group-atomic: a group is included only if the remaining budget can contain it in full. The priority order is seed, direct antecedent, prior source-authority context, then response/evidence. This is a declared policy for this task, not a universal selection algorithm.

## Controlled budget sweep

Word counts use whitespace-delimited words in the selected text representation. For fragment 484/0, the canonical compact JSON representation is counted so that queries and search-result objects are included. This is a reproducible coarse budget unit, not a claim of exact model-token accounting.

| Budget | Selected groups | Selected words | Omitted groups | Sufficiency result |
|---:|---|---:|---|---|
| 100 | Seed 483 | 14 | Antecedent, source-authority context, response/evidence | Insufficient. The question is present but its deployment context is absent. |
| 1,200 | Seed + antecedent 479–482 | 1,132 | Source-authority context, response/evidence | Insufficient for a grounded source-of-truth decision. The Git Repo workflow is visible, but the prior repository state and answer evidence are absent. |
| 1,400 | Seed + antecedent + source-authority context | 1,275 | Response/evidence 484 | Sufficient to reconstruct the user's Git-oriented intent and prior remote-repository report; insufficient to assess the subsequent answer or its search evidence. |
| 2,300 | All four groups | 2,231 | No load-bearing group omitted within this defined task | Sufficient for conversation-level assessment of response 484 against the recovered context. Not sufficient to establish live filesystem or Komodo state. |

The atomic selection groups contain:

| Group | Source items | Words |
|---|---|---:|
| Seed | 483/0 | 14 |
| Direct antecedent | 479/0, 480/0, 481/0, 482/0 | 1,118 |
| Prior source-authority context | 447/0; excerpt of 474/0 (lines 1–17 and 47–57) | 143 |
| Response/evidence | 484/0 TOOL_SEARCH; 484/1 RESPONSE | 956 |
| **Total** | | **2,231** |

The 2,300-word selection retains all task-load-bearing groups while leaving 69 words of unused budget because the policy does not truncate a group silently. The 100/1,200/1,400 runs are deliberate constrained perturbations, not failed attempts to fill the budget.

## Locator and lineage manifest

The following source-native locators and fragment digests were checked against the pinned source record:

| Message/fragment | Source array index | Parent ID | Active path? | Fragment SHA-256 |
|---|---:|---:|---|---|
| 447/0 | 446 | 446 | No | e671af307cf3d214682e1de9d58d2a093fc848a594e919a91a9ed0ab53a086b1 |
| 474/0 | 473 | 473 | No | 9dedd548451db17d5bb8142bc8f2c03c0c5f9d9e55bfb41a41cb47b1bcfc7c75 |
| 479/0 | 478 | 478 | No | 3ddda7f6cba826138db669e36f78318093120fe22c1875769cf583e1c018ba5b |
| 480/0 | 479 | 479 | No | e5b12a456b0daa73cb045684658ff047921013865fc812bc3eebd0da6b3a951b |
| 481/0 | 480 | 480 | No | 5c71c1a5155afea9c8e2cb7d7672ac980bf6e4c7cb0ac69e52d10b56c5fc16e8 |
| 482/0 | 481 | 481 | No | a944fa07e853118455033b7698ea6b7873cd51c1c0a7f1a113d8dc40eaa54d32 |
| 483/0 | 482 | 300 | Yes | cef9bde3a7696d3b27e16062768bef0c6fc7a6a321c2a9764a8eec146d12c90c |
| 484/0 | 483 | 483 | Yes | 1ae8918b37b92a1f24e2ffbfee40de5b431e087e899741dea32c2005b44c8a16 |
| 484/1 | 483 | 483 | Yes | 7d5261464aa279fa748bf80e13a19b1101eef95286590002678f1ee6ce276f23 |

The 474 excerpt has its own SHA-256: dd899de9fb18ef240d449057402c111481f5ea3cad6a6b64c6357adf89116733. Its source fragment digest remains the digest in the table; the excerpt digest identifies the selected projection, not a replacement source fragment.

## Reconstructed result and unresolved state

The 2,300-word context makes the following conversation-level assessment possible:

- The user had reported that the remote Forgejo repository existed and had an initial commit (447).
- The preceding stack-registration plan described the infrastructure stacks as under version control and specified the Forgejo Git URL (bounded excerpt of 474).
- The off-active-path antecedent chain 479–482 discussed adding the running stack as a Git Repo and the Clone Path field.
- Message 483 asks whether the “Files on Server” method is being used.
- Message 484 recommends Files on Server on the basis that compose files exist locally, while its own distinction says Git Repo is for files stored and versioned in a remote repository. It does not reconcile the prior Git-oriented plan and remote repository report.

Therefore the response at 484 is not adequately grounded by the context it appears to use. The conditional choice remains: Git Repo if the remote Forgejo repository is intended to be the deployment source of truth; Files on Server if the local server directory is intentionally authoritative and Git is managed through a separate sync arrangement. Local file presence alone does not decide this.

The assembled context does not establish whether the local directory contains a .git working tree, whether Komodo's configured stack mode was later changed, which exact Komodo version was in use, or which directory was authoritative at deployment time. These remain unknown, not omitted facts that may be inferred from the conversation.

## Omission and provenance report

| Item | Status | Reason / route |
|---|---|---|
| Source parent 300 and its locator | Retained as lineage; content not selected | Its APT-installation response is not load-bearing for the Komodo stack-source decision. Retrieve 300 separately if the inquiry returns to that branch. |
| Messages 475–478 | Not selected | Intervening credential/setup material is not needed for this task. Retrieve if private-repository authentication or deployment credentials become part of the task. |
| Message 448 | Not selected | Assistant elaboration after the user's report at 447; the user-originated report is retained and the assistant repetition is not needed for this bounded decision. |
| 474 content outside lines 1–17 and 47–57 | Not selected | Other stack settings, environment variables and operational details are outside the source-mode question; sensitive/credential-related material is not copied into this context. |
| Messages 485–486 and 533–536 | Excluded by temporal cutoff | Later trajectory; may be retrieved for a separate retrospective task but cannot be treated as available at message 483. |
| Actual local .git state and live Komodo configuration | Unknown / not acquired | Not established by these conversation records. Requires a separate observation of the host/Komodo state; do not infer from search snippets. |
| Exact Komodo version-matched source-mode semantics | Not verified here | Message 484 contains search results, but the conversation evidence does not establish a version-pinned authoritative documentation check. |

The report distinguishes “not selected” from “unknown/not acquired”. A source locator is retained for excluded ancestry where relevant; omission from this context does not imply absence from the source.

## TCR-05 disposition

**Partial pass for this bounded manual context-construction exercise.**

Demonstrated:

- explicit task and temporal boundary;
- deterministic, group-atomic selection at four declared budgets;
- reproducible word counts and source/fragment locators;
- separate source-native and observer-assessed relationships;
- explicit omission reasons and retrieval routes;
- sufficiency differentiated by task purpose and budget;
- disclosure of unresolved facts that the source does not establish.

Not demonstrated:

- execution by a repository-integrated context-construction component;
- exact model-token budgeting or model-specific truncation behaviour;
- machine-enforced policy or independently rerun selection by a second implementation;
- generality across other tasks or source terrains.

This does not close the TCR-05 implementation gap. It closes a narrower evidential question: a deterministic, explicit manual selection policy can produce a task-sufficient conversation-level assessment at 2,300 whitespace-delimited words, while constrained budgets expose precisely which load-bearing groups are lost.

## Next movement

1. Keep TCR-05's manual result separate from implementation conformance.
2. Use the omission table as the acceptance oracle for a future candidate context-construction capability; do not assume Files search itself provides this.
3. Keep post-484 trajectory retrieval as a separate retrospective context, not a silent expansion of the decision-time snapshot.
4. OI-02 still requires a materially different source terrain. No cross-terrain guarantee is inferred from this single DeepSeek session.
5. Do not modify the completed DeepSeek adapter or the original source specimen.


## Deterministic repeat check — 2026-12-22

The selection procedure was executed twice from the same materialized source bytes, with the same atomic groups, word-count function and budget order. The two generated manifests and assembled context hashes were identical.

| Budget | Context SHA-256 | Selection-manifest SHA-256 |
|---:|---|---|
| 100 | 4c3e909354e38573d8df1c89fd0e5ff561585febc144d0c201ba28b14db0d5af | 92f8d607bce4de54934d2952d77dd712029b40ee1e9fcfd4b2b99f3e29d4b99d |
| 1,200 | e101d15bbb2f0a64815dbaa35036866369f1b458eaaf5be0be062d78011aff0a | cc442720f0ebd57b8fa9901d36579e78b28de4651a523fa4a939cddc30a842f8 |
| 1,400 | a6785c91437108bb64ba40f6f18d701e87965bc22e93866a091aa669c7ba793a | 6492df0f3d0986af59c3fb522d2f25726f6d1a3e78d7ebfc8d72bb3550c71964 |
| 2,300 | c793e81057ea9f2716b84b8a7ac871b701301de224d434b1966f69ffe33febb1 | 48c99b6528a955ec04c678e5e129368e9cbcf5361f8cf06e7498deb5fe568697 |

This establishes deterministic repeatability for this consumer-side procedure and source revision. It is not an independent implementation comparison, a repository-integrated component test, or proof that the selection policy is semantically correct for other tasks.
