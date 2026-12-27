# sk-04s.5 round 3 report

Branch `feat/sk-04s.5-custom-steps`, worktree `~/dev/utils/skills-worktrees/sk-04s.5-custom-steps`. Tip `c79172b3daba351ad851a7d917d80ccb08da2f53`. Nothing pushed; no PR opened.

Browser checks: None
Design: None

## What changed

Round 2 refused publish and install for every build launched before this feature: those loops have `Rule copy: saved ...` and no `custom-steps.json`. Round 3 fixes that by making launch record the outcome and closeout read the record.

- Launch (`prepare` and `prepare_round`) always writes a `Custom steps` line when there is a rule copy: `saved N` when it saves the steps file, or `unreadable (<reason>)` when the copy cannot be read. A build with no copy gets no line.
- `require_custom_steps` refuses only when the line says `unreadable`, or says `saved` while `custom-steps.json` is missing or unreadable. The refusal names the file and the fix.
- `custom_steps` runs steps only when the line starts with `saved `. A loop with no `Custom steps` line (every build launched before this change) runs no steps, even if a file exists. This is the literal reading of the brief.
- `closeout.md`, the "Project steps" paragraph, describes the record.

## Commits

- `b0872223` fix(sk-04s.5): record saved custom steps at launch (launch.py, test_launch.py)
- `3b0ba416` fix(sk-04s.5): run steps only for launches that recorded them (closeout.py, test_closeout.py)
- `8caecbe9` docs(sk-04s.5): describe the Custom steps record in closeout (closeout.md)
- `c79172b3` refactor(sk-04s.5): name the launch record value apart from the file handle (launch.py)

## Evidence

TDD: the new tests were run red before the implementation.
- `test_launch -k records_the_steps -k saves_the_rule_copy`: 2 FAIL (no `Custom steps: saved 1` line).
- `test_closeout -k pre_feature -k refuses_a_rule_copy`: 2 FAIL (pre-feature publish and install refused).

After the change:
- Focused `test_launch` filter (records_the_steps, saves_the_rule_copy, unreadable, custom_steps, keeps_the_custom, saves_no): 7 tests OK.
- Focused `test_closeout` filter (pre_feature, refuses, launch, not_json, past_its_limit, after_merge, passing, failing, timeout): 69 tests, one failure. That failure was a round-2 assertion on the old message wording, which I updated to the new wording. The `unreadable` subset then passed (3 tests).
- Full `test_launch`: 377 tests OK (exit 0), after the final rename.
- Full `test_closeout` has not been run on its own this round; the gates below run it.

New tests:
- `test_pre_feature_rule_copy_without_a_launch_record_publishes_without_steps`
- `test_pre_feature_rule_copy_after_merge_installs_without_steps`
- `test_round_that_first_gets_the_rule_copy_records_the_steps_it_saved`
- The `saves_the_rule_copy` test now also asserts the `saved 1` line.

## Review (code-review: Standards, Spec, Risk; run inline, no subagents)

- Standards: one finding, fixed in `c79172b3`. In `prepare`, the local holding the record value shadowed the loop file handle used later in the same function.
- Spec: launch records `saved N` or `unreadable (...)` as the brief asks. Open point, disclosed: a build with no rule copy gets no `Custom steps` line at all, since there is nothing to record. Closeout treats that the same as a pre-feature build, so it runs no steps.
- Risk: no Critical or Important findings. Pre-feature loops keep working with no steps. Unreadable copies and saved-but-missing files refuse. A saved record with `saved 0` runs no steps. The record is written before the loop file, in the same write, so a launch that fails midway leaves no record.
- Fixed Critical/Important: none found, so none to fix.

## Remaining work and known gaps

- A relaunch does not repair an unreadable saved copy. The refusal tells the coordinator to copy the steps by hand and set the line to `saved N`.
- Decision 38 of the project-settings spec is not implemented. Out of scope; the coordinator files it.
- After-merge step failures are visible only through the exit status and `steps-after_merge.json`.
- Sibling tickets sk-04s.8, sk-04s.9 and sk-04s.11 touch factory.yaml, FACTORY_STEPS and closeout.py. My diff does not touch factory.yaml or FACTORY_STEPS, and no stage or event was added, so `verify-factory-stage-log` is only run as a gate.

## Final gate output

Command: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.5 --gate-timeout 5400 --gate ...)`, run in terminal t88x (`hc run --bg --name sk-04s5-gates-r3`). Record: `~/dev/utils/skills/builds/sk-04s.5/gates.json`, tip `c79172b3daba351ad851a7d917d80ccb08da2f53`.

| # | Command | Exit |
|---|---|---|
| 1 | `python3 scripts/check.py` | 0 |
| 2 | `python3 .claude/skills/verify-factory-stage-log/check.py` | 0 |
| 3 | `python3 .claude/skills/verify-factory-stage-log/mutants.py` | 0 |
| 4 | `python3 .claude/skills/verify-merge-approval/check.py` | 0 |
| 5 | `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts` | 0 |
| 6 | `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts` | 0 |
| 7 | `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts` | 0 |
| 8 | `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts` | 0 |

Gate terminal t88x exited 0. Its last lines: `check_gate sk-04s.5: ok`, `gates feat/sk-04s.5-custom-steps: ok`.

Passing HEAD: `c79172b3daba351ad851a7d917d80ccb08da2f53`.
