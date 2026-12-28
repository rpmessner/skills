# Brief: sk-ax0.12

## This build
- Ticket: sk-ax0.12
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-ax0.12-harness-package on refactor/sk-ax0.12-harness-package
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-ax0.12-harness-package
- Base: a30f996be55d7fa9d443768cdd4544420ce6c594
- Report: ~/dev/utils/skills/builds/sk-ax0.12/report.md
- Test-session model: openai-codex/gpt-6.3-astra

## Goal
Move the harness code (Pi, agy, Claude Code and Codex launch and model fallback) out of `launch.py` into one package inside skills, with launch.py importing it. Audit row 6, about 1,317 lines (sk-ax0.12). No behaviour change.


## Read first
- `docket show sk-ax0.12`; the plan and reviews in `builds/sk-hcd/message-r1.md` through `message-r4.md`; the order chosen in docket question sk-q-900b8a85d5d85961.
- `builds/sk-0kq.12/pr.md` (PR 385, merged at fc07f338): it rewrote worker harness choice, so read the current `launch.py` and `model_fallback.py` on main.
- Importers of `model_fallback` today: `launch.py`, `go-state.py`, `recheck.py`, `loop_record.py`.


## Tickets
sk-ax0.12

## Skills
- A pure move. The existing launch, fallback and harness tests are the seam: they must pass unchanged, apart from import paths, before and after. Move the harness tests with their code.
- Load `codebase-design` for where the package boundary goes: launch.py keeps its command line and the stage and loop code; the package owns harness specs, host checks, model lists and fallback.
- Load `verify-factory-stage-log` if any `factory_step` call or FACTORY_STEPS moves (it shouldn't).


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- launch.py's command line doesn't change (foreman calls it).
- `recheck.py` keeps working, still importing model fallback from wherever it ends up. Don't delete it; the dotfiles coordinator is told before any ticket deletes recheck.py.
- Move files with `git mv` and keep content byte-identical in the move commit. Make import fixes in a separate later commit. That way git's rename detection carries sibling builds' edits to `model_fallback.py` into the new location when branches merge.


## Scope and boundaries
- **Allowed:** a new package under `skills/dispatch/scripts/`, `launch.py`, `model_fallback.py` (moved), the four importers' import lines, and the harness tests (moved).
- **Off limits:** behaviour changes, docket, foreman, dotfiles.
- **Sibling work running now (name them in your report if a merge conflict appears):**
  - sk-0kq.14 (t895) changes the builder model and fallback list in `model_fallback.py`, `launch.py` model selection and `factory.yaml` `x-house.models`.
  - sk-0kq.13 (t89c) adds a shared `KNOWN_AGY_MODELS` set that launch.py's `valid_agy_spec` and `scripts/check_factory.py` both read.
  - sk-04s.5, .7, .10, .11 and .12 touch `launch.py`'s prepare, start, round and slot code.

  Keep to moving harness code; touch none of those areas' logic.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- launch.py's harness code is gone, the package holds it, and every launch, fallback and harness test passes. `python3 skills/dispatch/scripts/launch.py model show` prints the same as on main.
- Gates, run with `closeout.py gate sk-ax0.12 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-ax0.12 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-ax0.12 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-ax0.12-harness-package. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
