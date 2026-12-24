# Brief: sk-zss.7

## This build
- Ticket: sk-zss.7
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-zss.7-notice-rule on fix/sk-zss.7-notice-rule
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-zss.7-notice-rule
- Base: d4bdb0a7e6a83ea9d94ffea0c5640848558adb7d
- Report: ~/dev/utils/skills/builds/sk-zss.7/report.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
The Inbox notice for a merge without the owner's Approve names the rule that allowed it: "Merged by the prototyping rule" for `type_prototyping`, "Merged by the personal rule" for `type_personal`. On a no-review route, publish no longer prints Approve wording (sk-zss.7). The faults come from the sk-zss.5 live trial (form-engine fe-irb.4, PR 55): notice m-f3f436a222ff65127b93432c6f2aabd8 was titled "personal rule" after a `type_prototyping` verdict.


## Read first
- `docket show sk-zss.7`, and the epic `docket show sk-zss`, in the main checkout.
- `AGENTS.md` in the worktree.
- `skills/dispatch/scripts/closeout.py`:
  - `file_merge_notice`: the hardcoded `title = 'Merged by the personal rule'`, its dedupe on author, title and evidence, and its caller in retire.
  - where the verdict reason (`type_personal` / `type_prototyping` / `records_only`) is read, around the `'type_personal': 'docket allowed this head by the personal rule'` map.
  - publish's "pull request open for the owner's Approve" log line and the `Review in docket’s Pull requests screen` print, and how publish reads review routing (`docket repo review-routing`).
- `~/dev/music/form-engine/builds/fe-irb.4/loop.md`, read-only: the trial's real records.


## Tickets
sk-zss.7

## Skills
- Use `tdd` at the `closeout.py` CLI seam (`test_closeout.py`). The first red test: retire after a `type_prototyping` merge files a notice titled "Merged by the prototyping rule".
- Use `verify-merge-approval` if `approved`, `require_approval` or the verdict reading changes. Use `verify-factory-stage-log` if a stage log reason string changes.


## Decisions already made
- **Title:** follows the verdict reason. Personal stays "Merged by the personal rule"; prototyping becomes "Merged by the prototyping rule".
- **Dedupe:** match on author and evidence URL (and ticket), not title, so a rerun never files a second notice for the same merge, whatever title an earlier version used.
- **Body:** link, head and revert stay unchanged.
- **Publish wording:** on a route where `docket repo review-routing` says `needs_review: false`, publish doesn't print the Approve or "Review in docket" lines. It says the pull request will merge on the project's rule instead. The stage moves are unchanged.


## Scope and boundaries
- **Allowed:** `closeout.py` (the notice and publish wording), `test_closeout.py`, and `closeout.md` if it quotes the title.
- **Off limits:** the merge guard, docket, `records_only` handling, and form-engine.
- **Sibling work:**
  - sk-xr6.97 (publishing, `launch.py`) and sk-78y (building; it touches publish's wait for GitHub's head in `closeout.py`).
  - PR 359 (sk-xr6.95, `closeout.py approved`, fix round running).

  Keep the change local to the notice and publish print lines.
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp` and `--gate-timeout 5400`, one full suite at a time; focused tests with `nice -n 19`.


## Browser checks
None.


## Design
None: nothing a user sees changes.


## Done when
- Tests:
  - a prototyping merge's notice title;
  - a personal merge's notice title;
  - no duplicate notice when an old-title notice for the same URL exists;
  - a no-review publish prints no Approve line;
  - a review route still prints it.
- These gates pass:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-zss.7 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-zss.7-notice-rule. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
