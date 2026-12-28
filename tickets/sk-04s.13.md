---
id: sk-04s.13
title: "At merge, project steps follow the stricter of the saved copy and current settings"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["sk-04s.5"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 421: saved and current custom steps both apply"
stage: "end"
---

## For you
If a project adds or tightens a step while a build is running, the build still meets it at merge. Loosened steps keep the version the build started with.

## Why now
sk-04s.5's review on 2026-12-26 left spec decision 38 (docket `docs/specs/project-settings.md`) unbuilt. Close-out reads only the build's saved `custom-steps.json` and never current docket settings at merge.

## Touches
- `closeout.py`: the before-PR and after-merge step points read current settings too and take the stricter
- Its tests

## Leaves alone
- Projects with no steps, and projects not on settings
- Saving the steps at launch (sk-04s.5)

## How to check
With a fake docket, a step added after launch runs at merge; a step whose command changed after launch runs the saved command; docket failing at merge → the saved steps run, and close-out says it couldn't check.

## Risk or cost
Small to medium. What counts as stricter must come from docket's answer, not be computed here.

## Visual change
No
