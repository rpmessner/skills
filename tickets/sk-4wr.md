---
id: sk-4wr
title: "Split the coordinator loop from the session the owner talks to"
type: epic
status: open
priority: 2
parent: null
blocked_by: []
related: ["sk-rep"]
supersedes: []
discovered_from: null
labels: []
created: 2026-12-15
closed: null
close_reason: null
---

## For you
You talk to a chat session that answers from the records and files what you say; the coordinator loop launches, closes out and merges with no owner chat. Build reports no longer land in your conversation.

## Why now
You chose the split on 2026-12-15 (sk-q-e3cbe037e7ad771e): a chat session plus a coordinator loop, one pair per repo, tried in skills first. The design is builds/sk-rep/plan.md.

## Touches
dispatch, orient and tickets skills, dispatch scripts, the Stop hooks (through the dotfiles coordinator), pi house-guard. Children below, in order.

## Leaves alone
Docket itself (the inbox is docket-y88). Who may set Go, answer questions and approve pulls: still only you.

## How to check
The trial in skills: you get an answer from chat during a gate, "stop that build" stops the right build, each decision exists exactly once after a coordinator restart, and a build question reaches you with chat closed.

## Risk or cost
Eight tickets. Two sessions per repo cost more tokens than one. Until the last child the single-session coordinator keeps working as today.

## Visual change
No

## Notes
- 2026-12-15 docket: Backlog: Created without an approved epic
