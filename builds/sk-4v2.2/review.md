# Review: sk-4v2.2 at 075fc11

## Round 1 (5a66a56)
- The readers were listed: closeout's `gate_record` and its callers, `gate_log`, `sync-main`'s `fresh_receipt` and docket's `gate_carry.rs` (`publish_document`).
- skills' `.gitignore` gained the patterns, `sync-main` treats `gates.json` as unmanaged, and `clear_checks.py` waits for a closed ticket, merged PRs and 14 days. It has 12 tests.
- **Findings, sent back:**
  1. The ignore covered only skills, and docket still listed 532 check files.
  2. Nothing ran the clearing.

## Round 2 (075fc11)
- After a real sync, `sync-main` adds the two patterns to that checkout's `info/exclude`. It adds only missing lines, is idempotent, and leaves the user's lines alone. This covers docket and every dispatch repo.
- It then runs `clear_checks` with apply, looking up only files at least 14 days old, so it's cheap. A failure is printed and never fails the sync.
- Four new sync-main tests; 39 OK across the two modules.
- **Dry runs today:** skills 0 of 331 and docket 0 of 674 would clear, since no file is 14 days old yet.

## Standards and risk
- The broad `except` is deliberate, because housekeeping must not fail a merge sync. It runs only when records are managed, never on `--dry-run`.
- Stage logs stay in git, and history is untouched.
- Docket's `gate_carry.rs` should also exclude `gates.json`. It's harmless now that the file is ignored; passed to docket's coordinator.

Result: pass.
