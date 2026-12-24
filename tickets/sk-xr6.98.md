---
id: sk-xr6.98
title: "A fix round can redeem a leftover resume grant, as it can a step_up grant"
type: bug
status: closed
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: sk-xr6.97
labels: []
created: 2026-12-24
closed: 2026-12-24
close_reason: "PR 362 merged at 2095b3c: a resume grant is redeemed by resume, not left for a fresh build."
stage: "close-out"
---

## For you
A fix round can start on a leftover `resume` slot grant, as it now can on a leftover `step_up` grant. Builds that stopped on a usage limit and later reported can get their next round without waiting for a grant that never comes.

## Why now
2026-12-24, docket coordinator t5cg. docket-nwi.52 and docket-nwi.53 hold live `resume` grants from their old usage-limit asks:
- `launch.py round <t> --model claude:… --from <file>` refuses with "slot granted to resume, not fix_round".
- `docket slot ask <t> fix_round` refuses with "already has a slot granted for resume".

Docket keeps reissuing the `resume` grant, so neither merge round can start. sk-xr6.97 (PR 360) fixed the same deadlock for `step_up` only.

## Touches
- `skills/dispatch/scripts/launch.py` `inherited_step_up`: a fix round also accepts a live `resume` grant for the same ticket. Rename the helper to match, and keep printing one line naming the grant.
- `test_launch.py`.

## Leaves alone
- Other job pairs: `after_pick`, `new`, and `resume` used for a resume.
- Docket's slot jobs.
- Selection rules.

## How to check
In tests, a fix round with a live `resume` grant redeems it and sends the round, and prints the line. Other pairs still refuse.

## Risk or cost
Low. Both jobs finish an existing build and use the same one slot.

## Visual change
No
