---
id: sk-0kq.14
title: "Builds start on Codex Sol, with agy and the Codex CLI in the automatic fallback list"
type: feature
status: open
priority: 2
parent: sk-0kq
blocked_by: ["sk-0kq.12"]
related: []
supersedes: []
discovered_from: sk-0kq.4
labels: []
created: 2026-12-25
closed: null
close_reason: null
---

## For you
New builds start on Codex Sol in Pi, as you decided on December 24. When that runs out they move to agy, then the other accounts in your order. agy and the Codex CLI join the automatic fallback list, so you no longer have to pick them by hand.

## Why now
You answered sk-q-2660861815867eea with "use recommends" (sk-0kq.4), but that ticket was planning only and nothing was filed to make the change. The factory still starts builds on Haiku through the paid Anthropic API, which is marked out of credit, and its fallback list has no agy or Codex CLI entry.

## Touches
- `factory/workers/builder/worker.md`: the builder becomes Pi `openai-codex/gpt-6.2-sol`.
- `x-house.models.fallback` in `factory/factory.yaml`, in this order: Codex CLI `gpt-6.2-sol` (same Codex quota as Pi), agy Gemini, agy's Claude and GPT pool, Pi `google-ai-ultra`, Claude Code Sonnet 5.5, then Pi Anthropic Haiku and Sonnet.
- `skills/dispatch/scripts/model_fallback.py` and `launch.py` wherever they assume the old list, such as host checks for agy and Codex entries.
- `skills/dispatch/models.md`: the builder default, the fallback order and the line saying Codex entries are not in the list.
- Tests.

## Leaves alone
- Complex slices, stuck reviews and the Claude Max reserve (separate ticket).
- The step from Sol to Astra at fix round 2.
- The seven runner agents, which sk-0kq.12 moves.
- Coordinators and chats, still being planned on sk-0kq.
- Tracking the $100 monthly API cap.

## How to check
- `python3 skills/dispatch/scripts/launch.py model show` prints Pi Codex Sol as the default and the fallback list in the order above.
- In a scratch state folder, marking each entry limited in turn makes the next launch pick the following one, across all four harnesses.
- Every model named is listed by its own harness.
- `python3 scripts/check.py` and the dispatch tests pass.
- The first real Codex CLI build has its first file edits checked: an edit to a docket owner record is blocked and an ordinary edit is allowed (still open from sk-xr6.93).

## Risk or cost
Medium. Builds use Codex quota first and paid API credit last. Pi Sol and the Codex CLI share a quota, so both may run out together. Changing `factory.yaml` pauses foreman's runner until its pin is updated: tell the foreman coordinator when this merges.

## Visual change
No

## Notes
- Limit marks in `~/.local/state/dispatch/limited.json` are often stale: several agy marks and the Codex Sol mark had no usable end time on 2026-12-25. Confirm each account works before clearing its mark, or builds will skip it. How recorded reset times end a limit is being decided in sk-0kq.5.
- sk-0kq.12 also edits `launch.py` and `models.md`; build on it once merged.
