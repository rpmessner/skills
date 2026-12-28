# Brief: sk-0kq.16

## This build
- Ticket: sk-0kq.16
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-0kq.16-max-reserve on feat/sk-0kq.16-max-reserve
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-0kq.16-max-reserve
- Base: b2d82622692c00a87d766c42206ebcda2bd0a509
- Report: ~/dev/utils/skills/builds/sk-0kq.16/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
Complex builds run on Opus and stuck reviews on Fable, both in Claude Code on the owner's Max subscription instead of paid API credit. Builds skip Claude Code once 70% of Max's weekly window is used, so the owner's chats and coordinators keep the rest (sk-0kq.16).


## Read first
- `docket show sk-0kq.16`: Touches, Leaves alone and How to check are the spec. The owner accepted it in sk-q-2660861815867eea, points 3 and 6.
- `factory/factory.yaml` `x-house.models` (`complexSlice` around line 689, `stuckReview` around line 705), `scripts/check_factory.py` and the factory schema.
- `skills/dispatch/scripts/model_fallback.py` (stuckReview today accepts only the Pi harness) and `launch.py` (`--complex`, the round that picks Fable from Pi's list, and `available_model`).
- `omarchy-agent-usage-claude --limits-only` (sk-0kq.1) for the weekly used percentage and reset times. Probe its real output; don't guess.
- `skills/dispatch/models.md`. Main now also has sk-0kq.14 (Sol first, the new fallback order) and sk-04s.15 (docket model defaults).


## Tickets
sk-0kq.16

## Skills
- `tdd` at the `launch.py` CLI with a fake usage reader:
  - at 69% a `--complex` build starts on `claude:` Opus 5.5;
  - at 70% it starts on Astra and says why;
  - if usage can't be read, it skips Claude Code and says so;
  - three unclean fix rounds give the next round on `claude:` Fable 5.2, and a build on another harness keeps its worktree and commits (new session, not an in-place model switch);
  - `model show` prints all three.
- `verify-factory-stage-log` if anything in the stage paths changes (it shouldn't).


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- `complexSlice` becomes Claude Code Opus 5.5, with Astra as its fallback. `stuckReview` becomes Claude Code Fable 5.2. The 70% reserve is a setting in `x-house.models`.
- The reserve check runs before a Claude Code build starts, resumes or begins a fix round. A Claude Code build already mid-turn isn't stopped.
- Leave the ordinary fallback order alone (sk-0kq.14 set it), and the Sol→Astra step at fix round 2.
- The owner's Go covers editing `factory/factory.yaml` and `model_fallback.py`. The owner approves the PR. Foreman's runner pins `factory.yaml`, so the coordinator tells foreman's coordinator when this merges.


## Scope and boundaries
- **Allowed:** `factory/factory.yaml` `x-house.models`, `scripts/check_factory.py` and the schema if needed, `model_fallback.py`, `launch.py` model selection, `models.md`, tests.
- **Off limits:** stages and edges in factory.yaml, `closeout.py`, coordinator and chat model choice, and docket.
- **Sibling builds:** sk-0kq.18 (fix round, running) changes `launch.py` launch model order: Jev's pick over docket's default. sk-xr6.121 (running) changes `launch.py` slot code. Keep to complex and stuck-review selection and the reserve check.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each How to check item in the ticket holds, with a test each, plus one real `omarchy-agent-usage-claude --limits-only` read shown in the report.
- Gates, run with `closeout.py gate sk-0kq.16 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.16 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.16 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-0kq.16-max-reserve. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
