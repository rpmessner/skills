---
id: sk-ax0.13
title: "Orient reads ready work from docket; delete ready-repos.py"
type: chore
status: closed
priority: 2
parent: sk-ax0
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-29
closed: 2026-12-29
close_reason: "Merged in PR 437: orient reads projects from docket ticket-state --all-projects and ready work from docket ready; ready-repos.py deleted. Full checks passed at 2a4692da (gate recorded)."
---

## For you
Orient reads ready work across your repos with docket directly, and the last dispatch script that reads docket goes away.

## Why now
You answered sk-q-76dec5863e1e21ee: "we should finish removing the py scripts if they're done". `skills/dispatch/scripts/ready-repos.py` walks `~/dev` and runs docket in each checkout to list ready tickets, which the "Build it into the tool" rule says skills shouldn't do. `docket ticket-state --all-projects` reads every configured project's open tickets.

## Touches
- Delete `skills/dispatch/scripts/ready-repos.py` and `test_ready_repos.py`.
- `skills/orient/SKILL.md` step 3: read `docket ticket-state --all-projects --json` (plus `docket ready` per repo, as it does now) instead of the script. Check first that it covers what orient reports: repos, ready tickets, and failed reads named as unknown. If it doesn't, say what docket lacks instead of keeping the script.

## Leaves alone
- `coordinator-start`, until docket or foreman can start coordinators.
- `run_tests.py` and `house_toml.py`: repo tooling, not workflow.

## How to check
Nothing in skills calls `ready-repos.py`. Orient's Frontier section names one docket command. The dispatch script tests pass on Python 3 and 3.9.

## Risk or cost
Small. Only orient uses it.

## Visual change
No
