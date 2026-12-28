---
id: sk-zss.5
title: "Live trial: a form-engine prototyping build merges without review and leaves a notice"
type: task
status: closed
priority: 3
parent: sk-zss
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-21
closed: 2026-12-24
close_reason: "Live trial passed: form-engine fe-irb.4 (PR 55) went build -> publish with no review row; docket verdict type_prototyping at pushed head 59a9742; the guard accepted the pinned merge (c77d720); retire posted Inbox notice m-f3f436a222ff65127b93432c6f2aabd8 with link, head and revert. Wording faults (notice titled 'personal rule'; Approve lines on publish) filed under sk-zss."
---

## For you
You see the lighter merge rule work once for real: a prototyping build in form-engine skips review, merges on its typed verdict, and you get the Inbox notice saying it did.

## Why now
2026-12-21. sk-zss.4 merged (PR 291), the last code for this epic. Its tests use real git with fake docket and GitHub; no live typed merge has run. sk-zss.4's own check asks for one. form-engine is parked, so it cannot run today.

## Touches
Nothing in this repo unless the trial finds a fault. In form-engine, once it is back: one small non-visible build through dispatch, watching that the stage log goes build to publish with no review row, docket's pull verdict reads type_prototyping at the pushed head, the merge guard accepts it, and retire posts the Inbox notice with the link, head and revert instructions.

## Leaves alone
form-engine's project type and the park; both are the owner's.

## How to check
The form-engine build's loop.md shows build to publish, docket pull show returns type_prototyping, the pull request is merged, and the notice is in the Inbox. Any fault found is filed as its own ticket.

## Risk or cost
Small. One real merge in a prototyping project, revertible.

## Visual change
No
