# Continuation — clarification of A/B/C observer model

Date: 2026-12-20

## Clarification

The earlier description of A/B/C was inaccurate: A and B are not separate chunking stages.

- **A = question** and **B = answer**, the two sides of each turn in the flattened, turn-by-turn source transcript.
- **C = an independent agent session** that ingests that transcript in chunked form.
- C occupies a distinct observer position relative to the original A/B interaction.
- C's own successive responses build a new cognitive structure and establish an inferred cognitive trajectory.

The trajectory is an inference produced by C from its observer position. It is not a direct representation of the original participants' inaccessible internal cognitive states. The C session's developing responses and reconstruction must be retained as a distinct record, with lineage back to the A/B source turns and chunks.

## Relation to RAG

RAG provides textual structure: addressability, indexing, retrieval, ranking and query-dependent synthesis over text. It can supply evidence to C and can be guided or contextualised by C's evolving cognitive structure.

The key goal is a cognitive structure that produces an inferable continuing cognitive trajectory. RAG and C's cognitive reconstruction are complementary, not interchangeable.

## Repository updates

Clarified:
- docs/architecture/textual-and-cognitive-structure.md
- AGENTS.md
- PROJECT-STATE.md
- PROGRESS.md

The prior continuation remains as the historical record of the earlier formulation; this entry supersedes its mistaken characterisation of A/B as transcript/chunking stages.

## Next bounded action

Investigate chunking and ingestion continuity: how each C input chunk maps to A/B turns, how sequence and overlap/context are maintained, how C's observer position is made explicit, and how successive C responses build/revise a traceable inferred trajectory. Do not prescribe a schema before examining operational examples.
