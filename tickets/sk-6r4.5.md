---
id: sk-6r4.5
title: "Cheap gate checks run before a build waits for a gate slot"
type: task
status: closed
priority: 2
parent: sk-6r4
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch feat/sk-6r4.5-gate-preflight at 97ffeca99627 and worktree ~/dev/utils/skills-worktrees/sk-6r4.5-gate-preflight kept."
stage: "review"
---

## For you
A build whose formatting or lint is wrong finds out in a minute, before it waits in the gate queue, instead of after an hour or more of waiting.

## Why now
The docket coordinator (t805) saw this on 2026-12-27. docket-nwi.70 and docket-boo.14 each waited 1.5 hours or more for a gate slot, then failed in the first minute on Clippy's function-length lint. Their gates run fmt and clippy before the hour-long tests, but the slot is taken first.

## Touches
- `closeout.py` `gate`, `publish` and `regate`: run a project's declared preflight commands in the worktree before asking for a gate slot. A failure stops there, with its log, and never queues. The receipt lists what ran in preflight.
- The project declaration, next to `[document_gates]` in `.agents/closeout.toml`: `[gate_preflight] commands = [...]`. No declaration means today's behavior.
- `brief-template.md` and `launch.md`: Done when names the preflight, so builds run it before the final gate.
- `closeout.md`, tests.

## Leaves alone
- The gate commands and their order inside the slot. Preflight commands still run in the full gate, so nothing is skipped.
- The slot queue itself.

## How to check
With a declared preflight that fails, `closeout.py gate` exits in seconds with the preflight log and no queue entry. With a passing preflight, the gate queues and runs as today. With no declaration, nothing changes.

## Risk or cost
Small to medium. It edits `closeout.py` under the sk-6r4 epic's Go. Preflight must stay cheap: say in the docs that it isn't for tests.

## Visual change
No
