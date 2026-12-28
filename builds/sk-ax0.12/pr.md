## Summary

Harness code (Pi, agy, Claude Code and Codex launch, model checks, session lookup) and model fallback move out of `launch.py` into a `harness` package. No behaviour changes; launch.py keeps its command line, stages and loop code (sk-ax0.12, audit row 6).

```
skills/dispatch/scripts/
  harness/__init__.py
  harness/model_fallback.py   ← git mv (100% rename; relative paths adjusted after)
+ harness/runtime.py          723 lines extracted from launch.py
  launch.py                   −708: imports harness.runtime; keeps claude_session_id for closeout's runpy lookup
  go-state.py, recheck.py, loop_record.py: import from harness/
  tests: same tests, new import paths; test_hc_calls also scans harness/*.py
```

## Evidence

- The 30 moved functions have the same AST as before the move.
- `launch.py model show` prints the same as on main. `recheck.py --help` runs. All four importers load one fallback module.
- The hc call contract finds the same calls as on main.
- The first full gate caught closeout.py's string lookup of `claude_session_id` in the launch namespace (73 failures). That name was restored.
- All eight repo gates pass at 64eb5248 (`builds/sk-ax0.12/gates.json`).

## Merge Danger

**Door:** two-way; a pure move.

**Blast Radius:** every launch, fallback and worker start in every repo. Foreman calls launch.py by path, and its command line is unchanged. No code outside skills imports model_fallback. Builds that edit launch.py near the moved code (sk-0kq.13, sk-0kq.14, the sk-04s builds, sk-xr6.117) merge first, and their changes are carried into `harness/runtime.py` when this publishes.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
