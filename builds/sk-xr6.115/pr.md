## Summary

test_closeout's two go-state runs set `GO_STATE_TMP_WARN_FRACTION=2`, as test_go_state has since sk-xr6.113, so a full /tmp on the test machine can't fail them (sk-xr6.115).

```
test_closeout.py
  unreported():  env = dict(self.env, ..., GO_STATE_TMP_WARN_FRACTION='2')
  publish gate:  self.env.update(..., GO_STATE_TMP_WARN_FRACTION='2')
```

## Evidence

- On 2026-12-26 sk-xr6.114's first gate run failed `test_review_survives_failed_push_until_next_round` (`0 != 4`) while a docket trial held /tmp at 72%.
- With `GO_STATE_TMP_WARN_FRACTION=0` exported: before the change that test fails `0 != 4`; after it, both tests pass.
- All eight repo gates pass at 33d87204 (`builds/sk-xr6.115/gates.json`).

## Merge Danger

**Door:** two-way; tests only.

**Blast Radius:** two tests in test_closeout.py. go-state.py is unchanged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
