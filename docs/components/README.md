# Candidate components and source approaches

This register records candidates and reference approaches, not an approved architecture. A name or source does not establish its role, authority, suitability or interface.

| Candidate / approach | Initial description | Status |
|---|---|---|
| Obsidian | Note-taking and human-facing vault environment | Candidate |
| LLM Wiki | LLM-mediated wiki and knowledge synthesis over Markdown collections | Candidate |
| Hermes | Agentic harness | Candidate |
| Harness memory plugin | Memory/context capability for an agent harness | Candidate |
| Reconstruction foundation | Source ingestion, reconstruction and provenance capabilities | Under investigation |
| DeepSeek session export (dsh-obsidian-export) | Session-to-Markdown / Obsidian-vault export pattern | Reference approach |
| Perplexity history export (simwai/perplexity-ai-export) | Browser-based conversation extraction, Markdown export, incremental checkpoints and optional local RAG/search | Reference approach |

## Investigation method

For each candidate or source approach, investigate actual version and upstream source, affordances, constraints, persistence model, lifecycle and authority, input/output representations, permissions, failure modes, provenance behaviour and supporting evidence.

Distinguish an implementation from a transferable approach. A reference repository can inform the OE without becoming a dependency, component or submodule. Identify which mechanisms are demonstrated, which are source-specific, and which would need independent reconstruction before generalisation.

Then investigate possible relationships between actual components. Interface contracts describe required relational behaviour without prematurely prescribing implementation.

## Submodule status

No candidate is currently a submodule. Reconsider only when independent authority and lifecycle, meaningful boundary and contract, revision identity, and a concrete commit-pinning requirement are evidenced.
