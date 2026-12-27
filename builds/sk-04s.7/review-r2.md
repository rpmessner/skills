# Review: sk-04s.7 r2 at c0d74d6b (base 06ffe736)

## Spec
- Item 1 fixed. The legacy path reads `started_by` inside the existing `ready --go` loop, and `started_by` is in `LAUNCHER_FIELDS['ready --go']`. The board path has no ready loop, so it keeps one `ready --go` read. That is the only ready read on that path and the contract declares the field it reads. Accepted.
- Item 2 fixed. `selection_reason` falls back to "Go ticket selected" on any failure (missing command, error, bad JSON, non-object reply), with tests for each case.
- Gates 5 to 8 fail only on the contract tests (`test_docket_contract.ContractCLI` and `test_link.LinkCLI.test_apply_links_dispatch_and_declares_v1_without_touching_guard`): "ready --go: missing field(s): started_by". This was expected. docket-n0r.12 (docket PR 621, d02f13f6) declares the field. Publish waits until the installed docket includes it, and the publish gates confirm it.

## Standards, Risk
- No findings. The catch list and comments match the go-state and launch style. `startable` appears only when it is non-empty.

Verdict: pass. Publish after the installed `docket contract --json` lists `started_by`.
