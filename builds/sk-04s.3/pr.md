## Summary

In a project that follows settings, a non-visual change whose settings turn review off (never, or risky when it isn't) now publishes without a review. Its history says "skipped by settings", never that a review passed. Projects that haven't moved to settings behave exactly as today. This is the first slice of sk-04s.3. The other stage skips are filed as sk-04s.8 to sk-04s.12.

```diff
 factory.yaml     x-house.stageEvents + skipped
 loop_record.py   event "skipped": stage ∈ {design, review, try-it}, value ∈ {risky, never}, reason "skipped by settings"
 launch.py        stage_rules(ticket) ← docket repo rules <ticket> --json   (None when unreadable)
 closeout.py      publish: settings say review doesn't apply (non-visual) → log skipped, no review check
                  unreadable settings → the older review routing, unchanged
                  owner_needed → still prints the Approve line
```

Tickets: sk-04s.3

## Evidence

- **Acceptance check 4:** a fake docket with review set to never logs the exact `skipped` event before publish, records only the gate check (no passed review), and prints the owner line. Red first.
- **Also tested:** risky skip without owner → merges on the project's rule; settings that keep review win; null or garbled rules route as before; visible changes keep review; a moved base checks again; the event refuses stages that always run.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Publish for projects following settings; none does until docket-n0r.10.
- `factory.yaml` gains one event, so foreman needs a pin bump.
- sk-04s.10 (risky changes go back to the skipped stage) should land before any project follows settings.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
