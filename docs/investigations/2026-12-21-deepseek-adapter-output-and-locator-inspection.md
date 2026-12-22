# DeepSeek v3 adapter output and locator inspection

## Status and boundary

- Investigation: OI-01 projection fidelity.
- Status: adapter serializer shape inspected; source-relative locator derivation and the local projection specimen validated; byte-for-byte inspection of an existing portable bundle remains pending because no bundle directory or bundle files were present in the active working runtime or the Library listing.
- Repository branch at inspection: `investigation/candidate-affordance-reconnaissance`.
- Repository commit inspected: `45c7323bf4935681694b4531e2b9bca918f67786`.
- Adapter files inspected: `implementations/deepseek-v3-adapter/src/deepseek_v3_adapter/reader.py` and `bundle.py`.
- Original archive and extracted session were read-only. No adapter code or tests were changed or rerun.

## Pinned source evidence

- Archive: `deepseek_data-2026-11-25.zip`.
- Archive SHA-256, recomputed from the mounted original ZIP: `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df`.
- ZIP integrity: 54 members; `testzip()` reported no failing member.
- Docker Meta-stack session ID: `fd900b12-c0ae-4bd4-9155-cdc3fb1faa08`.
- Source member: `chat_sessions/fd900b12-c0ae-4bd4-9155-cdc3fb1faa08.json`.
- Session JSON SHA-256: `94b453b2c754c204ad3cb634939dac161d18c3af04451d67af6fe71dff96fc09`.
- The ZIP member bytes equal the separately materialized session JSON bytes.

## What the committed bundle serializer exposes

The committed `bundle.py` defines three bundle files:

1. `source.zip`: exact source archive copy.
2. `bundle.json`: source identity, adapter/bundle versions, ordered source-member inventory (name, size, compressed size, CRC32, SHA-256), and file identity records for `source.zip` and `structure.json`.
3. `structure.json`: separately derived structural output.

The `structure.json` payload includes:

- structure format/version and source archive SHA-256;
- session and message totals;
- session index order;
- for each session: source member path, ordered `source_message_order` IDs, roots, `parent_by_id`, `children_by_parent`, branch parent IDs, current message ID, active path and off-active path;
- aggregate fragment-type counts, incomplete-message count and unknown fragment types.

The serializer does **not** explicitly serialize a per-message numeric source-array index. It does serialize `source_message_order`, so the index is deterministically derivable by enumerating that ordered ID array and is cross-checkable against `messages[i].id` in the preserved source member.

The serializer does **not** serialize per-message fragment locators, fragment indices or per-message fragment-type sequences in `structure.json`. It records aggregate fragment counts only. The exact ordered fragment arrays remain in `source.zip`; a fragment locator is derivable by resolving the message's source-array index and then indexing `messages[i].fragments[j]`.

These are omissions from the derived structural file, not losses from the source bundle. The projection/lineage layer should make the derived locators explicit rather than changing the adapter's responsibility.

## Locator contract for the projection

For this specimen, an unambiguous parsed-source locator is:

- archive identity: source archive SHA-256;
- member path: `chat_sessions/fd900b12-c0ae-4bd4-9155-cdc3fb1faa08.json`;
- message source-array index: zero-based `messages[i]`;
- message identity: source-native `id`;
- fragment index: zero-based `messages[i].fragments[j]`;
- fragment type and canonical fragment digest as integrity/cross-check fields.

The source-native `parent_id` is recorded separately from the locator. Active-path index is a reconstructed position in the path derived from `current_message_id`; it is not the source-array index and must not be substituted for it.

No byte-offset locator into the JSON byte stream is provided. Parsed member path plus array indices is the declared locator strategy for this pilot.

## Branch interpretation correction

Direct inspection of the parent and child records supports two different interpretations, not one category for all branches:

- Parent 144: prompt-editing/reformulation alternatives.
- Parent 164: prompt critique/reframing alternatives.
- Parent 300: divergent continuations with apparent topic shifts. Its parent response concerns slow installation of `apache2-utils`; child 301 reports a Uptime Kuma/Traefik state change, while child 483 asks about adding Forgejo to Komodo. Their semantic relation to the immediate parent is weak or unresolved.

The source-native fact is the parent/child graph. The semantic labels remain provisional observer interpretations. Parent 300 must not be classified as prompt editing.

## Local projection specimen validation

The pre-existing local draft contains 13 selected messages (all three multi-child parents and their direct children) and 14 fragments. A read-only validation against the mounted source confirmed:

- every selected message ID, parent ID, role, status and source-array index;
- every selected fragment index, type and canonical JSON SHA-256;
- active-path membership and active-path indices independently derived from `current_message_id`;
- branch child order and selected active child;
- archive and session SHA-256 values;
- exact equality between the ZIP member bytes and the materialized session JSON.

The local draft's branch-300 interpretation is already corrected. Its earlier provenance wording saying the archive digest was inherited and not reverified is stale and should be refreshed before the draft is treated as a current projection artifact.

This validation is artifact-level checking of the projection draft, not a rerun of the adapter test suite and not proof of byte-for-byte regeneration by the adapter.

## Importer execution and persistence evidence

The supplied historical reference correctly reports `import_bundle()` as implemented and included in the tested adapter milestone. Inspection of the committed implementation confirms that it creates `source.zip`, `bundle.json` and `structure.json`; stages output beside the destination; verifies the copied source; commits by directory rename; and supports same-source idempotence, no-overwrite conflicts and staging recovery.

The tests establish that this operation executes. In particular, `RealExportBundleAcceptanceTests.test_real_archive_import_bundle_is_byte_exact_and_reproducible` calls `import_bundle()` twice against the real archive, reads and checks the three output files, and verifies the source digest, 54-member inventory, 51 sessions, 7,714 messages and 412 off-active-path messages. Crucially, the test places its destination inside `tempfile.TemporaryDirectory()`. The directory is removed when the test exits. Thus the reported passing test establishes **successful transient bundle creation and re-import within the test**, not persistence of a retrievable bundle instance.

The Library search performed during this continuation surfaced the Markdown projection and lineage drafts, but no portable bundle files or execution record identifying a retained destination. The user's account search also found sessions mentioning `structure.json` and `bundle.json` without corresponding file references in those sessions or their DOM. These observations do not prove that no bundle was ever created elsewhere; they do mean that no persisted instance is currently evidenced by the inspected repository, test, Library or session-reference evidence.

The evidential states are therefore:

| State | Finding |
|---|---|
| Designed output | Established by the importer contract |
| Implemented operation | Established by committed `import_bundle()` |
| Executed operation | Established for the real archive by the acceptance test; output is temporary |
| Persisted/retrievable instance | Not evidenced |

## Next bounded action

Do not search indefinitely for an assumed existing bundle and do not rerun the importer to manufacture historical evidence. Proceed with the projection contract using the hash-verified original archive, the inspected adapter implementation and the already validated source-relative locators. Treat `source.zip`/`bundle.json`/`structure.json` as the adapter's portable-ingestion contract, not as an observed persisted artifact instance. If a retained bundle is later located, its actual bytes can be verified as an additional evidence item. No adapter modification or adapter test rerun is warranted.
