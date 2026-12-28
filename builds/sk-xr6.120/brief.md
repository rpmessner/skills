# Brief: sk-xr6.120

## This build
- Ticket: sk-xr6.120
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.120-regate-round on fix/sk-xr6.120-regate-round
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.120-regate-round
- Base: bc0aa6f79599d966dd02cac2bf32f2a2de80a5d2
- Report: ~/dev/utils/skills/builds/sk-xr6.120/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
When an approved pull request's regate fails on a clean merge (main changed underneath it), `launch.py round` can send the build a fix round with the regate failure as findings, instead of refusing with "inspect docket stalled (in_review)" (sk-xr6.120).


## Read first
- `docket show sk-xr6.120`.
- `skills/dispatch/scripts/launch.py`: the round pickup check (around "inspect docket stalled ({kind})"), `round`, `start`.
- `skills/dispatch/scripts/closeout.py` `regate`: what a failed regate leaves behind (receipt removed, `gate-fail-<n>.log`, loop.md lines). Read only; don't change closeout.py.
- `skills/dispatch/closeout.md`: the Early regate and `approved` paragraphs ("A conflict or failed check removes the receipt: resolve and publish again").


## Tickets
sk-xr6.120

## Skills
- `tdd` at `launch.py round` with the existing fakes:
  - an in-review PR whose latest regate failed (receipt removed, failure recorded) → the round starts. Its findings cite the regate failure log, and the PR stays open;
  - an in-review PR with a good receipt → still refused as today;
  - an in-review PR with no regate record → still refused.
- Run `verify-factory-stage-log` if the round's stage events or `factory_step` calls change, and `verify-merge-approval` if anything near `approved` or gate receipts changes.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Keep the change in `launch.py` and closeout.md. `closeout.py` is foreman-protected until the runner update. If the failed-regate evidence can't be read without changing closeout.py, stop and ask the coordinator.
- The changed head still needs a fresh Approve. Nothing here touches approval.
- The coordinator writes the findings file; launch only accepts the round. Don't auto-send rounds from regate.


## Scope and boundaries
- **Allowed:** `launch.py` round's pickup check and its evidence read, `skills/dispatch/closeout.md` (the failed-regate step), tests.
- **Off limits:** `closeout.py`, `loop_record.py`, `factory/`, `factory.yaml`, docket.
- **Sibling work running now:** sk-04s.13 and sk-xr6.119 (building) change closeout.py. Fourteen approved PRs are regating and merging, several touching launch.py. Keep the change local.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above is covered by a test.
- Gates, run with `closeout.py gate sk-xr6.120 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.120 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.120 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.120-regate-round. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
