# Brief: sk-gmv.3

## This build
- Ticket: sk-gmv.3
- Coordinator: Herdr terminal t80b
- Worktree: ~/dev/utils/skills-worktrees/sk-gmv.3-delete-scores on chore/sk-gmv.3-delete-scores
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-gmv.3-delete-scores
- Base: afbb56ef8c9948ab380294e234ecae7d11047379
- Report: ~/dev/utils/skills/builds/sk-gmv.3/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Delete dispatch's unused build scores feature (sk-gmv.3), as the accepted audit's first deletion.


## Read first
- `docket show sk-gmv.3`; `builds/sk-gmv.2/report.md` → "First three deletions", item 1.
- `skills/dispatch/scripts/scores.py`, `test_scores.py`, `loop_record.py` (scores functions), `closeout.py` retire (the `append_scores` call), `skills/dispatch/closeout.md`.


## Tickets
sk-gmv.3

## Skills
- Deletion: the existing tests are the check; remove only the scores tests.


## Decisions already made
- Before deleting, `rg -n "Scores" ~/dev/utils/foreman` (read-only) and this repo: if anything reads `- Scores:` lines, stop and report.
- Delete `scores.py`, `test_scores.py`, `measure_scores`, `append_scores`, `build_stages`, `score_config`, `_publish_minutes` and their callers. Remove the `closeout.md` sentence about scores.
- Leave old `- Scores:` lines in existing `loop.md` files.


## Scope and boundaries
- **Allowed:** the files above.
- **Off limits:** other dispatch behaviour.
- **Sibling work:** sk-xr6.95's fix round changes `closeout.py` (tip-merge, regate) and `verify-merge-approval`; sk-nrc (PR 366) changes `closeout.py` retire; sk-78y's publish is queued. Keep your diff to the scores code.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- No caller of the deleted names remains (`rg`).
- Gates, run with `closeout.py gate sk-gmv.3 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-gmv.3 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-gmv.3-delete-scores. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
