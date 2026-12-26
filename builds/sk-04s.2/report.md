# sk-04s.2 report: PARTIAL, stopped before building

No code changed and no commits made. The brief says to stop if docket's rule-copy command or the new verdict reason isn't on docket main. The new reason is missing, and the `docket` on PATH doesn't have the command either.

## What docket main (4ec87cbd, PR 608) ships
- Source has `docket settings rule-copy <ticket> [--json]`. It is in `crates/docket-cli/src/catalog.rs:844`. The docket-n0r.2 report describes the output: `{"saved":true,"source":"saved","settings_version":N,"path":...}`. A second call returns `{"saved":false,"existing":true,...}`.
- The command is not owner-only. The rule copy is saved once and never replaced.

## What is missing
1. **The new reason.** `settings_allowed` appears nowhere in docket's `crates/`. It is only named in `tickets/docket-n0r.2.md:67`: accepted only with approved=true at the pinned head, never carried forward. The docket-n0r.2 report says "`settings_allowed` not added". So it presumably arrives with docket-n0r.3.
   - `docket pull show --help` still lists only owner_approved, approval_carried, type_personal, type_prototyping, records_only.
   - I would not invent the reason name or its JSON shape.
2. **The command on PATH.** The installed `docket` (mise shim) and `~/dev/utils/docket/target/release/docket` both answer `unknown command 'settings'`. Even launch-side work can't be tested against the real command until docket is rebuilt and installed from main.

## Possible next step
The launch half (checklist items 1 and 3) could proceed now, with a fake `docket` in the tests, once the binary is installed. Checklist items 2 and 4 (close-out accepting the reason, `verify-merge-approval` model) need docket-n0r.3 first. Splitting the ticket, or waiting, is your call.

Nothing was unverified or run beyond reading docket's help, source and reports.
