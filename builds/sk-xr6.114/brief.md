# Brief: sk-xr6.114

## This build
- Ticket: sk-xr6.114
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.114-trial-vartmp on fix/sk-xr6.114-trial-vartmp
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.114-trial-vartmp
- Base: 06ffe736f6bb1dbd9e92ddd29d26c10aca8805e4
- Report: ~/dev/utils/skills/builds/sk-xr6.114/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Close-out's trial checkout (and its records worktree) is created under /var/tmp by default, so a publish or regate never fills the /tmp RAM disk; an explicit TMPDIR still wins (sk-xr6.114).


## Read first
- `docket show sk-xr6.114`, including its correction note: the trial is `trial_tree()` (~line 2808) and the records worktree is `records_tree()` (~line 2709) in `skills/dispatch/scripts/closeout.py`.
- `skills/dispatch/closeout.md`: any advice to set TMPDIR by hand.


## Tickets
sk-xr6.114

## Skills
- `tdd` at the folder choice: with TMPDIR unset the parent is /var/tmp; with TMPDIR set it follows TMPDIR; with /var/tmp missing or unwritable it falls back to tempfile's default. One small helper used by both trial_tree and records_tree.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Only the trial and records worktrees move. Small temporary files (PR bodies, snapshots, findings) stay on the default tempdir.
- No new flag; the default changes, and TMPDIR overrides it.


## Scope and boundaries
- **Allowed:** `closeout.py` (the helper and its two callers), its tests, `closeout.md` wording.
- **Off limits:** everything else.
- **Sibling work running now:** sk-04s.5 and sk-04s.11 (closeout.py close-out steps and the trial record check), sk-04s.8 (`publish_skips_review`), sk-04s.9, sk-xr6.113 (go-state). Keep your diff to the two folder calls.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The three folder cases are tested.
- Gates, run with `closeout.py gate sk-xr6.114 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.114 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.114 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.114-trial-vartmp. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
