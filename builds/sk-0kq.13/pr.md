## Summary

`scripts/check.py` now catches a bad `x-house.fallback` list in a runner worker's `worker.md` when it's committed, instead of when foreman's runner first needs the fallback, which is exactly when Claude Code is limited (sk-0kq.13).

```
scripts/check_factory.py
+ KNOWN_AGY_MODELS   the one set of agy model names (from `agy models`, 24 names)
+ agy_entry_problem  non-agy entry or unknown model → reason
+ _check_worker_fallbacks  empty/non-list → error; each bad entry → error naming file and entry
launch.py  valid_agy_spec → check_factory.valid_agy_spec (same set at launch time)
```

## Evidence

- Check tests on temp worker files:
  - an empty list fails;
  - `codex:gpt-6-luna` fails as a non-agy entry;
  - `agy:gemini-4-neno-medium` fails as an unknown model;
  - known models pass.
- The real worker files pass: `factory: 11 stages, 9 workers, 0 errors`.
- All eight repo gates pass at 8f610bc9 (`builds/sk-0kq.13/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** `check.py` for this repo, plus each runner worker launch. An agy model missing from the set is refused at launch and at commit, until someone adds it to `KNOWN_AGY_MODELS`. A bad worker fallback makes `model_fallback.house()` raise for all dispatch, but check.py already refuses to commit one.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
