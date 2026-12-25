# Brief: sk-xr6.103

## This build
- Ticket: sk-xr6.103
- Coordinator: Herdr terminal t80b
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.103-xdg-state on fix/sk-xr6.103-xdg-state
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.103-xdg-state
- Base: afbb56ef8c9948ab380294e234ecae7d11047379
- Report: ~/dev/utils/skills/builds/sk-xr6.103/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Dispatch tests isolate `XDG_STATE_HOME` (and `XDG_CACHE_HOME`), so they never read this machine's real limit marks and pass the same in every terminal (sk-xr6.103).


## Read first
- `docket show sk-xr6.103`.
- `skills/dispatch/scripts/model_fallback.py` (`STATE`), and the env setup in `test_launch.py`, `test_go_state.py` and `test_harness_question.py`, which already isolate it.
- `test_closeout.py` (around line 370), `test_instruct.py` and `test_ask.py`, which don't.


## Tickets
sk-xr6.103

## Skills
- `tdd`. Red: with `XDG_STATE_HOME=$HOME/.local/state` exported, `python3 -m unittest test_closeout.FactoryStageTest.test_retire_closes_prepared_only_build` fails with "pi --list-models … exit status 1". Green after the fix.


## Decisions already made
- Set `XDG_STATE_HOME` and `XDG_CACHE_HOME` under each test root, matching the modules that already do it.
- Then run both suites with the variable exported to find any other module that leaks, and fix those the same way.


## Scope and boundaries
- **Allowed:** test files under `skills/dispatch/scripts/` and `scripts/`.
- **Off limits:** non-test code.
- **Sibling work:** sk-gmv.3 (deleting scores: `scores.py`, `loop_record.py`, `closeout.py` retire, `test_scores.py`), sk-gmv.4 (`worktree_sweep.py`), sk-xr6.95's fix round (`closeout.py`, `verify-merge-approval`), PR 366's regate and sk-78y's publish. Keep edits to the env setup lines.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Both suites pass with `XDG_STATE_HOME` exported and with it unset.
- Gates, run with `closeout.py gate sk-xr6.103 --gate-timeout 5400` (with `XDG_STATE_HOME` exported, to prove it):
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.103 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.103-xdg-state. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
