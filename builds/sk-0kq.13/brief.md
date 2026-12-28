# Brief: sk-0kq.13

## This build
- Ticket: sk-0kq.13
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-0kq.13-fallback-check on feat/sk-0kq.13-fallback-check
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-0kq.13-fallback-check
- Base: a30f996be55d7fa9d443768cdd4544420ce6c594
- Report: ~/dev/utils/skills/builds/sk-0kq.13/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
`python3 scripts/check.py` (through `scripts/check_factory.py`) catches a bad `x-house.fallback` list in any `factory/workers/*/worker.md` when it's committed, instead of when foreman's runner first needs the fallback (sk-0kq.13).


## Read first
- `docket show sk-0kq.13`.
- What sk-0kq.12 (PR 385, merged at fc07f338) added: each runner worker's `x-house.fallback` in `factory/workers/<name>/worker.md`, and `launch.py`'s launch-time check in `launch_worker`.
- `scripts/check_factory.py`, `scripts/test_check_factory.py`, and where `models.md` or `factory.yaml` list known model names.


## Tickets
sk-0kq.13

## Skills
- `tdd` at check_factory's public check with temp worker files: an empty fallback list fails, a non-`agy:` entry fails, a misspelled model fails (naming the file and entry), and the real files pass.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Reuse `launch_worker`'s rules; if the rule lives in launch.py, import or share it rather than writing a second definition that can drift.
- launch.py's launch-time check stays as a second guard.


## Scope and boundaries
- **Allowed:** `scripts/check_factory.py`, `scripts/test_check_factory.py`; a small shared helper in launch.py only if needed to avoid duplicating the rule.
- **Off limits:** worker files' content (unless one is actually wrong, then report it), docket, foreman.
- **Sibling work running now:** sk-0kq.14 (t895) changes the builder model and the fallback list in `factory.yaml` `x-house.models` and `model_fallback.py`. Keep to worker-file fallback validation. sk-04s.8 and .9 change factory.yaml rows.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The three failure cases fail check.py with a named entry, and the real files pass.
- Gates, run with `closeout.py gate sk-0kq.13 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.13 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.13 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-0kq.13-fallback-check. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
