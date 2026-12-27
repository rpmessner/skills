---
id: sk-0kq.18
title: "Builds start on the model Jev picks for the ticket"
type: task
status: in_progress
priority: 2
parent: sk-0kq
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: null
close_reason: null
stage: "review"
---

## For you
A build starts on the model tier Jev judged the ticket needs, within your rules (GPT first, top tier only with a reason), instead of the same model for every ticket.

## Why now
Owner, 2026-12-26 (answer to sk-q-7175432b0227cd8c): "i though we'd had a rule to use jev to decide which model is best". Docket already stores a Jev model pick per ticket (haiku, sonnet or opus, with confidence) and exposes it as scores in 'docket capacity --json' (docket build-slots spec decision 16), but launch.py never reads it, and skills isn't opted in: its capacity JSON has no scores.

## Touches
- launch.py go/prepare: read the ticket's score from 'docket capacity --json'; map haiku → Luna, sonnet → Sol, opus → a top-tier pick logged with Jev's pick and confidence as the reason; low confidence (below 0.55) or no score → the default builder. An explicit --model still wins.
- models.md: the mapping.
- Skills' Jev opt-in is an owner setting: ask the docket coordinator how it is set, and file an owner step if it is still off.

## Leaves alone
- Fallback on a limit, complex-slice and stuck-review rules.

## How to check
With fake capacity JSON: haiku → Luna, sonnet → Sol, opus → Astra with a logged reason, 0.4 confidence → Sol, no score → Sol, --model wins.

## Risk or cost
Medium: every launch. Jev picks Anthropic tiers; the mapping to GPT tiers is a judgment the owner may want to adjust.

## Visual change
No
