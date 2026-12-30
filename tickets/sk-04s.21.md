---
id: sk-04s.21
title: "ask.py files questions and steps in projects switched to the board"
type: chore
status: closed
priority: 2
parent: sk-04s
blocked_by: []
related: []
supersedes: []
discovered_from: sk-04s.20
labels: []
created: 2026-12-29
closed: 2026-12-29
close_reason: "Merged in PR 435: ask.py deleted; owner questions and steps use docket question new / step create --one-ask. Full checks passed at 66acc336 (gate recorded). README: nothing changed for a reader."
---

## For you
After skills switches to the board, owner chat and the coordinator can still file questions and steps for you through `ask.py`.

## Why now
The sk-04s.20 build found that `skills/dispatch/scripts/ask.py` always reads `docket hold --list --json` (`file_or_reuse`, and `docket release` for an owner hold). In a project switched to the board, docket refuses hold and release, so every `ask.py question` and `ask.py step` would fail after the switch. That has to be fixed before skills switches.

## Touches
- `skills/dispatch/scripts/ask.py` and `test_ask.py`: only shrink, per "Build it into the tool". Drop the hold read and owner-hold release, keeping the reuse check against open questions, steps and pulls. If that can't be done by shrinking, propose the docket command that would replace it instead.

## Leaves alone
- docket. Unswitched projects' behaviour, apart from no longer reading owner holds.

## How to check
In a scratch project switched to the board, `ask.py question` and `ask.py step` file or reuse a record without calling `docket hold`. `run_tests.py -s skills/dispatch/scripts` passes, including on Python 3.9.

## Risk or cost
Small. `ask.py` is the only path owner chat has for filing questions and steps.

## Visual change
No
