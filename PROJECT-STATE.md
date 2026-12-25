# Project state

## Identity

- Project: Reconstructive Knowledge Ecology.
- Repository: incus-skills/reconstructive-knowledge-ecology.
- Type: Operational Ecology.
- State: initial establishment; architecture and component selection remain under investigation.

## External anchor

Investigate and develop a design ecology whose component affordances, interfaces, relationships and contracts enable the collection and ingestion of information and its representation and reconstruction as a distinct information ecology, sufficiently preserving load-bearing structure and cognitive trajectory for continued AI inference. This is a working formulation; its adequacy remains open.

## Recursive distinction

- **OE₁ — design ecology:** design resides in interfaces, relationships and contracts; participating components provide affordances.
- **OE₂ — information ecology:** arises through OE₁'s operation and has its own state-space topology, load-bearing structure and cognitive trajectory.
- OE₁'s component operation provides affordances for representing and reconstructing OE₂. They are recursively related, not identical.

## Textual and cognitive structure

The project distinguishes textual structure from cognitive structure.

- **RAG provides textual structure:** it organises, indexes, retrieves, ranks and synthesises textual evidence.
- **A/B is a flattened representation:** A is the question and B is the answer in each turn. It applies directly to Perplexity AI chat exports as currently understood, but must not be assumed to describe every provider's native export.
- **C is an independent agent session:** it ingests source material in chunked form through a source-appropriate process, from a distinct observer position. Through its own successive responses, C builds a new cognitive structure and establishes an inferred cognitive trajectory.

The goal is a cognitive structure that produces an inferable continuing cognitive trajectory. C's reconstruction is an inference from its observer position, not an unmediated record of the original participants' internal cognitive states.

## Source export and chunking status

No general chunking/reconstruction approach has yet been selected for semi-structured ChatGPT and DeepSeek session exports.

- Perplexity: the A/B flattened question/answer representation applies directly to the reviewed export form, subject to preservation and validation of source provenance.
- ChatGPT: the native export is not a flat A/B transcript. Its semi-structured mapping and branching data require source-specific processing investigation. The recent branching perturbation identifies repeated content at both turn and shared-branch-prefix levels, including branches-of-branches, as a deduplication concern.
- DeepSeek: source structure and appropriate reconstruction/chunking remain to be investigated.

Do not conflate the ChatGPT export-processing perturbation with a decision to redefine A/B or adopt a universal DAG representation. Parent/current-node reconstruction, cross-session identity matching and graph-based deduplication are candidate techniques to test against actual fixtures, not settled architecture. Preserve provider-native source records and provenance.

See docs/architecture/textual-and-cognitive-structure.md.

## Candidates and reference approaches

Obsidian, LLM Wiki, Hermes and a harness memory plugin are candidates. Their actual affordances, constraints, interfaces and contractual relationships have not been established.

The dsh-obsidian-export and simwai/perplexity-ai-export repositories are recorded as reference approaches to conversation/session extraction and Markdown externalisation. They are not adopted dependencies or approved components. The Perplexity source review is recorded in docs/investigations/source-ingestion/perplexity-history-export.md.

No submodules have been admitted.

## Methodological anchors

- Operational Ecology definitions and documentation/ingress: https://github.com/incus-skills/operational-method-ecology
- Interface contracts and subsidiarity: https://github.com/incus-skills/open-baffle-lab/blob/main/docs/interface-contracts-and-subsidiarity.md
- MFHIS: https://github.com/incus-skills/MFHIS
- Canonical Diagram Policy: https://github.com/incus-skills/skills-development/tree/master/diagram-policy

These are reference terrains, not templates to copy mechanically. Preserve provenance and distinguish source definitions from this OE's applications.
