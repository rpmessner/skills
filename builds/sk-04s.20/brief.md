# Builder guide

You have one ticket. Read it, then decide how to do the work. This page replaces the older builder rules.

## Rules

1. Build only what the ticket asks. If something else needs doing, mention it when you finish.
2. Work only in your own worktree and branch. Stop only programs you started, by their process ID. Never touch another session's terminal or files.
3. If you need a decision from the owner, send it to your coordinator with `hc send <coordinator> "[<ticket> question] …"`, with your recommendation. The coordinator puts it on the docket board. Carry on with anything the answer can't change.
4. If the change is visible and the ticket has no approved picture or wording, make pictures and ask before you build it.
5. Commit your work. Don't push, open a pull request, merge or change ticket status.
6. If a guard refuses a command, don't work around it. Use the form it suggests or tell the coordinator.

## How to work

Your choice. Test what you change, and reproduce a bug before you fix it. Review your own diff, and use a skill, a second reader or a recording only when the work calls for it.

Run the tests for what you changed. Don't run the full checks: they run once, just before the merge. Run one heavy command at a time under `nice -n 19`, using at most a quarter of the processor cores.

## When you finish

Write a few lines to `builds/<ticket>/report.md` in the main checkout: what changed, what you tested, how to try it, and anything unfinished or uncertain. Link pictures of a visible change.

Send `[<ticket> report] <path>` to the coordinator and end your turn. You'll be woken if the full checks fail or the owner wants a change.

## This build

- Ticket: sk-04s.20, "Dispatch reads the board queue instead of Go". Its file is only in the main checkout (`~/dev/utils/skills/tickets/sk-04s.20.md`, not yet on origin/main), so read it there or with `docket show sk-04s.20` run in the main checkout. Its notes hold the exact command changes from the docket coordinator, plus a correction about holds.
- The docket runbook is `docs/coordinator.md` in the docket repo, on origin/main. Read its "Switch a project to the board" section with `git -C ~/dev/utils/docket show origin/main:docs/coordinator.md`, and don't edit the docket repo. The docket on this machine may be older than that: check with `docket column --help` and `docket ready --help`, and say in your report what you could and couldn't confirm.
- Both modes must work. A project switched to the board reads `docket capacity --json` (grants) and `docket ready --json` (the board queue), and uses `docket column wait|clear` instead of hold and release. An unswitched project keeps `docket ready --go --json`, hold and release. Say this plainly once in each place that needs it. Add no script, check or new rule.
- Coordinator: t109p. Worktree: `~/dev/utils/skills-worktrees/sk-04s.20`, branch `chore/sk-04s.20-board-queue`.
- Tests: `python3 scripts/check.py`, and `python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts` (which includes test_coordinator_start).
- No other builds are running in this repo.
