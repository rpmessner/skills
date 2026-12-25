# Brief: sk-gmv.5

## This build
- Ticket: sk-gmv.5
- Coordinator: Herdr terminal t80b
- Worktree: ~/dev/utils/skills-worktrees/sk-gmv.5-delete-captures on chore/sk-gmv.5-delete-captures
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-gmv.5-delete-captures
- Base: afbb56ef8c9948ab380294e234ecae7d11047379
- Report: ~/dev/utils/skills/builds/sk-gmv.5/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Delete closeout's screenshot capture validation (sk-gmv.5), as the accepted audit's third deletion. The reviewer and the owner still see every picture in the PR.


## Read first
- `docket show sk-gmv.5`; `builds/sk-gmv.2/report.md` → "First three deletions", item 3.
- `skills/dispatch/scripts/closeout.py` (the capture functions and their call sites in publish), `test_closeout.py`, `skills/dispatch/closeout.md`.


## Tickets
sk-gmv.5

## Skills
- Deletion: keep publish, gate and approval tests green; remove only the capture-refusal tests.


## Decisions already made
- Delete `check_captures`, `capture_sections`, `capture_file_lines`, `check_owner_names`, `added_capture_lines`, `capture_source_lines`, `recapture_message`, `require_capture_ancestor`, `capture_neutral`, `check_capture_head`, `publication_design`, `template_lines`, their call sites and tests, and the `closeout.md` lines describing those refusals.
- If any of them is also used outside capture checking (as `build_stages` was in sk-gmv.3), keep that use: move or keep the helper and say so in the report.
- Keep `design-images`, merge approval, gates and the review evidence check.


## Scope and boundaries
- **Allowed:** `closeout.py`, `test_closeout.py`, `closeout.md`.
- **Off limits:** everything else.
- **Sibling work:** sk-gmv.3's publish (deletes scores code in `closeout.py` retire and `loop_record.py`), sk-gmv.4 (`worktree_sweep.py`), sk-xr6.95's fix round (`closeout.py` approved, regate and tip-merge, `verify-merge-approval`), sk-xr6.103 (test env setup lines), sk-xr6.104 (`house.yaml`), PR 366 (sk-nrc, closeout retire). Keep edits to the capture code.
- Run gates with `XDG_STATE_HOME` unset (the known test leak, sk-xr6.103).


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- `rg` finds no caller of the deleted names.
- Gates, run with `env -u XDG_STATE_HOME closeout.py gate sk-gmv.5 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-gmv.5 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-gmv.5-delete-captures. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
