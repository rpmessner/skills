# Brief: sk-xr6.117

## This build
- Ticket: sk-xr6.117
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.117-check-start on feat/sk-xr6.117-check-start
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.117-check-start
- Base: a30f996be55d7fa9d443768cdd4544420ce6c594
- Report: ~/dev/utils/skills/builds/sk-xr6.117/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
When close-out starts a test pass (gates), it writes a start line to the build's stage log at once. Docket can then show "Tests running" and since when, until the existing result line arrives (sk-xr6.117, docket spec `docs/specs/home.md` decision 35).


## This round
Read `builds/sk-xr6.117/review.md`. Fix the Important finding: the check-start evidence must hold no absolute path (no worktree or /var/tmp trial path). Use something stable like the branch and the terminal, and add a test that the row has no absolute path. Also fix the two nits (closeout.md wording; `check-start` in the `event` CLI help). Commit, rerun all eight gates with `closeout.py gate` at the new tip, and update the report.

## Read first
- `docket show sk-xr6.117`; `~/dev/utils/docket/docs/specs/home.md` decisions 35 and 36.
- The existing result line: `closeout.py` writes `{"kind": "check", "check": "gate", "head": ..., "result": "pass"|"fail", ...}` through `loop_record.py` (see any `builds/<t>/loop.md` Stage log). Find every code path that runs gates: `closeout.py gate`, `publish`, `regate`, and the trial merge gates.
- `loop_record.py`: `EVENT_DETAILS`, how event rows are validated, and `parse_stage_log`.
- `.claude/skills/verify-factory-stage-log` (load it: this changes the stage log).


## Tickets
sk-xr6.117

## Skills
- `tdd` at the public close-out commands with fake gates:
  - a start line is written before the gate command runs (a gate that reads loop.md sees it);
  - pass and fail each still write their result line;
  - a killed pass leaves a start with no result, and the next pass still starts and finishes normally;
  - `parse_stage_log`, `current_stage` and the stage-log verifier ignore the new line.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Shape: an event row, not a check row, so readers that act only on stage and check rows pass over it (foreman's replay acts only on stage rows plus hold and recovery events). Use `{"kind": "event", "event": "check-start", "check": "gate", "head": "<sha>", "stage": ..., "foreman": ...}` with `at` as usual. Docket matches it to the next `check` row with the same `check` and `head`. Add `check-start` to `EVENT_DETAILS` with its fields. The coordinator tells the docket coordinator this shape.
- The result line doesn't change.
- Write the start line for builds' `closeout.py gate` and for the coordinator's publish and regate passes alike.


## Scope and boundaries
- **Allowed:** `closeout.py` gate-running paths, `loop_record.py` (event declaration), the stage-log verifier's model if it needs the new event, `closeout.md` (one line), tests.
- **Off limits:** docket and foreman code; which gates run and when.
- **Sibling work running now:**
  - sk-04s.11 (t87h) edits `closeout.py`'s `review_covers_start` and `record_walk`;
  - sk-04s.14 (t89q) edits `launch.py` `stage_rules`;
  - sk-ax0.12 (t89g) moves harness code out of `launch.py`.

  Keep to the gate-start record.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- Each checklist item in the ticket is covered by a test. For "installed readers accept it": run the installed `docket check` and foreman's stage-log reader, if one is runnable locally, against a scratch loop.md with the line, and report the result.
- Gates, run with `closeout.py gate sk-xr6.117 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.117 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.117 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.117-check-start. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
