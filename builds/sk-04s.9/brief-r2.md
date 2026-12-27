# Brief: sk-04s.9

## This build
- Ticket: sk-04s.9
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.9-stage-skips on feat/sk-04s.9-stage-skips
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.9-stage-skips
- Base: 06ffe736f6bb1dbd9e92ddd29d26c10aca8805e4
- Report: ~/dev/utils/skills/builds/sk-04s.9/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Docket's settings can turn the try-it and design stages off, or limit them to risky changes, per project; the stage log records each as skipped by settings (sk-04s.9).


## This round
Review of 1b01fec7 is in `builds/sk-04s.9/review.md`. Two Important items:
1. **Log the design skip whatever the pickup.** Docket likely reports a visible ticket whose design doesn't apply as `unclaimed`, not `needs_design`. For any visible ticket without an approved or specified pick, launch asks `design_skip` and logs the `skipped` design event before `prepare → build`. That keeps the runner row `launching → building [visible_and_not_picked, design_skipped]` backed by the log. TDD: pickup `unclaimed`, design never → skip logged and no Design line needed; design applies → today's behaviour.
2. **No change to the existing building row's effects.** You added `log_publish` to `building → writing_pr [review_not_required_and_non_visible]`, whose comment says publish logs only after gates pass. Revert that unless something requires it, and say which. Keep both building → writing_pr rows on the same effects.
Checked and fine: docket's review `applies` already folds in `visual_skips_review` (docket-core rules.rs:628).
Open item 2 (check-body and a skipped try-it): the coordinator is asking docket. Leave it.
Rerun `verify-factory-stage-log` check and mutants and all eight gates with `closeout.py gate` at the new tip. Update the report's guard table and anything foreman must change.

## Read first
- `docket show sk-04s.9`: decisions 6, 7 and 8 in the spec.
- `skills/dispatch/SKILL.md` → **Factory**; `factory/factory.yaml` (a protected path); `skills/dispatch/scripts/launch.py` (`FACTORY_STEPS`, `factory_step`, `stage_rules`), `loop_record.py`, `closeout.py`.
- What sk-04s.3 (PR 394, merged at 06ffe736) built: `git -C ~/dev/utils/skills show 06ffe736 --stat`, then its `review_skip`/`publish_skips_review` and the `skipped` event. Read `~/dev/utils/skills/builds/sk-04s.3/report.md` for its split list.
- Spec: `~/dev/utils/docket/docs/specs/project-settings.md` and `project-settings.design.md`. Docket answers settings from source on its main branch; the installed `docket` may be older, so test with a fake docket (see `test_launch.py`'s rule-copy and stage-rules stubs). Never rebuild or install docket.
- Foreman's acceptance-3 TLC mutant "visible skipping try-it" conflicts with a try-it skip. Read the foreman repo's model (`rg -n "skipping try-it" ~/dev/utils/foreman`) read-only.


## Tickets
sk-04s.9

## Skills
- `tdd` with a fake docket:
  - try-it never → close-out goes on without a trial, and the stage log shows `skipped` for try-it;
  - design never → no design round, and no Design line is needed at launch;
  - risky-only → a risky change still gets the stage.
- Load `verify-factory-stage-log`: run its check and mutants after any stage-table change.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Projects that have not moved to settings behave exactly as today.
- Stages that always run (prepare, build, publish, merge, close-out) can't be skipped.
- A second checkout for "before" comparisons goes under `/var/tmp/<build name>/`, never under the worktree's `.pi/`.
- The guard for skipping try-it must be agreed with foreman's coordinator (t807) before you change the stage table. **First step:** write the proposed guard (which edge, which condition, what foreman's mutant becomes) and send it to your coordinator with `hc send` as a question; wait for the answer before editing `factory.yaml`. Tests for the design skip can go first.
- sk-04s.4 (agent picks a design, PR 396) is about who picks; this is skipping design entirely.


## Scope and boundaries
- **Allowed:** `factory/factory.yaml`, `launch.py` (FACTORY_STEPS, the Design check at launch), `closeout.py` where a skipped try-it must be accepted, their tests, `.claude/skills/verify-factory-stage-log/`, dispatch docs.
- **Off limits:** docket, foreman (report what it must change), the merge-approval rules.
- **Sibling work running now:** sk-04s.5 (close-out custom steps), sk-04s.8 (visual review skip: factory.yaml, FACTORY_STEPS, `publish_skips_review`), sk-04s.9 (try-it and design skips: factory.yaml, FACTORY_STEPS), sk-04s.11 (trial record carry in closeout.py). PR 395 (sk-04s.6, `closeout.py approved`) and PR 396 (sk-04s.4, design picks) are approved and merging. Keep your diff to your own item; conflicts are resolved at publish.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- Gates, run with `closeout.py gate sk-04s.9 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.9 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.9 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.9-stage-skips. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
