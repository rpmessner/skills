# sk-xr6.108 report

## What changed (commit aace958a, branch fix/sk-xr6.108-gh-burst-retry)
- `closeout.py`: new `gh_retry` wraps both gh paths (`output` and `submit`). `gh_rate_limit` classifies a refusal as `burst` or `quota`. `burst_delay` picks the wait: 30/60/120/240 s, total capped at 600 s, `Retry-After` honoured, and `x-ratelimit-reset` honoured when quota remains and the reset is within the budget. `SLEEP` is injectable, and `CLOSEOUT_GH_SLEEP_SCALE=0` skips real waiting in child processes.
- Retried: secondary limit, and a bare "API rate limit exceeded" with no quota signal. That bare message is what the GraphQL burst looks like, with 3,700 calls left.
- Still refuses at once, with the reset time: `X-RateLimit-Remaining: 0`, "primary rate limit", or a stated "rate limit resets at".
- After the bound, the refusal and rerun command are unchanged.
- The merge is never retried: closeout runs no `gh pr merge`, and `gh_retry` only touches `gh` calls it wraps. Docket is untouched.
- `closeout.md` step 6 rate-limit line updated.
- `test_closeout.py`: the fake gh gains `GH_FAILS` and `GH_FAILS_FILE` (fail N times, then succeed). New tests: publish `pull_request` and `pr create` recover after failures. `approved` recovers after 2 failures. A permanent burst refuses after 5 calls with today's message. Delay table and `Retry-After`. Quota refuses at once. The sleep hook receives [30, 60]. Two older tests changed from "refuses immediately" to "refuses after the bound", e.g. secondary with `Retry-After: 90` now makes 5 `pr create` calls.

## Evidence
- Focused rate-limit tests: 10 OK.
- Full dispatch suite: 1305 tests OK.
- All 8 brief gates, recorded at HEAD aace958a via `closeout.py gate sk-xr6.108 --gate ...` in the order listed under Done when, with `--gate-timeout 5400`: "gates fix/sk-xr6.108-gh-burst-retry: ok".

## Review (self, no subagents)
- Standards: the helper is one shared function, with no new abstraction beyond `gh_retry`. No cleanup outside scope.
- Spec: every item in the brief is met.
- Risk: `submit` rechecks stops under the checkout lock on every attempt, and the lock is released while sleeping. Worst case a close-out step waits about 10 minutes more, as the ticket accepts. Non-gh commands (git push) never retry.
- Unverified: the red-first step wasn't done separately; tests and implementation were written together and the tests were run green. Nothing was run against the real GitHub.

## Remaining
None. Test terminal t83x has ended (the gate run).
