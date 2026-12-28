---
id: sk-0kq.13
title: "check_factory validates the runner workers' agy fallback lists"
type: task
status: closed
priority: 2
parent: sk-0kq
blocked_by: ["sk-0kq.12"]
related: []
supersedes: []
discovered_from: sk-0kq.12
labels: []
created: 2026-12-25
closed: 2026-12-27
close_reason: "Merged in PR 413"
stage: "end"
---

## For you
A typo in a runner worker's fallback list is caught by the factory check when it's committed, not when the runner first launches that worker.

## Why now
sk-0kq.12 gives each of the seven runner workers an `x-house.fallback` list of agy models in its `factory/workers/<name>/worker.md`. `launch.py` validates that list only at launch (a non-empty list of `agy:` entries), and `scripts/check_factory.py` ignores it. A mistake would surface only when foreman's runner needs the fallback, which is exactly when Claude Code is limited.

## Touches
- `scripts/check_factory.py`: validate `x-house.fallback` in each `factory/workers/*/worker.md`, using the same rules `launch_worker` applies (non-empty list, `agy:` entries, known model names if `models.md` or `factory.yaml` lists them).
- `scripts/test_check_factory.py`.

## Leaves alone
`launch.py`'s own launch-time check, which stays as a second guard.

## How to check
A `worker.md` with an empty fallback list, a non-agy entry or a misspelled model fails `python3 scripts/check.py`. The real files pass.

## Risk or cost
Small. Depends on sk-0kq.12 merging first.

## Visual change
No
