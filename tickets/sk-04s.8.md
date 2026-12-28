---
id: sk-04s.8
title: "Visual changes can skip review when the project allows it"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["sk-04s.3"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 406: visual changes can skip review when the project allows it"
stage: "end"
---

## For you
A project with "visual changes can skip review" on doesn't wait for a review on visual changes. The trial and its recording still happen.

## Why now
Split from sk-04s.3 on 2026-12-26: that PR skips review only for non-visual changes. Spec decisions 7 and 15 in docket `docs/specs/project-settings.md`.

## Touches
- `factory/factory.yaml`: a build → try-it edge for a visible skip, plus the x-runner rows.
- `launch.py` `FACTORY_STEPS`: `publish visible` skip rows; the `verify-factory-stage-log` check and mutants.
- `closeout.py` `publish_skips_review` (sk-04s.3's `review_skip`): also for visible builds when the switch is on.
- Foreman: its runner needs a rebuild for the new edge. Tell t807 when it merges.

## Leaves alone
- Projects that haven't moved to settings.
- Stages that always run.

## How to check
A fake docket with the switch on and review never → a visible build publishes with `skipped` logged for review, and the recording is still required. With the switch off, review stays.

## Risk or cost
Medium: a factory edge and a runner rebuild.

## Visual change
No
