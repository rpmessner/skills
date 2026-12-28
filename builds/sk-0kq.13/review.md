# Review: sk-0kq.13 at 8f610bc9 (base a30f996b)

## Spec
- check_factory validates every worker's `x-house.fallback`. An empty list, a non-agy entry or an unknown model fails, naming the file and entry. The real files pass. One `KNOWN_AGY_MODELS` set (from `agy models` on this host) is read by both the check and launch.py's `valid_agy_spec`, as answered. Both sk-0kq.14 models are in it.

## Standards
- Follows the checker's plain-function, error-string pattern. Loading check_factory by path matches how model_fallback loads it.

## Risk
- Launch is stricter: an unknown agy model is refused. That's the intent, and the set's comment says how to add one.
- sk-ax0.12 is moving `valid_agy_spec` into the harness package. Whichever merges second carries the delegation across; noted for that merge.

Verdict: pass.
