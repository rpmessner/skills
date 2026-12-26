# Brief: sk-04s.2

## This build
- Ticket: sk-04s.2
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.2-rule-copy on feat/sk-04s.2-rule-copy
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.2-rule-copy
- Base: f911d9741f2d5a3e6344b14cfebcf27e3f64aa7b
- Report: ~/dev/utils/skills/builds/sk-04s.2/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Each new build saves a copy of the project rules it started with, through docket. Close-out understands docket's new "allowed by settings" merge reason, and still refuses any reason it doesn't know (sk-04s.2).


## This round
The owner chose to split (sk-q-1d6c0056e8976868). sk-04s.2 is now the **launch half only**. The close-out half (checklist items 2 and 4) moved to sk-04s.6, which waits on docket-n0r.3. Don't touch `approved`, `require_approval` or the merge-approval model.

Build:
1. **Save the rule copy at launch.** `launch.py go`/`prepare` runs `docket settings rule-copy <ticket> --json` in the main checkout and records the result in `loop.md`. Use `saved`, `existing`, `settings_version` and `path` from the docket-n0r.2 report. A project that hasn't moved to settings, or a docket without the command, must launch exactly as today, with a one-line note in the record. Never refuse the launch for this.
2. **Builds already running when a project moves** get that day's rules. Choose a place (a one-time step, or the next `launch.py round`/`resume`/close-out step) and say which, with a test.
3. **Tests** use a fake `docket` covering `saved: true`, `existing: true`, `unknown command 'settings'`, and a project not on settings. Red first.

The installed `docket` lacks the command, so a live check isn't possible. Say so in the report and don't rebuild or install docket.

Report as `report-r2.md`. Run the 8 gates from the brief.

## Read first
- `docket show sk-04s.2` (checklist under Details: decisions 38, 41, 46 and 49).
- Docket's spec `~/dev/utils/docket/docs/specs/project-settings.md`, those four decisions, and the design pack `project-settings.design.md` (read-only).
- What docket main ships now (docket-n0r.2 merged as docket PR 608): `docket settings --help`, the command that saves a build's rule copy (find it there or in `docket --help`), and `docket pull show --help` plus its JSON reasons.
  - If the rule-copy command or the new verdict reason isn't on docket main yet (it may arrive with docket-n0r.3), stop and report exactly what's missing. Don't invent a format.
- `skills/dispatch/scripts/launch.py` → `go`/`prepare` (where a build is recorded) and `closeout.py` → `approved`, `require_approval` and `build_pull`, which read `docket pull show`.
- `.claude/skills/verify-merge-approval/SKILL.md`: required before changing `approved` or `require_approval`.


## Tickets
sk-04s.2

## Skills
- `tdd`. Red first, for each checklist item:
  1. `launch.py go` asks docket to save the rule copy, and a later settings change doesn't alter it.
  2. A build with no copy needs the owner's Approve, even when docket's reason says settings allow the merge.
  3. Builds already running when a project moves get a copy of that day's rules. Say where that happens: a one-time step, or at the next close-out.
  4. `approved` accepts the new reason only for the exact head docket names, and prints the pinned merge with that SHA. Unknown reasons are still refused.
- Run `verify-merge-approval/check.py` and update its model if the contract changes.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Close-out never decides a type's rules itself. It trusts `docket pull show` plus the saved rule copy, as decision 8 in `docs/specs/merge-types.md` says.
- Projects that haven't moved to settings behave exactly as today.


## Scope and boundaries
- **Allowed:** `launch.py` (record the rule copy at launch), `closeout.py` (`approved`, `require_approval`, `build_pull` and how the reason is shown), their tests, `verify-merge-approval`'s check and model, and `closeout.md`/`launch.md` lines.
- **Off limits:** docket and foreman repos (read-only), `factory.yaml`.
- **Sibling work:**
  - PR 383 (sk-4v2.1) changes `launch.note()`.
  - PR 386 (sk-xr6.108) adds `gh_retry` in `closeout.py`.
  - PR 382 makes `closeout.py` and `loop_record.py` protected paths.
  - sk-04s.3 and sk-04s.4 follow docket-n0r.3.
  - Expect merges in `closeout.py`.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- The red/green tests above pass, plus the merge-approval model check. The report names the docket commands and reasons used, with the docket commit they shipped in.
- Gates, run with `closeout.py gate sk-04s.2 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.2 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.2-rule-copy. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
