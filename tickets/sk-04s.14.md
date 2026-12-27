---
id: sk-04s.14
title: "stage_rules checks docket's answer version"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 411: stage_rules checks docket's answer version"
stage: "end"
---

## For you
Project settings are read only from an answer format skills understands, so a future docket format change can't silently skip review.

## Why now
sk-04s.10's review: its new review_applies_at_pull refuses any docket answer whose version isn't 1, but launch.py stage_rules, which decides publish-time skips, takes any version.

## Touches
- launch.py stage_rules: treat a version other than 1 as no answer (return None), as review_applies_at_pull does.
- test_launch or test_closeout: an unknown version means review runs.

## Leaves alone
- review_applies_at_pull and the rest of the settings code.

## How to check
A fake docket answering version 2 with review set to never: publish requires review.

## Risk or cost
Small; fail-closed direction.

## Visual change
No
