## Summary

A coordinator that no longer needs a finishing slot it asked for now takes the ask back with `docket slot withdraw`. Before, it held the ticket or let the grant lapse: a held job can come back when the hold releases, and a lapse pauses new grants. Docket added the verb in docket-nwi.53 (#595) on 2026-12-24.

```diff
 dispatch/go-queue.md, Slots
-  Never use `docket slot launch-failed` for a finishing ask you no longer need; it requeues the ask.
+  unneeded finishing ask (fix round, resume, step-up, after-pick, design round), waiting or granted but unredeemed:
+    docket slot withdraw <ticket> <job>; never launch-failed for it
+  withdraw refuses a redeemed ask: launch-failed is for a launch that cannot start; slot release frees a self build's slot
```

Tickets: sk-xr6.100

## Evidence

- The wording matches `docket slot withdraw --help` on the installed docket.
- `rg` found no other dispatch line about holding a ticket for an unneeded grant.
- **Gate:** `python3 scripts/check.py` passes.

## Merge Danger

**Door:** two-way

**Blast Radius:** coordinator guidance for unneeded finishing asks, in every dispatch repo.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
