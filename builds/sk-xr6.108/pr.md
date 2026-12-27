## Summary

Close-out waits out GitHub's short-burst limit and retries, for up to 10 minutes, instead of stopping halfway and needing a coordinator to rerun it. On 2026-12-25 the burst limit refused `approved` twice and a publish's `pull_request` step five times, while the hourly quota still had over 3,700 of 5,000 calls left.

```diff
 closeout.py
+  gh_retry: wraps gh calls (output, submit); burst → wait 30/60/120/240 s, at most 600 s, honouring Retry-After
   quota exhausted (remaining 0, "primary rate limit"): refuses at once with the reset time, as before
   after the bound: today's refusal and rerun command
 closeout.md  step 6 rate-limit line
```

Tickets: sk-xr6.108

## Evidence

- A fake `gh` that fails N times shows:
  - `publish`'s `pull_request` step and `approved` both recover;
  - a permanent burst refuses after five calls with today's message;
  - a quota refusal stops at once.
- Dispatch suite: 1305 tests pass.
- **Gates:** `scripts/check.py`, the stage-log check and mutants, the merge-approval check, and the dispatch and `scripts` suites on both Pythons, all pass.

## Merge Danger

**Door:** two-way

**Blast Radius:**
- Close-out steps in every dispatch repo can wait up to 10 minutes on a burst limit.
- The merge itself is never retried: the coordinator still runs the pinned `gh pr merge` alone.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
