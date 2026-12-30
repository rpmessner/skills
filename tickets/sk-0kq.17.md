---
id: sk-0kq.17
title: "Runner agents start on mid-tier or low-tier models"
type: task
status: closed
priority: 2
parent: sk-0kq
blocked_by: ["fm-0v5.11"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-29
close_reason: "Merged in PR 432: the reviewer worker starts on claude-sonnet-5-6. The rest was moot (instruction 3bcb409b786c). Full checks passed at 003c2d04."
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

## Notes
- 2026-12-29 user: Left open under instruction 347fb87c6806: part is still useful. Most of it is moot (seven of the ten workers and x-house.fallback are gone, PR 430), but factory/workers/reviewer/worker.md still pins claude-opus-5-5, and the answer in sk-q-7175432b0227cd8c moves runner agents off Opus.
- 2026-12-29 user: [instruction 3bcb409b786c] Part of this ticket is still useful and its Go stands. Reduce it to one change: factory/workers/reviewer/worker.md starts on claude-opus-5-5, and the owner answered sk-q-7175432b0227cd8c with mid-tier or low-tier first, on Sonnet 5.6. Move the reviewer to Sonnet 5.6. Record that the rest is moot (the seven old runner agents are deleted), then lift the hold: it waits on instruction f3f641ac5b40, and the script deletion it waited for has merged. Keep it to that one line; no script, check or rule.
- 2026-12-29 user: [instruction 3bcb409b786c acting] narrowing to the reviewer model, then lifting the hold
- 2026-12-29 user: Scope narrowed under instruction 3bcb409b786c to one change: factory/workers/reviewer/worker.md moves from claude-opus-5-5 to claude-sonnet-5-6. The rest is moot: the seven old runner agents and x-house.fallback are deleted (PR 430), and KNOWN_AGY_MODELS and models.md are gone (PR 429). No script, check or rule.
- 2026-12-29 user: [instruction 3bcb409b786c done] Scope narrowed by note; hold released; build t10h0 made the one-line change (003c2d04); foreman.check valid; PR opened for owner Approve.
