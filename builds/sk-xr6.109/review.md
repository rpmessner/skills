# Review: sk-xr6.109 (coordinator self build)

## Spec
- `closeout.md` step 6 gains **Merge order**:
  1. already gated on the current main;
  2. cheap docs regates;
  3. among heavy runs, the most unblocking, counting other repos' tickets;
  4. approved merges before publishes awaiting Approve;
  5. then arrival.

  A peer coordinator's reorder instruction wins. **Early regate** already referred to "your merge order", and now that order is defined.
- Replaying 2026-12-25 under the rule puts PR 382's regate and sk-04s.2's publish, which unblock docket-n0r.3 and with it n0r.4 to .10, ahead of PR 386 and PR 383.

## Standards and risk
- One bullet. `check.py` passes.

Result: pass.
