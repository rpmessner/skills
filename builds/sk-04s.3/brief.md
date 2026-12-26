# Brief: sk-04s.3

## This build
- Ticket: sk-04s.3
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.3-stage-settings on feat/sk-04s.3-stage-settings
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.3-stage-settings
- Base: 9f27c09bed85d6752735ae2ec8c692bf33aa6696
- Report: ~/dev/utils/skills/builds/sk-04s.3/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Builds follow docket's stage settings: design, review and trial can each run always, only for risky changes, or never. The stage log records a skipped stage as skipped by settings, never as passed (sk-04s.3).


## Read first
- `docket show sk-04s.3`: the checklist and decisions 6, 7, 8, 12, 15 and 16 in `~/dev/utils/docket/docs/specs/project-settings.md` and `project-settings.design.md`.
- Docket's answer on which stages apply, on its main branch (docket-n0r.2 and docket-n0r.3, merged; main `ff3339fb`): `rg -n "settings" ~/dev/utils/docket/crates/docket-cli/src/settings.rs` and the `skill.txt` lines. Read it from source. The installed `docket` binary may be older, so don't rebuild or install it; test with a fake docket, as sk-04s.2 did (`test_launch.py`'s `rule-copy` stub).
- `factory/factory.yaml` (the stage table; a protected path), `skills/dispatch/scripts/launch.py` (`FACTORY_STEPS`, `factory_step`), `loop_record.py` (the stage log), and `.claude/skills/verify-factory-stage-log/`.
- `skills/dispatch/SKILL.md` → **Factory**, and the `principles` skill → `state-machine-skeleton`.


## Tickets
sk-04s.3

## Skills
- `tdd`:
  - with review set to never for non-visual changes, a fake docket makes the stage log record review as skipped by settings, with no passed review;
  - visual changes keep review unless "visual changes can skip review" is also on;
  - a PR found risky after a stage was skipped as not risky goes back to that stage before merge;
  - a trial record stays good after change documents or a clean base merge that leaves the tried files alone.
- Load `verify-factory-stage-log` before committing: run its check and mutants after any stage-table or `FACTORY_STEPS` change.
- "Changing the stage table rebuilds the runner in the same change": the foreman runner reads `factory.yaml` by pin. Report what foreman must do, and don't edit foreman.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Stages that always run (prepare, build, publish, merge, close-out) can't be skipped.
- Projects that haven't moved to settings behave exactly as today.
- If this is too large for one PR, stop after the stage table and stage log, with tests, and report the remaining items as a split proposal. Don't build half of each.


## Scope and boundaries
- **Allowed:** `factory/factory.yaml`, `launch.py`, `loop_record.py`, `closeout.py` only where a skipped stage must be accepted, their tests, `verify-factory-stage-log`, and dispatch docs.
- **Off limits:** docket, foreman, the merge-approval rules (sk-04s.6).
- **Sibling work:**
  - sk-04s.4 (agent picks a design) touches the design step in `launch.py`.
  - sk-04s.6 touches `closeout.py approved`.
  - PR 386 (sk-xr6.108) touches `closeout.py`.


## Browser checks
None in this build. Recording visual changes is a new requirement that it describes. Say whether a recording step exists today (`walkthrough` skill).


## Design
None: nothing a user sees changes.


## Done when
- Spec acceptance check 4, from the ticket, passes with a fake docket.
- The checklist items are tested, or listed as split work.
- Gates, run with `closeout.py gate sk-04s.3 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.3 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.3-stage-settings. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
