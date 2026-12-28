---
id: sk-c63
title: "Builds wait once for their checks instead of every three minutes"
type: chore
status: closed
priority: 2
parent: null
blocked_by: []
related: ["sk-6r4"]
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch feat/sk-c63-one-gate-wait at beaeb50853e1 and worktree ~/dev/utils/skills-worktrees/sk-c63-one-gate-wait kept."
stage: "review"
---

## For you
A build waiting for its checks waits once, instead of waking every three minutes to look again.

## How to check
Watch a build during its final checks: one `hc wait` stays up until they finish. In its session file, a full check run has one to three waits, not ten or more.

## Visual change
No

## Details
Measured on 2026-12-27 over 79 Pi build sessions active in the last 36 hours: 1,027 `hc wait` calls, 44 hours in total, against 3.8 hours in every other command. Most use the default 180-second timeout, although a docket gate takes 14 to 40 minutes. Each wake is another model turn that reads the whole history again.

- [ ] The builder rule in `factory/workers/builder/worker.md` says to wait with a timeout that fits the check (for example `hc wait <terminal> --timeout 3600`, with the tool's own timeout a little longer), and not to read the log between waits unless one times out
- [ ] Check the longest tool timeout Pi and Claude Code allow, and that a coordinator's message still ends the wait
- [ ] Compare the number of waits per gate in the next three builds

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
- 2026-12-27 user: 2026-12-27 coordinator: stopped per owner instruction 0148f8b66ee7 (sk-biw trial). Clean commit: feat/sk-c63-one-gate-wait beaeb50853e1, reviewed and passed, not published. Worktree and branch kept.
