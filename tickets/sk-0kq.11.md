---
id: sk-0kq.11
title: "What does the list of sessions look like, and how do you switch one?"
type: decision
status: open
priority: 2
parent: sk-0kq
blocked_by: ["sk-0kq.10","sk-0kq.4"]
related: []
supersedes: []
discovered_from: null
labels: ["wayfinder:prototype"]
created: 2026-12-24
closed: null
close_reason: null
---

## For you
You pick, from mockups, a screen that lists every running session with the tool, model and account it's on, and lets you stop one and resume it on another.

## Why now
Owner, 2026-12-24: "id' also be nice to have an interface to swap, or to see in a more first-class manner a list of build sessions and what they're running on and be able to stop & resume on a different model/harness - we should do a full design pass on this".

## Touches
Planning only: mockups and the owner's pick, recorded here and in the spec for map sk-0kq.

## Leaves alone
Product code. The docket window ticket comes from the approved spec.

## How to check
The owner has picked a design from mockups that show every state listed below, and the pick is recorded on this ticket.

## Risk or cost
One design round and one conversation.

## Visual change
No

## Details
### Question
What does the list of sessions show, and how does the owner switch one?

The mockups cover:
- The list: project, ticket, session type (build, chat, coordinator), harness, model, account, state and how long it has been in it. Builds come first; chats and coordinators are included or one step away.
- Switching one session: choose the harness and model, see what carries over and what is lost, then confirm.
- Setting the default for each session type, if that belongs on the same screen (sk-0kq.4).
- Usage left on each account beside the choice, if it can be read (sk-0kq.1, sk-0kq.7).
- States: working, waiting on a question, stopped at a usage limit, mid-gate or publishing (not safe to stop), switching, switch failed, a model that is limited or missing on this machine, sessions on another machine, and an empty list.

Decide where it lives. By the house rule Herdr owns what is live and docket owns the record. The docket window already reads Herdr labels and has a factory view of builds in their stages (docket-gi0), so compare a docket window view with a Herdr one.

Dispatch's scripts do the stopping and resuming. The screen only asks for it, and only the owner can.

## Notes
- 2026-12-26 docket: Backlog: Deferred by request
- 2026-12-26 user: Paused by the owner (docket-q-17473c1bcaec1cde, instruction b93cab516d7c): returns only when the owner asks.
