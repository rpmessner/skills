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

---

## This build

- Ticket: sk-biw (`docket show sk-biw` in the main checkout). Owner instruction f3f641ac5b40 in its notes replaces the trial: the workflow scripts are deleted, one pull request per Details step, in order.
- This build is **step 1 only**: "New builds use `builds/sk-biw/coordinator.md` and `builds/sk-biw/builder.md`. Move both into the dispatch skill in place of its launch, model, queue, recovery and trial instructions."
- Goal: `skills/dispatch/` tells a coordinator to run builds the way those two pages say, and nothing in it still sends anyone to `launch.py`, model fallback, the Go queue procedure, recovery or the trial. The two pages' text belongs to owner chat: move it as is. Change only the wording needed to make the moved pages fit their new place (paths, the line about the old scripts).
- What to do, roughly: put the coordinator page in `SKILL.md` (or a page it loads) and the builder page where builds read it. Remove `launch.md`, `models.md`, `go-queue.md`, `recovery.md`, `trial.md` and `brief-template.md`, and the parts of `SKILL.md` that route to them. Keep `chat.md`, `global.md`, `issue-chat.md` and `closeout.md`: closeout goes in a later step. Fix every reference to a removed page across the repo (`rg` for each filename) and keep `catalog.toml` and `python3 scripts/check.py` passing.
- Leave alone: every script (later steps delete them), `factory/`, hooks, the `principles` and `lessons` skills (step 5), and other repos.
- Don't port deleted guidance anywhere or write replacements. The owner's rule "Build it into the tool" is in `~/dev/AGENTS.md`.
- Worktree: `~/dev/utils/skills-worktrees/sk-biw-1-new-guides`. Branch: `docs/sk-biw-1-new-guides`, made from `origin/main`.
- Main checkout: `~/dev/utils/skills`. Report path: `~/dev/utils/skills/builds/sk-biw/report.md`.
- Coordinator: `t82n`.
