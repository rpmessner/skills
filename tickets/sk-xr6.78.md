---
id: sk-xr6.78
title: "Publishes run one at a time have no recorded state, so queued tickets read as stalled"
type: chore
status: in_progress
priority: 2
parent: sk-xr6
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-22
closed: null
close_reason: null
stage: "merge-approval"
---

## For you

When the coordinator runs publishes one at a time to keep the desktop responsive, the tickets waiting their turn show as waiting on a publish, not as stalled or as stale holds that need attention.

**What happened**

2026-12-22, after the owner's "Stop everything" pause for load 48, the skills coordinator (t5c8) ran publishes in series from chained `hc run` terminals (`hc wait <previous>` then `closeout.py publish`). Docket has no state for "publish queued": the stop hook listed the queued tickets as stalled Go work, so the coordinator added re-scope holds naming the terminal; an hour later `go-state.py` reported those holds as `stale_holds`, and the coordinator re-recorded them by hand. Several wakes went to bookkeeping instead of work.

**Wanted**

- `closeout.py publish` gains a serial mode (for example `--after <ticket>` or a repo-level publish queue) that records the waiting publish so `docket stalled`, the stop hook and `go-state.py` account for it, and starts it when the one ahead finishes or fails.
- Or, if the gate supervisor fix (sk-xr6.72) makes parallel publishes safe again, document in `closeout.md` that publishes run in parallel and drop the need for a queue. Decide with measured load from a few parallel publishes after sk-xr6.72 merges.

## How to check

- Two publishes queued in series: neither ticket appears in `docket stalled` as stalled or in `go-state.py` `stale_holds` while waiting, and the second starts when the first ends.
- Or the measured load of three parallel publishes after sk-xr6.72 is recorded in the ticket, with the decision.

## Visual change

No
