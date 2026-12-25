## Summary

When the coordinator takes back a ticket that foreman's runner held, `recovery.md` now says to log a recovery event in the build record as well as releasing the docket hold. On 2026-12-25 the coordinator released three runner holds without the event. Foreman then reported sk-gmv.4's move to review as a disagreement (sk-ji4), the second coordinator-caused one that day.

```diff
 dispatch/recovery.md
+ **Taking back from the runner:** docket release <ticket>, then
+   loop_record.py event <ticket> recovery --outcome resume --resume-at <stage> …
+   (a release alone leaves the record held)
```

Tickets: sk-xr6.107

## Evidence

- **Gate:** `python3 scripts/check.py` passes.

## Merge Danger

**Door:** two-way

**Blast Radius:** coordinator guidance only.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
