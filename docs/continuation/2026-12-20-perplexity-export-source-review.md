# Continuation — Perplexity export source review

Date: 2026-12-20

## Ingress completed

Reviewed repository identity and current state, candidate-component register, provenance ingress, and the upstream simwai/perplexity-ai-export README and architecture documentation.

## Work completed

- Added Perplexity history export as a reference approach, distinct from an adopted component or dependency.
- Recorded its documented browser-based extraction, Markdown externalisation, checkpointing/content hashing and optional hybrid retrieval/RAG layers.
- Recorded upstream operational caveats, including stated Windows-tested status and headful browser requirement.
- Added a source review at docs/investigations/source-ingestion/perplexity-history-export.md.
- Updated the candidate register, project state, progress and provenance ingress.

## Evidence boundary

This was a documentary review of upstream README and architecture documentation. The implementation was not executed or audited. No claim is made that the described extraction is complete, stable, compliant with all provider conditions, or suitable for production use.

## Current interpretation

The source is relevant as a reference approach to source-specific acquisition followed by inspectable Markdown externalisation, incremental synchronisation and separately layered retrieval/synthesis. Those operations should remain analytically distinct. The approach is not yet a generalised contract or accepted locus pattern.

## Next bounded action

Compare Perplexity, DeepSeek and ChatGPT session-export approaches across:
- acquisition route and source authority;
- preserved message and conversation structure;
- metadata, timestamps, citations, attachments, tool activity and branching;
- stable identifiers and provenance;
- incremental update, deletion and partial-failure handling;
- transformation loss between source records and Markdown;
- traceability of retrieval and generated synthesis to source material.

Do not propose a common interchange schema until the observed provider differences and common invariants are recorded.

## Submodule status

No submodule was created. The Perplexity repository remains an external reference only.
