---
id: sk-04s.16
title: "Every custom-step attempt stays on record"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["sk-04s.13"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch feat/sk-04s.16-step-attempts at 66de8fa77597 and worktree ~/dev/utils/skills-worktrees/sk-04s.16-step-attempts kept."
stage: "review"
---

## For you
docket can show every attempt at a project's custom steps, not just the last one, as the picked design for custom steps shows.

## Why now
docket's coordinator (t805), 2026-12-27, for docket-n0r.8 (custom steps; the owner picked the design and it is building). `closeout.py` `run_custom_steps` writes `{point, steps}` to `builds/<t>/steps-<point>.json` and overwrites it on every retry, so earlier attempts are lost.

## Touches
- `closeout.py` `run_custom_steps`: keep every attempt (attempt-numbered records), and keep today's top-level `{point, steps}` as the latest attempt so current readers still work.
- Its tests. The n0r.8 builder reports the exact result-file shape docket reads; match it.

## Leaves alone
- Which steps run and when (sk-04s.5, sk-04s.13).
- Gate-fail logs.

## How to check
A step fails, then passes on retry: the file holds both attempts in order, and the top-level `steps` is the passing attempt. A first-time pass looks like today's file plus one attempt.

## Risk or cost
Small. `closeout.py` is protected under the owner's pause, but this unblocks project settings. sk-04s.13 also changes the step points: build after it, or rebase on it.

## Visual change
No

## Notes
- 2026-12-27 user: Shape agreed with docket-n0r.8's builder (t9c8), 2026-12-27: steps-<point>.json keeps {point, steps} with step fields unchanged (name, point, status ok|exit N|timeout after <t>, time UTC ISO 8601, optional log basename). Add an optional top-level earlier_attempts: an array of step arrays, oldest first. steps is always the latest attempt. A new attempt begins when run_custom_steps starts a new run (the previous steps move to earlier_attempts), not on each per-step write. Absent key = one attempt.
- 2026-12-27 user: From sk-04s.13's review: launch.py's docstring saying close-out never reads docket settings is stale now that close-out reads current custom steps. Fix it in this ticket.
- 2026-12-27 user: Added 2026-12-27 for docket-n0r.8's picked design ('Finished in 42 s', 'Stopped at the 5 min limit'), via t805: each step entry also gets ended (UTC ISO 8601), seconds (elapsed, a number) and timed_out (bool, true exactly when status is 'timeout after …'), plus limit_seconds copied from the step. time stays the start. These are additive, so older readers keep working. Applies to steps and to each array in earlier_attempts.
- 2026-12-27 user: 2026-12-27 coordinator: stopped per owner instruction 0148f8b66ee7 (sk-biw trial). Clean commit: feat/sk-04s.16-step-attempts 66de8fa77597, reviewed and passed, not published. Worktree and branch kept.
