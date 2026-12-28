# Brief: sk-xr6.116

## This build
- Ticket: sk-xr6.116
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.116-research-retire on fix/sk-xr6.116-research-retire
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.116-research-retire
- Base: 2dd95f4ad3d5314433ee16da064b9b78cbf27173
- Report: ~/dev/utils/skills/builds/sk-xr6.116/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
`closeout.py retire <ticket> --review` succeeds for an accepted research build whose branch holds commits that only add the notes already copied into the main checkout. It archives the branch as design rounds do. Builds also get clear guidance on whether to commit research notes (sk-xr6.116).


## Read first
- `docket show sk-xr6.116`.
- `skills/dispatch/scripts/closeout.py`: `check_retire` and the `--review` path; how `--design-round` archives a branch as `archive/<branch>`.
- `skills/dispatch/closeout.md` → **Research results**; the research brief text in `launch.py` or `brief-template.md`, whichever tells research builds where to write notes.


## Tickets
sk-xr6.116

## Skills
- `tdd` with real git repos in a temp dir:
  - two note-only commits on the branch, notes byte-identical in the main checkout → retire --review succeeds and the branch is archived;
  - a commit touching another path → refused, naming the path;
  - a note that differs from the main checkout copy → refused, naming the note;
  - a branch with no commits (today's case) → unchanged.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Never drop unreported work: accept only when every changed path is a note identical to the main checkout's copy.
- Archive, don't delete, the branch (`archive/<branch>`, numeric suffix if taken).
- Retire for real builds is unchanged: unmerged code still refuses.


## Scope and boundaries
- **Allowed:** `closeout.py` (`check_retire` for `--review`), its tests, `closeout.md` Research results, and the research brief wording.
- **Off limits:** docket, the merge path (`approved`, `require_approval`), factory.yaml.
- **Sibling work running now:** sk-04s.5, .10, .11 and .12 edit `closeout.py` elsewhere (publish, approved, the trial record, install), and sk-xr6.115 edits test_closeout. Keep your diff to retire.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- The four cases pass.
- Gates, run with `closeout.py gate sk-xr6.116 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.116 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.116 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.116-research-retire. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
