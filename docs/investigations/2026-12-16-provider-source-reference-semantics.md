# Provider source-reference semantics — 2026-12-16

## Record identity and status

- **Record type:** source-reference and deletion-semantics investigation.
- **Status:** preliminary; interface hypothesis only.
- **Observer position:** determine whether memory-provider references can preserve the relationship between operational context and OE₂ source/knowledge records.
- **Implementation status:** source inspection only; no provider or knowledge environment installed or integrated.

## OpenViking resource references

Inspected source identity: `volcengine/OpenViking`, Hermes catalogue pin `69cfdc1d3f2d37791df9051e500a64a8beae72ee`, plugin version `3.0.2`.

### Source-defined observations

- OpenViking imports resources including Markdown, local files, Git repositories, code repositories, URLs and other document/media types.
- Resource operations return a `root_uri` / `resource_id`, typically a `viking://` URI, along with task and parsing metadata.
- Resource URIs have scoped forms, including shared, user-home and peer-specific paths.
- The `ResourceMemoryLinkService` module states that resource files remain immutable and that traceability is stored in memory files' `MEMORY_FIELDS` metadata.
- When a resource is added with a reason, the service creates a synthetic session commit containing the resource URI, source name, addition time, user reason and a short directory abstract. The service description says the memory extraction uses these fields and does not inspect or expand the full resource content.
- The resource-reference helper can extract, store and unlink resource URIs in memory text and `resource_refs` metadata.
- The resource API documentation at this pin states that deleting a resource leaves existing memory content and its resource references in place.
- The inspected resource-delete route delegates to the generic filesystem removal path. The provider source also contains a `before_resource_delete` helper that can update mutable memories and unlink references, but its invocation through the inspected delete route was not established. The API documentation and helper therefore leave an unresolved implementation/documentation boundary; cleanup must not be assumed.
- The resource API exposes path/URI and parsing metadata. No immutable content revision identifier or content-hash lineage was established in the inspected material.

### Interpretation

OpenViking offers a stronger source locator than providers whose recall surfaces only unreferenced text. A resource URI can identify an OpenViking resource and can be attached to memory metadata.

However:
- a resource URI is a locator, not demonstrated immutable revision identity;
- a memory reference to an OpenViking resource is not automatically a reference to an LLM Wiki source-summary page or raw source;
- the resource-reason memory is generated from the user's reason and available resource abstract, not necessarily from the full resource contents;
- resource deletion and memory-reference cleanup are not sufficiently established at this pin.

OpenViking may provide a useful reference affordance, but it does not yet satisfy AC-03 or AC-09 without an OE-owned mapping and verified lifecycle semantics.

**Inspected source paths**
- `examples/hermes-plugin/README.md`
- `examples/hermes-plugin/__init__.py`
- `examples/hermes-plugin/_flow.py`
- `openviking/service/resource_memory_link_service.py`
- `openviking/session/memory/utils/resource_refs.py`
- `openviking/service/resource_service.py`
- `openviking/server/routers/resources.py`
- `openviking/server/routers/filesystem.py`
- `docs/en/api/02-resources.md`

## CortexLayer page references

Inspected source identity: `Cortex-Layer/cortexlayer-hermes-plugin`, Hermes catalogue pin `099e4b3e77f73086bbf94fb32e052c864295e2ee`, plugin version `0.1.1`.

### Source-defined observations

- The plugin is a thin Hermes `MemoryProvider` adapter over the hosted `CortexClient`; storage and retrieval logic live in the CortexLayer service.
- The plugin is platform/hosted mode only at this pin. The README explicitly states that there is no local or embedded mode.
- `sync_turn` sends the user and assistant turn text to the hosted client using `add`.
- `prefetch` calls `search` and returns only the hit text or snippet; the inspected adapter does not return page identifiers or source-reference metadata with the recalled text.
- `on_session_end` performs a best-effort relink.
- `on_pre_compress` sends message text to the hosted client, records local content digests to avoid duplicate checkpoint submissions and returns the resulting page IDs to the compression summary.
- The README states that the API key itself determines identity and Hermes gateway identity fields do not participate. Agent/session provenance tagging was described as a possible future engine change, not part of this plugin version.
- The README says the plugin's tests use an HTTP mock and a local Hermes test double; live verification against the real Hermes base class and hosted API had not been completed by the plugin authors at the inspected commit.

### Interpretation

The backend's page-linked memory model and the pre-compression checkpoint are relevant context-preservation affordances. But the Hermes adapter does not expose page IDs in ordinary recall results, and the plugin does not establish an OE source-record/revision link. Its hosted-only data boundary is a material constraint.

The page-link model is not evidence of a direct LLM Wiki integration. Any such relationship would require a documented mapping between the two systems' record identities and a way to return those references during recall.

**Inspected source paths**
- `README.md`
- `plugins/memory/cortexlayer/__init__.py`
- `plugins/memory/cortexlayer/plugin.yaml`

## Cross-provider finding

The provider models currently expose different kinds of reference:

- Holographic: operational origin and fact-version metadata.
- OpenViking: URI references to its own resources in memory metadata.
- CortexLayer: backend-owned page IDs and link expansion, with page IDs not returned by ordinary Hermes prefetch.
- Supermemory: source-agent tagging and conversation-document IDs.
- Other candidates: source-reference semantics remain unestablished from the inspected material.

None has yet demonstrated an end-to-end, version-stable mapping from an LLM Wiki source/knowledge record through a derived context item to the context returned to Hermes.

## Candidate OE relationship contract

The following is a **provisional interface hypothesis**, not an adopted contract or data schema.

A source-linked context item should, where applicable, carry:

1. **Context identity:** a stable identifier for the memory/context item and its provider revision.
2. **Source identity:** a stable OE source or knowledge-record identifier, not merely a display name or filesystem path.
3. **Source revision:** a content hash, immutable revision identifier or equivalent version reference where available.
4. **Derived-record identity:** the Wiki/synthesis record from which the context item was derived, if distinct from the raw source.
5. **Transformation lineage:** the extraction, synthesis or human curation operation that produced the context item.
6. **Epistemic status:** source-supported, human-authored, human-confirmed, agent-inferred, operational or unknown, without collapsing these classes.
7. **Temporal state:** validity and recorded/revised times where the item makes temporal claims.
8. **Resolution state:** current, superseded, stale, missing, deleted or unresolvable source reference.
9. **Scope and authority:** the observer/profile/project scope and a clear indication that retrieved context is not itself authoritative source evidence.

The context returned to Hermes should include the reference metadata or a resolvable handle, not only unqualified text. If a provider cannot retain the structured fields, an OE-owned adapter or mapping layer may be needed. That possibility is not yet an implementation decision.

## Source-change and deletion semantics

A source update, move, correction or deletion should not silently rewrite the meaning or provenance of an already stored context item.

The OE relationship must eventually distinguish:
- a source record being superseded by a new revision;
- a source being moved while its identity remains stable;
- a source becoming unavailable;
- a source being intentionally deleted;
- a derived context item being corrected or forgotten independently of its source.

The context provider's local deletion operation cannot be assumed to propagate to the Wiki, source store, session history, logs or backups. Each copy and its deletion authority must be identified. Until then, stale or unresolvable references must remain visible rather than being represented as valid source links.

## Submodule consequence

Neither OpenViking's resource-linking implementation nor CortexLayer's page-link backend creates a reason to add those repositories as OE submodules. The parent should own any mapping contract, adapter and verification tests. Provider source remains an external dependency unless source-level co-development in the OE repository is separately justified.

## Unresolved questions

- Can OpenViking's resource URI be mapped to an LLM Wiki source-summary or raw-source identity without losing revision lineage?
- Does OpenViking's resource deletion path actually invoke the cleanup helper at the inspected pin, and which memory types remain after deletion?
- Can CortexLayer return page identifiers and provenance with recall results, or are page links internal to its backend?
- Can provider-specific metadata preserve an OE source/revision reference across extraction, update, merge and deletion?
- Should an OE-owned source-reference registry exist independently of any chosen memory provider?
- What is the acceptable local, self-hosted and hosted data boundary?

## Next bounded action

Reconstruct the required relationship between LLM Wiki source/knowledge records and agent-context items independently of provider choice. Establish what must be linkable, what counts as a stable revision and how stale/deleted references are represented. Then determine which candidate, if any, can implement that relationship with an OE-owned adapter.
