---
id: sk-6r4.3
title: "Stopping a build's check run also takes it out of the line"
type: bug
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
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch fix/sk-6r4.3-cancel-gate at 29bb3cfc3a1f and worktree ~/dev/utils/skills-worktrees/sk-6r4.3-cancel-gate kept."
stage: "review"
---

## For you
Cancelling a build's check run really cancels it, so it no longer takes a turn in the line for a result nobody wants.

## How to check
Start a check run that has to queue, then stop its terminal. Within a few seconds nothing from that run is left in the queue. The same holds when it is stopped halfway through.

## Visual change
No

## Details
Seen on 2026-12-27 with docket-8xg.1. The build ran `hc kill t1023` while its gate was queued, and Herdr recorded the terminal as finished with reason `killed`. About 30 minutes later the whole chain was still alive under the user's systemd: `timeout 7500` (pid 672915), `closeout.py gate`, `_supervise_gate_admission` and `gate_slot.py`, still holding second place in docket's queue.

Likely cause, not proven: `timeout` and the gate supervisor run in their own process groups or sessions, so the terminal's hang-up signal never reaches them.

- [ ] Reproduce first: kill the terminal of a queued gate, then of a running one, and list what survives
- [ ] `closeout.py gate` ends its whole process tree when its terminal goes away, queued or running
- [ ] The queue place and lane are given up at once
- [ ] A coordinator's own detached publish and regate runs keep surviving on purpose

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
