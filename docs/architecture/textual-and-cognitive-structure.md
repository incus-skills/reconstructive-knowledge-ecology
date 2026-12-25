# Textual structure and cognitive structure

## Working distinction

**RAG provides textual structure. C-agent ingestion provides a pathway to cognitive-structure reconstruction.**

This distinction separates organisation and retrieval of textual material from an independent agent's reconstruction of an inferable cognitive trajectory. It does not prescribe one universal source-export or chunking method.

## Source-specific ingestion precedes A/B/C

The source formats under investigation differ. The project has not yet selected or validated a general chunking/reconstruction approach for semi-structured chat-session exports.

- **Perplexity AI:** the reviewed export approach externalises conversations as question/answer material in Markdown. The A/B flattened turn-by-turn representation applies directly to this form, subject to validation of the actual export and preservation of provenance.
- **ChatGPT:** its export is not itself a flat A/B transcript. It contains semi-structured conversation data, including mapping relationships and branch-related fields. Processing must investigate how to reconstruct the relevant source sequence and remove repeated content, including duplication at turn level and repeated shared-branch-prefix level, before producing any desired flattened representation.
- **DeepSeek:** its export and extraction approach remain under investigation. Do not assume its structure or processing requirements are equivalent to ChatGPT or Perplexity.

These are source-specific observations, not a settled common ingestion contract. Preserve provider-native records and transformation lineage. Do not prematurely impose a universal graph, linear transcript, or chunking scheme on all providers.

### ChatGPT branching perturbation

Context-window pressure can encourage more session branching, including branches created from earlier branches. Exported sessions may consequently repeat shared conversation history at multiple branch depths. A naive concatenation or per-session export can duplicate substantial portions of the logical interaction.

The processing investigation therefore needs to distinguish:
- turn-level repetition;
- repeated shared prefixes across sibling branches;
- repeated shared prefixes inherited by branches-of-branches;
- genuinely distinct messages whose text happens to be identical.

Potential use of parent references, current-node information, content matching and graph/DAG techniques is an implementation question to investigate against actual export fixtures. Content equality alone must not be treated as proof of message identity. The objective is correct source reconstruction and deduplicated materialisation, not a change to the A/B definition.

## A/B: flattened question/answer representation

Where the source format supports it, A and B identify the two sides of each turn in the flattened, turn-by-turn transcript:

- **A = question** (the user/human contribution).
- **B = answer** (the responding assistant contribution).

This is a useful target representation for Perplexity exports and may be a derived representation for other providers after source-specific processing. It is not a claim that every provider's native export is already a flat A/B transcript, nor that this is necessarily the best intermediate representation for every source.

The general chunking strategy for semi-structured ChatGPT and DeepSeek exports remains undetermined. The project must compare source-native structural reconstruction, transformation to a flattened representation, and possible other chunking approaches before deciding. Any chosen method must preserve source identity, ordering, branch/parent context where applicable, and traceability back to original records.

## C: independent agent and observer position

**C is an independent agent session** that ingests source material in a chunked form selected through the source-appropriate ingestion process. It is not simply another stage of transcript formatting, nor merely a retrieval operation.

C occupies a distinct observer position relative to the original interaction. Through its own responses to the ingested material, C builds a new cognitive structure and establishes an **inferred cognitive trajectory** across the source material.

The trajectory is an inferential reconstruction made from C's distinct observer position. It is not the original participants' inaccessible internal cognitive state, and it must not be presented as an unmediated record of what they thought. C's observations, interpretations, associations, uncertainties and evolving understanding belong to C's own session and must remain distinguishable from the source records.

The intended result is a cognitive structure that makes a continuing cognitive trajectory inferable and supports further AI inference. The C session is itself a developing record: its successive responses build and revise the reconstruction as additional source material is ingested. Continuity across C responses is part of the structure to preserve, not incidental chat output.

## Textual structure: RAG

RAG organises a collection of textual material so relevant passages can be found, ranked, assembled and supplied to inference. Mechanisms may include segmentation, lexical indexes, semantic embeddings, hybrid retrieval, query expansion, ranking fusion, cross-encoder reranking, fact extraction and cited synthesis.

These mechanisms provide addressability and query-dependent relationships across textual material. They can make inference substantially more effective by finding relevant evidence across large collections. Retrieval relevance and textual proximity do not, by themselves, reconstruct a cognitive trajectory. RAG output is a derived retrieval or synthesis product and must remain traceable to its sources.

## Complementarity of RAG and cognitive reconstruction

- RAG makes textual evidence discoverable across the collection.
- Source-specific ingestion preserves and reconstructs the provider's records without assuming equivalent export structures.
- A/B provides a flattened question/answer representation where appropriate.
- C's independent observer position produces a new, explicit, inferential cognitive structure and trajectory.
- RAG can retrieve evidence that informs C's reconstruction; the reconstructed trajectory can in turn guide, contextualise and constrain retrieval.

Their combination can make inference more effective than either textual retrieval or cognitive reconstruction operating alone. Retrieved associations are not automatically established cognitive relationships; C's inferences are not source evidence; and C's trajectory must not be conflated with the original participants' cognitive states.

## Evidence and provenance requirements

Maintain traceability between:
1. original provider records and acquisition conditions;
2. provider-specific parsing and reconstruction operations;
3. deduplication decisions and evidence for message identity;
4. any flattened A/B representation and its source records;
5. chunk boundaries, ordering and source-record lineage;
6. C-agent session identity, observer position, ingestion sequence and responses;
7. the evolving cognitive structure and inferred trajectory produced by C;
8. RAG indexes, retrieved passages, rankings and generated synthesis.

Preserve uncertainty, contradictory evidence, revisions, unresolved questions and the distinction between source statements and C's interpretations. Do not flatten C's evolving reconstruction into decontextualised facts.

## Provisional formulation

**RAG = textual structure. A/B = a useful flattened question/answer representation where supported by the source-specific ingestion process. C = independent agent ingestion from a distinct observer position, whose responses build a new cognitive structure and establish an inferred cognitive trajectory.**

The goal is a cognitive structure that produces an inferable continuing cognitive trajectory. Source-specific export processing and chunking remain open investigations; no universal method has yet been selected.
