# Brief: sk-gmv.4

## This build
- Ticket: sk-gmv.4
- Coordinator: Herdr terminal t80b
- Worktree: ~/dev/utils/skills-worktrees/sk-gmv.4-delete-worktree-move on chore/sk-gmv.4-delete-worktree-move
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-gmv.4-delete-worktree-move
- Base: afbb56ef8c9948ab380294e234ecae7d11047379
- Report: ~/dev/utils/skills/builds/sk-gmv.4/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Delete the one-time `--move` migration from `worktree_sweep.py` (sk-gmv.4), as the accepted audit's second deletion. Keep the sweep that removes merged worktrees.


## Read first
- `docket show sk-gmv.4`; `builds/sk-gmv.2/report.md` → "First three deletions", item 2.
- `skills/dispatch/scripts/worktree_sweep.py` and its tests; `skills/dispatch/recovery.md` (the line about the one-time move).


## Tickets
sk-gmv.4

## Skills
- Deletion: keep the sweep tests green; remove only the move tests.


## Decisions already made
- **First check it ran everywhere:** run `git worktree list` (read-only) in `~/dev/utils/skills`, `~/dev/utils/docket`, `~/dev/dotfiles`, `~/dev/utils/foreman` and form-engine (find its path in `docket coordinator --json`). Every build worktree should be under `<repo>-worktrees/`. If any repo still has old sibling worktrees that need the move, stop and report them without deleting anything.
- Then delete `move_tree`, `pi_rewrites`, `brief_rewrite`, `dependent_rewrites`, `FileRewrite`, `has_agy_conversation`, `MigrationRefused`, `write_file`, the `--move` option and their tests. Update `recovery.md`.


## Scope and boundaries
- **Allowed:** `worktree_sweep.py`, its tests, `recovery.md`.
- **Off limits:** the merged-worktree sweep, other scripts.
- **Sibling work:** sk-gmv.3 (deleting scores, in `loop_record.py`, `closeout.py`, `scores.py`), sk-xr6.95's fix round (`closeout.py`), PR 366 (sk-nrc), sk-78y's publish.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The check result is in the report. No caller of the deleted names remains.
- Gates, run with `closeout.py gate sk-gmv.4 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-gmv.4 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-gmv.4-delete-worktree-move. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
