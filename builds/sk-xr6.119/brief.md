# Brief: sk-xr6.119

## This build
- Ticket: sk-xr6.119
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.119-picture-race on fix/sk-xr6.119-picture-race
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.119-picture-race
- Base: bc0aa6f79599d966dd02cac2bf32f2a2de80a5d2
- Report: ~/dev/utils/skills/builds/sk-xr6.119/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
When two publishes push design pictures at once, the second one rebuilds its picture commit on the new `pr-assets` tip and retries once, instead of failing after its gates passed (sk-xr6.119).


## Read first
- `docket show sk-xr6.119`.
- `skills/dispatch/scripts/closeout.py`: `publish_design_images`, `picture_commit` (reads the remote tip and builds on it), `push_pictures` (one push, then `verify_picture`), `submit` and `assets_tip`.


## Tickets
sk-xr6.119

## Skills
- `tdd` with the existing fake remote:
  - the pr-assets tip moves between `picture_commit` and the push → publish fetches, rebuilds on the new tip, retries once and lands. The new pin holds both commits' files, and the printed Image URLs name the new pin;
  - a second non-fast-forward rejection fails as today, with a clear message;
  - any other push failure is not retried.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- One retry only. Detect a non-fast-forward rejection from git's result, not by retrying every failure.
- Verification still runs against the pin that actually landed.


## Scope and boundaries
- **Allowed:** those `closeout.py` functions and tests. The owner gave this ticket Go, which overrides the protected-file pause for `closeout.py`.
- **Off limits:** `factory/`, `factory.yaml`, `loop_record.py`, other pushes, docket.
- **Sibling work:** sk-04s.13 (building now) changes `closeout.py`'s custom-step points. Several approved PRs touching `closeout.py` are regating and merging now. Keep the change local to the picture functions.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Each case above is covered by a test.
- Gates, run with `closeout.py gate sk-xr6.119 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.119 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.119 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.119-picture-race. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
