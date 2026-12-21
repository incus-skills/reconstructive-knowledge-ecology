# Architectural ingress

The design is in the interfaces between components and in the relationships and contracts defined there. Components provide affordances. A component list or deployment diagram is not, by itself, an architecture.

OE₁ is the design ecology. OE₂ is the information ecology arising through OE₁'s operation. OE₁'s component operation provides affordances to represent and reconstruct OE₂. Do not collapse these levels.

## Textual and cognitive structure

RAG provides textual structure through segmentation, indexing and retrieval of textual evidence. A/B denotes question/answer turns in a flattened source transcript. C is an independent agent session ingesting chunked A/B material from a distinct observer position; C's successive responses build a new cognitive structure and an inferred cognitive trajectory. Preserve source turns, chunk lineage, C's observer position and responses, RAG retrieval and generated synthesis as distinct but related records. C's inferred trajectory is not source evidence or an unmediated record of the original participants' internal states.

Obsidian, LLM Wiki, Hermes and a harness memory plugin are candidates only. Investigate their actual affordances and constraints before defining relationships and contracts.

The parent repository owns this OE's design records. A submodule is considered only when independent authority and lifecycle, a meaningful boundary and contract, revision identity, and a concrete commit-pinning requirement are evidenced.

Adopt the Canonical Diagram Policy as a reference for diagrams. Mermaid source is canonical. Diagrams must express explicit relationship semantics and be checked against an independently established intended structure.

## Alternative approaches as design perturbations

Do not infer architecture from a component list, deployment diagram, graph model or named product pattern. Investigate multiple implementations and skills for the affordances they provide and the relationships/contracts those affordances imply. Preserve differences in authority, lifecycle, representation and operational semantics. A graph, wiki, ledger, index, retrieval service, context packet or skill may be one mechanism within OE₁'s operation; none is presumed to define OE₂ by default.

## Retrieval and context construction

OE₂ is an accumulating information ecology and is expected to exceed any one context window. Retrieval identifies one or more seed points; it does not necessarily deliver a complete context. A task-relative context is assembled by traversing preserved relationships backward, forward and laterally from those seeds.

The context budget limits the projection assembled for a particular operation, not the underlying ecology. Traversal must be purpose-relative and relationship-aware. Fixed hop counts or ranking alone do not establish reconstructive sufficiency. The context projection should preserve source/provenance lineage and disclose material omissions, inaccessible paths and unresolved gaps. Sufficiency is assessed against the intended reconstruction and its RSR requirements.

## Candidate addition and topology evolution

A candidate source or processed structure is assessed against the existing topology before integration. Relevant dimensions include correspondence, novelty, independent convergence, contradiction, divergence, structural contribution and reconstructive value. Inclusion can be whole or partial at contribution level, provisional, or withheld. Source identity and provenance remain addressable regardless of integration outcome.

Similarity must not be treated as evidential agreement. The existing topology is an evaluative reference, not an unquestionable authority. Topology changes require an explicit account of what was added, qualified, contradicted, left out or left unresolved. These are investigation requirements, not adopted schema or final interface contracts.

See [outstanding investigations](../investigations/2026-12-17-outstanding-investigations.md) and [alternative knowledge-ecology approaches](../investigations/2026-12-17-alternative-knowledge-ecology-approaches.md).
