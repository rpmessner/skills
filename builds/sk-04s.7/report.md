# sk-04s.7 report: settings starts in go-state

Worktree: `~/dev/utils/skills-worktrees/sk-04s.7-settings-start` on `feat/sk-04s.7-settings-start`, base `06ffe736`.
Passing HEAD: `6c1bcc61`. Not pushed; no PR opened.

## What changed

- `skills/dispatch/scripts/go-state.py`
  - `settings_start(row)` and `settings_starts(rows)` list a `ready --go` row as startable when `started_by == "settings"` and its pickup is `unclaimed`, `granted` or `waiting_for_slot`.
  - Each entry is `{id, title, label: "started by settings"}`. Nothing says "Go" for it, and `go` is never set.
  - `emit()` gained `startable`; the output key `startable` appears only when non-empty, and counts as work.
  - Board path and legacy path both pass `startable`. Both call `docket ready --go` once more for it. That read is new on the board path.
- `skills/dispatch/scripts/launch.py` (`prepare_build`): the stage-log reason reads `started by settings` for a settings start, `Go ticket selected` otherwise. This adds a `docket show <ticket> --json` call on every non-self prepare.
- `skills/dispatch/go-queue.md`: one paragraph on settings starts.
- `skills/dispatch/scripts/test_go_state.py`: `ticket()` takes `started_by`; the mock's `ready --go` returns `[]` on the board path when no queue is given; new tests for startable-and-labelled, held/building not startable, and owner Go unchanged, plus a board-path startable test.

Commits:

- `5d4cef66` feat(sk-04s.7): list settings starts as startable in go-state
- `1be633c8` feat(sk-04s.7): name settings starts in the prepare stage log
- `9681ade2` docs(sk-04s.7): describe settings starts in go-queue
- `6c1bcc61` fix(sk-04s.7): keep the legacy ready loop as the contract expects

## Checks against the brief

- Settings start, no owner Go: listed as startable, labelled `started by settings`, no `go` key, no "Go" in the output. Covered by `test_settings_start_is_startable_and_labelled_settings_never_go` and the board-path test.
- Held or building settings start: not startable. Covered by `test_settings_start_held_or_running_is_not_startable`.
- Owner Go and rows with no `started_by`: unchanged. Covered by `test_owner_go_and_no_settings_field_are_unchanged`.
- Slot ranker picks it: **not tested here.** The ranking lives in docket (`slot ask` / `capacity`), and `launch.py` does not filter on `go`. `launch.py` accepts the pickup unchanged, so a settings start with `unclaimed` or `granted` pickup goes through the same path as any other start. There is no fake-JSON test that shows the ranker choosing a settings start. That needs a docket-side check, or a fake `capacity` fixture in `test_launch`.

## Contract gap (needs a docket ticket)

`docket_contract.py` lists the `ready --go` fields Dispatch reads. `started_by` is not in docket's declared contract (`docket contract --json`), and I did not add it to Dispatch's `LAUNCHER_FIELDS`. Adding it would make `link.py --apply` fail on the installed docket until docket declares the field. Until then, Dispatch reads a field docket's contract does not declare. Follow-up: docket declares `started_by` in `launcher_fields["ready --go"]`; then Dispatch adds it to `LAUNCHER_FIELDS`.

The first gate run caught this: `test_declares_fields_read_by_board_and_launcher` failed because the legacy loop's read was moved into a variable. The loop is back to its original form in `6c1bcc61`. The `startable` read is now a separate `settings_starts(...)` call, which the contract test does not follow.

## Hooks

`~/.claude/hooks/stalled-go.py` and `recorded-asks.py` contain no `go` or `started_by` handling (grep only; not read in full). No dotfiles ticket is needed from this build.

## Evidence

- `test_go_state`: 94 tests, OK (before the last fix).
- `test_launch`: 372 tests, OK (before the last fix; the last fix touches only `go-state.py` and the contract test).
- `test_docket_contract` + `test_go_state` after the last fix: 104 tests, OK. `docket_contract.py check` (live): compatible with Dispatch.

## Gates

Run from the main checkout root via `closeout.py gate sk-04s.7 --gate-timeout 5400`, in this order:

1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

- First run at `9681ade2`: gates 1–4 passed; gate 5 failed (`test_docket_contract`, the legacy-loop issue above). Log: `builds/sk-04s.7/gate-fail-1.log`.
- Second run at `6c1bcc61`: all eight passed (`gates feat/sk-04s.7-settings-start: ok`). Log: `/var/tmp/sk-04s.7-gates2.log`.

## Review (Standards, Spec, Risk)

- Standards: the new helpers follow the module's existing style. No new dependencies.
- Spec: settings starts are startable and labelled; owner Go is unchanged. The ranker check is open (above).
- Risk: the board path makes one extra `docket ready --go` read per go-state call; the prepare path makes one extra `docket show` per prepare. Both are read-only. If `docket show` fails on an old docket, prepare fails. Old dockets without `started_by` return no settings row, so the new `docket show` only reads the field.

## Remaining work

1. Docket: declare `started_by` in the consumer contract for `ready --go`.
2. Dispatch: add `started_by` to `LAUNCHER_FIELDS` after (1).
3. Test: a fake-JSON check that the slot ranker picks a settings start.

No ticket status was changed. Nothing was pushed.
