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

- Ticket: sk-04s.21, "ask.py files questions and steps in projects switched to the board". Its file is only in the main checkout (`~/dev/utils/skills/tickets/sk-04s.21.md`, not yet on origin/main), so read it there or with `docket show sk-04s.21` run in the main checkout.
- The rule from `~/dev/AGENTS.md` → "Build it into the tool": you may only shrink or delete `ask.py`, never add to it. If the fix needs more than removing code, stop and tell me which docket command would replace it.
- Docket's board runbook: `git -C ~/dev/utils/docket show origin/main:docs/coordinator.md`, section "Switch a project to the board". The sk-04s.20 build tested against a scratch board fixture; its report (`~/dev/utils/skills/builds/sk-04s.20/report.md`) says what it did. Never switch a real repo.
- Coordinator: t109p. Worktree: `~/dev/utils/skills-worktrees/sk-04s.21`, branch `chore/sk-04s.21-ask-board`.
- Tests: `python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`, and the same under `uv run --python 3.9 --no-project python …`.
- Running sibling: sk-04s.20 (t10j1) is changing dispatch docs, orient and `coordinator-start`. It doesn't touch `ask.py` or `test_ask.py`; leave its files alone.
