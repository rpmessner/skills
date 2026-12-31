---
id: sk-1mh
title: "Owner chat takes over the last coordinator jobs"
type: task
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-30
closed: 2026-12-30
close_reason: "sk-1mh: owner chat now closes dropped tickets, stops and resumes Foreman builds, saves ticket records and restarts foreman when the owner asks; it never approves or merges code. It cannot put a card in Backlog (docket refuses); follow-ups not filed. PR 441. No live owner-chat run was exercised."
---

## For you
You can close the repo coordinators and just talk to the owner chat. When you ask, it closes tickets you agreed to drop, stops a build, puts a card back in Backlog, saves ticket records and restarts foreman if it dies.

## Why now
Foreman builds, reviews and merges approved work (dot-p3r, 2026-12-30). These small jobs are all that still need a coordinator. The owner asked on 2026-12-30: "is the coordinator something I can close down now and just talk w/ you directly?"

## Touches
`skills/dispatch/chat.md`, and the lines in `orient` and `tickets` that send these jobs to a coordinator.

## Leaves alone
The owner approves work, approves merges, answers questions and sets limits. Foreman does the building and merging of code. No new scripts.

## How to check
With no coordinator running, an owner chat asked to close a named ticket, put a card in Backlog and stop a build does each one and says what changed. It refuses to approve or merge code. If docket or foreman refuses one of these from a chat, the build reports which command and the fix is filed in that tool.

## Risk or cost
Medium: the chat can now change records. It acts only on something the owner asked for in that conversation.

## Visual change
No

## Details
Check each job against installed docket (contract 5): `docket column` allows a coordinator, not a chat, to clear a wait. Also cover who gets the notices that now go to a coordinator.

## Notes
- 2026-12-31 user: [instruction 851093fc3d9e] Skills coordinator (t109p): the uncommitted edits to skills/orient/SKILL.md and skills/tickets/SKILL.md are the owner's. They asked agy (t10nk) for them at 11:28 on 2026-12-31: "can we update your skills/context you start w/ about foreman tickets to always refer to a tickets' title when you mention the ticket number". Put just those two files in a pull request from a worktree on current origin/main. orient merges cleanly; tickets conflicts on the "docket ready lists cards" paragraph: keep the origin/main text and add only the new title sentence. Leave .claude/settings.json and the ticket and build files out. Do not discard the main-checkout copies until the pull request holds both edits. Merging still needs the owner's Approve.
- 2026-12-31 user: Instruction 851093fc3d9e was recorded here by mistake (owner chat). Ignore it; it belongs to sk-86a as ea16b0ea6ef4.
