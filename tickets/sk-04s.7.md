---
id: sk-04s.7
title: "go-state and the slot ranker start tickets docket started by settings"
type: task
status: closed
priority: 2
parent: sk-04s
blocked_by: ["docket-n0r.12","docket-n0r.4"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-26
closed: 2026-12-26
close_reason: "Merged in PR 403: settings starts show as started by settings, never Go"
stage: "end"
---

## For you
In a project that follows settings, a ticket docket lets start on its own (no Go from you) gets launched by the coordinator. Nothing calls that your Go.

## Why now
docket-n0r.4 (in review on 2026-12-26) adds `"started_by": "settings"` to `docket ready` and `docket show` JSON, for a ticket that started alone (no `go`, no `go_from`). Docket's coordinator (t805) flagged that go-state and the slot ranker may skip such tickets or misreport them. No project follows settings until docket-n0r.10.

## Touches
- `skills/dispatch/scripts/go-state.py` → where it reads `go` and `go_from` (around the queue and `go_outside_queue` building): treat `started_by == "settings"` as cleared to start, and label it "started by settings", never "Go".
- The slot ranker in `launch.py` (`prepare_slot` and its ranking), if it filters on `go`.
- `skills/dispatch/go-queue.md`: one line on the new field.
- The stalled-Go and recorded-asks hooks (`~/.claude/hooks/stalled-go.py`), read only. Report if they need the same change, as a dotfiles ticket.

## Leaves alone
- Tickets with an owner Go.
- Projects that don't follow settings.

## How to check
- A fake `docket ready --go --json` with a `started_by: settings` ticket → go-state lists it as startable, labelled settings.
- The slot ranker picks it.
- No output says "Go" for it.

## Risk or cost
Small to medium. go-state drives every coordinator wake.

## Visual change
No
