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

- Ticket: sk-l7t (`docket show sk-l7t --json` in the main checkout)
- Goal: replace `factory/factory.yaml` in place with a short, plain Open Factory Spec 0.2.0 factory for the new foreman (build, then merge), as the ticket's Details say.
- Worktree: ~/dev/utils/skills-worktrees/sk-l7t-plain-factory
- Branch: feat/sk-l7t-plain-factory (from origin/main b9c76bfe)
- Main checkout: ~/dev/utils/skills
- Coordinator: t109p

## Facts the ticket lacks

- **The launch side is deleted** (sk-biw, PR 429), so nothing in skills reads today's `factory.yaml` route any more. Foreman's old runner is also deleted (foreman PR 47).
- **Keep the merge-types table.** Docket still reads `merge-types` (`protectedPaths` and `types`: production, personal, prototyping) from `factory/factory.yaml`. Its reader is `crates/docket-core/src/pull/merge_types.rs` in ~/dev/utils/docket. Keep that table, readable by docket exactly as now, until docket holds it itself (owner instruction 0193c7000cd9). Otherwise merges without Approve stop working. Check it against that reader and its tests; don't edit docket.
  - In `protectedPaths`, the entries for `skills/dispatch/scripts/closeout.py` and `loop_record.py` name deleted files. Leave them unless the docket reader shows they matter. Changing what counts as protected is the owner's call, so ask me first.
- **Builder text:** `builds/sk-biw/builder.md` named in the ticket is now `skills/dispatch/builder.md` (the owner's original is `notes/2026-12-28-decision-sk-biw-builder-guide.md`).
- **Foreman's contract:** the foreman commands workers call (`foreman stage`, `foreman ask`, `foreman done`) are in ~/dev/utils/docket/docs/specs/foreman.md, approved by the owner on 2026-12-27. Foreman's own check is in ~/dev/utils/foreman; read its README for how to run it on a factory folder. Don't edit foreman.
- **`factory/workers/` and `factory/schemas/`:** the ticket says other worker files go. Remove what the new factory no longer uses, and say in the report what you removed and why.
- **Foreman pins this file** (`factory.pin` in foreman). Tell me in the report if the new file changes anything foreman's pin or check depends on.
