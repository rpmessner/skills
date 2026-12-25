---
id: sk-dvd
title: "Planning maps file an owner step when the next ticket needs the owner"
type: bug
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "PR 364 merged: a planning map files one owner card for a HITL next ticket; orient flags a map waiting on the owner with no card."
stage: "end"
---

## For you
When a planning conversation is waiting on you, a card appears in docket that says where to go and what to say.
## How to check
- A map whose next unblocked ticket needs a live talk with the owner (grilling, prototype or an owner task) has one open owner step, naming the chat tab and what to say.
- The step is marked done or withdrawn when that conversation starts or the ticket closes. A map never has two open steps for the same ticket.
- A research ticket files no step. Its report already appears under Results.
- orient names any map ticket that waits on the owner with no card.
## Visual change
No
## Details
On 2026-12-24 the owner asked what form-engine was waiting on, then said: 'I have zero cards for form engine'. fe-b01.4, a wayfinder:grilling ticket, was the only thing moving that project and waited only on the owner. It had been asked for only in chat.

skills/wayfinder/SKILL.md never files a docket step for a HITL ticket. dispatch/go-queue.md tells coordinators not to launch, hold or count map pickups, so no session owns telling the owner.

## Notes
- 2026-12-24 docket: Backlog: Created without an approved epic
