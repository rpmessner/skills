# Review: sk-04s.2 (launch half) at 396ff8d

## Round 1
- Stopped correctly: docket main had `settings rule-copy` but not `settings_allowed`, and the installed binary has neither. The owner chose to split (sk-q-1d6c0056e8976868), and the close-out half is now sk-04s.6.

## Round 2
- **Launch:** `prepare` (and so `go`, including `--self`) runs `docket settings rule-copy <ticket> --json` in the main checkout and writes one `- Rule copy:` line, one of:
  - `saved` or `existing`, with the version and path;
  - `none: …; every merge needs the owner's Approve`;
  - `unavailable: …`.

  The launch never fails for this.
- **Running builds:** the next `launch.py round` asks again when the line isn't saved or existing. Docket never replaces a saved copy. A build that never rounds keeps no copy and so needs Approve, which is the safe default the ticket asks for.
- **Tests:** a fake docket covers saved, existing, none, garbage, failure and unknown command. Red first (6 failures), green after.
- The command matches docket PR 608 (`4ec87cbd`), with its fields read from `crates/docket-cli/src/settings.rs`.

## Risk
- `loop.md` gains a plain single-line field that `loop_record` ignores. The path goes through `home_relative`.
- Not live: the installed docket lacks `settings`, so real builds record `unavailable` until docket is rebuilt and installed from main.

Result: pass.
