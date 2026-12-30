---
id: sk-h3a
title: "Skills stop turning every slip into a ticket or a formal design"
type: chore
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-28
closed: 2026-12-28
close_reason: "Merged in PR 431 (1b9d1a24): lessons fix the cause once and file a ticket only for real cost or a repeat; state machines are for complicated flows only. Full checks passed at d5e4a617. README: nothing changed for a reader."
---

## For you
Skills stop telling agents to turn every slip into a ticket or a formal design. Agents fix a cause once and choose the simplest thing that works.

## How to check
Read the changed lines. None of them asks for a ticket after every correction, or for a state machine on a plain status field. The repo's normal checks pass.

## Visual change
No

## Details
The shared rules in `~/dev/AGENTS.md` were already changed on 2026-12-28 (rules 5 and 11, "Complex state", and the last line of "Build it into the tool"). Bring the skills into line with them by rewriting in place. The result should be shorter, with no dated notes, new rules or checks.

- [ ] `AGENTS.md`: remove "This repo's coordinator treats friction in its own loop as a defect in the skills and files a lesson ticket here."
- [ ] `skills/lessons`: a correction no longer always ends in a lesson ticket. Fix the cause once. File a ticket only if it cost the owner real time or happened again. Update the description, "Every user correction is a lesson", step 5 and "Done when" to match.
- [ ] `skills/principles/references/encode-lessons-in-structure.md`: the same rule.
- [ ] State machines are for complicated flows only: many states and events that interact, or retries and timeouts. A status field, a toggle or a short linear flow stays plain code, by judgment. Drop "binding" and "not a judgement call" in `principles/SKILL.md`, `principles/references/state-machine-skeleton.md`, `code-review/references/standards-baseline.md`, `tdd/SKILL.md`, `tight-spec/SKILL.md`, `to-tickets/SKILL.md`, and in `design-pack` if it needs it.

Existing state machines stay as they are.

## Notes
