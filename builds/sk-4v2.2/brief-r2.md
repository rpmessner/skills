# Brief: sk-4v2.2

## This build
- Ticket: sk-4v2.2
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-4v2.2-check-logs on fix/sk-4v2.2-check-logs
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-4v2.2-check-logs
- Base: ff944265115a0ee951b516b7887accff5a62d11f
- Report: ~/dev/utils/skills/builds/sk-4v2.2/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
Check results (`gates.json`) and failed-check logs (`gate-fail-*.log`) under `builds/` stay out of git and are cleared 14 days after the ticket closes and its PR merges. Tickets, specs, briefs, reports, review and pr documents are still committed (sk-4v2.2).


## This round
Review found two gaps against the ticket. Everything else holds: the readers list, the clearing rules and the tests.

1. **Ignore in every dispatch checkout, not only skills.** The ticket was measured in docket's checkout. `git -C ~/dev/utils/docket status --short builds` still lists 532 `gates.json` and `gate-fail-*.log` files, and skills' `.gitignore` does nothing there.
   - Have `sync-main.py` (it runs in every repo's main checkout after each merge) make sure the checkout's `info/exclude` holds `builds/*/gates.json` and `builds/*/gate-fail-*.log`.
   - Resolve it with `git rev-parse --git-path info/exclude`, as `launch.py` does around line 548.
   - Add only missing lines, never rewrite the user's lines, and stay idempotent.
   - Keep skills' `.gitignore` lines too.
   - Test it in a scratch repo: after sync, `git status` doesn't list the files.
2. **Clearing has to happen without a person.** Call `clear_checks` with apply from `sync-main.py` after a successful sync, for that checkout.
   - Keep it cheap: look only at tickets that have a check file on disk whose mtime is at least 14 days old. Only those need a ticket or PR lookup.
   - A failed lookup is skipped, never cleared, and must never fail the sync. Print one summary line, for example `cleared check files: N tickets`.
   - Test both: the sync clears an eligible old file, and a lookup failure keeps the file and the sync still succeeds.
   - Keep `clear_checks.py --apply` usable by hand.

Update `closeout.md` step 11 to say that sync-main does both. Say in the report how many files a dry run would clear today in skills and in docket (read only: don't apply in docket).

Gates: the same eight commands, `closeout.py gate sk-4v2.2 --gate-timeout 5400`.

I'll file the docket `gate_carry.rs` exclusion myself.

## Read first
- `docket show sk-4v2.2`: the checklist; agreed in docket-q-491c792d846b3215.
- Siblings already merged: sk-4v2.1 (PR 383: `tilde_records.py`) and sk-4v2.3 (PR 384: pictures under `builds/` unmanaged in `sync-main`, approved but not merged yet).
- Every reader of check results and stage logs:
  - here: `rg -n "gates.json|gate-fail|gate_record" skills/dispatch/scripts --type py`;
  - in docket: `rg -n "gates.json|gate-fail" ~/dev/utils/docket/crates`, read only.

  List them all in the report before ignoring or clearing anything (checklist item 1).
- How close-out publishes documents: `closeout.py` → the `documents` step and the records PR (`closeout.md` step 9). `sync-main.py`'s managed and unmanaged paths.


## Tickets
sk-4v2.2

## Skills
- `tdd`:
  - a build with failed-check logs and `gates.json` → git status doesn't list them, and the PR still shows checks passed (the gate record is read from disk);
  - clearing removes them only once the ticket is closed and its PR merged, and older than 14 days;
  - an open ticket's files are never cleared.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Stage logs (`loop.md`) stay in history unless every reader has another source. If you find they could leave git, stop and report: that's an owner question, and I'll file it.
- 14 days, until docket's project-settings cleanup time exists. Read it from settings if docket main already exposes it, otherwise use the constant and note it.
- Files already in history are left there.


## Scope and boundaries
- **Allowed:** `.gitignore` (or the docket-managed ignore list, whichever the repo uses), `closeout.py` (documents step), `sync-main.py`, a clearing step in an existing script, tests, and dispatch docs.
- **Off limits:** docket source (report what it would need), and deleting tracked history.
- **Sibling work:**
  - PR 384 (sk-4v2.3) changes `sync-main`'s handling of `builds/`.
  - sk-04s.6 and PR 386 (sk-xr6.108) edit `closeout.py`.
  - sk-04s.3 edits `loop_record.py`.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- The readers are listed and the cases above are tested red, then green.
- Gates, run with `closeout.py gate sk-4v2.2 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-4v2.2 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-4v2.2-check-logs. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
