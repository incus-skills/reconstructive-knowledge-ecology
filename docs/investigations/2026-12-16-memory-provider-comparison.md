# Memory-provider candidate comparison — 2026-12-16

## Record identity and status

- **Record type:** comparative source-documentation review.
- **Status:** preliminary; no provider selected.
- **Observer position:** compare independent Hermes memory-provider candidates against provisional agent-context requirements AC-01 through AC-12.
- **Host catalogue source:** `NousResearch/hermes-agent` commit `5a5164914337892860a8c7b85c8712f85b888fb3`.
- **Evidence level:** pinned catalogue descriptors and provider READMEs/docs; no provider installed or executed.

This is a capability and data-boundary inventory, not a scorecard. Catalogue descriptions are maintainer disclosures, not independent verification. Where a source README could not be retrieved, the limitation is recorded.

## Candidate inventory

| Provider | Storage/deployment described at inspected pin | Context/retrieval model described | Provenance/source-reference evidence in inspected material |
|---|---|---|---|
| **Holographic** | Local SQLite by default; optional online embeddings/reranking | Structured facts, entity resolution, relevance-based prefetch, fact tools | Strong operational fact history and origin metadata; no native external Wiki/source revision identifier found in inspected schema |
| **Hindsight** | Cloud, local external service and local embedded daemon | Knowledge graph, entity resolution, recall/reflect/retain, multi-strategy retrieval | Catalogue describes graph/entity features; source-level external source lineage not established in this pass |
| **Honcho** | Managed cloud or self-hosted server | User/peer representations, background reasoning, profile context at session start and per-turn context | Session, repository/machine scope and identity metadata; source-document lineage not established in inspected README |
| **Supermemory** | Hosted API or self-hosted local server | Semantic search, profile recall, per-conversation capture, explicit memory tools | Writes one document per conversation and tags source agent as Hermes; this identifies the integration source, not the original evidence/source document |
| **Mem0** | Cloud, self-hosted HTTP server or in-process OSS SDK | Automatic fact extraction/capture and recall, user-scoped memory, add/search/update/delete tools | User/agent/channel metadata described; external source-document lineage not established in inspected README |
| **OpenViking** | Managed service, own server or Quick Local profile-local server | Automatic capture/recall plus server MCP tools; events, entities, preferences, experiences, resources and skills | Resource/context model is broader than a simple fact store; exact link from a memory item to an OE source/revision not established in inspected README |
| **CortexLayer** | Platform/hosted API only at inspected plugin version; no local/embedded mode | Page-linked long-term memory, link-expansion retrieval, pre-compression checkpoint, per-turn prefetch/sync | Page-linked description is relevant, but the semantics of a page reference and its ability to identify an LLM Wiki source/revision remain unverified |

## Provider-specific observations

### Holographic

Inspected repository `itpartypattaya/hermes-plugin-holographic`, pin `c059ef7376e8bddcd37cec529fe55fca4328f76d`, version `0.52.2`.

- Local SQLite storage by default; network/model calls are optional features.
- Relevance-based prefetch supplies selected facts to Hermes; it is not a guarantee that all memory is present in each turn.
- Fact versions preserve valid time separately from recorded time.
- Provenance describes where a fact was written and distinguishes said, confirmed and inferred origins.
- The experience journal is explicitly an agent report, not a human confirmation.
- Forgetting removes local fact history and uses HMAC tombstones, but external copies remain outside its guarantee.
- The inspected schema does not expose a typed source-document/revision identifier.

Detailed evidence is in [the provider boundary investigation](2026-12-16-memory-provider-boundary.md).

### Hindsight

Hermes catalogue entry `hindsight` pins `vectorize-io/hindsight` at `0aca9f80ec87237756c445ac27bf9e5affdc67fe`, under `hindsight-integrations/hermes`.

The catalogue describes a knowledge graph, entity resolution and multiple retrieval strategies, with cloud, local external and local embedded modes. Its disclosure states that cloud and local-external modes send conversation turns and tool-call names/arguments to the configured backend. The pinned provider README could not be retrieved through the available repository surface, so this remains catalogue-level evidence only.

### Honcho

Hermes catalogue entry `honcho` pins `plastic-labs/honcho` at `0be37c2f0b4c4b1b9ee331914259e1ef90ef11c4`, under `hermes-plugin-honcho`.

The pinned README describes user/peer representations, background reasoning, profile context at session start and context supplied to turns. It supports Honcho cloud or a self-hosted server. Sessions are scoped using repository and machine identities; the catalogue disclosure states that conversation turns, derived conclusions and peer/session identifiers are sent to the configured service, and that profile memory files are uploaded on first use. This is a user-model/context service, not simply a local fact cache.

### Supermemory

Hermes catalogue entry `supermemory` pins `supermemoryai/hermes-supermemory` at `2b5eb2e9d23eb998925b2b2e2639fa2c0052d90a`.

The pinned README describes semantic recall, profile facts, explicit tools and one document per conversation. It supports hosted and self-hosted endpoints, with gateway scope options for user, chat or shared memory. Its `x-sm-source: hermes` / `metadata.sm_source: hermes` tagging distinguishes the source agent/integration; it does not by itself identify the source document or claim from which a remembered item derives. The README describes explicit forget and document-reading tools.

### Mem0

Hermes catalogue entry `mem0` pins `mem0ai/mem0` at `43849c6e9d4d773b83a8144b6373aedc67241a5d`, under `integrations/hermes-plugin-mem0`.

The pinned README describes automatic capture and recall with Cloud, self-hosted HTTP server or in-process OSS modes. OSS can use local Qdrant/PGVector and Ollama, but the configured model/vector services remain part of its data path. The provider exposes add/search/update/delete tools and user/agent/channel metadata. Source-document lineage was not established in the inspected README.

### OpenViking

Hermes catalogue entry `openviking` pins `volcengine/OpenViking` at `69cfdc1d3f2d37791df9051e500a64a8beae72ee`, under `examples/hermes-plugin`.

The pinned README describes automatic conversation capture and contextual recall, plus server-supplied MCP tools. The context model includes events, entities, preferences, experiences, resources and skills. Deployment can be managed, self-hosted or Quick Local; Quick Local keeps a profile-local server and data under the Hermes home, while the plugin also installs a Node bridge for automatic capture/recall. Remote MCP servers are marked untrusted under the described setup; localhost Quick Local uses full trust. This is a broader context/resource system than a simple fact store, but its exact source/revision lineage semantics remain to be established.

### CortexLayer

Hermes catalogue entry `cortexlayer` pins `Cortex-Layer/cortexlayer-hermes-plugin` at `099e4b3e77f73086bbf94fb32e052c864295e2ee`.

The pinned README describes page-linked long-term memory, link-expansion retrieval, per-turn prefetch/persistence and a pre-compression checkpoint. It is platform mode only and sends turn queries/conversation content to the hosted CortexLayer API. The page-link model is potentially relevant to source/knowledge traceback, but the actual reference schema, resolution behaviour and compatibility with LLM Wiki paths/revisions have not been validated.

## Cross-candidate observations against AC-01–AC-12

### Retrieval and context supply

All inspected candidates advertise some form of context recall. Their models differ: structured facts, user/peer representations, semantic conversation documents, extracted facts, hierarchical resources or linked pages. A shared Hermes `prefetch` hook does not make these models semantically equivalent.

### Source lineage

No candidate has yet demonstrated the complete requirement of carrying an OE source/knowledge identifier and revision through extraction, storage, retrieval and inspection.

- Holographic's operational origin fields are not source citations.
- Supermemory's Hermes source tag identifies the integration, not the original source.
- Honcho's repository/machine scope identifies context boundaries, not claim-level source lineage.
- Mem0's user/agent/channel metadata does not establish source lineage.
- OpenViking's resources and skills require deeper inspection to determine reference semantics.
- Hindsight's catalogue description is insufficient to assess source-level provenance.
- CortexLayer's “page-linked” description warrants source inspection before any conclusion about reference semantics.

This is a current evidence gap, not proof that no provider can support external references through metadata or an adapter.

### Authority and history

Provider-owned fact/document histories are histories of provider state. They must not be conflated with the complete history of OE₂ or with the source acquisition and transformation record.

A provider may hold selected context while the Wiki/source environment remains the place to inspect source evidence and persistent knowledge. The OE must define how the two remain linked and how stale copies are detected.

### Data boundary and deployment

The candidates differ materially in locality and external data flows. Local or self-hosted options are not automatically offline: a local store may still call configured embedding, reranking or extraction services. Hosted and remote modes disclose conversation data to external services. These distinctions must be evaluated against an explicit OE data-boundary requirement, not inferred from the word “local”.

### Deletion and retention

The providers expose different deletion affordances. A tool named `forget` or `delete` does not establish system-wide deletion. The OE must identify copies in source repositories, Wiki pages, agent sessions, provider databases, caches, logs and backups, and state which component can remove each copy.

## Provisional fit observations

These are investigative directions, not rankings or selections:

- Holographic merits further scrutiny where local-by-default operation, fact history and operational provenance are important.
- Hindsight merits further scrutiny where graph/entity relationships and local deployment modes are important.
- OpenViking merits further scrutiny where a broad context/resource ecology and MCP tools are relevant.
- CortexLayer merits further scrutiny specifically for its page-linked retrieval and pre-compression checkpoint, subject to its hosted-only boundary.
- Honcho merits further scrutiny if modelling people/peers and their changing representations is part of the required context role.
- Supermemory and Mem0 offer semantic conversation/fact capture models; their source-lineage fit remains open.

No candidate is selected. The project has not established a mandatory local-only constraint, a specific user-model requirement or a particular memory backend.

## Submodule implication

All inspected providers are distributed as independent repositories and referenced by Hermes catalogue entries with exact commit pins. If a provider is selected for use through Hermes, its initial integration can be represented as an external plugin dependency plus an OE-owned semantic adapter/contract. No source submodule is warranted at this stage.

## Work not performed

- No plugin installed, enabled or configured.
- No data sent to any provider.
- No runtime, security, privacy or performance testing.
- No source-link interoperability test with LLM Wiki.
- No provider selected and no submodule created.

## Next bounded action

Inspect the source-reference semantics of the most relevant provider candidates, beginning with OpenViking's resource/context identifiers and CortexLayer's page-link model, and determine whether either can point to LLM Wiki source/knowledge records without collapsing source evidence into operational memory. Keep all candidate roles provisional.


## Further source-reference investigation

See [Provider source-reference semantics](2026-12-16-provider-source-reference-semantics.md) for deeper inspection of OpenViking resource URIs and memory references, CortexLayer page IDs and recall behaviour, and the unresolved deletion/reference lifecycle.
