# sk-xr6.115 report

## What changed
`skills/dispatch/scripts/test_closeout.py`, two env lines, in commit `33d87204`
(`fix(sk-xr6.115): pin go-state's /tmp warning in test_closeout's go-state runs`):

- `test_review_survives_failed_push_until_next_round`, the `unreported()` helper: `env = dict(self.env, BOARD_TEST='1', STALLED=json.dumps(board), GO_STATE_TMP_WARN_FRACTION='2')`
- `test_running_publish_is_not_unreported`, the publish gate: `self.env.update(BOARD_TEST='1', STALLED=json.dumps(board), GO_STATE_TMP_WARN_FRACTION='2')`

go-state.py is unchanged. No other test changed.

## Evidence
TDD, with `GO_STATE_TMP_WARN_FRACTION=0` exported in the shell:

- Red, before the pin (`python3 -m unittest` on both tests): `test_review_survives_failed_push_until_next_round` fails with `AssertionError: 0 != 4`. `test_running_publish_is_not_unreported` **passes**. Its assertions read only the `unreported` list, and the gate ends with `exit 9` whether go-state returns 0 or 4, so the fill level doesn't change what it checks. I pinned it anyway, as the brief asks. Log: `/var/tmp/sk-xr6.115-closeout-tmp/gate.log` is the gate log; the red and green logs are `/var/tmp/sk-xr6.115-closeout-tmp-red.log` and `/var/tmp/sk-xr6.115-closeout-tmp-green.log`.
- Green, after the pin, with `GO_STATE_TMP_WARN_FRACTION=0` still exported: both tests pass (`Ran 2 tests ... OK`).

## Review notes
- Standards: the env kwarg follows the `GO_STATE_TMP_WARN_FRACTION='2'` pattern from sk-xr6.113 in `test_go_state.py`. Pass.
- Spec: diff is exactly the two env lines the brief allows. Pass.
- Risk: test-only; no persistence, wire format, public API, shared config, or concurrency change. Nothing to flag. I did not run a subagent review.
- Findings: none open.

## Gates
Run once at HEAD `33d87204` with the brief's `closeout.py gate` form (`--gate-timeout 5400`, from `~/dev/utils/skills`), in the order listed:

1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

Result: `GATE_EXIT=0`, `gates fix/sk-xr6.115-closeout-tmp: ok`, passing HEAD `33d87204ca0fa8e510521554e85648b6ed93406d`. The gate wrapper is `/var/tmp/sk-xr6.115-closeout-tmp/gate.sh`; its terminal was `t890`, now exited.

The brief's second, shorter record form (without `--gate-timeout`) names the same eight commands. I did not run it again, since the run above already recorded them at this HEAD. Say if you want it repeated.

The gate queued for admission behind other builds' gates for most of its run, about 35 minutes in total. This is slot contention, not a failure.

## Remaining work
None for this ticket. Coordinator owns publication and closing sk-xr6.115.

## Try it
Not user-facing. No preview or walkthrough.

## Notes for coordinator
- The main checkout `~/dev/utils/skills` has uncommitted changes from other sessions (`.claude/settings.json`, several `builds/*/loop.md`). I did not touch them.
- The git commit hook printed a docket records-warning listing (uncommitted tickets and "no Go" notices). It's not from this change.
- Scratch: `/var/tmp/sk-xr6.115-closeout-tmp/` (gate wrapper and log). Remove when done.
