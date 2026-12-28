# Brief: sk-04s.11

## This build
- Ticket: sk-04s.11
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.11-trial-carry on feat/sk-04s.11-trial-carry
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.11-trial-carry
- Base: 06ffe736f6bb1dbd9e92ddd29d26c10aca8805e4
- Report: ~/dev/utils/skills/builds/sk-04s.11/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
A trial record stays good across change-document commits and clean base merges that leave the tried files alone; a merge that changes a tried file makes it stale (sk-04s.11).


## This round
Review (`builds/sk-04s.11/review.md`): **Critical, wrong record.** The ticket's trial record is the try-it record: the stage log's try-it entry and its head, read by `reviewed_head` (closeout.py ~1286) and walked by `review_covers_start`. It is not the gate receipt. Carrying `gates.json` across a clean base merge merges untested main commits. That breaks verify-merge-approval's ExactGates and the rule that a moved main needs a regate. The branch also drops the receipt's `tip == head` check.
Do:
1. Revert every gate receipt change: `gate_record`, `merge`, `write_documents`, the `tried` field in `gates`, and the test_publish allowlist line if nothing else needs it. Keep `record_walk` and `changed_paths`.
2. Apply the tried-paths rule to the try-it record. A try-it at head T counts at the publish head when the commits between are documents commits, or clean base merges that leave the build's changed paths (diff of base..T) untouched. A merge touching one of those paths makes the try-it stale, so publish sends the visible build back to try-it.
3. Tests with real git repos (your TrialCarryTest cases a, b, c), now asserting on the try-it record, plus one asserting a gate receipt is NOT carried across a base merge (regate still required).
4. Load `verify-merge-approval` and run its check. Its model must still hold unchanged, since gates.json behaviour doesn't change. Run the `code-review` skill on the final diff.
If you think the ticket means something else, send a question before coding. Rerun all eight gates with `closeout.py gate` and write the report.

## Read first
- `docket show sk-04s.11`.
- `skills/dispatch/SKILL.md` → **Factory**; `factory/factory.yaml` (a protected path); `skills/dispatch/scripts/launch.py` (`FACTORY_STEPS`, `factory_step`, `stage_rules`), `loop_record.py`, `closeout.py`.
- What sk-04s.3 (PR 394, merged at 06ffe736) built: `git -C ~/dev/utils/skills show 06ffe736 --stat`, then its `review_skip`/`publish_skips_review` and the `skipped` event. Read `~/dev/utils/skills/builds/sk-04s.3/report.md` for its split list.
- Spec: `~/dev/utils/docket/docs/specs/project-settings.md` and `project-settings.design.md`. Docket answers settings from source on its main branch; the installed `docket` may be older, so test with a fake docket (see `test_launch.py`'s rule-copy and stage-rules stubs). Never rebuild or install docket.
- `closeout.py`'s `review_covers_start`: follow its pattern for reviews.
- `skills/dispatch/trial.md` for how the trial record is written today.


## Tickets
sk-04s.11

## Skills
- `tdd` at the trial-record check with real git repos in a temp dir:
  - trial at head A, then a documents-only commit → still counts;
  - a clean base merge leaving the tried files alone → still counts;
  - a merge that changes a tried file → doesn't.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Projects that have not moved to settings behave exactly as today.
- Stages that always run (prepare, build, publish, merge, close-out) can't be skipped.
- A second checkout for "before" comparisons goes under `/var/tmp/<build name>/`, never under the worktree's `.pi/`.
- Reuse `review_covers_start`'s notion of documents and clean merges; don't write a second definition.


## Scope and boundaries
- **Allowed:** `closeout.py` (the trial record check), its tests, `trial.md` / `closeout.md` wording.
- **Off limits:** docket, foreman, the merge-approval rules, `factory.yaml`.
- **Sibling work running now:** sk-04s.5 (close-out custom steps), sk-04s.8 (visual review skip: factory.yaml, FACTORY_STEPS, `publish_skips_review`), sk-04s.9 (try-it and design skips: factory.yaml, FACTORY_STEPS), sk-04s.11 (trial record carry in closeout.py). PR 395 (sk-04s.6, `closeout.py approved`) and PR 396 (sk-04s.4, design picks) are approved and merging. Keep your diff to your own item; conflicts are resolved at publish.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- Gates, run with `closeout.py gate sk-04s.11 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.11 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.11 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.11-trial-carry. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
