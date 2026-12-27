# Brief: sk-xr6.113

## This build
- Ticket: sk-xr6.113
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.113-tmp-hermetic on fix/sk-xr6.113-tmp-hermetic
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.113-tmp-hermetic
- Base: 06ffe736f6bb1dbd9e92ddd29d26c10aca8805e4
- Report: ~/dev/utils/skills/builds/sk-xr6.113/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
test_go_state passes regardless of how full the machine's /tmp is: the subprocess runs of go-state.py no longer read the real /tmp's fill level, while the /tmp warning keeps working in real use (sk-xr6.113).


## Read first
- `docket show sk-xr6.113`.
- `skills/dispatch/scripts/go-state.py`: `TMP`, `TMP_WARN_FRACTION`, `tmp_pressure` (around line 515-585).
- `skills/dispatch/scripts/test_go_state.py`: `run_script` (how the subprocess is started and its env), and the tmp_pressure tests near line 1400.


## Tickets
sk-xr6.113

## Skills
- `tdd`: first reproduce: force the warning in the subprocess path (for example a threshold of 0 through the same knob) and show an empty-board test fails; then pin `run_script` so the host's /tmp can't affect it, and keep one test that proves the warning still reaches the report when asked for.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Use one environment knob read by go-state.py (for example `GO_STATE_TMP_ROOT` or a warn fraction), set by `run_script`'s env. No change to the default threshold or to what real runs report.
- No other test changes.


## Scope and boundaries
- **Allowed:** `go-state.py` (the knob only), `test_go_state.py`.
- **Off limits:** everything else.
- **Sibling work running now:** sk-04s.5, sk-04s.8, sk-04s.9, sk-04s.11 (factory and close-out). None touch go-state.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- test_go_state passes while /tmp is over 70% full (it is right now, from a docket trial; check `df /tmp`), or with the knob forced low in a test.
- Gates, run with `closeout.py gate sk-xr6.113 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.113 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.113 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.113-tmp-hermetic. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
