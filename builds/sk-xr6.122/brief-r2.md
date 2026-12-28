# Brief: sk-xr6.122

## This build
- Ticket: sk-xr6.122
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-xr6.122-stale-ask on fix/sk-xr6.122-stale-ask
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-xr6.122-stale-ask
- Base: 6b5573010ea6ad95f593b0728f5d4c1ac856bb65
- Report: ~/dev/utils/skills/builds/sk-xr6.122/report-r2.md
- Test-session model: openai-codex/gpt-6.2-sol

## Goal
After the coordinator accepts a build's report, or takes over its fix, no stale finishing slot ask stays open to collect a new grant that then lapses (sk-xr6.122).


## This round
Review (`builds/sk-xr6.122/review.md`), one Important finding: `withdraw_hidden_slot_ask` compares the whole stderr to docket's no-match line, but the installed docket prints two more lines after it. Real output, rc 2:

    error: sk-04s.9 has no matching finishing slot ask to withdraw.
    Usage: docket slot withdraw <id> fix_round|resume|step_up|after_pick
    Try: docket slot withdraw --help

So a taken-over build with no hidden ask fails close-out. Fix it to treat rc 2 with that first line as "no ask", and keep raising on any other refusal. Make the fake print docket's real three-line stderr, and see the takeover test go red before the fix. Add a short comment naming the docket wording it depends on. Rerun all eight gates with `closeout.py gate` at the new head and report.

## Read first
- `docket show sk-xr6.122` and `docket show sk-xr6.91` (the earlier withdraw fix and its tests).
- docket's slot commands: `docket slot --help`, `docket capacity --json` (waiting asks), and its withdraw verb.
- `launch.py` slot ask and withdraw code (search `withdraw` and `slot ask`), `review-start`. In `closeout.py`, publish and the takeover handling.


## Tickets
sk-xr6.122

## Skills
- `diagnosing-bugs` first: reproduce with the existing fakes. Start with a pending finishing ask (fix round or resume). Then (a) review passes and publish runs, and (b) a takeover, then a coordinator fix and publish. Check whether the ask is withdrawn.
- Then `tdd`: each path leaves no waiting ask for the ticket. An ask that's still needed (a live fix round in progress) is kept.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Withdraw through docket's existing verb. Don't change grant expiry.


## Scope and boundaries
- **Allowed:** `launch.py` and `closeout.py` where the ask is left, tests, and a sentence in closeout.md if a procedure changes. The owner gave this ticket Go, which covers `closeout.py`.
- **Off limits:** `factory/`, `factory.yaml`, `loop_record.py`, docket.
- **Sibling work:** sk-xr6.123 (building now) touches launch.py slot jobs. Several approved PRs are merging. Keep the change local.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- Each case above is covered by a test.
- Gates, run with `closeout.py gate sk-xr6.122 --gate-timeout 5400` from the main checkout root:
  1. `python3 scripts/check.py`
  2. `python3 .claude/skills/verify-factory-stage-log/check.py`
  3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
  4. `python3 .claude/skills/verify-merge-approval/check.py`
  5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
  7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
  8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
- After the final commit, record those gates in order: `(cd ~/dev/utils/skills && TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.122 --gate-timeout 5400 --gate '<command>' ...)`. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.122 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-xr6.122-stale-ask. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
