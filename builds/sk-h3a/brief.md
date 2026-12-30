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

- Ticket: sk-h3a, "Skills stop turning every slip into a ticket or a formal design". Its file is only in the main checkout (`~/dev/utils/skills/tickets/sk-h3a.md`, not yet on origin/main); read it there or with `docket show sk-h3a` run in the main checkout. The ticket is the spec: follow its checklist.
- Coordinator: t109p. Worktree: `~/dev/utils/skills-worktrees/sk-h3a`, branch `chore/sk-h3a-shared-rules`.
- The source rules are in `~/dev/AGENTS.md` (rules 5 and 11, "Complex state", last line of "Build it into the tool"). Match their meaning; rewrite in place, shorter. No dated notes, new rules or checks.
- Catalog modes: lessons and design-pack are `own`; principles, code-review, tdd and tight-spec are `merge`; to-tickets is `adapt`. Keep each provenance comment; you may need to add a one-line house-edit note to it, as code-review's comment already does.
- Tests to run: `python3 scripts/check.py` (it checks the always-on description token budget, which matters for the lessons description change), and `python3 skills/dispatch/scripts/run_tests.py -s scripts`.
- No other builds are running in this repo.
