# sk-vew: Declare Docket consumer contract v2

Commit `71a7eab6` on `feat/sk-vew-contract-v2`. `docket_contract.py` now requires v2 before declaring it. No dispatch caller changed. With v1 on `PATH`, the checker refuses to declare and leaves an existing declaration untouched; `link.py --apply` still installs the links before reporting that refusal.

Verified: the new declaration test failed on v2 before the bump. Afterward, 10 contract tests and 4 link tests passed on Python 3.9, plus the focused launch design test. `scripts/check.py`, `git diff --check` and `docket check` passed (docket reported 64 existing ticket warnings).

Built docket `474c86be` from `origin/main` in scratch. V2 retains the v1 pickup values, field groups and command flags. Compared real v1/v2 outputs for queue reads, pull and design verdicts, `check`, unknown commands and other refusals. The slot-withdraw probe with a Herdr fixture preserved the exact diagnostic and exit. No breaking change found in the dispatch readers checked. `link.py --apply` with a temporary HOME wrote v2, and docket's install preflight then listed only `guard-hook` as behind.

After merge, from the skills main checkout, run `PATH=/var/tmp/sk-vew-docket.1qkhWt/src/target/debug:$PATH python3 skills/dispatch/scripts/docket_contract.py declare`. That uses the verified candidate without installing it and writes the launcher declaration from the main checkout. No live declaration or install was done. Shared caller, typed refusals, and the future `paused` pickup were left out of this build.
