---
id: sk-0kq.21
title: "Run foreman and reviewer factory workers on Pi instead of Claude Code"
type: chore
status: open
priority: 2
parent: sk-0kq
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-31
closed: null
close_reason: null
---

## For you
New ticket runs launched by Foreman use Pi (openai-codex/gpt-6.2-sol) for all three factory workers (foreman, builder, and reviewer) instead of spending Claude Code quota by default.

## Why now
You asked to stop using Claude Code for builders/ticket runs and keep Claude as a backup only when subscriptions run dry. `builder` was already on Pi, but `foreman` (`claude-code`) and `reviewer` (`claude` / `claude-sonnet-5-6`) still overrode Foreman's Pi default.

## Touches
- `factory/workers/foreman/worker.md`: switch harness from `claude-code` to `pi` (`openai-codex/gpt-6.2-sol`).
- `factory/workers/reviewer/worker.md`: switch harness from `claude` (`claude-sonnet-5-6`, `reasoningLevel: high`) to `pi` (`openai-codex/gpt-6.2-sol`).

## Leaves alone
- `factory/workers/builder/worker.md` (already `pi` / `openai-codex/gpt-6.2-sol`).
- `docket model-defaults` and coordinator/chat harnesses.
- Currently running ticket sessions (they keep their existing harness until finished).

## How to check
- Run `python3 scripts/check.py` in `skills`.
- Load the updated `factory/` directory with `Foreman.FactorySpec.load/1` and confirm `{:ok, _}` with all three workers resolving to `pi` (`openai-codex/gpt-6.2-sol`).

## Risk or cost
Low; two-way door. `factory/` is a protected path, so the change goes through PR approval. If Pi struggles on merge or review, reverting two frontmatter blocks restores Claude immediately.

## Visual change
No
