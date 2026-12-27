# Brief: sk-04s.8

## This build
- Ticket: sk-04s.8
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.8-visual-skip on feat/sk-04s.8-visual-skip
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.8-visual-skip
- Base: 06ffe736f6bb1dbd9e92ddd29d26c10aca8805e4
- Report: ~/dev/utils/skills/builds/sk-04s.8/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
With docket's "visual changes can skip review" switch on and review set to never, a visual build publishes without waiting for review, logging review as skipped by settings; the trial and its recording still happen (sk-04s.8).


## This round
Review of 18160f46 is in `builds/sk-04s.8/review.md`. One Important item: **use sk-04s.9's guard names.** Foreman must code every guard, and sk-04s.9's list is the one sent to foreman.
- Don't rename `review_required_or_visible`. The building → reviewing row becomes `[review_in_effect, review_required_or_visible]`.
- Your new row: building → trying `[review_skipped, visible, try_it_applies]`, replacing `visual_review_skipped`.
- Define `review_in_effect`, `review_skipped` and `try_it_applies` exactly as sk-04s.9 does. Read `git -C ~/dev/utils/skills-worktrees/sk-04s.9-stage-skips show 1b01fec7 -- factory/factory.yaml skills/dispatch/scripts/closeout.py` for the definitions (same docket field, same fail-closed rule).
- Don't add sk-04s.9's `[review_skipped, visible, try_it_skipped] → writing_pr` row.
Update the mutants and the TLA tables to match, then rerun `verify-factory-stage-log` check and mutants and all eight gates with `closeout.py gate` at the new tip. Main now has PR 400, so test_go_state no longer fails on a full /tmp. Update the report's guard list for foreman.

## Read first
- `docket show sk-04s.8`: decisions 7 and 15 in the spec.
- `skills/dispatch/SKILL.md` → **Factory**; `factory/factory.yaml` (a protected path); `skills/dispatch/scripts/launch.py` (`FACTORY_STEPS`, `factory_step`, `stage_rules`), `loop_record.py`, `closeout.py`.
- What sk-04s.3 (PR 394, merged at 06ffe736) built: `git -C ~/dev/utils/skills show 06ffe736 --stat`, then its `review_skip`/`publish_skips_review` and the `skipped` event. Read `~/dev/utils/skills/builds/sk-04s.3/report.md` for its split list.
- Spec: `~/dev/utils/docket/docs/specs/project-settings.md` and `project-settings.design.md`. Docket answers settings from source on its main branch; the installed `docket` may be older, so test with a fake docket (see `test_launch.py`'s rule-copy and stage-rules stubs). Never rebuild or install docket.


## Tickets
sk-04s.8

## Skills
- `tdd` with a fake docket:
  - switch on, review never → a visible build publishes with `skipped` logged for review, and the recording is still required;
  - switch off → review stays required for visible builds.
- Load `verify-factory-stage-log`: run its check and mutants after any `factory.yaml` or `FACTORY_STEPS` change, and add a mutant for the new edge.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Projects that have not moved to settings behave exactly as today.
- Stages that always run (prepare, build, publish, merge, close-out) can't be skipped.
- A second checkout for "before" comparisons goes under `/var/tmp/<build name>/`, never under the worktree's `.pi/`.
- Changing the stage table rebuilds foreman's runner in the same change: describe in the report exactly what foreman must change (the new build → try-it edge and x-runner rows). Don't edit foreman; the coordinator tells t807.


## Scope and boundaries
- **Allowed:** `factory/factory.yaml`, `launch.py` `FACTORY_STEPS`, `closeout.py` `publish_skips_review`, their tests, `.claude/skills/verify-factory-stage-log/`, dispatch docs.
- **Off limits:** docket, foreman, the merge-approval rules.
- **Sibling work running now:** sk-04s.5 (close-out custom steps), sk-04s.8 (visual review skip: factory.yaml, FACTORY_STEPS, `publish_skips_review`), sk-04s.9 (try-it and design skips: factory.yaml, FACTORY_STEPS), sk-04s.11 (trial record carry in closeout.py). PR 395 (sk-04s.6, `closeout.py approved`) and PR 396 (sk-04s.4, design picks) are approved and merging. Keep your diff to your own item; conflicts are resolved at publish.


## Browser checks
None. Say whether the recording requirement for visible builds is enforced today (`walkthrough` skill) and keep it enforced.


## Design
None: nothing a user sees changes.

## Done when
- Gates, run with `closeout.py gate sk-04s.8 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.8 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.8 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.8-visual-skip. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
