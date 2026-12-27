# Brief: sk-04s.10

## This build
- Ticket: sk-04s.10
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.10-risky-sendback on feat/sk-04s.10-risky-sendback
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.10-risky-sendback
- Base: 69924057e38989c56beb0b1caf8085fe07475b8c
- Report: ~/dev/utils/skills/builds/sk-04s.10/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
If a stage was skipped at publish because the change did not look risky, and docket's answer with the pull request says it now applies, the build goes back to that stage and merge is refused until it is done (sk-04s.10). This must land before any project follows settings (docket-n0r.10 waits on it).


## Read first
- `docket show sk-04s.10`.
- `skills/dispatch/closeout.md` steps 6–8 and **Review routing**; `skills/dispatch/scripts/closeout.py` (`publish`, `approved`, `require_approval`, `publish_skips_review`); `.claude/skills/verify-merge-approval/` (load its skill before committing).
- What sk-04s.3 (PR 394) and sk-04s.6 (PR 395, merged at 69924057) built: their `pr.md` in `~/dev/utils/skills/builds/sk-04s.3/` and `builds/sk-04s.6/`.
- Spec: `~/dev/utils/docket/docs/specs/project-settings.md`. Docket answers `docket repo rules <t> [--pull <url>] --json`; test with a fake docket as `test_closeout.py` does. Never rebuild or install docket.


## Tickets
sk-04s.10

## Skills
- `tdd` with a fake docket:
  - review risky, not applying at publish, then applying with `--pull` → publish (after the PR exists) sends it back to review, logged in the stage log;
  - `approved` refuses while a stage skipped as risky now applies, and accepts once a review is recorded at the head;
  - docket failing on the `--pull` recheck → treated as applies.
- `verify-merge-approval`: add the guard to its model with a mutant that merges after the skipped stage became required; run check and mutants.
- `verify-factory-stage-log` if the send-back adds a factory row.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Projects that have not moved to settings behave exactly as today.
- Stages that always run cannot be skipped.
- Fail closed: if docket cannot answer (failed command, unknown version, unreadable JSON), the stage applies.
- Only docket's answer decides; dispatch never computes risk itself.
- The send-back to review goes through the existing review path (`launch.py round` / `review-start`), not a new one.


## Scope and boundaries
- **Allowed:** `closeout.py` (publish recheck, `approved` refusal), its tests, `.claude/skills/verify-merge-approval/`, factory rows only if the stage log needs one (with `verify-factory-stage-log`), `closeout.md`.
- **Off limits:** docket, foreman, dotfiles hooks. If the dotfiles merge guard needs the same check, report it.
- **Sibling work running now:** sk-04s.12 also changes `closeout.py approved` and the verify-merge-approval model; keep to your own guard and name new mutants distinctly. Also sk-04s.5 (project steps in `publish`), sk-04s.8/.9 (factory skips), sk-04s.11 (trial record), sk-04s.7 (go-state), sk-xr6.114 (trial folder).


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The ticket's How to check passes with a fake docket.
- Gates, run with `closeout.py gate sk-04s.10 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.10 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.10 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.10-risky-sendback. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
