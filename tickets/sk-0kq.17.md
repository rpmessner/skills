---
id: sk-0kq.17
title: "Runner agents start on mid-tier or low-tier models"
type: task
status: open
priority: 2
parent: sk-0kq
blocked_by: ["fm-0v5.11"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: null
close_reason: null
---

## For you
Foreman's seven runner agents stop starting on Opus. They start on a mid-tier or cheaper model, as you answered in sk-q-7175432b0227cd8c.

## Why now
Owner answer 2026-12-26: "mid-tier yes, but sonnet is on 5.6 now, but yes, mid-tier or low-tier first". The workers set up in sk-0kq.12 start on Claude Code claude-opus-5-5 and fall back to agy models that include gemini-4-neon-high, both top tier.

## Touches
- factory/workers/*/worker.md: harness model Claude Code claude-sonnet-5-6 (or a low-tier model where the job is mechanical); x-house.fallback lists agy medium models only (carbon or hydrogen medium), no neon-high.
- sk-0kq.13's KNOWN_AGY_MODELS if a new agy name is used; models.md runner-agent line.

## Leaves alone
- The builder and its fallback list (sk-0kq.14).
- Which harness runner agents use.

## How to check
check.py passes; no worker names claude-opus-*, *-neon-high or another top tier; foreman's runner launches each worker on the new model.

## Risk or cost
Small. factory/workers files are protected: build it after foreman's single runner update (fm-0v5.11) and tell the foreman coordinator at merge.

## Visual change
No
