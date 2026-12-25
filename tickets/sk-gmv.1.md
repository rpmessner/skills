---
id: sk-gmv.1
title: "Rule: a new script needs one of four reasons"
type: chore
status: closed
priority: 2
parent: sk-gmv
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "PR 367 merged: a new committed script needs one of four reasons (build-the-lever, The script rule); lessons, principles and writing-for-agents point to it."
stage: "end"
---

## For you
Agents write prose by default. A new script, or a new check inside one, needs one of four stated reasons.
## Why now
Our rules push toward scripts and nothing pushes back. Dispatch's non-test code grew from 1,642 lines on 2026-12-14 to 13,169 on 2026-12-24. Decided in sk-q-37b8a9b1ced9559a.
## Touches
- `skills/principles/references/build-the-lever.md`: "Default to building the lever" and "Applying this principle produces a file".
- `skills/principles/references/encode-lessons-in-structure.md`: "Pick the strongest mechanism" for any repeated instruction.
- `skills/lessons/SKILL.md` step 3: a check is the default output, and "Too much work" is not accepted as a reason for prose.
- The matching index lines in `skills/principles/SKILL.md`, and `skills/writing-for-agents` where it covers bundled scripts.

The rule: commit a new script only for an irreversible action, state shared between agents, strict validation, or heavy parsing. Otherwise write prose. State it once and point to it from the other places.
## Leaves alone
Existing scripts (the audit ticket covers those), hooks, throwaway scripts in a scratchpad, and tests.
## How to check
- Reading the changed files together gives one consistent answer to "should this be a script?".
- Try three past cases with a fresh agent: pinned merge approval (script), a style correction (prose), and a short sequence of git commands (prose).
- `python3 scripts/check.py` passes.
## Risk or cost
Some repeated mistakes will be covered by prose that agents can miss. The rule itself is prose; do not build a script to enforce it.
## Visual change
No

## Notes
- 2026-12-24 docket: Backlog: Created without an approved epic
