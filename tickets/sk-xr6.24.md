---
id: sk-xr6.24
title: "Main fails dispatch tests after today's parallel merges"
type: bug
status: closed
priority: 0
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-19
closed: 2026-12-20
close_reason: "Merged in PR #269: main's two tests pass after the parallel merges."
---

## For you
Main's gates pass again. Several PRs passed their gates separately on 2026-12-19, but they break tests when merged together.

## Why now
At 82c2f47:
- test_model_fallback.test_house_refuses_factory_without_x_house_models_block fails. Its fixture strips everything from 'x-house:' to the end of factory.yaml, which now also removes x-house.abandon. sk-xr6.14's runner-row check then refuses x-runner row 34 before the models check runs.
- test_closeout.FactoryStageTest.test_retire_records_declared_scores_from_the_first_publish errors with KeyError 'to': sk-rjs's score test reads entry['to'] from every stage-log row, and sk-zss.3 added check rows without 'to'. scores.py may share the bug.
- Full list: from the main-suite run.
Every open PR's publish now fails at gates on these.

## Touches
skills/dispatch/scripts/test_model_fallback.py (strip only the models block), test_closeout.py and scores.py (read only kind 'stage' rows, or rows that have 'to'), plus anything else the main-suite run shows.

## Leaves alone
The behaviour of the merged features.

## How to check
On the fix branch: python3 scripts/check.py, python3 -m unittest discover -s scripts, the verify-factory-stage-log check, and the dispatch suite on both Pythons, all pass.

## Risk or cost
Tests and one reader.

## Visual change
No
