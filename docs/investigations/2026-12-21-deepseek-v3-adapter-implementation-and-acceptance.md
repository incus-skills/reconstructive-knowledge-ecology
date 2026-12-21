# DeepSeek v3 adapter implementation and acceptance results

## Status

- **Status:** Source-fidelity reader, structural reconstruction and portable source-bundle importer implemented and tested against the supplied v3 archive.
- **Implementation:** `implementations/deepseek-v3-adapter/`.
- **Scope:** Read-only DeepSeek v3 package reader, separately callable structural reconstruction operation and non-destructive portable ingestion bundle.
- **Runtime tested:** Python 3.13.5, standard library only. The code targets Python 3.11+; Python 3.11 itself has not yet been exercised.
- **No integration:** No Obsidian, LLM Wiki, Hermes, DSH, RAG, external service or third-party runtime dependency.
- **Not implemented:** Markdown/Obsidian projection, attachment interpretation/extraction, persistent multi-source registry, cross-source runtime or target-specific projection idempotence/recovery. Portable source-bundle idempotence and staging recovery are implemented.

## 1. Repository investigation and package boundary

The current working branch was inspected recursively before creating the implementation. Its 50 tracked paths comprised project guidance, ingress, investigation/continuation records, skills provenance notes and historical perturbation material. There was no source package, runtime metadata, dependency manifest, build configuration, test scaffold or CI workflow. The newer `main` tree was also inspected; it contained 23 paths, all documentation-oriented, with no competing implementation convention. No local source package or runtime could therefore be reused.

The implementation is isolated at `implementations/deepseek-v3-adapter/`. This is deliberately a bounded pilot package, not a new repository-wide core namespace and not a claim that all future source adapters belong in the same package. The chosen runtime is Python 3.11+ because the task is ZIP and JSON inspection, graph validation and content hashing; the implementation uses only the standard library (`zipfile`, `json`, `hashlib`, `pathlib`, `dataclasses`, `argparse`, `unittest`). There is no build backend or installation step: the component runs directly from its `src/` directory via `PYTHONPATH`. This avoids adding a package manager, external dependency or root-level project structure before a broader runtime contract exists.

This placement is a provisional implementation boundary, not a final OE₁ component decomposition.

## 2. Separation of operations

The public API keeps source reading and structural reconstruction separately callable:

- `read_archive(path) -> SourceArchive`: validates ZIP/package integrity, explicit v3 version, required members, session-index/file correspondence and index message counts. It retains parsed source records and their fields/order. It does not reconstruct message relationships or interpret fragment semantics.
- `reconstruct_structure(source) -> ArchiveSnapshot`: builds a separate graph index and fragment inventory from the source records. It does not mutate or reorder them.
- `inspect_archive(path)`: convenience composition of the two operations.
- `python -m deepseek_v3_adapter <archive.zip>`: aggregate-only CLI; it does not print user metadata or conversation content.

The original ZIP remains the byte-level authority. The adapter records archive size/hash and per-member size, CRC, compressed size and SHA-256. It reads every member, thereby checking member CRCs, but never writes to the archive. Source message arrays remain in their original order; session records follow the source session-index order; fragment arrays remain ordered. The real-archive acceptance test checks the observed session/message field inventory and verifies that graph source-order IDs exactly match each original message array. Parent/child indexes preserve child order from the source message array. The selected current path and off-path set are separate derived tuples.

Unknown fragment types and extra archive members remain present in the source records/member inventory. The adapter does not assign unknown fragments invented semantics. Four INCOMPLETE records remain available in the source records and are counted separately.

Structural anomalies are explicit errors: duplicate member names, unsafe paths, missing required members, unsupported versions, index/file mismatches, message-count mismatches, duplicate message IDs, unresolved parents, cycles, invalid roots/disconnection, invalid current pointers and non-leaf current pointers. No pointer fallback, graph repair, sorting or branch-operation classification is performed.

## 3. Acceptance corpus

The real export is not copied into Git. Its retained Library artifact is the fixed external fixture. The companion expected-value record is `tests/fixtures/deepseek-v3-2026-11-25.expected.json`; it pins the archive SHA-256, byte length and expected structural counts.

- SHA-256: `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df`
- Size: 9,901,753 bytes
- 54 members; 51 indexed sessions; 7,714 messages
- 7,302 active-path and 412 off-active-path messages
- 18 branch points; four INCOMPLETE messages
- 8,035 fragments: REQUEST 3,857; RESPONSE 3,857; TOOL_SEARCH 147; CONTENT_RISK 114; READ_LINK 60
- No unknown fragment types or non-session members beyond manifest, user metadata and session index.

The archive acceptance test requires `DEEPSEEK_V3_FIXTURE` to point to the original ZIP. Synthetic tests independently exercise malformed and edge-case structures.

## 4. Test coverage and observed result

**27 tests passed** with the real archive supplied, using Python 3.13.5:

- Real archive hash, size, version, member/session/message counts and fragment counts.
- Active/off-path and branch-point totals; INCOMPLETE count.
- Source message order, session-index order and fragment order.
- Unknown source fields and unknown fragment payload preservation.
- Source read succeeds independently of graph reconstruction; invalid parent data remains visible to the source layer and fails only when structural reconstruction is requested.
- Invalid/missing current pointer and non-leaf pointer rejection.
- Duplicate message IDs, missing parents, cycles and index count/session-file mismatches.
- Unknown manifest version rejection.
- Duplicate ZIP member, unsafe path and corrupted CRC rejection.
- Extra payload member inventory rather than silent omission.
- Repeated inspection determinism, exact raw member retrieval, detection of post-read archive mutation and confirmation that the source ZIP bytes remain unchanged.
- Portable bundle byte-exact source copy, member inventory, deterministic structure output, same-source idempotence, different-source no-overwrite conflict, corrupted-bundle rejection, staging rollback, stale-stage recovery and real-archive bundle creation/re-import.

Run:

```sh
cd implementations/deepseek-v3-adapter
DEEPSEEK_V3_FIXTURE=/path/to/deepseek_data-2026-11-25.zip \
  PYTHONPATH=src python -m unittest discover -s tests -v
```

Without the environment variable, the synthetic tests run and the real-archive acceptance test is skipped. The CLI can be checked with:

```sh
PYTHONPATH=src python -m deepseek_v3_adapter /path/to/deepseek_data-2026-11-25.zip
```

The local test run also completed `compileall`. No CI workflow was added because the repository has no existing CI convention and Python-version matrix has not been established.

## 5. Portable source-bundle importer

The source adapter now has a separate `import_bundle(source, destination)` operation. It creates a portable directory with three files:

- `source.zip`: byte-for-byte copy of the original provider export.
- `bundle.json`: bundle/adapter version, source archive identity and ordered per-member inventory (size, compressed size, CRC32 and SHA-256).
- `structure.json`: derived session-index order, source message order, roots, parent/child relationships, branch parents, current pointers, active/off-path paths and fragment inventory.

The original message/fragment payloads are not duplicated into a transformed representation; they remain in the exact copied source ZIP. The derived structure file is explicitly a separate projection of those records.

The bundle writer:
- stages beside the destination and commits by same-filesystem directory rename;
- verifies the copied archive hash and size;
- emits deterministic JSON without an import timestamp;
- returns `unchanged` when an existing verified bundle has the same source hash;
- rejects different, incomplete or corrupted destinations rather than overwriting them;
- removes adapter-marked stale staging directories for the same destination on retry;
- cleans up its staging directory after an ordinary failed write.

The implementation assumes one writer per destination. Concurrent import coordination is not implemented. The bundle is additive and does not mutate the original source archive. This is a bounded source-preservation policy for this pilot, not a general repository-wide source-custody decision.

CLI:

```sh
PYTHONPATH=src python -m deepseek_v3_adapter.bundle source.zip /path/to/new-bundle
```

## 6. Acceptance-layer status

| Layer | Status | Boundary |
|---|---|---|
| Source fidelity | Implemented and tested | ZIP/package records, parsed source fields, message/fragment ordering, opaque unknowns and archive identity |
| Structural reconstruction | Implemented and tested | Parent/child graph, roots, branches, current pointer, active path and off-path alternatives |
| Portable ingestion | Implemented and tested | Exact source ZIP copy, separate derived structure bundle, idempotence, conflict and staging recovery |
| Projection fidelity | Not implemented | Markdown/Obsidian is a future independent consumer; transformations and omissions must be disclosed |

The repeated-inspection test establishes deterministic, read-only source inspection. The portable bundle tests establish bundle-level idempotence and staging recovery; they are **not** Obsidian/Markdown projection idempotence or source-evidence regeneration tests. No Markdown regeneration or source-evidence restoration test has yet been performed.

## 7. Remaining work

1. Add deeper source-record preservation checks where needed, including raw member access/lineage ergonomics and the full observed field inventory.
2. Decide whether source reading should expose additional diagnostics for future v3 variants without relaxing strict validation of known required invariants.
3. Exercise the supported runtime on Python 3.11 and add CI only after a repository-level runtime policy is justified.
4. Design a separate projection contract. Keep Markdown/Obsidian outside this package; test reversible writes, deterministic regeneration, target idempotence, re-import and recovery there.
5. Continue the parallel DSH-free runtime investigation without treating this source adapter as the future core ontology or assuming every source terrain has a parent graph.

The package is a tested source-preserving DeepSeek v3 importer into a portable bundle. It is not the DSH-free runtime or an Obsidian projection.


## Governing acceptance distinction

This first component exercises the first two parts of the project's acceptance distinction:

- Successful ingestion preserves the source.
- Successful reconstruction recovers its load-bearing structure.
- Successful operation makes that structure available for continuing inquiry.

The third part remains an OE runtime and projection objective. The source adapter alone does not make the ecology operationally available to a human or agent.
