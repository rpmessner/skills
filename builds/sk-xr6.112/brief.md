# Brief: sk-xr6.112

## This build
- Ticket: sk-xr6.112
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.112-review-start on fix/sk-xr6.112-review-start
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.112-review-start
- Base: 9f27c09bed85d6752735ae2ec8c692bf33aa6696
- Report: ~/dev/utils/skills/builds/sk-xr6.112/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
After a coordinator's sent-back fix, `launch.py review-start` records review at the new head, so publish no longer stops at "no review recorded for this head" (sk-xr6.112).


## Read first
- `docket show sk-xr6.112`.
- `skills/dispatch/scripts/launch.py` → `review_start` (returns at once when the stage is `review`), `factory_step`, `check_tree`.
- How publish checks the review: `rg -n "no review recorded" skills/dispatch/scripts/closeout.py` and the code around it.
- `skills/dispatch/closeout.md` → the Takeover paragraph's sentence on sent-back fixes.
- `factory/factory.yaml` → the `review-start`, `sent_back` and `correct` edges, and `.claude/skills/verify-factory-stage-log/`.


## Tickets
sk-xr6.112

## Skills
- `tdd` at `review_start`: the stage is `review`, the last review check is at an older head, and the branch head has moved → after `review-start`, publish's review check passes at the new head. Same stage and same head → no-op, as today.
- If the fix adds a stage step or edge, load `verify-factory-stage-log` and run its check and mutants.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Prefer that `review-start` does the right thing over a refusal. If the factory has no edge for it, refuse with the exact commands to run instead, and say why.
- Fix the `closeout.md` sentence so it matches the code.


## Scope and boundaries
- **Allowed:** `launch.py`, `test_launch.py`, `closeout.md`, and `closeout.py` only if publish's check is where the fix belongs.
- **Off limits:** `factory/factory.yaml` unless an edge is truly needed (report first).
- **Sibling work:**
  - sk-04s.3 (stage settings) and sk-04s.4 (agent design pick) are building and edit `launch.py`.
  - sk-04s.6 edits `closeout.py`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The test above is red, then green.
- Gates, run with `closeout.py gate sk-xr6.112 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.112 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.112-review-start. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
