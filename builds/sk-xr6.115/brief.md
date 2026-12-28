# Brief: sk-xr6.115

## This build
- Ticket: sk-xr6.115
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.115-closeout-tmp on fix/sk-xr6.115-closeout-tmp
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.115-closeout-tmp
- Base: 2dd95f4ad3d5314433ee16da064b9b78cbf27173
- Report: ~/dev/utils/skills/builds/sk-xr6.115/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
test_closeout's two go-state runs no longer depend on how full the machine's /tmp is: they set `GO_STATE_TMP_WARN_FRACTION=2` as test_go_state does since sk-xr6.113 (sk-xr6.115).


## Read first
- `docket show sk-xr6.115`.
- `skills/dispatch/scripts/test_closeout.py`: `unreported()` near line 2321 and the publish gate near line 2352, the two places that run go-state.py.
- How sk-xr6.113 pinned test_go_state: `git -C ~/dev/utils/skills log -1 --format=%H --grep sk-xr6.113`, then its diff of `test_go_state.py`.


## Tickets
sk-xr6.115

## Skills
- `tdd`: first show the two tests fail with `GO_STATE_TMP_WARN_FRACTION=0` exported in your shell, then pin the env in both runs and show they pass with it still exported.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Tests only; go-state.py is unchanged.
- No other test changes.


## Scope and boundaries
- **Allowed:** `test_closeout.py`.
- **Off limits:** everything else.
- **Sibling work running now:** sk-04s.5, sk-04s.10, sk-04s.11 and sk-04s.12 edit test_closeout.py elsewhere; keep your diff to the two env lines.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The two tests pass with `GO_STATE_TMP_WARN_FRACTION=0` exported in the shell.
- Gates, run with `closeout.py gate sk-xr6.115 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.115 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.115 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.115-closeout-tmp. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
