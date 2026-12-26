# sk-04s.2 report (round 2): launch half, done

Commit `396ff8dc` on feat/sk-04s.2-rule-copy (base f911d974). Not pushed.

## What changed
- `launch.py`: new `rule_copy_note(ticket, checkout)`. `prepare` (so `go` and `prepare`, including `--self`) runs `docket settings rule-copy <ticket> --json` in the main checkout and records one `- Rule copy: …` line in `loop.md`:
  - `saved settings version N <path>` or `existing settings version N <path>`
  - `none: <reason>; every merge needs the owner's Approve` (docket's `needs: approve`)
  - `unavailable: …` for a docket without `settings` (exit 2, `error: unknown command`), another non-zero exit, a timeout, or an answer that doesn't parse. The launch never fails for this.
- Running builds (item 2): `prepare_round` asks again at the next `launch.py round` whenever the loop line isn't `saved` or `existing`, and replaces the line. Docket never replaces a saved copy, so this is safe. Chosen place: next round, no separate one-time step. A build that closes without a round keeps no copy and needs the owner's Approve. That is the safe failure under decision 38.
- `launch.md`: one "Rule copy" paragraph.
- `test_launch.py`: stub `docket settings rule-copy` (modes saved, existing, none, garbage, fail, and unset for "unknown command") plus 4 tests. They were red first (6 failures or errors), then green:
  - prepare records saved, existing and none, and runs docket in the main checkout
  - launch succeeds with no command, garbage output, or a failing command
  - round fills a missing copy
  - round leaves a `saved` line alone and makes no docket call

## Docket commands and reasons used
`docket settings rule-copy <ticket> --json`, shipped in docket PR 608 (docket-n0r.2), main commit `4ec87cbd`. JSON fields `saved`, `existing`, `source`, `settings_version`, `path`, `needs`, `reason` were read from `crates/docket-cli/src/settings.rs`. No merge reason is used: `settings_allowed` is not on docket main, and its close-out half moved to sk-04s.6. `approved`, `require_approval` and the merge-approval model are untouched.

## Not verified live
The installed `docket` has no `settings` command, and per the brief I did not rebuild or install it. The command was exercised only through the fake `docket`. In the real project today the line will read `unavailable: docket has no settings command`.

## Review
- Standards: follows the repo's launch.py style and adds no new abstraction. Never-raise matches the "never refuse the launch" rule.
- Spec: items 1 and 3 and the fake-docket tests are covered. Checklist items 2 and 4 are sk-04s.6.
- Risk (loop.md is persisted): the new line is a plain `- Key: value` field. `loop_record` ignores unknown keys, and the full suite passes. Paths are normalised with `home_relative`. The text is single-line, so a hostile docket reason can't inject lines.
- Open note: a re-prepared ticket reports `existing`, because docket keeps the first copy. That is docket's rule (never replaced), not a launch bug.

## Gates
`closeout.py gate sk-04s.2 --gate-timeout 5400` with the 8 gates in the brief's order, run as `--gate '<command>'` once each. Result: `check_gate sk-04s.2: ok` and `gates feat/sk-04s.2-rule-copy: ok`, at HEAD `396ff8dc5794b4493ee625329809c1c0e08ee51a`. Gate terminal: t856 (finished, for you to remove).
