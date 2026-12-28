# Brief: sk-0kq.20

## This build
- Ticket: sk-0kq.20
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-0kq.20-pi-model-check on fix/sk-0kq.20-pi-model-check
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-0kq.20-pi-model-check
- Base: c584dd9c7cc887d00987d4f1a86e8efc8c7351ca
- Report: ~/dev/utils/skills/builds/sk-0kq.20/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
A Pi `--model` whose model pi doesn't list (for example `openai-codex/gpt-6.2-luna`) is refused at launch, naming the closest listed models, instead of failing at the build's first turn (sk-0kq.20).


## Read first
- `docket show sk-0kq.20`.
- `skills/dispatch/scripts/launch.py` `check_provider`: the Pi branch checks only that `pi --list-models <provider>` lists the provider. The codex and agy branches show the name check to copy.
- Run `pi --list-models openai-codex` to see the real columns (`provider model context ...`).


## Tickets
sk-0kq.20

## Skills
- `tdd` with the existing pi fake in `test_launch.py`:
  - `go --model openai-codex/gpt-6.2-luna` refuses before preparing and names `gpt-6-luna`;
  - `--model openai-codex/gpt-6-luna` passes;
  - pi failing to run warns and goes on, as today;
  - an unqualified name is unchanged.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Exact match on the first two columns. Suggestions are a hint only (`difflib.get_close_matches` is fine).


## Scope and boundaries
- **Allowed:** `launch.py` `check_provider`, tests.
- **Off limits:** everything else. Fallback and `available_model` are unchanged.
- **Sibling work:** sk-04s.15 and sk-0kq.18 are waiting to merge and touch launch.py model selection, but not `check_provider`. Keep the change local.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above is covered by a test.
- Gates, run with `closeout.py gate sk-0kq.20 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.20 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.20 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-0kq.20-pi-model-check. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
