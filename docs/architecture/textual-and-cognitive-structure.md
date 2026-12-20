# Textual structure and cognitive structure

## Working distinction

**RAG provides textual structure. A/B chunking and C-agent ingestion provide a pathway to cognitive structure.**

This is a foundational working distinction for the OE. It is not a claim that RAG has no cognitive value, nor that chunking alone produces cognitive structure. It distinguishes the organisation and retrieval of textual material from the reconstruction of a continuing, inferable cognitive trajectory.

## Textual structure: RAG

RAG organises a collection of textual material so that relevant passages can be found, ranked, assembled and supplied to inference.

Its mechanisms may include:
- segmentation and chunking;
- lexical indexes and semantic embeddings;
- hybrid retrieval;
- query expansion such as HyDE;
- ranking fusion and cross-encoder reranking;
- fact extraction and synthesis with source citations.

These mechanisms provide addressability and query-dependent relationships across textual material. They can make inference substantially more effective by finding relevant evidence across large collections.

However, retrieval relevance and textual proximity do not, by themselves, reconstruct the cognitive trajectory that produced the material. RAG output is a derived retrieval or synthesis product and must remain traceable to its sources.

## Cognitive structure: A/B/C

The project's working A/B/C approach has a different objective:

- **A:** turn-by-turn flattened transcripts, retaining the conversation as a sequential source record as far as the export permits.
- **B:** chunking strategies applied to A, with the purpose of preserving or exposing meaningful conversational and conceptual organisation rather than merely creating retrieval-sized passages.
- **C:** ingestion by an agent that reconstructs and maintains a sufficiently meaningful cognitive structure for continued inference.

The intended result is a **cognitive structure that produces an inferable continuing cognitive trajectory**.

That trajectory is not an assertion of access to an inaccessible internal model state. It is a reconstructable representation grounded in observable interaction records: propositions, questions, challenges, revisions, dependencies, context shifts, unresolved tensions, decisions, provenance and the relations among them.

Chunking is not itself cognitive reconstruction. B provides a structured input and affordances; C performs the agentic ingestion and reconstruction work. The actual A/B schemas and C-agent operations remain to be specified and tested.

## Complementarity

Textual and cognitive structures are complementary, not competing alternatives.

- RAG makes textual evidence discoverable across the collection.
- Cognitive structure preserves and reconstructs the relationships and trajectory needed to interpret that evidence in context.
- RAG can retrieve evidence that informs cognitive reconstruction.
- Cognitive structure can guide, constrain and contextualise retrieval.
- Combined, they can make inference more effective than either textual retrieval or cognitive reconstruction operating alone.

Neither should silently overwrite the other. Retrieved associations are not automatically established cognitive relationships; agent-generated interpretations are not source evidence.

## Evidence and provenance requirements

Maintain traceability between:
1. original provider records and acquisition conditions;
2. A transcript representations;
3. B chunking outputs and their boundaries/lineage;
4. C-agent ingestion events and transformations;
5. reconstructed cognitive structures and their supporting evidence;
6. RAG indexes, retrieved passages, rankings and generated synthesis.

Preserve uncertainty, contradictory evidence, revisions and unresolved questions. Do not flatten a trajectory into a set of decontextualised facts.

## Provisional formulation

**RAG = textual structure. A/B/C = cognitive-structure reconstruction. Cognitive structure produces an inferable continuing cognitive trajectory. RAG and cognitive structure together provide complementary affordances for more effective continued inference.**

This is a project-level working distinction to be investigated and refined through source comparisons and operational trials, not yet a validated implementation contract.
