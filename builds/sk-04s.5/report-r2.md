# sk-04s.5 report, round 2

Tip: `0ee24c046666290f5fd83b7b67c4f04b167d3ee9` (branch `feat/sk-04s.5-custom-steps`, base `06ffe736`).

## Changes

Commits on the branch, after round 1 (`6e33e602`):

- `0d445d1f` fix(sk-04s.5): record an unreadable rule copy at launch
  - `launch.py`: `rule_copy` returns the reason when a saved or existing copy's `custom_steps` cannot be read. `prepare` and `prepare_round` record `- Custom steps: unreadable (<reason>)` in loop.md. Nothing is saved for that build.
  - `test_launch.py`: `test_unreadable_rule_copy_is_recorded_and_saves_no_custom_steps`.
- `0ee24c04` fix(sk-04s.5): refuse publish and install without a readable steps file
  - `closeout.py`: `require_custom_steps` runs in `check_publish` (after the gates, before merge) and in `check_install` (before install and the after-merge steps). A loop with a saved or existing `Rule copy` refuses, exit 2, while `custom-steps.json` is missing or unreadable. The message names the file, the rule copy path, and the launch record if there is one. Builds with `unavailable` or `none` run as before.
  - `test_closeout.py`: after-merge step past its limit is a failure (`test_after_merge_step_past_its_limit_is_a_failure`). Publish refuses a missing file, a file that is not JSON, and names the launch record when it was unreadable. Install refuses a missing file.
  - `skills/dispatch/closeout.md`: one sentence on the refusal and the launch record.

## Tests

- `test_launch -k unreadable -k custom_steps -k keeps_the_custom -k saves_no`: 5 tests, OK.
- `test_closeout` (full closeout module, 55 tests): 1 failure on my own assertion (after-merge refusal checked the absolute path; the message uses the `builds/x-1/...` form). Fixed. The refusal test then passed alone (1 test, OK). The full module was not re-run after this one-line fix; the eight gates below include the full `skills/dispatch/scripts` suite at the final tip.
- TDD order: I did not see the new round-2 tests fail before writing the implementation. The first run failed on exit code (I expected 1, refusals exit 2) and a misnamed test, both fixed.

## Review

`code-review` (Standards, Spec, Risk) was run on the round-2 diff by reading it against the brief. No Critical or Important findings. Risk notes: an unreadable rule copy fails closed at publish and install; relaunch does not repair a saved copy (the refusal says to copy `custom_steps` into the file by hand).

## Gates

Run with `closeout.py gate sk-04s.5 --gate-timeout 5400` from `~/dev/utils/skills` in terminal t888. Record: `~/dev/utils/skills/builds/sk-04s.5/gates.json`, tip `0ee24c04`.

| # | Command | Exit |
|---|---------|------|
| 1 | `python3 scripts/check.py` | 0 |
| 2 | `python3 .claude/skills/verify-factory-stage-log/check.py` | 0 |
| 3 | `python3 .claude/skills/verify-factory-stage-log/mutants.py` | 0 |
| 4 | `python3 .claude/skills/verify-merge-approval/check.py` | 0 |
| 5 | `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts` | 0 |
| 6 | `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts` | 0 |
| 7 | `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts` | 0 |
| 8 | `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts` | 0 |

## Known gaps

- Decision 38 (the stricter of the saved copy and current settings at merge) is not implemented; out of scope, for the coordinator to file.
- After-merge step failures show only in the exit status and `steps-after_merge.json`.
- Relaunch does not repair an unreadable saved copy; the owner copies `custom_steps` into `custom-steps.json` by hand.
