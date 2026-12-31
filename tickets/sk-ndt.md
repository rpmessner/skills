---
id: sk-ndt
title: "Cap factory review rounds and stop reviewers from re-running full gates"
type: chore
status: open
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-31
closed: null
close_reason: null
---

## For you
Builds stop burning 60–90 minutes ping-ponging between builder and reviewer for 7–12 rounds and re-running the full gate on every review pass.

## Why now
On 2026-12-31, `docket-skc.10` ran 12+ reviewer rounds (dying on a `git am` nitpick) and `docket-uba.17.6` ran 7+ reviewer rounds, each re-running `scripts/gate.sh` (7–12 min) before Foreman ran `scripts/gate.sh` again at merge time.

## Touches
- `factory/workers/reviewer/worker.md`: inspect the diff and focused tests (leave the single full gate run to Foreman's merge stage), only reject for concrete bugs, failing tests, or missing ticket requirements (no hypothetical edge-case nitpicks), and keep review to a single pass unless a fix introduces a new defect.
- `factory/workers/builder/worker.md`: route to `review` only for genuinely risky changes (not routine chores or re-reviewing small fixups endlessly); after one review pass is addressed and focused tests pass, exit `build` to `merge`.

## Leaves alone
- Foreman's required full gate run at `merge` (every PR still passes the full project gate at its exact head before merging).
- Worker harnesses and models (`pi` / `openai-codex/gpt-6.2-sol`).

## How to check
- `python3 scripts/check.py` passes with 0 errors.
- `foreman check factory/` reports `Factory is valid.`

## Risk or cost
Low; two-way door. Full project checks still run on every PR before merge.

## Visual change
No
