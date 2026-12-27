# Brief: sk-04s.5

## This build
- Ticket: sk-04s.5
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.5-custom-steps on feat/sk-04s.5-custom-steps
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.5-custom-steps
- Base: 06ffe736f6bb1dbd9e92ddd29d26c10aca8805e4
- Report: ~/dev/utils/skills/builds/sk-04s.5/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Close-out runs a project's own steps from docket's settings: before the pull request opens and after the merge, each with a time limit, recording how each went (sk-04s.5).


## This round
Review of 6e33e602 (`builds/sk-04s.5/review.md`) found one Important and one Minor item:
1. **Important: fail closed on unreadable steps.** When loop.md's `Rule copy:` is `saved` or `existing` but the copy's `custom_steps` can't be read (`copy_custom_steps` returns None), launch must record `- Custom steps: unreadable (<reason>)` in loop.md instead of saving nothing. `publish` (and the after-merge point) must refuse when the build has a saved or existing rule copy but `custom-steps.json` is missing or unreadable, naming the file and how to fix it. Builds with no copy (`unavailable` or `none`, projects not on settings) behave as today. TDD: one launch test for the unreadable copy, and one publish test for the refusal.
2. **Minor:** add a test for an after-merge step timing out.
Decision 38 (stricter of the saved copy and current settings at merge) is out of scope; the coordinator files it. Rerun all eight gates with `closeout.py gate` at the new tip and update the report.

## Read first
- `docket show sk-04s.5`: decisions 13, 14 and 16 (install as a step) in the spec; custom steps come from docket's answer as name, point, command, time limit.
- `skills/dispatch/SKILL.md` → **Factory**; `factory/factory.yaml` (a protected path); `skills/dispatch/scripts/launch.py` (`FACTORY_STEPS`, `factory_step`, `stage_rules`), `loop_record.py`, `closeout.py`.
- What sk-04s.3 (PR 394, merged at 06ffe736) built: `git -C ~/dev/utils/skills show 06ffe736 --stat`, then its `review_skip`/`publish_skips_review` and the `skipped` event. Read `~/dev/utils/skills/builds/sk-04s.3/report.md` for its split list.
- Spec: `~/dev/utils/docket/docs/specs/project-settings.md` and `project-settings.design.md`. Docket answers settings from source on its main branch; the installed `docket` may be older, so test with a fake docket (see `test_launch.py`'s rule-copy and stage-rules stubs). Never rebuild or install docket.


## Tickets
sk-04s.5

## Skills
- `tdd` at `closeout.py`'s public commands with a fake docket:
  - a failing before-PR step stops publish with the step named and its output path; no PR opens;
  - a failing after-merge step keeps the merge and leaves the ticket open with the failure recorded;
  - running out of time is a failure and stops the command;
  - a changed command counts as looser: a running build keeps the steps it started with (save them at launch beside the rule copy from sk-04s.2).
- Load `verify-factory-stage-log` before committing if you add any stage or event.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Projects that have not moved to settings behave exactly as today.
- Stages that always run (prepare, build, publish, merge, close-out) can't be skipped.
- A second checkout for "before" comparisons goes under `/var/tmp/<build name>/`, never under the worktree's `.pi/`.
- No steps in settings → close-out unchanged.
- Step output goes to a log under `builds/<ticket>/` named like the gate-fail logs, so sk-4v2.2's ignore and clearing covers it if you match `gate-fail-*.log`; otherwise add your pattern to `sync-main`'s managed list.


## Scope and boundaries
- **Allowed:** `closeout.py`, `launch.py` (saving the steps at launch), `loop_record.py` events if needed, their tests, dispatch docs (`closeout.md`).
- **Off limits:** docket, foreman, the merge-approval rules.
- **Sibling work running now:** sk-04s.5 (close-out custom steps), sk-04s.8 (visual review skip: factory.yaml, FACTORY_STEPS, `publish_skips_review`), sk-04s.9 (try-it and design skips: factory.yaml, FACTORY_STEPS), sk-04s.11 (trial record carry in closeout.py). PR 395 (sk-04s.6, `closeout.py approved`) and PR 396 (sk-04s.4, design picks) are approved and merging. Keep your diff to your own item; conflicts are resolved at publish.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- Gates, run with `closeout.py gate sk-04s.5 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.5 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.5 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.5-custom-steps. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
