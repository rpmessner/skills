---
id: sk-xr6.102
title: "Owner chat files a plan awaiting approval as a confirm card, not a chat question"
type: chore
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "PR 369 merged: dispatch chat.md files a plan awaiting the owner's yes as a confirm card, overriding the harness plan note."
stage: "end"
---

## For you
When a chat has a plan waiting for your yes, you get a confirm card in docket with the plan file attached, never a chat question. The plan sidebar only shows the plan; it doesn't stand in for the ask.

## Why now
On 2026-12-24 you corrected form-engine's owner chat (t7w2) for asking you to approve a plan in chat instead of on a card. The real case is fe-q-c5abc72382c57522 on fe-zrt. The chat had followed a prompt.submit note ("…change nothing else until they tell you to start"), which seems to come from Claude Code itself and isn't in our files. The docket coordinator (t5cg) agrees the fix belongs in dispatch's `chat.md`.

## Touches
- `skills/dispatch/chat.md`: one rule. A plan waiting for the owner's yes is filed as `ask.py question <ticket> --kind confirm` with the plan file as evidence. The plan sidebar only shows it. This rule takes precedence over the harness's prompt.submit plan note.
- If dispatch's `SKILL.md` → Owner asks needs it, a one-line pointer there.

## Leaves alone
The harness note itself (not ours to change), `ask.py`, and docket.

## How to check
- `chat.md` states the rule once, naming `ask.py question --kind confirm` and the plan file as evidence, and says it wins over the prompt.submit note.
- A fresh chat given a plan request plus that note files a confirm card rather than asking in chat.
- `python3 scripts/check.py` passes.

## Visual change
No
