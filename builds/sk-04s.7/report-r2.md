# sk-04s.7 round 2 report

Branch `feat/sk-04s.7-settings-start`, tip `c0d74d6b`. Base `06ffe736`. Nothing pushed, no PR, no ticket status changed.

## Changed

Commits on the branch since round 1:

- `fec7fd4f` fix(sk-04s.7): read settings starts inside the ready loop
- `e399116f` feat(sk-04s.7): declare started_by as a launcher field
- `c0d74d6b` fix(sk-04s.7): fall back to Go wording when the stage log cannot read started_by

Round 1 commits (`5d4cef66`, `1be633c8`, `9681ade2`, `6c1bcc61`) are unchanged.

### Review item 1: no second `docket ready --go` read

- Legacy path (`go-state.py`): `startable` is now collected inside the existing `for row in ticket_rows("ready", "--go", *flags)` loop. A row with `started_by == "settings"` and a pickup in `START_PICKUPS` is appended there. The second read is gone.
- Board path (`go-state.py`): there is no ready loop on this path, so it keeps one `ticket_rows("ready", "--go", *flags)` call. That is the only ready read on the board path. I did not add a loop to the board path, because a second `For` over that iterable would make the contract test's AST lookup (`launcher_fields`, which takes the first matching `For` in `main`) ambiguous.
- `started_by` is declared in `docket_contract.py` `LAUNCHER_FIELDS['ready --go']`.

### Review item 2: launch must not fail on a label

- `launch.py` `selection_reason(ticket)` reads `docket show --json` and returns `started by settings` only when `started_by == "settings"`. Any failure (OSError or missing command, SubprocessError, bad JSON, non-object JSON) returns `Go ticket selected`. `prepare_build` uses it in place of the inline check.
- I did not take `started_by` from the ready row. `prepare_build` runs on the `go` path, which does not read ready rows at that point, so using the row would mean threading data through `start`. I kept `docket show` with the fallback, as the review allowed.

## Verified

Unit runs (in the worktree, `skills/dispatch/scripts`):

- `test_launch.py` (full): `Ran 376 tests ... OK`. This includes 4 new `SelectionReasonTest` tests: settings start named by source; owner Go and missing or null field give Go; failed show (FileNotFoundError, CalledProcessError, ValueError, JSONDecodeError) gives Go; a non-object reply gives Go.
- `test_go_state.py`: `Ran 94 tests ... OK`. The settings-start tests on both board and legacy paths pass, and owner Go is unchanged.
- `test_docket_contract.py`: 4 failures, listed below.

Gates, `closeout.py gate sk-04s.7 --gate-timeout 5400`, one invocation per gate, at `c0d74d6b`. Logs are at `/var/tmp/sk-04s.7-r2-gate-<n>.log`, summary at `/var/tmp/sk-04s.7-r2-gates.summary`.

| # | Gate | Result |
|---|---|---|
| 1 | `python3 scripts/check.py` | pass (rc 0) |
| 2 | `verify-factory-stage-log/check.py` | pass (rc 0) |
| 3 | `verify-factory-stage-log/mutants.py` | pass (rc 0) |
| 4 | `verify-merge-approval/check.py` | pass (rc 0) |
| 5 | `run_tests.py -s skills/dispatch/scripts` | FAIL (rc 1), 4 tests, see below |
| 6 | `run_tests.py -s scripts` | FAIL (rc 1), 1 test, see below |
| 7 | `uv run --python 3.9 ... -s skills/dispatch/scripts` | FAIL (rc 1), same 4 tests as gate 5 |
| 8 | `uv run --python 3.9 ... -s scripts` | FAIL (rc 1), same 1 test as gate 6 |

Failing tests, all with the same cause:

- Gates 5 and 7, `test_docket_contract.ContractCLI`:
  - `test_check_is_read_only`
  - `test_declare_writes_v1_to_dockets_home_relative_path`
  - `test_missing_or_unsupported_launcher_disables_issue_chat` (two subtests)
  - Error: `docket-contract: ready --go: missing field(s): started_by`
- Gates 6 and 8, `test_link.LinkCLI.test_apply_links_dispatch_and_declares_v1_without_touching_guard`:
  - Error: `link: launcher not declared: ready --go: missing field(s): started_by`

Cause: the installed docket's `docket contract --json` does not yet declare `started_by` in `launcher_fields["ready --go"]`. The contract fixture in `test_docket_contract.py` mirrors the installed docket, and `link.py --apply` runs the same check. I did not edit the fixture or work around the check.

Every failure in the eight gates is one of these 5 tests. No other test failed.

## Review (code-review: Standards, Spec, Risk, run inline)

- **Standards**: no Critical or Important findings. Helper naming and the `(OSError, ValueError, ...)` catch list follow the existing `go-state` and `launch` style. The `# comments` state the why (settings start is never Go; fallback wording).
- **Spec**: covered. Settings start listed as startable and labelled "started by settings", never "Go". Owner Go and Approve are unchanged, since they carry no `started_by`. The go-queue doc paragraph describes the behaviour. The slot-ranker test was not added, as the review allowed.
- **Risk**: `startable` sets `work` in the `emit` path, so a settings start keeps the coordinator working, which is the intent. Only `unclaimed`, `granted` and `waiting_for_slot` pickups are startable. Held, running and blocked settings starts are not. The `startable` key appears only when non-empty, so existing consumers of the JSON see no change when there are no settings starts.

No findings were left open.

## Not verified

- No live run against a docket that declares `started_by`. The installed docket emits the field on rows but does not declare it in contract output.
- The `SelectionReasonTest` tests were written in the same step as the helper, so I did not see them fail first. The helper is a 6-line function; the failure-path tests cover it directly.
- The `started_by` label on a live settings start is not exercised end to end. The fake-JSON tests cover it.

## Dependency

Docket must declare `started_by` in `launcher_fields["ready --go"]` (in `docket contract --json`). Until it does, gates 5–8 fail on the 5 tests above, and `link.py --apply` refuses. Once docket declares it, those gates should pass with no change in this branch. I have not re-run the gates since the declaration would only need the installed docket to change.

Publication is yours. I have not pushed.
