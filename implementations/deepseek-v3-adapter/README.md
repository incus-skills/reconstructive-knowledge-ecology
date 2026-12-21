# DeepSeek v3 source adapter and portable importer

This is a read-only, DSH-independent source adapter and a non-destructive portable importer for the explicitly supported DeepSeek export format v3. It has no Obsidian, LLM Wiki, Hermes, RAG or DSH dependency.

## Boundary

- The original ZIP is the byte-level source authority. The reader hashes and inspects it but never writes to it.
- Parsed manifest, user metadata, session index and session records remain distinct. Unknown source fields and unknown fragment types remain present in parsed source records.
- Source message-array order and ordered fragment arrays are retained. Parent/child indexes and active paths are separate derived views.
- Invalid current pointers, graph anomalies, duplicate ZIP members, unsafe paths, index mismatches and unsupported manifest versions fail explicitly; there is no fallback or silent repair.
- The portable bundle copies the original ZIP byte-for-byte and stores the derived graph/fragment index separately. All source members remain available inside the preserved ZIP.
- Existing bundle destinations are never overwritten. Re-importing the same verified source is an idempotent no-op; a different source revision or corrupted bundle is a conflict.

## Runtime and package boundary

The parent repository had no existing runtime, package metadata, source tree or test convention. This component is isolated under `implementations/deepseek-v3-adapter/` as a self-contained Python package, rather than introducing a repository-wide core package or selecting an architecture for future adapters.

Runtime: Python 3.11+; standard library only. Tests use `unittest`. No third-party runtime dependency, build backend, external application or service is required. Run from this directory:

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```

Run the fixed archive acceptance tests as well:

```sh
DEEPSEEK_V3_FIXTURE=/path/to/deepseek_data-2026-11-25.zip \
  PYTHONPATH=src python -m unittest discover -s tests -v
```

The real ZIP is intentionally not copied into Git. Its SHA-256, byte length and expected corpus counts are fixed in `tests/fixtures/deepseek-v3-2026-11-25.expected.json`; supply the original retained artifact to run the real-archive tests.

## Independently callable operations

- `read_archive(path)` returns a `SourceArchive` after package/member/index validation. It does not reconstruct message relationships.
- `read_member_bytes(source, member_name)` returns exact archived member bytes after verifying that the archive identity and member digest still match the captured inventory.
- `reconstruct_structure(source)` returns graph/path and fragment views from a `SourceArchive`, without changing source records.
- `inspect_archive(path)` is the convenience composition of source reading and structural reconstruction.
- `deepseek_v3_adapter.bundle.import_bundle(path, destination)` creates a portable source bundle containing `source.zip`, `bundle.json` and `structure.json`.

## Portable import bundle

Create a bundle at an explicit new destination:

```sh
PYTHONPATH=src python -m deepseek_v3_adapter.bundle \
  /path/to/deepseek_data-2026-11-25.zip \
  /path/to/new/deepseek-v3-bundle
```

The bundle is deterministic for the same source and adapter version:

- `source.zip` is an exact byte-for-byte copy of the original export.
- `bundle.json` records source identity, adapter/bundle version and the ordered member inventory (size, CRC and SHA-256).
- `structure.json` records source-index order, message order, parent/child relationships, roots, branches, current pointers, active/off-path paths and fragment inventory. It contains no replacement for the original message/fragment payloads; those remain in `source.zip`.

The importer stages beside the destination and commits by same-filesystem directory rename. A failed staging operation is rolled back; adapter-marked abandoned staging directories for the same destination can be recovered on retry. Existing valid same-source bundles return `unchanged`; different or damaged destinations are rejected, never overwritten. The implementation assumes one writer per destination; concurrent import coordination is not implemented.

## Inspection CLI

```sh
PYTHONPATH=src python -m deepseek_v3_adapter /path/to/export.zip
```

The CLI emits aggregate structural metadata only; it does not print `user.json` contents or message text.

## Scope exclusions

- Classic/older export formats are unsupported.
- Future v4+ formats require a specimen and separate compatibility review.
- No Obsidian projection, Markdown writer, source registry, attachment interpretation/extraction, multi-source runtime, context provision or knowledge reconstruction is implemented here.
- Graph semantics are structural; branch labels such as prompt editing/regeneration are not inferred by this adapter.

## Acceptance layers

1. **Source fidelity:** archive hash/size/member identity, exact raw member access, untouched parsed source records, source-array order, ordered fragments, unknown fields/types and incomplete messages.
2. **Structural reconstruction:** exact parent references, roots, child ordering, branch points, active path and off-active-path alternatives; invalid structures fail explicitly.
3. **Portable ingestion:** exact source copy, deterministic derived structure bundle, no-overwrite conflicts, same-source idempotence, staged rollback and stale-stage recovery.
4. **Projection fidelity:** deliberately not implemented here. A future projection must be a separate consumer and disclose preserved, transformed, inferred, omitted and unsupported material.
