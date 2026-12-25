---
id: sk-nrc
title: "Leftover compile caches in /tmp fill the quota and stop every agent"
type: bug
status: closed
priority: 1
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-25
close_reason: "PR 366 merged: retire removes the build's own tagged compile caches; go-state warns at 70% of /tmp; second copies are built under /var/tmp."
stage: "end"
---

## For you
Finished builds no longer fill the temp folder, so agents don't all stop at once with 'Disk quota exceeded'.
## How to check
- A build that compiles a second copy of a project, for example for before pictures, puts the compiled output on disk, not under /tmp.
- Retiring a build removes the compile caches it left in its scratch folder. Pictures, logs and notes stay, and so does anything a running process uses.
- When /tmp nears its quota, the coordinator gets a message naming the largest folders while commands still work.
## Visual change
No
## Details
On 2026-12-24 the coordinators t5cg and t5c8 and the builds t7xg, t7r4, t7vp and t7xc stopped between about 2:35 and 2:55 PM EST. /tmp is a 31 GB in-memory filesystem, and use stopped at 25 GB (80%) with EDQUOT. The Claude Code shell guard writes a temp file before each command, so it refused every command, including df and the ones needed to clean up.

Four leftover cargo target folders of about 5 GB each held 20 GB of it. They were compiled from an older docket copy in Claude Code scratchpads, and were 4 to 16 hours old: main-target (twice), before-src/target and target-before. Owner chat deleted those four at the owner's request, which took /tmp to 26%.

closeout.py retire removes worktrees, terminals, previews and branches, not scratchpad contents. Cargo target folders carry a CACHEDIR.TAG file, which identifies them safely.

Related but separate: the guard in dotfiles could avoid needing a temp file, so a full /tmp doesn't block cleanup.

## Notes
- 2026-12-24 docket: Backlog: Created without an approved epic
- 2026-12-24 user: Scope added 2026-12-24 (docket coordinator t5cg): before-copies go in a git worktree or archive outside the build worktree (under /var/tmp), because copies under the worktree's .pi/ carry .claude/skills symlinks that make check_publish refuse ('unsafe path', docket-1ph.10 and docket-ys4); check_publish names the folder and the fix. Sent to build t7xk.
