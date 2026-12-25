# Review: sk-xr6.103 at 7ebf0a8

## Standards
- Three one-line env additions, matching the modules that already isolate `XDG_STATE_HOME` and `XDG_CACHE_HOME`.

## Spec
- Red first: with `XDG_STATE_HOME` exported, `test_retire_closes_prepared_only_build` failed on "pi --list-models … exit status 1". Green after.
- Both suites pass with the variable exported and with it unset:
  - dispatch: 1294 tests across 28 modules;
  - `scripts`: 64 tests across 5 modules.
- No other module leaks.

## Risk
- Test-only. `model_fallback.py` and the real state path are untouched.

Result: pass.
