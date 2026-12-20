# Source review: Perplexity history export

## Source identity

- Repository: https://github.com/simwai/perplexity-ai-export
- Reviewed upstream files: README.md and docs/ARCH.md
- README revision reviewed: f01f7e39f679571b2d26aa0abc9dfdefd00857a9
- Review date: 2026-12-20
- Review status: documentary review only; source code has not been executed or independently audited.

## What the source documents

The project externalises Perplexity conversation history into organised Markdown files. Its README describes Playwright-based browser extraction, parallelised thread retrieval, browser-context recovery and retries, persistent checkpoints, SHA-256 content hashing to skip unchanged threads, and a command-line interface for search and synthesis.

It separates basic extraction and keyword search from optional AI-backed retrieval. Its documented retrieval design combines exact text search through ripgrep; semantic retrieval using embeddings and a vector store; Reciprocal Rank Fusion to combine result rankings; optional HyDE query expansion; cross-encoder reranking; and MapReduce-style fact extraction and cited synthesis.

The README says the implementation is developed and tested on Windows; Linux and macOS are described as untested. It also documents headful browser operation because headless mode is non-functional under the described Cloudflare Turnstile condition. These are upstream claims, not independently verified findings.

## Relevance to this OE

This is a useful reference approach because it brings together several separable affordances:

1. **Conversation acquisition:** browser automation can collect a history where a direct export interface is unavailable or insufficient.
2. **Externalisation:** conversations become Markdown files that can be inspected and used by other tools.
3. **Incremental continuity:** checkpoints and content hashes support resumable extraction and change detection.
4. **Retrieval:** lexical and semantic search offer different access paths into a collection.
5. **Inference over a collection:** planning, reranking, granular extraction and synthesis provide a separate retrieval/inference layer over exported material.

These should not be collapsed into one indivisible exporter. Extraction, preservation, indexing, retrieval and synthesis are distinct operations with different evidence and failure conditions.

## Comparison implications

The approach should be compared with DeepSeek and ChatGPT session-export routes, not treated as the default general solution. Investigate:

- whether acquisition uses an official export, accessible data endpoint, browser automation or manual transfer;
- what conversation structure survives (message order, roles, timestamps, attachments, citations, tool activity, branches/edits and metadata);
- whether source identifiers and stable links survive;
- how partial, changed, deleted or inaccessible threads are represented;
- whether checkpoints and hashes apply to raw source records or transformed Markdown;
- how extraction errors and missing material are reported;
- whether Markdown is a faithful source projection, a lossy rendering, or a derived view;
- whether indexing and synthesis remain reproducible and traceable to source passages.

A common interchange representation may eventually be useful, but it must be derived from observed source differences and explicit contracts. Do not assume all providers expose equivalent conversation structures.

## Boundaries and cautions

- This repository is a reference implementation, not an adopted OE component or dependency.
- Its Playwright/Node.js stack, local vector store, model choices and RAG pipeline are implementation choices, not requirements for this OE.
- Browser automation has operational fragility and may depend on authentication, UI changes and anti-automation controls.
- The README's platform support statements and feature claims require testing before operational reliance.
- Markdown externalisation alone does not establish preservation of load-bearing structure or cognitive trajectory. The actual export schema and transformation behaviour must be inspected and tested.
- RAG output is a derived inference product; it must not replace source records or be confused with source evidence.

## Provisional observation

The source demonstrates a potentially useful pattern: **source-specific acquisition followed by inspectable Markdown externalisation, incremental synchronisation, and independently layered retrieval/synthesis**.

This is an observation about the documented approach, not yet a generalised contract or accepted locus pattern. Generalisation requires comparison across providers and examination of the actual source implementations and exported records.

## Next bounded investigation

Compare the Perplexity, DeepSeek and ChatGPT export approaches using the same evidence dimensions listed above. Identify common invariants and provider-specific differences before proposing a source-ingestion contract or canonical interchange representation.
