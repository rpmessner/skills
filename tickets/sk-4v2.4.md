---
id: sk-4v2.4
title: "Delete tilde_records.py now that every checkout is clean"
type: chore
status: closed
priority: 2
parent: sk-4v2
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged in PR 393: tilde_records.py, its test, closeout.md step 10 and the recovery.md paragraph removed"
stage: "end"
---

## For you
One less one-off script in dispatch. It already did its one job.

## Why now
`skills/dispatch/scripts/tilde_records.py` (PR 383, sk-4v2.1) rewrote local build records that differed from their committed copies only in the home folder. On 2026-12-26 docket's coordinator applied it (715 rewritten). A dry run on every docket checkout under `~/dev` then reported `rewrite: 0`. The one exception, `~/dev/dotfiles-pushtests`, printed no count; check it first.

## Touches
- Delete `skills/dispatch/scripts/tilde_records.py` and its test.
- `skills/dispatch/recovery.md` → the `tilde_records` paragraph.
- Any catalog or script-rule list that names it.

## Leaves alone
The `~` normalisation that writers now do themselves (sk-4v2.1).

## How to check
- `rg tilde_records` finds nothing.
- `~/dev/dotfiles-pushtests` dry run reports 0, or is gone, before deleting.

## Risk or cost
Small.

## Visual change
No
