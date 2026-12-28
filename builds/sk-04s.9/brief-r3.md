# Brief: sk-04s.9

## This build
- Ticket: sk-04s.9
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.9-stage-skips on feat/sk-04s.9-stage-skips
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.9-stage-skips
- Base: 06ffe736f6bb1dbd9e92ddd29d26c10aca8805e4
- Report: ~/dev/utils/skills/builds/sk-04s.9/report-r3.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Docket's settings can turn the try-it and design stages off, or limit them to risky changes, per project; the stage log records each as skipped by settings (sk-04s.9).


## This round
PR 407 was sent back: it conflicts with main at d0ac8dc5. sk-04s.8 (visual changes can skip review by settings) merged first, in PR 406 (d19d9d92), and changed the same places. In your worktree, run `git fetch origin main && git merge --no-ff -m "chore(sk-04s.9): merge main into feat/sk-04s.9-stage-skips" origin/main` and resolve the conflicts:

- `factory/factory.yaml`: keep both building→ edges. Main has visible + review skipped + try-it applies → `trying`. Yours has visible + review skipped + try-it skipped → `writing_pr`. Also update the build stage's `when:` lines so the two cases read clearly together.
- `.claude/skills/verify-factory-stage-log/FactoryTables.tla`: keep main's `skip review` rows (build → try-it → publish, try-it → publish, publish) and yours (`skip review and skip try it` build → publish, review + `skip try it` → publish). Rerun its check and mutants.
- `skills/dispatch/scripts/closeout.py`, four hunks:
  - keep both `try_it_skip` and main's `visual_review_skip`;
  - review skip for a marked change: use `visual_review_skip` at build, try-it or publish. When `try_it_skip` is also set at build, publish comes straight from build (your path). Otherwise try-it runs (main's path);
  - the publish recheck: `visual_review_skip if a.marked else review_skip` for review, and keep your `try_it_skip` recheck;
  - merge the docstrings so both cases read clearly.

Keep every existing test from both sides passing. Add one test where a visible change has both skips (build → publish, no try-it) on top of main's visible-skip tests. Then rerun all eight gates with `closeout.py gate` at the new head and report.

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
