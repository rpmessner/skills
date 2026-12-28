---
id: sk-04s.15
title: "New sessions start on the owner's model defaults from docket"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["docket-n0r.15"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 412: builds start on docket's model defaults"
stage: "end"
---

## For you
Builds, coordinators and chats start on the models you pick in docket, not on defaults written in skills files.

## Why now
docket-n0r.15 (the owner picked A) adds 'docket model-defaults show --json'. Skills must read it for the picks to take effect.

## Touches
- launch.py (or harness/runtime.py after sk-ax0.12): an unpinned ordinary build starts on .next.builds.model.id.
- coordinator-start: project and global coordinators start on .next.coordinators.model.id; owner chat on .next.owner_chat.model.id; issue chats on .next.issue_chat.model.id.
- model: null or no answer → today's behaviour (factory builder, or refusal where launch refuses now).
- models.md: where defaults come from.

## Leaves alone
- Explicit --model pins, the complex-slice and stuck-review rules, and fallback for running sessions.

## How to check
With a fake docket answering v1, each launch path starts on its default; null, an old docket or bad JSON keeps today's behaviour; --model still wins.

## Risk or cost
Medium: every launch path. The JSON shape may change before docket-n0r.15's PR; docket's coordinator confirms at publish.

## Visual change
No

## Notes
- 2026-12-26 user: Docket confirmed the final shape (2026-12-26): 'docket model-defaults show --json' v1 has saved.{builds,coordinators,chats} and next.{builds,coordinators,owner_chat,issue_chat}. Each has status available|limited|missing and a model, which is null when no permitted fallback can start; then keep today's wait or refusal. Launch from next.*.model.id, never saved, and re-read it just before launch. docket-n0r.15 publishes after docket-n0r.5.
