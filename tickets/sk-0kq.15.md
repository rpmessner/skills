---
id: sk-0kq.15
title: "README says which agents the house skills support: Claude Code, Pi, agy and Codex"
type: chore
status: closed
priority: 2
parent: sk-0kq
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-25
close_reason: "Merged PR 388: README and CLAUDE.md name Claude Code, Pi, agy and Codex, with a harness table. Five dangling skill links removed with link.py --apply (owner, sk-q-00c381e25ea18c75)."
stage: "end"
---

## For you
The README says which agents the house skills work with today: Claude Code, Pi, agy and Codex for builds, and Claude Code or Pi for coordinators and chats.

## Why now
You read "Claude Code and pi" in the README and couldn't tell whether agy and Codex support had landed. Builds have run on agy since December 17 (sk-mav), on Claude Code since December 23 (sk-xr6.92), and can run on the Codex CLI since December 24 (sk-xr6.93). The README mentions none of these.

## Touches
`README.md`:
- the title and opening paragraph;
- the "Build one slice" row and the `dispatch` line, which say builds are Pi sessions;
- the install section: Codex also reads `~/.agents/skills/`. State what agy reads only after checking it;
- the house guard sentence: agy and Codex builds have their own hook adapters in `pi/house-guard/`;
- one short table of which harness can run builds, coordinators and chats.

`CLAUDE.md`'s opening line, which makes the same Claude Code and Pi claim.

## Leaves alone
- Model names and the fallback order, which live in the factory and `models.md`.
- Adding agy or Codex to coordinators and chats, still being planned on sk-0kq.
- Linking skills into agy's own folder. If agy can't see the house skills, report it for a separate ticket.

## How to check
- Every harness named in the table matches `HARNESSES` in `model_fallback.py` for builds and the `--agent` and `--chat-agent` choices in `coordinator-start` for the rest.
- A fresh agy session is asked to list its skills, and the README's agy sentence matches the result.
- `python3 scripts/check.py` passes.

## Risk or cost
Small. PR 387 (sk-gmv.7) also edits the README, so expect a simple merge.

## Visual change
No
