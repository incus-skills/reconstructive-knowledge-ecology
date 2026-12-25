# Architectural ingress

The design is in the interfaces between components and in the relationships and contracts defined there. Components provide affordances. A component list or deployment diagram is not, by itself, an architecture.

OE₁ is the design ecology. OE₂ is the information ecology arising through OE₁'s operation. OE₁'s component operation provides affordances to represent and reconstruct OE₂. Do not collapse these levels.

## Textual and cognitive structure

The project distinguishes textual structure from cognitive structure:

- **RAG provides textual structure** through segmentation, indexing, retrieval, ranking and synthesis over textual material.
- **A/B is a flattened representation:** A is the question and B is the answer in each turn, where the source export supports this representation. Perplexity AI chat exports currently provide the clearest direct case.
- **C is an independent agent session** that ingests source material in chunked form through a source-appropriate process, from a distinct observer position. Through its own successive responses, C builds a new cognitive structure and establishes an inferred cognitive trajectory.
- The goal is a cognitive structure that produces an inferable continuing cognitive trajectory.

Do not assume that ChatGPT or DeepSeek native exports are already flat A/B transcripts. Their source-specific reconstruction and chunking strategies remain undetermined. ChatGPT's semi-structured export raises a deduplication problem involving repeated turns and shared branch prefixes across nested branches. This is an export-processing investigation, not a redefinition of A/B or a decision to adopt a DAG architecture.

C's trajectory is an inferential reconstruction, not an unmediated record of the original participants' internal cognitive states. Preserve native source records, transformations, any A/B materialisation, chunk lineage, C session and evolving C responses as distinct but related records.

RAG and C's cognitive reconstruction are complementary. RAG makes textual evidence discoverable; C reconstructs relationships and trajectory that make evidence inferable in a continuing context. A retrieved association is not automatically an established cognitive relationship. C's inference is not source evidence.

See [Textual and cognitive structure](../architecture/textual-and-cognitive-structure.md) for the working distinction and source-specific status.

Obsidian, LLM Wiki, Hermes and a harness memory plugin are candidates only. Investigate their actual affordances and constraints before defining relationships and contracts.

The parent repository owns this OE's design records. A submodule is considered only when independent authority and lifecycle, a meaningful boundary and contract, revision identity, and a concrete commit-pinning requirement are evidenced.

Adopt the Canonical Diagram Policy as a reference for diagrams. Mermaid source is canonical. Diagrams must express explicit relationship semantics and be checked against an independently established intended structure.
