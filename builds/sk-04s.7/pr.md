## Summary

A ticket that docket starts because of project settings (not the owner's Go) now shows in `go-state.py` as startable, labelled "started by settings". It never says Go. The prepare stage log names it the same way (sk-04s.7).

```
go-state.py
+ settings_start(row): started_by == "settings" AND pickup in (unclaimed, granted, waiting_for_slot)
                       → {id, title, label: "started by settings"}
  legacy path: collected inside the existing ready --go loop
  board path:  one ready --go read (it has no loop)
  emit(): "startable" key only when non-empty; counts as work
docket_contract.py  LAUNCHER_FIELDS['ready --go'] += started_by
launch.py
+ selection_reason(ticket): docket show → "started by settings" | "Go ticket selected" (any failure → Go wording)
go-queue.md  one paragraph on settings starts
```

## Evidence

- Fake-JSON tests:
  - a settings start is startable and labelled, with no `go` key;
  - held or building settings starts are not startable;
  - owner Go is unchanged.
- `selection_reason` falls back to the Go wording when docket is missing, fails, returns bad JSON or returns a non-object.
- The contract test now covers `started_by`. docket declares it in docket-n0r.12 (docket PR 621).
- All eight repo gates pass at publish (`builds/sk-04s.7/gates.json`).

## Merge Danger

**Door:** two-way. Every new output is labelled by source, and a missing field reads as before.

**Blast Radius:** what `go-state.py` prints for the coordinator in every docket repo, plus one extra `docket ready --go` read per wake on the board path. `link.py --apply` refuses a docket that doesn't declare `started_by`, so docket must be at least at docket-n0r.12 on every machine.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
