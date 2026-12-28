---
id: sk-0kq.18
title: "Builds start on the model Jev picks for the ticket"
type: task
status: closed
priority: 2
parent: sk-0kq
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch feat/sk-0kq.18-jev-model at 2cfefc8247eb and worktree ~/dev/utils/skills-worktrees/sk-0kq.18-jev-model kept."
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

## Notes
- 2026-12-27 user: [instruction 58cf08f09026] docket-nwi.69 failed at its first turn on 27 December: "The gpt-6.2-luna model is not supported when using Codex with a ChatGPT account". Please check that neither the model Jev picks (sk-0kq.18, PR 415) nor the Codex defaults (sk-0kq.14, PR 414) can start a build on Luna through the ChatGPT account, and correct the Luna advice in dispatch/models.md if it is still there. File a ticket if this needs its own fix.
- 2026-12-27 user: [instruction 58cf08f09026 acting] checking Luna in sk-0kq.18 (PR 415), sk-0kq.14 (PR 414) and models.md
- 2026-12-27 user: [instruction 022f92ff7b4c] This replaces instruction 58cf08f09026, which was wrong: Luna does work on the ChatGPT account. The docket-nwi.69 launch used gpt-6.2-luna, which does not exist; the listed name is gpt-6-luna, as dispatch/models.md already says. Nothing to change in the model advice. One optional improvement: launch.py could refuse a --model that pi --list-models does not list, so a typo fails before a build starts.
- 2026-12-27 user: [instruction 58cf08f09026 done] superseded by instruction 022f92ff7b4c; pi --list-models openai-codex lists gpt-6-luna (models.md's name), and gpt-6.2-luna doesn't exist
- 2026-12-27 user: [instruction 022f92ff7b4c acting] checking whether launch.py refuses an unlisted --model
- 2026-12-27 user: [instruction 022f92ff7b4c done] pi --list-models openai-codex lists gpt-6-luna and no gpt-6.2-luna, so models.md is right and unchanged. launch.py check_provider's Pi branch checks only the provider, so the typo passed; filed sk-0kq.20 in Backlog to refuse unlisted Pi models
- 2026-12-27 user: sk-0kq.18 https://github.com/rpmessner/skills/pull/415 78333905e15d2061eb52b49c8ceabb036145c5d0 breaks; log: ~/dev/utils/skills/builds/sk-0kq.18/gate-fail-2.log
- 2026-12-27 user: 2026-12-27 coordinator: stopped per owner instruction 0148f8b66ee7 (sk-biw trial). Clean commit: feat/sk-0kq.18-jev-model 2cfefc8247eb, reviewed and passed; PR 415 is open but was sent back and is not re-approved. Worktree and branch kept.
