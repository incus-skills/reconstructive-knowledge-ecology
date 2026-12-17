# Alternative knowledge-ecology approaches as interface-design perturbations

**Date:** 2026-12-17  
**Investigation status:** preliminary documentary reconnaissance; no candidate selected  
**Repository branch observed:** `investigation/candidate-affordance-reconnaissance`  
**Branch head at ingress:** `b2cfa9d52f9bbe22fbedc15a71fc41ca3fab706b`

## Purpose and observer position

The user corrected the scope of candidate investigation: component affordances are a substrate for designing and operating the informational OE, not a mandate to adopt a graph/node representation or the default LLM-Wiki pattern.

This investigation therefore treats existing projects, architectures and skills as **design perturbations**. Their value includes:
- direct component affordances and operational mechanisms;
- the interfaces and relationships those mechanisms require;
- responsibilities, authority boundaries and contracts made explicit or left implicit;
- alternative ways to compose capabilities across components;
- tensions, failure modes and omissions that can inform this OE's design.

A candidate's own ontology, terminology, vault schema or product boundary is not imported as canonical. The design remains in OE₁ interfaces, relationships and contracts; OE₂ remains the information ecology arising through OE₁'s operation.

## Search and inspection scope

A GitHub repository search was performed for `llm-wiki obsidian hermes`. It returned a broad set of related repositories, skills and ports. This is a purposive first sample, not an exhaustive survey or ranking.

The following source material was inspected:

1. **r0b0tlab — LLM Wiki Brain**
   - [Architecture](https://github.com/r0b0tlab/llm-wiki_obsidian_hermes_r0b0tlabbra1n/blob/master/docs/architecture.md)
   - [README](https://github.com/r0b0tlab/llm-wiki_obsidian_hermes_r0b0tlabbra1n/blob/master/README.md)
   - Documentary description of raw evidence, compiled Markdown, rebuildable indexes and agent integration.

2. **AgriciDaniel — claude-obsidian**
   - [README](https://github.com/AgriciDaniel/claude-obsidian/blob/main/README.md)
   - [Operation transaction contract](https://github.com/AgriciDaniel/claude-obsidian/blob/main/skills/wiki/references/operation-transactions.md)
   - [Evidence and provenance contract](https://github.com/AgriciDaniel/claude-obsidian/blob/main/skills/wiki/references/provenance.md)
   - [Ingest skill](https://github.com/AgriciDaniel/claude-obsidian/blob/main/skills/wiki-ingest/SKILL.md)
   - Documentary description of read-only specialist agents, a single transaction core, hash preconditions, recoverable writes, source/claim ledgers and consent-bounded acquisition.

3. **learning-kai — claude-obsidian-hermes**
   - [README](https://github.com/learning-kai/claude-obsidian-hermes/blob/master/README.md)
   - [Scope](https://github.com/learning-kai/claude-obsidian-hermes/blob/master/docs/scope.md)
   - [Gap matrix](https://github.com/learning-kai/claude-obsidian-hermes/blob/master/docs/GAP-MATRIX.md)
   - Explicitly describes itself as a Hermes-native port of claude-obsidian, with adapted skills, a `co` CLI, BM25 retrieval and a vault template. It is a derivative/adaptation, not an independent origin for every shared pattern.

4. **hlonety — llm-wiki-obsidian-skill**
   - [Skill](https://github.com/hlonety/llm-wiki-obsidian-skill/blob/main/SKILL.md)
   - Agent-neutral skill contract with raw/wiki/behaviour-contract separation, source hashes and dependency manifests, explicit confidence and update gates, and optional Obsidian adapters.

5. **GongYuanCaiJi — dsh-obsidian-second-brain**
   - [Skill](https://github.com/GongYuanCaiJi/dsh-obsidian-second-brain/blob/main/SKILL.md)
   - Describes direct filesystem operation as the default and an optional MCP server for other clients including Hermes; also describes session hooks, cross-note propagation and bi-temporal fact timelines.

6. **tquoc229 — ace-wiki**
   - [Skill](https://github.com/tquoc229/ace-wiki/blob/main/SKILL.md)
   - [Ingest workflow](https://github.com/tquoc229/ace-wiki/blob/main/references/commands/ingest.md)
   - [Lint workflow](https://github.com/tquoc229/ace-wiki/blob/main/references/commands/lint.md)
   - Agent-neutral abstract capabilities, a raw/wiki/agent-contract separation, structured ingestion, and an explicit boundary between countable scripted checks and agent judgment.

This is documentary inspection of selected repository files. It does not establish that every advertised capability works in a live installation. No candidate was installed, executed, tested, or integrated in this investigation.

## Reconstructed design contributions

### 1. Multiple representation layers need distinct authority and lifecycle

The r0b0tlab architecture separates:
- raw evidence;
- compiled Markdown knowledge;
- rebuildable search, graph, backlink and hash indexes;
- agent-facing integration surfaces.

Its graph is a derived index, not the whole architecture. Its FTS5/BM25 retrieval, weighted ranking, bounded context packet, drift check and retrieval evaluation are separate capabilities. This is a useful counterexample to treating graph/node as the default or sufficient representation.

The claude-obsidian and ace-wiki materials also separate captured source material, agent-maintained knowledge and local behaviour/authority rules. They differ in schema and operational details, so the common pattern is a candidate relationship, not proof of one canonical three-layer ontology.

**Interface questions exposed**
- Which representation is authoritative for a given purpose?
- Which representations are derived, disposable, rebuildable or reviewable?
- How is a derived representation tied to the exact source revision and transformation?
- What is the lifecycle of an index, cache, summary, graph, claim record or context projection?
- How are human corrections distinguished from generated synthesis?

### 2. Mutation can be mediated by a transaction boundary

claude-obsidian documents a particularly explicit write architecture:
- specialist agents read and draft without mutating shared vault state;
- an orchestrator constructs one transaction bundle;
- expected SHA-256 values act as preconditions;
- the transaction is inspected and approved before apply;
- the transaction core applies a coupled set of writes and keeps recovery journals;
- operation types constrain which paths and managed records may be changed;
- Git checkpointing is a separate explicit action.

This exposes a possible separation between analytical work and mutation authority. It also provides an optimistic-concurrency mechanism for detecting intervening edits rather than silently overwriting them.

The design contribution is not “use this transaction engine”. It is the explicit relationship among proposal, validation, approval, mutation, conflict detection and recovery.

**Interface questions exposed**
- Which actors may propose, approve, apply, reverse or recover a change?
- Are writes atomic at a logical-operation boundary?
- How are concurrent human edits detected?
- Which writes must be coupled to keep indexes, ledgers and navigation consistent?
- Which operations require explicit approval, and what exactly is approved?
- How are idempotency, retry and partial-failure semantics expressed?

### 3. Provenance may require several linked records, not one overloaded metadata object

claude-obsidian distinguishes:
- a legacy ingestion manifest;
- a source ledger for stable source identity, authority, hash, freshness, review state and linked pages;
- a claim ledger for falsifiable claims, support, contradictions, confidence, risk and review state.

Its ingest skill also distinguishes source capture, extraction, claim assessment, synthesis and canonical page updates. It makes capture maturity adapter-dependent and explicitly records unsupported extraction rather than implying that a PDF, image, audio or other binary source has been read when it has not.

This offers a useful challenge to any design that collapses source identity, evidence location, claim status and knowledge-page dependencies into a single record.

**Interface questions exposed**
- Which provenance relations belong to source identity, acquisition event, evidence segment, claim, reconstruction and synthesis?
- Which authority and review states apply to which object?
- How are independence and contradiction represented?
- How are partial capture and unsupported extraction communicated downstream?
- How can one claim link to multiple evidence segments and transformations without losing source lineage?

### 4. Agent skills can be adapters over abstract capabilities

ace-wiki defines abstract FETCH, READ, WRITE, EDIT, SEARCH and EXEC capabilities, then maps them to different host runtimes. hlonety similarly targets multiple agent environments and treats Obsidian-specific tools as optional adapters. The Hermes port of claude-obsidian demonstrates a concrete runtime adaptation, retaining a CLI and skill surface while replacing host-specific integration.

This suggests that a skill is not necessarily a component boundary. It may instead be an operational contract or adapter that maps a capability interface onto a particular host.

**Interface questions exposed**
- What is the smallest stable capability contract independent of any one agent runtime?
- Which capabilities are mandatory and which are optional accelerators?
- How does an adapter declare unavailable operations and degraded behaviour?
- How are permissions and provenance preserved across runtime-specific tools?
- When does an adapter have an independent lifecycle that could justify a separate component or repository?

### 5. Retrieval, evaluation and maintenance are separate operational concerns

Across the inspected approaches, distinct mechanisms appear for:
- lexical retrieval (FTS5/BM25);
- optional reranking or vector retrieval;
- tier/confidence/status/recency weighting;
- bounded context assembly;
- retrieval evaluation against gold queries;
- link/index linting;
- source drift detection;
- contradiction and staleness review;
- gap discovery and research workflows.

These should not be collapsed into a generic “search” or “graph” function. They have different inputs, quality criteria, failure modes and authority.

**Interface questions exposed**
- Does retrieval return evidence, knowledge pages, candidate context or a mixture?
- How is relevance distinguished from authority, confidence, freshness and task sufficiency?
- What is the contract for context budgets and omission reporting?
- Which quality properties are mechanically testable, and which require judgment?
- How are evaluation results connected to changes in retrieval configuration or source processing?

### 6. Automation and propagation create authority and scope risks

The dsh second-brain and other wiki approaches describe self-updating pages, propagation across linked notes, scheduled maintenance and automatic reconciliation. These may reduce orphaning and stale references, but they also create risks:
- one interpretation can propagate across many records;
- a local update may have wider effects than the initiating operation;
- automatic contradiction resolution can erase disagreement if not carefully constrained;
- agent convenience can displace human editorial authority;
- scheduled operations can mutate knowledge without a contemporaneous review.

claude-obsidian's bounded transactions and approval gates offer a contrasting mechanism. Neither pattern should be adopted wholesale.

**Interface questions exposed**
- Which propagation is mechanical, and which requires interpretive judgment?
- What is the scope preview before a multi-page update?
- How are contradictions retained rather than silently resolved?
- What is the difference between automatic maintenance and knowledge-authoring authority?
- How are scheduled operations constrained, audited and reversed?

## Cross-approach tensions to preserve

| Tension | Why it matters to this OE |
|---|---|
| Immutable raw evidence vs mutable vault files | Source custody and editorial authority are not the same as a storage default. |
| Graph as navigation vs graph as ontology | A graph index may be useful without defining the informational OE's structure. |
| Agent autonomy vs transaction approval | Analytical delegation need not confer mutation authority. |
| Propagation vs bounded change | Cross-page consistency can conflict with locality, reviewability and preservation of disagreement. |
| Human-facing vault vs agent-facing context | A representation useful for browsing may not be sufficient for inference, and vice versa. |
| Portable skill vs runtime-specific adapter | Reusable behaviour and host integration have different boundaries. |
| Mechanical validation vs interpretive assessment | Passing a schema/lint check does not establish reconstructive adequacy. |
| Retrieval relevance vs evidential authority | A highly ranked result is not necessarily authoritative, current or sufficient. |

## Provisional implications for OE₁ interfaces

The inspected approaches suggest investigating, without yet adopting, separate interface boundaries for:

1. **Acquisition and custody** — source identity, capture event, byte/revision identity, permissions and retention.
2. **Representation adaptation** — mapping source-native structures into a representation without silently flattening or inventing relations.
3. **Evidence segmentation and location** — source-relative locators, ranges, branches, omissions and transformation provenance.
4. **Reconstruction and interpretation** — recoverable structure, observer position, inference and uncertainty.
5. **Knowledge synthesis and claim assessment** — claims, support, contradiction, confidence, review and editorial authority.
6. **Persistence and revision** — authoritative stores, derived stores, mutation boundaries, concurrency and recovery.
7. **Retrieval and context projection** — task-relative selection, ranking, budgets, omissions and return of provenance.
8. **Evaluation and maintenance** — quality tests, drift, staleness, gaps, audits and scheduled operations.
9. **Agent/runtime integration** — portable capability contracts, host adapters, permissions and failure/degradation behaviour.
10. **Human governance** — approval, correction, conflict resolution, scope review and explicit egress.

These are candidate interface concerns, not a finalized component decomposition or contract set. Interfaces may cross-cut several capabilities; components may implement more than one interface; and several components may jointly satisfy one interface.

## Boundaries and non-decisions

- No graph/node ontology has been selected.
- No LLM-Wiki pattern has been selected as the default.
- No candidate repository or skill has been selected, installed, integrated or admitted as a submodule.
- No candidate's source immutability rule is adopted as this OE's policy.
- The previously unresolved captured-source immutability decision remains an operator decision.
- This documentary pass does not validate runtime behaviour, security claims, performance, completeness or actual interoperability.
- The GitHub search sample is not exhaustive; candidates and skills may be duplicated, forked, derivative or only superficially related.

## Next bounded investigation

Build a comparative interface/contract matrix from these approaches, separating:
- observed or source-documented affordance;
- the interface relationship it implies;
- the contract or invariant it appears to require;
- authority and lifecycle;
- evidence strength and unresolved assumptions;
- whether the pattern is independent, derivative or an adapter of another approach.

Prioritize deeper inspection of the claude-obsidian transaction/provenance mechanisms, the r0b0tlab retrieval/evaluation/index mechanisms, and the Hermes port's adaptation boundary. Compare these against existing OE investigations before proposing any schema or selecting a component.

The source-format investigations (flattened session reconstruction, scientific-paper structural inference and provider-export serialization) remain distinct terrain/representation concerns. They should inform the representation-adaptation and evidence-segmentation interfaces rather than being collapsed into a generic ingestion step.
