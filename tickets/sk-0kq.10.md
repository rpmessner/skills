---
id: sk-0kq.10
title: "Research: stop a session on one harness and continue it on another"
type: task
status: open
priority: 2
parent: sk-0kq
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: ["wayfinder:research"]
created: 2026-12-24
closed: null
close_reason: null
---

## For you
You'll know what happens when any session, a build, chat or coordinator, stops on one tool and continues on another: what carries over, what is lost, and what must be true before it's safe.

## Why now
Owner, 2026-12-24: they want to "be able to stop & resume on a different model/harness". Today a build with commits, uncommitted changes or a report can't be moved by hand to another harness without asking the owner, and chats and coordinators can't move at all.

## Touches
Research only: a report under `builds/`, and a note on this ticket.

## Leaves alone
All code and running sessions. Probes use throwaway terminals and a scratch repo.

## How to check
The report has a table of every pair among Claude Code, agy, Codex and Pi, for builds, chats and coordinators. Each cell says what carries over, with a source or a probe result, or says it was not tested. The owner accepts it in Results.

## Risk or cost
Small usage on each account for probes.

## Visual change
No

## Details
### Question
What does it take to stop a session and continue its work on a different harness or model?

Cover:
- Same harness, new model: does resume with a model flag beat the recorded model? sk-0kq.2 left this unconfirmed for pi and agy.
- New harness: no transcript carries over. What handoff is enough: brief, loop record, commits, uncommitted changes, report, open questions, or a written summary from the old session?
- When it is safe to stop: mid-turn, during a gate, with a question open, during publish.
- What must follow the session: worktree guard, Herdr space and labels, slot grant, stage log, coordinator address, instructions not yet handled.
- Guards on each harness for chats and coordinators. sk-0kq.2 found agy guarded only in build worktrees and Codex not guarded. dot-jip has since registered the shell guard for Codex; confirm what it covers, including file edits.
- What `launch.py restart`, `resume`, `round --model` and `fallback` already do, and what `coordinator-start` lacks (it accepts only claude and pi).

## Notes
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): returns only when the owner asks.
