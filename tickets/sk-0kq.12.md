---
id: sk-0kq.12
title: "Runner agents run on Claude Code with agy as the fallback"
type: task
status: closed
priority: 2
parent: sk-0kq
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged in PR 385: factory workers start on Claude Code with agy as fallback"
stage: "end"
---

## For you
The runner's own agents run on Claude Code with your Claude subscription. If Claude Code hits its limit, they fall back to agy and never to Codex.

## Why now
On 2026-12-25, during the runner's first live drive of skills, all three recovery agents (t82c, t82d, t82f) failed. The Anthropic API account they use is marked out of credit, and the launcher's fallback, Codex, had hit its usage limit. You gave Go to the foreman side, fm-0v5.32, and foreman holds it on this ticket.

## Touches
- `factory/workers/<name>/worker.md` for the seven runner agents: recovery, reviewer, briefer, answerer, follow-up, writer and presenter. Each moves from pi to claude and keeps its model tier (Opus or Haiku) and reasoning level.
- The fallback these agents use. `launch_worker` in `skills/dispatch/scripts/launch.py` prefers `complexSlice.fallback` (`openai-codex/gpt-6.3-astra`) when a worker's model is limited. Give runner workers an agy fallback without changing it for ordinary builds.
- `docs/specs/factory-runner.md` decision 37 and `skills/dispatch/models.md`, which describe the old choice.

## Leaves alone
- The builder's default model and the fallback order for ordinary builds.
- The missing factory row for an approved merge that asks for a regate (separate ticket).

## How to check
- In a scratch run, each of the seven workers starts on Claude Code, reads its packet and writes a result.
- With the Claude Code model marked limited in a scratch state folder, the recovery worker starts on agy.
- With agy marked limited too, the launcher says so clearly and doesn't try Codex.

## Risk or cost
These agents share your Claude subscription limit with your own sessions, which still keep a 70% weekly reserve (sk-0kq.4). This replaces your 2026-12-19 choice of the metered API for the reviewer (sk-q-b2c2b95c77fbcfac). Changing `factory.yaml`, if needed, pauses foreman's runner until its pin is updated.

## Visual change
No

## Details
- Foreman's side is fm-0v5.32, found from fm-0v5.11 and fm-q-91b0177d7740121f.
- Three agy models are marked limited in `~/.local/state/dispatch/limited.json` with no end time, though their errors gave resets of about two hours. Confirm agy works before clearing the marks.
