# Review: sk-xr6.108 at aace958

## Spec
- `gh_retry` wraps both close-out `gh` paths (`output` and `submit`). It retries only when `args[0] == 'gh'` and the refusal is a burst: a secondary limit, or a bare "API rate limit exceeded" with no quota signal, the shape seen on 2026-12-25.
- Backoff is 30/60/120/240 s, at most 600 s in all, honouring `Retry-After` and `x-ratelimit-reset` within that budget. Quota exhaustion still refuses at once with the reset time. After the bound, the refusal and rerun command are as before.
- No merge is retried: close-out doesn't run `gh pr merge`. `submit` releases the checkout lock while it sleeps.
- Tests: the fake `gh` fails N times. Covered: publish `pull_request` and `approved` recover; a permanent burst refuses after five calls; quota refuses at once. Dispatch suite: 1305 tests pass.

## Standards
- One helper. Tests were written alongside the code, not red first; accepted for a contained helper with explicit failure-count tests.

## Risk
- A close-out step can wait up to 10 more minutes.
- `CLOSEOUT_GH_SLEEP_SCALE` is a test knob that defaults to 1.

Result: pass.
