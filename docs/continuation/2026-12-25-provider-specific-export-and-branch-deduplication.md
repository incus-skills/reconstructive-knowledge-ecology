# Continuation — provider-specific export reconstruction and branch deduplication

Date: 2026-12-25

## Clarification from this investigation

The recent ChatGPT branching observation is a perturbation to export processing and deduplication. It does **not** redefine A/B, and it does **not** establish a universal graph/DAG source model or a general chunking strategy.

The A/B model remains question/answer in a flattened, turn-by-turn transcript. That representation applies directly to the Perplexity AI export form currently reviewed. ChatGPT's native export is not itself a flat A/B transcript. DeepSeek's appropriate representation and processing remain to be investigated.

The project has not yet determined the chunking/reconstruction approach for semi-structured chat-session exports such as ChatGPT and DeepSeek. Do not assume they should first be flattened into A/B, or that they should share one transformation strategy.

## ChatGPT branching perturbation

Context-window pressure is reported to have increased branching and branches-from-branches. This creates repeated shared content at more than one level:
- repetition of turns within exported session material;
- shared prefixes repeated across branches from a common point;
- shared prefixes repeated across branches-of-branches.

A naive export concatenation or per-session materialisation can therefore duplicate logical content extensively.

Candidate investigation techniques include reconstructing parentage from provider fields such as parent references and current-node information, comparing message identity across exported sessions, and using content/ancestry matching to detect repeated material. A DAG may prove useful as an internal representation for deduplication, but this is not an architectural decision.

Content identity must not be inferred from text equality alone: identical text may occur in distinct messages or contexts. Provider identifiers, parentage, position, metadata and ancestry should be evaluated as evidence. Preserve the native export and record uncertain matches rather than silently merging them.

## What remains unchanged

- A = question; B = answer in the flattened transcript representation.
- C = independent agent session ingesting appropriately chunked source material from a distinct observer position; C's responses build a new cognitive structure and inferred cognitive trajectory.
- RAG provides textual structure and complements cognitive reconstruction.
- The goal remains a cognitive structure that produces an inferable continuing cognitive trajectory.

## Repository updates

Updated:
- docs/architecture/textual-and-cognitive-structure.md
- PROJECT-STATE.md
- PROGRESS.md
- docs/ingress/architectural.md

## Next bounded investigation

Obtain and inspect representative native export fixtures from ChatGPT and DeepSeek. Document their actual structures, identifiers, parent/branch metadata, message ordering, export boundaries and information loss. For ChatGPT, test turn-level and nested shared-prefix deduplication against fixtures, distinguishing true message identity from coincidental content equality. Compare possible source-native and flattened transformations. Only after this evidence should a provider-specific chunking/reconstruction approach or common contract be proposed.
