# Brief: sk-xr6.91

## This build
- Ticket: sk-xr6.91
- Coordinator: Herdr terminal t5c8
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.91-drop-stale-ask on fix/sk-xr6.91-drop-stale-ask
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.91-drop-stale-ask
- Base: 6bf2d4296d6d7597ceab3854a832d8de1e998051
- Report: ~/dev/utils/skills/builds/sk-xr6.91/report-r2.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
Dispatch drops a finishing slot ask (fix round, resume, step-up, after-pick) as soon as it stops being needed. It never lets the grant lapse and never launch-fails it. Today (2026-12-23), `closeout.py tip-merge` asked for a `fix_round` slot for sk-xr6.78, and the coordinator then resolved the conflict by hand. Docket kept granting the ask, each lapse paused skills, and `slot launch-failed` re-queued it (Launching + LaunchFailed → Waiting). The only thing that drops a waiting ask today is a hold, losing Go, or parking.


## This round
**Review finding (Important, Risk): the drop writes a factory `hold` row that nothing ever closes.**

`settle_publish_holds` logs `factory_event(..., 'hold', cause='owner', ...)` for each dropped ask. When `launch.py` later releases that hold, or the PR merges, no typed `recovery` row (`outcome resume`, `resume_at`) follows. Foreman's watcher reads holds only from `loop.md` and treats a hold as cleared only after such a recovery row. So every later stage move of that build reads as "held, hold still recorded" and files a false bug; a driven build would stop. This happened today with sk-xki, sk-d80, sk-sjd and sk-aoc. `cause='owner'` is also wrong: the owner didn't hold anything.

**What to change:**
- This docket hold is a queue device, like the serial-publish holds, not a build hold. Don't write a factory `hold` row for it.
- Keep one record in `loop.md` that a finishing ask was dropped and why. Use a note or a non-hold event that the stage log and Foreman don't treat as a hold. Check `loop_record.py` for an existing kind that fits. If none fits, use a plain loop note and say which in the report.
- Update the tests to match: no hold row in the stage log after a republish drop, the record of the drop present, and release on a later round or merge unchanged.


## Read first
- `docket show sk-xr6.91` in the main checkout.
- `AGENTS.md` in the worktree.
- `skills/dispatch/scripts/launch.py`: `slot_ask` and every caller, `round`, the "waiting for a slot … round rolled back" path.
- `skills/dispatch/scripts/closeout.py`: `tip-merge` (it asks a fix_round through `launch.py round` when the merge conflicts), and `publish` (a republish moves the PR head).
- `skills/dispatch/closeout.md` → Sent back and step 6; `skills/dispatch/go-queue.md` → Slots and Holds.
- Docket, read-only: `docket slot --help`, `docket hold --help`. docket-nwi.53 (in docket's Backlog) will add a withdraw command. It doesn't exist yet.


## Tickets
sk-xr6.91

## Skills
- Use `tdd` at the CLI seams with the fake docket the dispatch tests use.
- First test red: tip-merge asks for `fix_round` and the conflict is then resolved by a republish. Today nothing drops the ask.


## Decisions already made
- **The moment:** when `closeout.py publish` pushes a new head for a ticket that has a finishing ask waiting or granted, the ask is no longer needed. Read `docket capacity --json` for the ticket's `waiting[]` or `granted[]` entry.
- **The drop, until docket-nwi.53 lands:** hold the ticket with `--waits-on <PR URL>` and log a `hold` event saying why. The hold is released when the ticket merges or the coordinator next asks a round for it. Write the drop as one small function so the withdraw command can replace it later.
- `retire` already releases holds. Make sure a ticket held this way is released on merge, and that `launch.py round` on that ticket releases the hold before asking.
- Never call `slot launch-failed` for an ask that wasn't needed. Say so in one line in `go-queue.md` → Slots.
- Asks that are still wanted are untouched.


## Scope and boundaries
- **Allowed:**
  - `launch.py`, `closeout.py`
  - `test_launch.py`, `test_closeout.py`
  - `skills/dispatch/go-queue.md`, `skills/dispatch/closeout.md`
- **Off limits:** everything else, including docket.
- **Sibling work:**
  - sk-xr6.90 is building in `launch.py` fallback and resume. Stay out of those.
  - sk-xr6.88 is publishing; it changes `closeout.py` design-images.
  - sk-xr6.73 is building its contract check, whose drift test scans `launch.py` reads. If you read new `capacity` fields, use ones the contract lists (`waiting[]` job and ticket, `granted[]` job, ticket and id).
- **Load:** run gates through `closeout.py gate` in their own Herdr terminal with `TMPDIR=/var/tmp`, one full suite at a time, focused tests with `nice -n 19`.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- The changed tests pass; `python3 .claude/skills/verify-factory-stage-log/check.py` and `mutants.py` still pass.
- These gates pass at the final head, recorded with `closeout.py gate` in its own Herdr terminal with `TMPDIR=/var/tmp`:
  - `python3 scripts/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/check.py`
  - `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  - `python3 .claude/skills/verify-merge-approval/check.py`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  - `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record the listed gates for the paths you touched: `(cd "~/dev/utils/skills" && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.91 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.91-drop-stale-ask. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
