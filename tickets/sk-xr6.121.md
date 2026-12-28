---
id: sk-xr6.121
title: "Slot grant notices leave a delivery and response record"
type: task
status: closed
priority: 3
parent: sk-xr6
blocked_by: ["docket-nwi.67"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch feat/sk-xr6.121-grant-notices at 85daf790293a and worktree ~/dev/utils/skills-worktrees/sk-xr6.121-grant-notices kept."
stage: "review"
---

## For you
Grant notices leave a trail, so before anyone changes the ten-minute grant expiry you can see whether a grant reached the coordinator, whether it was read, and what the launcher did with it.

## Why now
docket-nwi.66 (docket's coordinator t805, 2026-12-27) studied 22 lapsed grants. Its notes are at `notes/2026-12-27-research-slot-grant-lapses.md` in docket (PR coming). Skills keeps no Herdr delivery receipt for grant notices, so delivery and response can't be measured.

## Touches
- Where dispatch reads and acts on grants: `go-state.py --grants` and `launch.py` slot redemption. Record per grant ID:
  - the route result of the notice, if hc returns one;
  - when the coordinator's `go-state --grants` returned the grant;
  - each launcher attempt or refusal before redemption.
- Records go where docket can read them (agree the place with docket's coordinator).

## Leaves alone
- The expiry itself.
- How grants are issued.

## How to check
A fake grant flows through go-state and launch: a refused launch and a later redemption each leave one record linked to the grant ID, and a grant never read shows no read record.

## Risk or cost
Small. Records only.

## Visual change
No

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
- 2026-12-27 user: Docket's coordinator (t805), 2026-12-27: write the records through docket, not files. docket-nwi.67 (Backlog) adds 'docket slot notice <grant-id> --result …', which appends a grant-linked event that the capacity report shows per grant. Flags get settled there. Blocked on it.
- 2026-12-27 user: 2026-12-27 from the docket coordinator (t805): docket-nwi.67 is publishing. Command: `docket slot notice <grant-id> --result <delivered|refused|failed|not-routed|uncertain|read|launch-attempted|launch-refused> [--json]`. Returns {grant_id, result, at}; exits 2 on an unknown grant or result; works outside a checkout; still recordable after expiry or redemption. 'delivered' = the route accepted the notice; 'read' = the coordinator's capacity read returned the grant. Events show as grant_notices[] in `docket capacity report --json`.
- 2026-12-27 user: 2026-12-27: Gap: a launch that fails before the launcher's existing capacity read records nothing, because docket has no read-only live-grant lookup. Docket filed docket-nwi.70 (Backlog, needs owner Go): read-only 'docket slot show <ticket> [--job J] --json' returning live grants (grant id, job, granted_at, expiry) or an empty list, written into the consumer contract. A follow-up can close the gap once it ships.
- 2026-12-27 user: 2026-12-27 coordinator: stopped per owner instruction 0148f8b66ee7 (sk-biw trial). Clean commit: feat/sk-xr6.121-grant-notices 85daf790293a, reviewed and passed, not published. Worktree and branch kept.
