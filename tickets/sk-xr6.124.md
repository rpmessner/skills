---
id: sk-xr6.124
title: "The coordinator skips paused tickets and the launcher explains a refused start"
type: task
status: closed
priority: 2
parent: sk-xr6
blocked_by: ["docket-8xg.1"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-28
close_reason: "Not built: the owner's instruction f3f641ac5b40 (on sk-biw, item 4) says go-state.py needs no fix for the paused status, since sk-biw deletes go-state.py and launch.py. The stalled-go hook and dispatch-recheck that ran go-state.py are already gone (dot-qel). Slot grant left unused."
---

## For you
When you pause a ticket in docket, the coordinator leaves it alone instead of stopping on an unknown state, and a refused new build on it says it's paused.

## Why now
docket-8xg.1 (Pause and Resume, being built) adds the `ready --go` pickup value `paused`. `go-state.py` raises `unknown pickup` on any value it doesn't know (`go-state.py` around line 709), so every coordinator wake would fail once docket ships it. The docket coordinator (t805) asked for this on 2026-12-27 and will send the exact field names from docket-8xg.1's report.

## Touches
- `go-state.py`: accept `paused` and skip it. Not hidden, not unclaimed, no start.
- `launch.py`: a refused new start on a paused ticket names the pause. Finishing rounds keep their current handling.
- `docket_contract.py` if the contract lists pickups.
- `go-queue.md`.
- Tests.

## Leaves alone
- Pause and resume themselves (docket).
- Finishing-round slots.

## How to check
With a fake `ready --go` row `pickup: paused`, `go-state.py --grants` exits 0 and lists it as paused, not unclaimed or outside the queue. `launch.py go` on it refuses with a message naming the pause.

## Risk or cost
Low. It must land before or with docket-8xg.1's install, or coordinators stop on every wake.

## Visual change
No

## Notes
- 2026-12-27 user: 2026-12-27 coordinator, per instruction 0148f8b66ee7 step 4: today's launcher would NOT start a ticket paused with docket-8xg.1. A new start needs a docket slot grant (launch.py require_grant for new/design_round), and docket-8xg.1's design never offers a paused ticket a slot. A paused ticket is never offered a slot. But go-state.py raises 'unknown pickup' on any pickup it doesn't know, so once docket-8xg.1 ships the 'paused' pickup, every coordinator wake fails (exit 1, unknown) until this ticket lands. Held, not built. docket-8xg.1 should not merge before the owner decides this, or docket keeps 'paused' out of ready --go's pickup for now.
- 2026-12-27 user: 2026-12-27 coordinator: correction to the note above. docket refused a hold here (not a ready approved ticket: it is blocked by docket-8xg.1), so it stays unstarted rather than held.
