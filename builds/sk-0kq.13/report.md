# sk-0kq.13 report: check worker x-house.fallback at commit time

Branch: `feat/sk-0kq.13-fallback-check`. Commit: `8f610bc9`. Base: `a30f996b`.

## What changed

- `scripts/check_factory.py`
  - `KNOWN_AGY_MODELS`: the one set of agy model names. Seeded from `agy models` on this host (24 names). A comment says to update it when agy adds or renames a model.
  - `agy_entry_problem(entry)`: returns a reason string or None. Rejects non-`agy:` entries and `agy:` entries whose model is not in the set.
  - `valid_agy_spec(entry)`: `agy_entry_problem(entry) is None`.
  - `_check_worker_fallbacks`: runs in `inspect_factory` for every `factory/workers/*/worker.md` that has `x-house.fallback`. An empty or non-list value fails by name. Each bad entry fails with the file and entry named.
- `scripts/test_check_factory.py`: tests at the public check with temp worker files. Covered: empty list fails, non-agy entry fails (`codex:gpt-6-luna`), misspelled model fails (`agy:gemini-4-neno-medium`), known models pass, and the set includes both sk-0kq.14 builder fallbacks (`agy:gemini-4-neon-medium`, `agy:claude-sonnet-5-5-medium`).
- `skills/dispatch/scripts/launch.py`: `valid_agy_spec` now delegates to `check_factory.valid_agy_spec`, loaded by path the same way `model_fallback.py` loads it.
- No change to worker files, `factory.yaml`, or `model_fallback.py`. The real worker fallbacks all pass.

## Set-sharing choice

Option (A) from the coordinator: `KNOWN_AGY_MODELS` lives in `scripts/check_factory.py`, and launch.py imports the checker by path. I did not add a new shared file, because that was outside the allowed file list. Launch and the commit-time check read the same set, so they cannot drift.

## Tradeoffs to know about

- Launch is stricter now. An `agy:` entry not in the set is refused at launch, where before it only had to pass `fallback.valid`. A newly added real agy model fails at launch until the set is updated.
- A null `fallback:` value is now flagged by the check. Launch treats None as absent, so the check is stricter than launch here.
- `model_fallback.house()` calls `check_factory.check_factory`, so a bad worker fallback now makes `house()` raise for all dispatch, not just that worker. This is intended, but it is a wider blast radius.
- sk-0kq.14 (t895) must add `agy:gemini-4-neon-medium` and `agy:claude-sonnet-5-5-medium` to the fallback list. Both are already in the set.

## Evidence

- Unit tests: `python3 -m unittest discover -s scripts -p 'test_check_factory.py'`: 48 tests, OK.
- `python3 scripts/check_factory.py`: "factory: 11 stages, 9 workers, 0 errors".
- `python3 scripts/check.py`: rc 0, "63 skills ... 0 errors".
- Gates: `closeout.py gate sk-0kq.13 --gate-timeout 5400` with the eight brief commands, run from the main checkout root, at HEAD `8f610bc9`. Result: `check_gate sk-0kq.13: ok`, `gates feat/sk-0kq.13-fallback-check: ok`, exit 0.
- First attempt was run from the worktree and refused with "run at the root of the main checkout". No gate ran in that attempt.

## Review

- Standards: the change follows the house checker pattern (plain functions, errors as `factory: ...` strings, no new dependencies). The set has one comment and one owner. No cruft added.
- Spec: all four required cases are covered by tests and the real files pass. The set-sharing choice matches the coordinator's answer (A).
- Risk (shared config and public API): `valid_agy_spec` in launch.py now re-executes `check_factory.py` on each call. It is cheap, but it could be cached if it shows up in dispatch timing. Not changed here.
- Critical or Important findings: none outstanding.
