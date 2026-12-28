---
id: sk-04s.9
title: "Projects can skip the trial and design stages by settings"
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
close_reason: "Merged in PR 407: projects can skip the trial and design stages by settings"
stage: "end"
---

## For you
Trying a change out, and designing it, can be turned off or limited to risky changes per project. The history says they were skipped by settings.

## Why now
Split from sk-04s.3 on 2026-12-26 (checklist: stages design and try-it). Decisions 6, 7 and 8.

## Touches
- `factory.yaml` and `FACTORY_STEPS`: skip paths around try-it and design.
- Foreman's acceptance-3 TLC mutant "visible skipping try-it" conflicts: agree the new guard with t807 first.
- Design overlaps sk-04s.4 (agent picks). This is skipping design entirely, not who picks.

## Leaves alone
- Projects that haven't moved to settings.
- Stages that always run.

## How to check
A fake docket with try-it never → close-out goes on without a trial, and the stage log shows `skipped` for try-it. Design never → no design round, and no Design line is needed.

## Risk or cost
Medium: factory edges, foreman's model and mutants.

## Visual change
No

## Notes
- 2026-12-27 user: Foreman notes for the merge notice to t807 (from report-r3): Runner.tla PublishOnlyReviewedHead lets visible builds publish without a review head only when review_skipped holds, and build→writing_pr is the only visible path from build. VisibleTriedBeforePublish accepts tried = head or tryItSkipped. VisibleDesignFirst accepts picked or designSkipped. The visible_skips_try_it mutant still applies.
