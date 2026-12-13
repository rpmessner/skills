---
id: sk-9ro.3
title: "Build sessions use devserve for browser checks"
type: task
status: open
priority: 2
parent: sk-9ro
blocked_by: ["sk-9ro.1","sk-9ro.2"]
related: []
supersedes: []
discovered_from: null
labels: ["initiative"]
created: 2026-10-18
closed: null
close_reason: null
go: {"by":"owner","at":"2026-12-13T21:47:13.398252485Z"}
---

## What to build
Wire devserve into the dispatch workflow so build sessions stop improvising ports, acceptance databases and servers. Spec Decision 8, acceptance check 6.

## Interfaces
Consumes: devserve CLI (ticket 1); a configured app (ticket 2).


## Acceptance
- [ ] dispatch brief template: 'run devserve up for browser checks' replaces 'use another port and your own databases'; the preview's owner is the session name
- [ ] dispatch close-out: devserve down --drop-db for the session's previews before killing the window
- [ ] The next real dispatch runs its browser check on a devserve preview and close-out leaves no preview or database (check 6)
- [ ] check.py green

## Notes
Merged adbeffa: brief template and close-out cleanup. Open: check 6 on the next real dispatch of a registered app (foreman).
- 2026-12-13 user: Status reset from in_progress to open by the skills coordinator: no terminal carried ticket=sk-9ro.3 and nothing had touched it since 2026-10-18. Code merged in adbeffa; open: check 6. Foreman is parked, so the 'next real dispatch' must be arranged, not awaited.
