# Brief: sk-xr6.106

## This build
- Ticket: sk-xr6.106
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.106-regate-row on feat/sk-xr6.106-regate-row
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.106-regate-row
- Base: eb49bd1d00405173448184db14351dffc64a380a
- Report: ~/dev/utils/skills/builds/sk-xr6.106/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
The factory table has a row for an approved merge whose gates are stale or missing: regate, then `approved` again. Foreman's runner can then follow it instead of holding the PR as `missing-rule` (sk-xr6.106).


## Read first
- `docket show sk-xr6.106`.
- `factory/factory.yaml`:
  - `rows` from `awaiting_approve` and `merging`;
  - how world events, guards and effects are declared (see the `go_ready` row);
  - `integrate` stage state names.
- `skills/dispatch/scripts/closeout.py` → `approved` refusals ("missing gates", "gates ran against another base") and `regate`.
- `.claude/skills/verify-factory-stage-log/` (`check.py`, `mutants.py`, `SKILL.md`), and `.claude/skills/verify-merge-approval/` for the regate-before-approve rule from sk-xr6.95.
- `docs/specs/factory-runner.md` for how the runner reads rows and effects.


## Tickets
sk-xr6.106

## Skills
- `tdd` with the model checks:
  - add the row;
  - add a mutant that drops it (or sends it straight to merging without a regate), and show the check catches it;
  - `check.py` passes.
- Read the `verify-factory-stage-log` skill before editing.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Regate never changes the head, so Approve still covers it. The row goes from the approved, refused state through a regate effect, then retries `approved`, then `merging`. A failed regate leads to a fix round or hold, the same as a failed gate elsewhere.
- Name the new event and effect so the runner can map them to `closeout.py regate <ticket>` and `closeout.py approved <ticket>`.


## Scope and boundaries
- **Allowed:** `factory/factory.yaml` (rows and any state, event or effect names the row needs), the two verify skills' checks, mutants and tests, `factory-runner.md` if it lists rows.
- **Off limits:** `closeout.py` behaviour; foreman's repo.
- **Sibling work:**
  - sk-0kq.12 changes the runner workers' models (`worker.md`, `launch.py`, maybe `factory.yaml` `x-house`).
  - PR 376 (sk-cmw) changes `factory.yaml` `protectedPaths`.
  - sk-gmv.4 trims `worktree_sweep.py`.
- Changing `factory.yaml` pauses foreman's runner until its pin is updated. Say so in the report.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The new row, a mutant that catches its removal, and the model checks pass.
- Gates, run with `closeout.py gate sk-xr6.106 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.106 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.106-regate-row. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
