---
id: sk-xr6.79
title: "Builds can write owner instruction notes; nothing checks who wrote one"
type: bug
status: closed
priority: 1
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-22
closed: 2026-12-22
close_reason: "Fixed in dotfiles by dot-r2r (dotfiles PR 157, 71bb971): the shell guard lets only owner chat and the repo coordinator write [instruction ...] notes or run instruct.py new/outcome/stop. Installed hooks carry the rule; its 10 instruction tests pass there. No skills change needed."
---

## For you

Only owner chat and the repo coordinator can write owner instruction notes and their outcomes, so a build session (or text injected into one) can't resume a stopped build, mark a stop done or forge an owner instruction on its own ticket.

**What's open today**

Owner instructions, their outcomes and resumes live as ticket notes of the form `[instruction <id> …] <text>`. `instruct.py` (its `NOTE` pattern) and Foreman's copy of it read any matching note. Nothing checks who wrote it: docket records every note's author as `user`, and neither `role_commands.py`/`docket-owner.py` (Claude Code) nor the pi house guard refuses `docket note <ticket> '[instruction …] …'` from a build session. A build could therefore write a resume after a stop, or an outcome line, and `check_stops`, `release_resumed`, `go-state.py`'s `pending_instructions` and Foreman's resume check would accept it. The docket hold's `waits_on` does not help, because it is derived from the same notes. Raised 2026-12-22 by the foreman coordinator (t5cj) reviewing fm-0v5.20.

**Wanted**

- The guards refuse a `docket note` (and `docket update --body` that adds one) whose text contains `[instruction ` unless the session's Herdr role is `owner-chat` or the repo `coordinator` for that checkout. Same rule in Claude Code's hooks and the pi house guard, sharing one implementation or test table.
- `instruct.py new` (owner chat) and `instruct.py outcome`/`stop` (coordinator) keep working through the guard.
- Note in the ticket whether docket should also record a real author per note (a docket ticket), since a guard only covers guarded harnesses.

## How to check

- Guard tests: from a build session (`ticket=` label, no coordinator role), `docket note sk-1 '[instruction abc123def456] resume'` is refused with a message saying instruction notes come from owner chat or the coordinator; from owner chat and the coordinator it passes; ordinary notes from builds still pass.
- The same cases in `node pi/house-guard/test.ts`.

## Visual change

No
