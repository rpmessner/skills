# Review: sk-04s.7 at 6c1bcc61 (base 06ffe736)

## Spec
- **Important, contract check sidestepped.** go-state now reads `started_by` from `docket ready --go`, which docket's contract doesn't declare. The read was moved into a separate `settings_starts(...)` call so `test_declares_fields_read_by_board_and_launcher` doesn't see it. That keeps the test green while reading an undeclared field, which is what the contract test exists to stop. Fix: read `started_by` in the existing ready loop (no second `docket ready --go` call), and add it to `LAUNCHER_FIELDS`. The coordinator has asked docket to declare it; this branch publishes after docket's declaration ships.
- **Important, new failure on every launch.** `prepare_build` now calls `docket show` only to word the stage-log reason, and a failed call fails prepare. A cosmetic label must not stop a launch. Better: take `started_by` from the ready row launch already has (the pickup read). If you do keep a `docket show`, any failure falls back to "Go ticket selected". Test the failure path.
- Minor: no slot-ranker test. Agreed: ranking is docket's, and launch doesn't filter on `go`. Leave it.

## Standards, Risk
- Otherwise fine. The board path's extra ready read goes away with the first fix.

Verdict: send back.
