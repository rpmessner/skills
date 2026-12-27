# Brief: sk-04s.4

## This build
- Ticket: sk-04s.4
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-04s.4-agent-design-pick on feat/sk-04s.4-agent-design-pick
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-04s.4-agent-design-pick
- Base: 9f27c09bed85d6752735ae2ec8c692bf33aa6696
- Report: ~/dev/utils/skills/builds/sk-04s.4/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
When docket's settings allow it, the build's design step lets the agent pick a design and shows it to the owner afterwards. The record says the agent picked, never that the owner approved (sk-04s.4).


## Read first
- `docket show sk-04s.4`: the checklist and decisions 6, 7 and 11 in `~/dev/utils/docket/docs/specs/project-settings.md` and `project-settings.design.md`.
- Docket's design-pick setting on its main branch (docket-n0r.2 and docket-n0r.3, merged; main `ff3339fb`): `rg -n "design" ~/dev/utils/docket/crates/docket-cli/src/settings.rs`. Read it from source. The installed `docket` binary may be older, so don't rebuild or install it; test with a fake docket, as sk-04s.2 did (`test_launch.py`'s `rule-copy` stub).
- The design step today: `launch.py` (`launch.py design`, `--design`, the design question), `skills/dispatch/launch.md` design sections, and the `design-pack` skill.


## Tickets
sk-04s.4

## Skills
- `tdd` with a fake docket:
  - set to "agent picks", a visual ticket goes on with no owner question, and the loop or ticket records "agent picked", not an owner approval;
  - set to "you pick" (every template), nothing changes;
  - when docket can't tell whether the setting applies, the owner is asked.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- The pictures are still made either way. Only who picks changes.
- Never write anything that docket or close-out would read as the owner approving the design.


## Scope and boundaries
- **Allowed:** `launch.py`, `test_launch.py`, `skills/dispatch/launch.md`, the `design-pack` skill docs if they name who picks.
- **Off limits:** docket, `factory/factory.yaml` (sk-04s.3 owns the stage table; report if you need a stage edge), `closeout.py`.
- **Sibling work:**
  - sk-04s.3 (stage settings) touches `launch.py`, `loop_record.py` and the factory.
  - sk-04s.6 touches `closeout.py`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The three cases above are tested red, then green.
- Gates, run with `closeout.py gate sk-04s.4 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.4 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-04s.4-agent-design-pick. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
