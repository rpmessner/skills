# Brief: sk-04s.6

## This build
- Ticket: sk-04s.6
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.6-settings-merge on feat/sk-04s.6-settings-merge
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.6-settings-merge
- Base: 9f27c09bed85d6752735ae2ec8c692bf33aa6696
- Report: ~/dev/utils/skills/builds/sk-04s.6/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
`closeout.py approved` accepts docket's `settings_allowed` verdict only with `approved: true` at the pinned head and a saved rule copy, and otherwise still requires the owner's Approve (sk-04s.6).


## Read first
- `docket show sk-04s.6`: the full checklist and decisions 38, 41, 46 and 49 in `~/dev/utils/docket/docs/specs/project-settings.md`.
- Docket's contract on its main branch, merged in docket PR 613 (docket-n0r.3, `ff3339fb`): `rg -n settings_allowed ~/dev/utils/docket/crates` (the pull show JSON, the verdict reasons, and the merge guard). Read it from source. The installed `docket` binary may be older, so don't rebuild or install it.
- `skills/dispatch/scripts/closeout.py`: `approved`, `require_approval`, `build_pull`, `gate_record`.
- The rule copy line that sk-04s.2 added to `loop.md`: `rg -n "Rule copy" skills/dispatch/scripts/launch.py skills/dispatch/launch.md`.
- `.claude/skills/verify-merge-approval/` (SKILL.md, `check.py`, model and mutants).
- The merge guard in dotfiles: `~/dev/dotfiles` → `rg -ln merge-approval` (read only; a change there is a separate ticket, so report it).


## Tickets
sk-04s.6

## Skills
- `tdd` at `closeout.py approved`, with a fake `docket pull show` answer:
  - no rule copy + `settings_allowed` → refuses, needs Approve;
  - copy + `settings_allowed` at the pinned head → prints the pinned merge for that head;
  - an older head → refused;
  - an unknown reason → refused.
- Extend the verify-merge-approval model so it covers the new reason, and run its check and mutants. Load `verify-merge-approval` before committing.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Close-out never accepts a reason it doesn't know. `settings_allowed` without a saved copy (`saved` or `existing` in the loop's Rule copy line) is treated as no approval.
- `closeout.py` is a protected path (sk-04s.1), so this PR always waits for the owner's Approve.


## Scope and boundaries
- **Allowed:** `closeout.py`, `test_closeout.py`, `.claude/skills/verify-merge-approval/`, `closeout.md`.
- **Off limits:** docket, the dotfiles merge guard (report what it would need), `launch.py`.
- **Sibling work:**
  - sk-04s.3 (stage settings) and sk-04s.4 (agent picks a design) are building now and touch `launch.py`, the factory and `loop_record.py`.
  - PR 386 (sk-xr6.108) edits `closeout.py`'s rate-limit retries.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The four cases above are tested red, then green.
- The model check and mutants pass.
- Gates, run with `closeout.py gate sk-04s.6 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.6 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.6-settings-merge. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
