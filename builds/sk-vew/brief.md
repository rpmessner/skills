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

- Ticket: sk-vew (read it with `docket show sk-vew --json` in the main checkout). Only one part of it is in scope now; see Goal.
- Goal: skills declares docket's consumer contract **version 2** for the dispatch launcher, honestly, so docket's install preflight can go ahead. Docket's next install waits for this declaration (`~/.config/docket/consumer-contract/launcher.json` with `"version":2`), and the docket coordinator installs once both consumers have declared.
- Worktree: ~/dev/utils/skills-worktrees/sk-vew-contract-v2
- Branch: feat/sk-vew-contract-v2
- Main checkout: ~/dev/utils/skills
- Coordinator: t82n

## Facts the ticket lacks

- The owner limited sk-vew (instruction f3f641ac5b40, item 4) to "only what lets docket install itself while the scripts still exist". The rest of the ticket (shared caller, typed refusals, tests over every docket call) is out of scope, and the dispatch scripts are deleted soon in sk-biw. ~/dev/AGENTS.md "Build it into the tool" says existing scripts that wrap docket may only shrink, so keep the change as small as this goal allows.
- The declaration comes from `skills/dispatch/scripts/docket_contract.py` (`VERSION = 1`, `check()`, `declare()`), called by `scripts/link.py --apply`. Its test is `skills/dispatch/scripts/test_docket_contract.py`.
- `check()` reads the *installed* docket's `docket contract --json`, which is still version 1. Docket's README ("Consumer contract") says that, to see what a new build requires before installing it, you read `crates/docket-core/src/consumer_contract.json` in that checkout. Docket main (with v2) is at ~/dev/utils/docket, `origin/main`. Read it with `git -C ~/dev/utils/docket show origin/main:crates/docket-core/src/consumer_contract.json`. Don't edit the docket repo.
- v2 came from docket-z06, docket PR #655 (merge c2415b87). It touched refusal codes and command output in `crates/docket-cli/src/` (main.rs, capacity.rs, question/new.rs and others). "Tested against version 2" should mean you checked that nothing the dispatch scripts read or match changed in a way that breaks them. If something did, say so in the report instead of widening the change.
- Writing the real `~/.config/docket/consumer-contract/launcher.json` is the coordinator's step after merge, not yours. Test with a temporary HOME.
