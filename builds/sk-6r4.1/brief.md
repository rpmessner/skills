# Brief: sk-6r4.1

## This build
- Ticket: sk-6r4.1
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-6r4.1-combined-queue on feat/sk-6r4.1-combined-queue
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-6r4.1-combined-queue
- Base: c584dd9c7cc887d00987d4f1a86e8efc8c7351ca
- Report: ~/dev/utils/skills/builds/sk-6r4.1/report.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
Approved pull requests waiting in the merge queue are combined and checked once. If the check passes, they all merge. A breaking one is found with as few extra runs as possible and goes back alone, and the merged result is exactly the tree that was checked (sk-6r4.1, epic sk-6r4).


## Read first
- `docket show sk-6r4.1` and `docket show sk-6r4`: the Details checklist is the spec.
- `skills/dispatch/scripts/closeout.py`: `queue`, `trial_merge`, `approved`, `require_approval`, `gate_record`, `require_gates` and `regate`. `skills/dispatch/closeout.md` covers merge order and the queue.
- `.claude/skills/verify-merge-approval/` and `.claude/skills/verify-factory-stage-log/`: run them, and extend their model if the queue's states change.
- `principles` → state-machine-skeleton if the queue gains states.


## Tickets
sk-6r4.1

## Skills
- `tdd` at the `closeout.py queue --gate` CLI with the existing fake forge and docket in `test_closeout.py`:
  - three approved, one run, three merges;
  - one breaking PR among three: it is isolated and noted, and the other two merge;
  - a candidate that doesn't merge cleanly is left out and noted;
  - main moves during the run, or an approval changes: nothing merges;
  - main's tree after the last merge differs from the checked tree: stop.
- `verify-merge-approval` before committing changes to approved, require_approval, gate_record, require_gates or passing.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Each PR still merges only with its own pinned `--match-head-commit` and docket's Approve for that head. No `--auto`, and nothing merges on a stale approval.
- Gates run are the union of the candidates' recorded gates, run once on the combined trial tree.
- Bisection, or another minimal search, is fine for finding the breaker. Note the breaker on its PR the way a failed regate does today (sent back).
- The owner's Go on this ticket covers editing `closeout.py` (protected under the pause plan). The owner approves the PR.


## Scope and boundaries
- **Allowed:** `closeout.py` queue/regate code, `closeout.md`, tests, and the verify-merge-approval and factory-stage-log models if states change.
- **Off limits:** what approval means, the gate commands themselves, docket, factory.yaml stages (unless the model check requires it; ask first), and `launch.py`.
- **Sibling builds:** sk-6r4.2 (document-only checks), running now, also edits `closeout.py`'s gate selection in `gate`, `publish` and `regate`. Keep your change in the queue path and coordinate through the coordinator if you must touch the same functions. Several other approved PRs (sk-xr6.115, sk-04s.12 and others) touch `closeout.py` and `test_closeout.py`. Keep edits local.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Every checklist item in the ticket's Details holds, with a test each.
- Gates, run with `closeout.py gate sk-6r4.1 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.1 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.1 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-6r4.1-combined-queue. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
