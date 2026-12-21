# Continuation trace — 2026-12-21 DeepSeek projection specimen selection

## Observer position

OI-01 remains active at the boundary between the tested DeepSeek v3 preservation/reconstruction layers and a not-yet-implemented projection consumer. The provisional projection fidelity contract exists; no Markdown renderer, Obsidian integration or sidecar schema has been selected.

The immediate bounded action was to select an actual source specimen for the projection experiment, not to implement a renderer or assume that a visually complete Markdown document would be reconstructively sufficient.

## Mandatory ingress

Read during this action:

- `AGENTS.md`
- `README.md`
- `docs/ingress/README.md`
- `docs/ingress/architectural.md`
- `docs/ingress/operational.md`
- `PROJECT-STATE.md`
- `PROGRESS.md`
- `docs/continuation/README.md`
- the latest DeepSeek continuation trace
- `docs/investigations/2026-12-21-projection-fidelity-contract.md`
- `docs/investigations/2026-12-17-outstanding-investigations.md`
- `implementations/deepseek-v3-adapter/README.md`
- `docs/investigations/2026-12-21-deepseek-v3-adapter-implementation-and-acceptance.md`

The live branch was checked through GitHub's branch endpoint before editing. At ingress it resolved to `80a6dca3d7e33d611bc094c734e502afcd7841ab`.

## Source artifact and inspection

The retained Library artifact `/deepseek/deepseek_data-2026-11-25.zip` was located and materialized for read-only inspection. It is 9,901,753 bytes. The expected archive SHA-256 recorded by the adapter acceptance report is `41cbce7153ae2d171d1272a1d52f36efe8d0a7e8f12713e1fc2bbfb3c29143df`.

The source ZIP was opened read-only. No archive member or source record was modified.

## Specimen selection

The primary specimen is the 540-message `Tree Reconstruction Lab` session:

- Session ID: `57fc2195-285e-47fa-8625-75f34431d72c`.
- Current pointer: `current_message_id=542`.
- Branch parent 378 (ASSISTANT) has USER children 379 and 385.
- Branch parent 482 (ASSISTANT) has USER children 483 and 485.
- Message 250 is an ASSISTANT record with source status `INCOMPLETE`, parent 249.
- Observed fragment types include REQUEST, RESPONSE, TOOL_SEARCH, READ_LINK and CONTENT_RISK.

This is a suitable first specimen because it contains branch alternatives, typed fragments and an incomplete record in one source session. Source-native branch relationships are preserved as observed. The source adapter does not classify branch semantics; any interpretation such as prompt editing must remain a separately attributable inference.

The 858-message `Docker Meta-stack` session remains a secondary stress specimen. It has branch parents 144 (six USER children), 164 (two USER children) and 300 (two USER children), and typed fragments, but no INCOMPLETE record. It should not be combined with the primary specimen merely to create an artificial single-session example.

Detailed selection and acceptance questions are recorded in [DeepSeek projection specimen selection](../investigations/2026-12-21-deepseek-projection-specimen-selection.md).

## Repository reconciliation finding

The live `PROGRESS.md` still contains a 27-test statement in its current-stopping-point section. The adapter implementation-and-acceptance report states 28 tests passed on Python 3.13.5 with the real archive supplied. This action did not run the test suite, so the discrepancy is recorded rather than silently resolved. Reconcile the stale progress statement against the implementation record and, if needed, a fresh test run in a suitable checkout.

## Completed in this action

- Re-read mandatory ingress and relevant contract/implementation records.
- Located and materialized the original ZIP from Library.
- Inspected the candidate Tree Reconstruction Lab session and its two branch points, incomplete message and fragment types.
- Inspected the Docker Meta-stack branch specimen as a secondary candidate.
- Created the specimen-selection investigation record.

No renderer, projection sidecar, Obsidian layout or target write was implemented. No adapter code was changed. No tests were run. No independent observer assessment was performed.

## Next bounded action

Use the existing adapter API and its separately derived reconstruction output to construct a minimal Markdown projection of the Tree Reconstruction Lab specimen, with source-addressable records around both branch points and the incomplete message. Let the sample determine the disclosure/lineage sidecar fields rather than selecting a sidecar format in advance.

Test mechanical fidelity separately from reconstructive usefulness. Preserve source-array order, active-path membership, off-path alternatives, typed fragment sequence and INCOMPLETE status. Distinguish source-native relationships from projection-created navigation. Do not infer a branch operation from child count alone.

Before claiming implementation or validation, inspect the actual adapter API and execute the relevant tests in a suitable checkout. Keep the source archive and portable bundle unchanged.
