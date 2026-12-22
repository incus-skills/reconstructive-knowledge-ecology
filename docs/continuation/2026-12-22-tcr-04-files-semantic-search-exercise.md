# TCR-04 — lateral task-context discovery using Files semantic search

**Date:** 2026-12-22  
**Repository branch:** investigation/candidate-affordance-reconnaissance  
**Starting HEAD:** 49e4f63c3742148a882ee2ed6319224591dca964

## Question and bounded task

Can an available retrieval capability, starting from the task expressed in source message 483, discover the relevant Komodo antecedent trajectory in messages 479–482, without rewriting source-native parentage?

Task seed: message 483 asks whether the existing Forgejo stack should use Komodo's “Files on Server” stack method. The source-native parent remains message 300. The target antecedent 479–482 is a separate source-native chain and is not an ancestor of 483.

## Candidate and method

The available ChatGPT Files semantic-search capability was exercised against the exact original session JSON in the current conversation/Library scope. This is a real invocation of an available retrieval capability, not a simulated search API, repository implementation, or newly installed plugin.

Two task-seeded queries were issued:

1. Komodo Files on Server versus Git Repo existing Forgejo repository Clone Path stack deployment
2. messages about adding existing stack to Komodo, Git Repo stack, Clone Path, Files on Server

A second retrieval pass tested the earlier repository/source-of-truth context:

1. Forgejo infrastructure repository stack version control Komodo, using the exact repository URL as a query term
2. Komodo Git Repo Clone Path existing local repository Forgejo remote source of truth Files on Server

Search was scoped to conversation and Library surfaces, with top_k 10. Both passes returned the original file fd900b12-c0ae-4bd4-9155-cdc3fb1faa08.json, 3,045,152 bytes, in the conversation surface. Search results exposed file identity/version metadata and citation refs; snippets included source message IDs and content where present.

## Observed retrieval

The first pass returned:

- content from the 479–482 trajectory about adding the existing stack to Komodo, Git Repo registration and Clone Path;
- message 483, the task seed;
- message 484, its response and search results;
- later related material, including a subsequent recommendation to keep Files on Server and use a Git sync.

The second pass recovered:

- message 474, which states that infrastructure stacks are under version control and identifies the Forgejo repository https://git.ring-zero.co.uk/infra/forgejo;
- messages 447–448, which report that the remote Forgejo repository exists, is populated with an initial commit, and is under version control;
- additional repository setup and Git-submodule context.

The retrieval therefore found both the immediate lateral antecedent and earlier repository/source-of-truth context. It also surfaced later and potentially contradictory recommendations. That is useful retrieval, not an instruction to select the highest-ranked or latest snippet as authoritative.

## Relationship assessment

The source-native structure is unchanged:

- 479 → 480 → 481 → 482 is a source-native parent-child chain.
- 483 has source-native parent 300, not 482.
- 474 is in a separate earlier chain (its parent is 473).

The relation between 479–482 and 483 is **observer-assessed topical/task continuity**. The relation between 474 and the later Komodo decision is also an observer-assessed task-context relation. Neither should be promoted to source-native ancestry.

The retrieved context materially changes assessment of message 484. Its “Files on Server” recommendation relies on the local presence of compose files but does not reconcile the already-existing Forgejo repository and the immediately preceding Git Repo/Clone Path discussion. A conditional distinction is warranted:

- Git Repo is indicated if the remote Forgejo repository is intended to be the deployment source of truth.
- Files on Server remains possible if the local server directory is deliberately authoritative.
- Local file presence alone does not decide the question.

This assessment is an observer interpretation of retrieved conversation evidence, not a source-native result-to-claim link or proof of the actual deployment configuration.

## TCR-04 assessment

**Result: partial operational success for lateral discovery and retrieval; not full conformance.**

What this invocation demonstrates:

- A task-seeded semantic retrieval capability can discover relevant material outside the seed's source-native ancestry.
- It can recover snippets from the 479–482 trajectory and the earlier repository context at 474/447–448.
- It returns source-file identity and citation references that permit the retrieved material to be traced back to the source file.
- The task seed and query text provide an operation-level account of why the retrieval was initiated.

What it does not demonstrate:

- A first-class, typed relationship record distinguishing source-native from observer-assessed relations.
- A complete and guaranteed message/fragment locator for every returned snippet in a uniform structured form.
- A reproducible, version-pinned retrieval contract or conformance oracle across implementations.
- Explicit observer identity/position, uncertainty, selection rationale, or claim-level evidence attribution as structured output.
- Task-budgeted context construction, omission reporting, or sufficiency assessment (TCR-05).

The search result itself does not certify semantic continuity. The observer must assess relevance and record the relation's origin and basis. Search ranking is not a truth, quality, or authority score.

## Contract implications — provisional

This experiment supports a narrow candidate affordance: task-seeded retrieval over a preserved source can discover candidate context outside source-native ancestry. If this capability is later expressed as a contract, its guarantees must be tested rather than inferred from this single invocation. At minimum, the contract would need to distinguish:

- source identity and revision;
- query/task provenance and retrieval parameters;
- returned source locators and snippet/content completeness;
- ranking metadata from evidential authority;
- observer-assessed relevance from source-native relationships;
- unresolved, omitted and inaccessible context.

No API, universal schema, component boundary or runtime is proposed here. Files semantic search is an available product capability used for this experiment, not evidence that the repository already contains a substitutable retrieval component.

## Next movement

1. Preserve this partial TCR-04 result as a candidate-capability observation.
2. Do not mark TCR-04 fully passed until the relationship-origin, locator/completeness and provenance requirements have an explicit acceptance test.
3. Keep TCR-05 separate: no controlled context-budget sweep or reproducible omission report was performed.
4. Seek a second materially distinct source terrain for OI-02; this single JSON session does not establish cross-terrain generality.
5. Do not change the source specimen, DeepSeek adapter, or unrelated repositories.
