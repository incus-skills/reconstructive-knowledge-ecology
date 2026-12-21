# DeepSeek v3 source adapter (standalone pilot)

This is a read-only, DSH-independent source adapter for the explicitly supported DeepSeek export format v3. It has no Obsidian, LLM Wiki, Hermes, RAG or DSH dependency.

## Boundary

- The original ZIP is the byte-level source authority. The adapter hashes and reads it but never writes to it.
- Parsed manifest, user metadata, session index and session records remain distinct. Unknown source fields and unknown fragment types remain present in parsed source records.
- Source message-array order and ordered fragment arrays are retained. Parent/child indexes and active paths are separate derived views.
- Invalid current pointers, graph anomalies, duplicate ZIP members, unsafe paths, index mismatches and unsupported manifest versions fail explicitly; there is no fallback or silent repair.
- Extra ZIP members are inventoried. This first pilot does not interpret attachment references or export Markdown.

## Runtime and package boundary

The parent repository has no existing runtime, package metadata, source tree or test convention. This pilot is therefore isolated under `implementations/deepseek-v3-adapter/` as a self-contained Python package, rather than introducing a repository-wide core package or selecting an architecture for future adapters.

Runtime: Python 3.11+; standard library only. Tests use `unittest`. No third-party runtime dependency, build backend, external application or service is required. Run from this directory:

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
```

Run the fixed archive acceptance test as well:

```sh
DEEPSEEK_V3_FIXTURE=/path/to/deepseek_data-2026-11-25.zip \
  PYTHONPATH=src python -m unittest discover -s tests -v
```

The real ZIP is intentionally not copied into Git. Its SHA-256, byte length and expected corpus counts are fixed in `tests/fixtures/deepseek-v3-2026-11-25.expected.json`; supply the original retained artifact to run that acceptance test.

## Independently callable operations

- `read_archive(path)` returns a `SourceArchive` after package/member/index validation. It does not reconstruct message relationships.
- `reconstruct_structure(source)` returns graph/path and fragment views from a `SourceArchive`, without changing source records.
- `read_member_bytes(source, member_name)` returns the exact archived member bytes after verifying that the archive identity and member digest still match the captured inventory.\n- `inspect_archive(path)` is the convenience composition of source reading and structural reconstruction.

This separation makes source fidelity testable independently of structural reconstruction.

## Inspection CLI

```sh
PYTHONPATH=src python -m deepseek_v3_adapter /path/to/export.zip
```

The CLI emits aggregate structural metadata only; it does not print `user.json` contents or message text.

## Scope exclusions

- Classic/older export formats are unsupported.
- Future v4+ formats require a specimen and separate compatibility review.
- No Obsidian projection, Markdown writer, source registry, archive mutation, attachment extraction, import transaction, idempotent target write or recovery mechanism is implemented here.
- Graph semantics are structural; branch labels such as prompt editing/regeneration are not inferred by this adapter.

## Acceptance layers

1. **Source fidelity:** archive hash/size/member identity, untouched parsed source records, source-array order, ordered fragments, unknown fields/types and incomplete messages.
2. **Structural reconstruction:** exact parent references, roots, child ordering, branch points, active path and off-path alternatives; invalid structures fail explicitly.
3. **Projection fidelity:** deliberately not implemented by this source adapter. A future projection must be a separate consumer and disclose preserved, transformed, inferred, omitted and unsupported material.
