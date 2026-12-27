# Brief: sk-04s.14

## This build
- Ticket: sk-04s.14
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.14-rules-version on fix/sk-04s.14-rules-version
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.14-rules-version
- Base: a30f996be55d7fa9d443768cdd4544420ce6c594
- Report: ~/dev/utils/skills/builds/sk-04s.14/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
`launch.py stage_rules` treats a docket answer whose version isn't 1 as no answer (returns None), the same way sk-04s.10's `review_applies_at_pull` does. A future docket format then can't silently skip review (sk-04s.14).


## Read first
- `docket show sk-04s.14`.
- `skills/dispatch/scripts/launch.py` `stage_rules`, and its callers in closeout.py (`review_skip`, `install_skip` once sk-04s.12 lands).
- sk-04s.10's `review_applies_at_pull` on branch `feat/sk-04s.10-risky-sendback` (not merged yet), for the version check's shape.


## Tickets
sk-04s.14

## Skills
- `tdd` with the existing fake docket used by stage_rules tests: version 2 with review set to never → publish requires review; version 1 is unchanged.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Unknown version means None, which callers already treat as "use the old routing / review runs".


## Scope and boundaries
- **Allowed:** `stage_rules` in launch.py and its tests.
- **Off limits:** everything else.
- **Sibling work running now:**
  - sk-04s.10 adds `review_applies_at_pull` next to `stage_rules` in launch.py;
  - sk-ax0.12 (t89g) is moving harness code out of launch.py (`stage_rules` stays);
  - sk-04s.5, .7, .11 and .12 also edit launch.py or closeout.py.

  Keep the diff to `stage_rules`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The version 2 case runs review, and existing tests pass.
- Gates, run with `closeout.py gate sk-04s.14 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.14 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- Small.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.14 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.14-rules-version. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
