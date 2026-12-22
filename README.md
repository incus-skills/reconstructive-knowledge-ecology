# Reconstructive Knowledge Ecology

## Purpose

This repository establishes an Operational Ecology (OE) concerned with investigating and developing a design ecology whose participating components provide affordances for representing, preserving and reconstructing an information ecology produced through its operation.

The design resides in the interfaces between participating components and in the relationships and contracts defined there. Components provide affordances; they are not, individually or collectively, the design.

Two recursive levels are foundational:

- **OE₁ — design ecology:** the ecology being designed and investigated. Its design is located in component interfaces, relationships and contracts.
- **OE₂ — information ecology:** an ecology arising through the operation of OE₁, comprising collected and ingested information, its state-space topology, load-bearing structure and cognitive trajectory.

OE₁ provides affordances through which OE₂ can be represented and reconstructed sufficiently to support continued AI inference. These ecologies are recursively related but must not be collapsed into one another.

## Textual and cognitive structure

RAG provides textual structure by segmenting, indexing and retrieving textual evidence. A/B denotes the question/answer turns in a flattened source transcript: A is the question and B the answer. C is an independent agent session that ingests the chunked A/B transcript from a distinct observer position. Through its successive responses, C builds a new cognitive structure and establishes an inferred cognitive trajectory. The goal is a cognitive structure that supports an inferable continuing trajectory, not a claim to recover the original participants' inaccessible internal states. Preserve source turns, chunk lineage, C's observer position and responses, RAG retrieval and generated synthesis as distinct but related records.

## Candidate components

Obsidian (note-taking), LLM Wiki, Hermes (agentic harness) and a harness memory plugin are candidates under investigation, not approved architecture. Reconstruction and interoperability capabilities are also under investigation. No component is presumed indispensable, and no submodule boundary is established by this list.

See [Ingress](docs/ingress/README.md), [current position](docs/ingress/operational.md), and [candidate components](docs/components/README.md).


## Initial source implementation

A standalone, DSH-independent [DeepSeek v3 source adapter and portable importer](implementations/deepseek-v3-adapter/README.md) now provides a read-only source reader, a separately callable structural reconstruction operation and a portable source bundle importer. The importer preserves the original ZIP byte-for-byte, records an ordered member inventory and stores derived graph structure separately. Same-source re-import, no-overwrite conflicts and staging recovery are tested against the retained 2026-11-25 export. It does not depend on Obsidian and does not yet implement a Markdown projection.

The parallel [DSH-free runtime boundary investigation](docs/investigations/2026-12-21-dsh-free-runtime-boundary-and-source-adapter-separation.md) keeps this format-specific adapter separate from the longer-term OE-owned runtime question. The [source-terrain, reconstruction-method and intermediary-architecture clarification](docs/investigations/2026-12-21-source-terrains-reconstruction-and-intermediary-architecture.md) relates that adapter to Session Thread Mining, Cross-Terrain Structural Chunking, documentary reconstruction, inquiry construction and downstream projections. The follow-on [comparative capability matrix and reconstruction-lineage investigation](docs/investigations/2026-12-21-comparative-capability-matrix-and-reconstruction-lineage.md) keeps multiple reconstructions per source and the revision histories of source, reconstruction, observer interpretation, inquiry context and projection distinct.


## Governing acceptance distinction

**Successful ingestion preserves the source. Successful reconstruction recovers its load-bearing structure. Successful operation makes that structure available for continuing inquiry.**

The first two are exercised by the initial DeepSeek source adapter. The third remains an OE runtime/projection objective and is not claimed as implemented.


The first cross-source comparison now contrasts the DeepSeek v3 archive with a revision-bound Markdown documentary source: [Cross-source affordance comparison](docs/investigations/2026-12-21-cross-source-affordance-comparison-deepseek-v3-and-markdown.md). The common runtime hypothesis is limited to source identity, revision, locators, provenance and raw/derived separation; message graphs and document structures remain terrain-specific.


The current evidence-grounded [operational-affordance and contract analysis](docs/investigations/2026-12-22-operational-affordance-and-contract-analysis.md) evaluates the existing Docker Meta-stack projection through concrete observer tasks. It distinguishes branch discovery from branch-trajectory reconstruction, source ancestry from semantic relation, and source-addressable lineage from task-sufficient context.
