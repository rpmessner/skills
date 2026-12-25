## Summary

When the coordinator fixes a sent-back PR itself, `closeout.md` now names the stage to log: `--to review`, the factory's row for a sent-back PR. On 2026-12-25 the coordinator logged `--to correct` for sk-78y's sent-back conflict fix. That step was off the factory graph, and foreman reported it as a disagreement (sk-4p5).

```diff
 dispatch/closeout.md, Takeover
+  For a sent-back fix, log `loop_record.py stage <ticket> --to review` (the factory's sent_back row), commit the fix,
+  then `launch.py review-start`; `--to correct` is only for a fix found during review.
```

Tickets: sk-xr6.105

## Evidence

- `factory/factory.yaml` lists one row out of `awaiting_approve` for `head_changed` and `sent_back`, and it goes to `reviewing`.
- **Gate:** `python3 scripts/check.py` passes.

## Merge Danger

**Door:** two-way

**Blast Radius:** coordinator guidance only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
