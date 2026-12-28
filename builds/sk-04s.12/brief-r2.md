# Brief: sk-04s.12

## This build
- Ticket: sk-04s.12
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.12-approve-install on feat/sk-04s.12-approve-install
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.12-approve-install
- Base: 69924057e38989c56beb0b1caf8085fe07475b8c
- Report: ~/dev/utils/skills/builds/sk-04s.12/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Projects can set when the owner's Approve is needed (always, risky only) and when installs run (always, never), and close-out follows docket's answer (sk-04s.12, decision 12).


## This round
Review passed (`builds/sk-04s.12/review.md`). One small addition from foreman's coordinator: when install is skipped by settings, the close-out evidence writer gets no `install.json`, and `factory/workers/writer/worker.md` says nothing about install. Add one short instruction there: when the stage log has a `skipped` event naming `install`, the close-out evidence says the install was skipped by settings, with its setting and value, and expects no `install.json`. When install ran, it reports `install.json`'s result as now. No code change. Commit, then rerun all eight gates with `closeout.py gate` at the new tip and update the report.

## Read first
- `docket show sk-04s.12`.
- `skills/dispatch/closeout.md` steps 6–8; `skills/dispatch/scripts/closeout.py` (`approved`, `require_approval`, the install steps); `.claude/skills/verify-merge-approval/` (load its skill before committing).
- What sk-04s.6 (PR 395, merged at 69924057) built: `~/dev/utils/skills/builds/sk-04s.6/pr.md` (the `settings_allowed` path and the rule copy line).
- Spec: `~/dev/utils/docket/docs/specs/project-settings.md` (decision 12). Docket answers `docket repo rules <t> [--pull <url>] --json`; test with a fake docket as `test_closeout.py` does. Never rebuild or install docket.


## Tickets
sk-04s.12

## Skills
- `tdd` with a fake docket:
  - approve risky, install never → a non-risky PR merges on the project's rule (with a saved rule copy, as sk-04s.6 requires) and no install runs, logged as skipped by settings;
  - a risky PR waits for the owner's Approve;
  - no rule copy, or docket failing → Approve needed and installs run as today.
- `verify-merge-approval`: model the approve setting with mutants (merge a risky PR without Approve; merge without a rule copy); run check and mutants. High risk: the merge path.
- `verify-factory-stage-log` if an install skip adds a stage-log event.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Projects that have not moved to settings behave exactly as today.
- Fail closed: if docket cannot answer (failed command, unknown version, unreadable JSON), Approve is needed and installs run.
- Only docket's answer decides; dispatch never computes risk itself.
- Build on sk-04s.6's `settings_allowed` path; don't add a second acceptance route.
- Installs skipped by settings are logged as a `skipped` event, never as passed.


## Scope and boundaries
- **Allowed:** `closeout.py` (`approved`, install steps), its tests, `.claude/skills/verify-merge-approval/`, `closeout.md`; loop_record events only if needed.
- **Off limits:** docket, foreman, dotfiles hooks (report if the merge guard must change).
- **Sibling work running now:** sk-04s.10 also changes `closeout.py approved` and the verify-merge-approval model; keep to your own guard and name new mutants distinctly. Also sk-04s.5 (project steps at publish and after merge, near the install point), sk-04s.8/.9 (factory skips), sk-04s.11 (trial record), sk-04s.7 (go-state), sk-xr6.114 (trial folder).


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- The ticket's How to check passes with a fake docket, and the model check and mutants pass.
- Gates, run with `closeout.py gate sk-04s.12 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.12 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.12 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.12-approve-install. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
