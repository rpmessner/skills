# Brief: sk-4v2.3

## This build
- Ticket: sk-4v2.3
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-4v2.3-pictures-pr-assets on feat/sk-4v2.3-pictures-pr-assets
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-4v2.3-pictures-pr-assets
- Base: eb49bd1d00405173448184db14351dffc64a380a
- Report: ~/dev/utils/skills/builds/sk-4v2.3/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Pictures stop being committed with build records. They're stored on the repo's `pr-assets` branch and linked from tickets and PRs, so every copy of the repo stops growing (sk-4v2.3).


## Read first
- `docket show sk-4v2.3` and `docket show sk-4v2`.
- Where pictures are written and committed today:
  - `rg -n "pr-assets|evidence/|\.png" skills/dispatch/scripts/closeout.py skills/dispatch/scripts/*.py skills/dispatch/*.md | head -60`;
  - `prepare_pictures`, `design-images` and `file-design-question.py`;
  - the records PR step in `closeout.py`, which decides which `builds/<ticket>/` files ride it.
- How docket and design questions already use `pr-assets` URLs: `docket question new --help` (the `--design-options` text) and `local_design_pictures` in `docket.toml`.
- Measure first (read-only): `git ls-files builds | grep -ciE '\.(png|jpe?g|gif|webp)$'` and their total size in skills and docket.


## Tickets
sk-4v2.3

## Skills
- `tdd` at the records step: a test fails if a picture under `builds/<ticket>/` is staged into a records or code PR. A second test checks that a published picture gets a `pr-assets` URL the PR body and ticket can link.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- `pr-assets` is as public as its repository, the same as today. A picture marked private stays local and isn't uploaded. Say how a build marks one.
- Leave pictures already in history; don't rewrite history. New ones stop being committed. `.gitignore` for `builds/**/*.png` and similar is fine if the records step relies on it.
- Projects that set `local_design_pictures = true` keep their local design pictures. Don't break that path.


## Scope and boundaries
- **Allowed:** `closeout.py`'s records and picture steps, picture upload helpers, `.gitignore`, tests, and `closeout.md` or `design-pack` lines about where pictures live.
- **Off limits:** git history, docket's repo (read-only).
- **Sibling work:**
  - PR 377 (sk-gmv.5) deletes capture checks in `closeout.py` and keeps `prepare_pictures`, `check_design_images` and the `capture_*_lines` helpers; expect a merge.
  - sk-4v2.1 changes how recorded paths are written.
  - sk-0kq.12 edits `launch.py`; sk-xr6.106 edits `factory.yaml` rows; sk-gmv.4 edits `worktree_sweep.py`.


## Browser checks
None, unless you change how a PR body shows pictures; if so, open one test PR body's rendered Markdown locally.


## Design
None: nothing a user sees changes.


## Done when
- The tests above are red first, then green. The report gives the picture counts and sizes, and how a private picture stays local.
- Gates, run with `closeout.py gate sk-4v2.3 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-4v2.3 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-4v2.3-pictures-pr-assets. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
