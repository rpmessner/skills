# Brief: sk-cmw

## This build
- Ticket: sk-cmw
- Coordinator: Herdr terminal t80b
- Worktree: ~/dev/utils/skills-worktrees/sk-cmw-protected-paths on fix/sk-cmw-protected-paths
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-cmw-protected-paths
- Base: cc2ed24e0edebaee6360e7bd083a749aeb2be286
- Report: ~/dev/utils/skills/builds/sk-cmw/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
A pull request that changes a project's branch settings (`docket.toml`) or its after-merge install command (`.agents/closeout.toml`) always needs the owner's Approve, even in Personal and Prototyping projects (sk-cmw).


## Read first
- `docket show sk-cmw` (Details give the hole and its source, docket's `builds/docket-d6j.1/report.md` section 5).
- `factory/factory.yaml` → `merge-types.protectedPaths`.
- Who reads it: `rg -n protectedPaths` in this repo, and read-only in `~/dev/utils/docket` (its verdict code) and `~/dev/utils/foreman`. Find how a protected path turns a type's verdict into "needs Approve".
- `docs/specs/factory-runner.md` and any spec naming `protectedPaths`.


## Tickets
sk-cmw

## Skills
- `tdd`. Red: a test (in this repo's factory check, or at the seam that computes the verdict) shows a PR touching `docket.toml`, or adding `.agents/closeout.toml`, gets a no-Approve verdict today. Green: it needs Approve. A PR touching neither keeps its type's rule.
- If the verdict is computed only in docket (another repo), test what this repo owns (that `factory.yaml` lists the paths and `check_factory.py` accepts them), and say in the report how docket picks them up.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Add `docket.toml` and `.agents/closeout.toml` (both the add and the change case) to `protectedPaths`.
- The other unprotected files the research names (docket's verdict code, `closeout.py`, `loop_record.py`, `agents/claude-hooks.json`) matter only if docket, skills or dotfiles stop being production. The ticket leaves that to the owner. Don't add them; give a one-line recommendation in the report.
- **Editing `factory.yaml` pauses foreman's runner** until its pin is updated. Say so in the report; the coordinator tells foreman (t807) at merge.


## Scope and boundaries
- **Allowed:** `factory/factory.yaml` (`protectedPaths` only), this repo's factory check and its tests.
- **Off limits:** docket and foreman (read-only), other `factory.yaml` sections.
- **Sibling work:** sk-xr6.104 is publishing (`house.yaml`, `check_factory.py` x-house runner key; a different part of the file). sk-gmv.4 and sk-gmv.5 delete dispatch code. sk-xr6.103 fixes test env. PR 359's fix round touches `closeout.py` and `verify-merge-approval`.
- Run gates with `XDG_STATE_HOME` unset (the known test leak, sk-xr6.103).


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The red/green test above, and the report says how docket's verdict reads the list.
- Gates, run with `env -u XDG_STATE_HOME closeout.py gate sk-cmw --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-cmw --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-cmw-protected-paths. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
