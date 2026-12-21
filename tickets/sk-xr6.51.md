---
id: sk-xr6.51
title: "Runner rows 22 and 31 start no writer, so a build waits in writing_pr or closing"
type: bug
status: in_progress
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-21
closed: null
close_reason: null
stage: "integrate"
---

## For you
After you try a build, the factory runner starts the worker that writes its pull request. After a merge it starts the worker that writes the close-out evidence. Today neither is started by the table, so the build would wait with nothing working on it.

## Why now
2026-12-21, foreman coordinator, from the fm-0v5.10 build. Runner row 22 (trying to writing_pr on presented) has the effect log_publish only, while row 18, which enters the same state, has log publish plus start writer. After a try-it nothing starts the PR writer. Row 31 has the same shape for the close-out evidence writer; foreman's fm-0v5.7 starts that one inside install. Foreman's build leaves row 22 as tabled.

## Touches
factory/factory.yaml x-runner rows 22 and 31 and the same rows in docs/specs/factory-runner.md: add the effect that starts the writer, matching row 18's wording. scripts/check_factory.py: if it can, a check that every row entering a state whose work is done by a worker starts that worker. Tests. Take the details from builds/fm-0v5.10/report.md in the foreman checkout once that build reports; the brief must quote it.

## Leaves alone
Row 18. The writers' worker files. Foreman's runner; tell its coordinator the exact before and after at merge.

## How to check
check_factory passes. A table test: every row whose target is writing_pr lists the start-writer effect, and row 31 lists the evidence writer's start. The stage-log check passes.

## Risk or cost
Small. Blocked on foreman's fm-0v5.10 report.

## Visual change
No

## Notes
- 2026-12-21 user: 2026-12-21 coordinator t5c8: hold released; foreman's report is in (~/dev/utils/foreman/builds/fm-0v5.10/report.md, 'Blocking contract gaps'). The brief quotes its item.
