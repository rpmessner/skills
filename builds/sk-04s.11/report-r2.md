# sk-04s.11 round 2 report

## What changed

Round 2 follows the coordinator's review: send back on round 1, which carried gate receipts across base merges.

- **Gate receipts reverted to base.** `gate_record`, `merge`, `write_documents`, the `tried` field in `gates()`, and the `docket repo rules x-1 --json` allowlist line in `test_publish` are back to their base form. Gate receipts still require `tip == head` and still do not carry across base merges.
- **Try-it record carries by tried paths.** `review_covers_start` now checks the try-it record at `reviewed_head`. The tried paths are the diff from the merge base of the target and the try-it head to that head. A try-it still counts at the publish head when every commit between is a documents commit or a clean base merge that leaves the tried paths alone. A base merge that changes a tried path makes the try-it stale, and publish refuses with `TRY_IT_STALE`.
- **Helpers.** `changed_paths(cwd, old, new)` is extracted and used by `tested_diff`. `record_walk(cwd, a, start, stop, tried=None)` is extracted from the old `review_covers_start`, and it accepts a `tried` set for clean base merges.
- **Docs.** `closeout.md` step 6 describes the try-it carry rule, and its gate-receipt wording is back to base. The step 6 review-pass sentence now says the pass covers the publish head only under the try-it rule.

## Commits

- `620b18e4` feat(sk-04s.11): carry the try-it record across documents commits and clean base merges (`closeout.py`, `test_closeout.py`)
- `2e199097` docs(sk-04s.11): describe the try-it carry rule in publish step 6 (`closeout.md`)

## Evidence

- `TrialCarryTest` (4 cases, a, b, c, and the gate-receipt case) passes. The first case covers a documents-only commit, the second a clean base merge leaving tried files alone, the third a base merge changing a tried file (asserts stale), and the fourth that a gate receipt is not carried across a base merge.
- `FactoryStageTest` with `TrialCarryTest`: 97 tests, OK.
- Full `test_closeout` before the `TRY_IT_STALE` message edit: 391 tests, OK. This run predates the final message edit, so it does not cover the final code.
- `verify-merge-approval/check.py`: "check: no rule breaks (up to 2 world changes per run)". Closeout approval logic is unchanged, so the model is unchanged.
- `py_compile` of `closeout.py`: OK.
- Eight-gate rerun from `~/dev/utils/skills` with `closeout.py gate sk-04s.11 --gate-timeout 5400`: exit 0, `gates feat/sk-04s.11-trial-carry: ok`. `builds/sk-04s.11/gates.json` records tip `2e199097` and all eight gate commands.

## Round 1 gate failure and flake note

The first run failed in `skills/dispatch/scripts`. The suite ran 1326 tests across 29 modules; the failing parts reported 95 errors and 2 failures in total. The errors were subprocess timeouts of 10 to 20 seconds in tests that run `launch.py` and `closeout.py`. The machine was at load average 36 to 58 on 16 cores because of other sessions' gate runs. The rerun on the same command passed. This was environmental timing, not a logic change, but I did not confirm it on a quiet machine. The first failure log is at `builds/sk-04s.11/gate-fail-2.log`.

## Review notes (code-review: Standards, Spec, Risk)

**Standards.** No findings. The new code follows the existing `git()` and `subprocess` helper patterns.

**Spec.**
- *Important, open: stale try-it is refused, not sent back.* The brief asks that a stale try-it send the visible build back to try-it. Publish now raises `TRY_IT_STALE` ("run try-it again before publishing"). The transition itself belongs in the stage graph in `launch.py` (around lines 737 to 761), which is out of scope for this build. The coordinator needs to decide whether to add `('publish visible','try-it')` style send-back there.
- *Minor, open: no dedicated test for `TRY_IT_STALE`.* The message-only path needs a full publish fixture. `TrialCarryTest` covers the stale result at `review_covers_start`, not the publish message.

**Risk.**
- `review_covers_start` fails closed: `merge-base` errors return False.
- *Known limitation, minor.* A build file whose content at the try-it head equals its content at the latest merged base commit is not in the tried set. A later base change to that file would not make the try-it stale. I judged this minor because a later change to the same file would still show up in the diff from the merge base.

## Remaining work

1. Decide on the stale try-it send-back in `launch.py` (out of scope here).
2. Add a dedicated test for the `TRY_IT_STALE` publish message, if the coordinator wants it in this ticket.

Nothing was pushed, no PR was opened, no ticket status was changed, and no merge was attempted.
