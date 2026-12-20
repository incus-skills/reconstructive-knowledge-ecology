# Continuation — textual and cognitive structure

Date: 2026-12-20

## Trigger

The Perplexity RAG capabilities prompted a distinction between RAG over a textual collection and the project's A/B/C transcript chunking and agent ingestion approach.

## Working distinction established

**RAG = textual structure. A/B/C = pathway to cognitive-structure reconstruction.**

- RAG organises textual material for addressability, retrieval, ranking and query-dependent synthesis.
- A represents turn-by-turn flattened transcripts.
- B applies chunking strategies intended to preserve or expose meaningful conversational and conceptual organisation.
- C-agent ingestion reconstructs a cognitive structure from those representations.
- The key goal is a cognitive structure that produces an inferable continuing cognitive trajectory.

This is not a claim that chunking alone creates cognitive structure, nor that RAG is cognitively irrelevant. RAG provides textual evidence retrieval; A/B/C ingestion is intended to reconstruct the relationships and trajectory that make the information inferable as a continuing context.

## Complementarity

RAG and cognitive structure can make inference more effective together. Retrieval can supply evidence across the collection; reconstructed cognitive structure can contextualise and guide retrieval. Retrieved similarity must not be mistaken for a verified cognitive relationship. Generated synthesis must remain distinct from source evidence.

## Repository changes

- Added docs/architecture/textual-and-cognitive-structure.md.
- Updated AGENTS.md, README.md, PROJECT-STATE.md, PROGRESS.md and docs/ingress/architectural.md.
- This continuation records the proposition as a working distinction, not a validated implementation contract.

## Next bounded action

Investigate the actual A/B chunking strategies and C-agent ingestion operations, then examine how RAG retrieval can support or be constrained by the reconstructed cognitive trajectory. Preserve source lineage, temporal and conversational relationships, revisions, unresolved tensions and uncertainty. Do not prematurely prescribe a canonical schema or assume the current A/B/C labels already define complete interfaces.
