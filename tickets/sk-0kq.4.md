---
id: sk-0kq.4
title: "Default harness and model, and fallback chain, for each session type"
type: decision
status: closed
priority: 2
parent: sk-0kq
blocked_by: ["sk-0kq.2","sk-0kq.3","sk-0kq.7"]
related: []
supersedes: []
discovered_from: null
labels: ["wayfinder:grilling"]
created: 2026-12-18
closed: 2026-12-24
close_reason: "Owner answered sk-q-2660861815867eea ('use recommends', 2026-12-24): all six defaults and fallback chains recorded in the note above; pointer added to map sk-0kq Decisions so far. Revises sk-0kq.3 (Codex leads builds; builds may use Claude Max to a 70% weekly reserve)."
---

## For you
Wayfinder decision (grilling) on map sk-0kq. Nothing is built from it.

## Why now
Charted from round 1 (sk-q-3f7368767e34244f, answered "yes to all").

## Touches
Planning only.

## Leaves alone
Code.

## How to check
A resolution note records the answer and the ticket is closed.

## Risk or cost
Planning cost only.

## Visual change
No

## Details
## Question
For builds, repo coordinators, the global coordinator, owner chats and issue chats: the default harness and model, the fallback chain when its account runs out, and any per-task rules (Opus for really complex slices, Fable after stuck reviews). Uses the account order and what each harness can switch.

## Notes
- 2026-12-18 user: Input from Ryan (sk-q-24d2146450c337b6): about $200 of free Anthropic API credits exist now, so builds stay on the API (Haiku/Sonnet) and burn them. For the switching feature: spend existing credits first. Credits do not count toward the $100/month API cap; the cap applies to paid spend only. Also from agy usage: Antigravity has a separate 'Claude and GPT models' pool on the Ultra plan (5-hour and weekly windows) that isn't in .3's spend order yet.
- 2026-12-24 user: Owner, 2026-12-24 (docket owner chat): "yea i'd like to be able to use any one of agy/codex/claude for coordinator/chat or builders or any of their respective models on pi for build sessions". So the allowed set is decided: agy, Codex or Claude Code for chats, coordinators and builds, plus their models on Pi for builds. Still open here: the default and the fallback chain for each session type, and whether this changes sk-0kq.3, which reserves Claude Max for chats and coordinators. Owner chat suggested Claude as the default, agy as the first backup for chats, and coordinators moving only after the guards prove themselves in chats; the owner has not answered that.
- 2026-12-24 user: Answered sk-q-2660861815867eea: "use recommends" (Ryan, 2026-12-24T22:24Z). All six recommendations accepted. 1) Build default: Pi, Codex gpt-6.2-sol (Codex now ahead of agy, revising sk-0kq.3). 2) Build fallback: agy Gemini, then agy Claude/GPT pool, then Pi google-ai-ultra, then Claude Code Sonnet 5.5 (Max), then Pi Anthropic API Haiku/Sonnet (paid, $100 cap). Codex CLI sits beside Pi Codex once sk-xr6.93 lands (shared quota). 3) Builds may use Claude Max as a fallback, stopping at a 70% weekly-window reserve (revises sk-0kq.3, which reserved Max for coordinators and chats). 4) Repo and global coordinators: Claude Code Opus 5.5, then Sonnet 5.5, then Codex CLI gpt-6.3-astra, then agy. Codex and agy only after their house guards have proven themselves in chats. Until then, a coordinator that runs out waits for the reset with one docket question. 5) Owner chats: Claude Code Opus 5.5. Issue chats: Sonnet 5.5. Fallback agy, then Codex CLI. 6) Complex slices (Opus 5.5) and stuck reviews (Fable 5.2) run in Claude Code on Max under the reserve, not the paid API. Astra stays the backup. Sol-to-Astra step-up at fix round 2 unchanged. Ready to close.
