---
id: sk-04s.12
title: "Approve and install steps follow project settings"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["sk-04s.3","sk-04s.6"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-27
close_reason: "Merged in PR 410: approve and install steps follow project settings"
stage: "end"
---

## For you
Projects can set when your Approve is needed and when installs run, and close-out follows it.

## Why now
Split from sk-04s.3 on 2026-12-26 (decision 12 in docket's spec). It overlaps sk-04s.6, which accepts `settings_allowed` merges.

## Touches
- `closeout.py` `approved` and the install steps; `verify-merge-approval`. Build after sk-04s.6.

## Leaves alone
- Projects that haven't moved to settings.
- Stages that always run.

## How to check
A fake docket with approve risky and install never → a non-risky PR merges on the project's rule, with a saved rule copy, and no install runs. Risky waits for Approve.

## Risk or cost
High: the merge path. Model check required.

## Visual change
No

## Notes
- 2026-12-26 user: The install skip goes live with docket-n0r.13 (install setting plus a Stage::Install row in repo rules). Until then a missing install row means the install runs, so nothing waits on it.
- 2026-12-26 user: docket-n0r.13 publishing (t805): repo rules answer.stages[] gains an install row {stage, applies, why:{setting:install,value,risks}} between integrate and close-out. Templates default to always and the values come from factory until docket-n0r.10, so applies stays true for now. Under risky with no --pull, pull risks are unknown, so install applies.
- 2026-12-27 user: docket-n0r.13 merged (docket #629); install pending. sk-04s.12 publishes in queue order and doesn't depend on the install: a missing install row means the install runs.
