# sk-04s.5 report: project steps before the PR and after merge

Branch `feat/sk-04s.5-custom-steps`, base `06ffe736`, tip `6e33e602`. Worktree `~/dev/utils/skills-worktrees/sk-04s.5-custom-steps`.

## Commits

- `6923e969` feat(sk-04s.5): save a build's custom steps at launch
- `809798be` feat(sk-04s.5): run project steps before the PR and after merge
- `5c319ed3` docs(sk-04s.5): describe project steps in closeout
- `6e33e602` fix(sk-04s.5): keep the publish plan unchanged without project steps

## What changed

- `launch.py`: reads `custom_steps` from the docket rule copy and saves them as `builds/<ticket>/custom-steps.json` beside the loop file. Written once at launch; a round keeps the file a build started with.
- `closeout.py`:
  - Reads only the saved file, so a later docket change does not affect a running build.
  - Before-PR steps run after `gates` and before `push` in `publish`. A failure stops publish before the branch is pushed or the PR is opened.
  - After-merge steps run after `install`. A failure keeps the merge and leaves the ticket open, since retire does not run.
  - Each step runs under `sh -ec` with its own process group, with a time limit. A timeout kills the group and counts as a failure (`timeout after Ns`).
  - Failure output goes to `gate-fail-N.log` (named like the gate logs, so sync-main's exclusion covers it). The record goes to `steps-<point>.json`. The error names the step and the log path.
  - A build with no saved steps gets no step effects in its plan, so the progress output and the plans match today's behaviour (fix `6e33e602`).
- `closeout.md`: a "Project steps" paragraph after step 7.
- Tests: 3 in `test_launch.py` (save at launch, no copy saves nothing, round keeps the started steps). 4 in `test_closeout.py` (failing before-PR step stops the PR; passing before-PR step runs before the PR; time limit is a failure; failing after-merge step keeps the merge and the ticket open).

## Gate evidence

Command, in order, run once with `closeout.py gate sk-04s.5 --gate-timeout 5400` from the main checkout (`hc run --bg --name sk045-gates2`, terminal t880, exit 0, `gates feat/sk-04s.5-custom-steps: ok`). Record: `builds/sk-04s.5/gates.json`, tip `6e33e602`.

1. `python3 scripts/check.py`: ok
2. `python3 .claude/skills/verify-factory-stage-log/check.py`: ok
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`: ok
4. `python3 .claude/skills/verify-merge-approval/check.py`: ok
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`: ok
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`: ok
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`: ok
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`: ok

Failed run before this (tip `5c319ed3`, `gate-fail-1.log`): gate 5 failed on three tests. The progress and remaining output listed the before-PR effect for projects with no steps. Fixed in `6e33e602`. The gate run at `6e33e602` is the one above.

## Known gaps

- Decision 38 (at merge, take the stricter of the saved copy and current docket settings) is not implemented. Merge does not read current docket settings.
- If the rule copy is unreadable at launch, the build records `unavailable` and saves no steps. A build in that state runs no project steps without saying so.
- In a round, `keep_custom_steps` only runs when the rule copy is asked again.
- After-merge failure is reported only through the command's error output, the nonzero exit, and `steps-after_merge.json`. No docket question is filed.
- No test yet for an after-merge timeout (before-PR timeout is covered).
- `loop_record.py` is untouched. No stage or event was added, so `verify-factory-stage-log` ran as a gate but was not needed for a model change.
- `run_tests.py` for `test_launch` was not run alone end to end by me; the gate run covers it.
