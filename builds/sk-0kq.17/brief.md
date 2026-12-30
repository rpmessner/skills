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

- Ticket: sk-0kq.17. Read it with `docket show sk-0kq.17` in the main checkout (`~/dev/utils/skills`). Its latest notes narrow it: the owner's instruction 3bcb409b786c reduces it to one change, and the Touches and How to check sections in its body are out of date.
- The change: in `factory/workers/reviewer/worker.md`, change the harness model from `claude-opus-5-5` to `claude-sonnet-5-6`. Change nothing else, and add no script, check or rule.
- Coordinator: t109p. Worktree: `~/dev/utils/skills-worktrees/sk-0kq.17`, branch `chore/sk-0kq.17-reviewer-sonnet`.
- Test: `python3 scripts/check.py`. If foreman is checked out at `~/dev/utils/foreman`, also run `mix foreman.check <worktree>/factory` from there, and say in your report if you couldn't.
- No other builds are running in this repo.
