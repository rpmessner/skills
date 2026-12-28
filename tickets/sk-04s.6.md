---
id: sk-04s.6
title: "Close-out accepts merges allowed by settings, only with a saved rule copy"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["docket-n0r.3","sk-04s.2"]
related: []
supersedes: []
discovered_from: sk-04s.2
labels: []
created: 2026-12-25
closed: 2026-12-26
close_reason: "Merged in PR 395: close-out accepts a merge allowed by settings only for approved <ticket> with a saved rule copy; verify-merge-approval model extended"
stage: "end"
---

## For you
Close-out accepts merges your project settings allow, but only for a build that saved its rules, and only at the exact commit docket names. A build with no saved rules still waits for your Approve.

## Why now
Split from sk-04s.2 on 2026-12-25 (owner, sk-q-1d6c0056e8976868). The launch half, which saves each build's rule copy, goes first. Docket's new verdict reason, `settings_allowed`, arrives with docket-n0r.3, which this ticket waits on.

## Touches
- `skills/dispatch/scripts/closeout.py` → `approved`, `require_approval`, `build_pull`: accept `settings_allowed` only with `approved: true` at the pinned head and a saved rule copy, and show the reason.
- `.claude/skills/verify-merge-approval/`: the model and check for the new reason.
- `closeout.md`.

## Leaves alone
- Merges that wait for Approve today.
- Projects that haven't moved to settings.
- Unknown reasons, which are still refused.

## How to check
- A build with no rule copy and `settings_allowed` from docket still needs Approve.
- With a copy, `approved` prints the pinned merge for the exact head docket named.
- An older head or an unknown reason is refused.
- `verify-merge-approval/check.py` and its mutants pass.

## Risk or cost
A mistake could stop close-out in every project, or merge without Approve. The merge-approval model check is required. `closeout.py` is a protected path (sk-04s.1).

## Visual change
No

## Details
Decisions 38, 41, 46, 49 in docket's `docs/specs/project-settings.md`. These are checklist items 2 and 4 from sk-04s.2.
