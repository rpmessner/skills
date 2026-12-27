# Review: sk-04s.13 at 6d721c14 (base bc0aa6f7)

## Spec
- At each point: the saved steps, then current `docket settings show --json` steps whose names aren't saved. A same-name step keeps the saved command. A removed step still runs. This is the union from the brief.
- `saved 0` still counts as a saved record, so a step added after launch runs even when the copy had none. A loop without a saved record runs no steps and never asks docket, as before.
- Docket failing, an unknown command, bad JSON, another version, `unreadable` set, or a bad list or entry → a warning, and only the saved steps run. Publish isn't stopped.

## Standards
- No findings. One shape check (`read_steps`) serves both sides. The plan pruning moved from before the run (`without_empty_steps`) to after it, because whether a point has steps now depends on a live read. A step effect that ran nothing drops out, and `step(plan, index - 1, True)` moves to the next effect correctly. With no saved record, both step effects are dropped right after `check_publish` or `check_install`, so projects without steps see the plan they always had.

## Risk
- Publish and install now call docket once per point that has a saved record, with a 10 s timeout and fail-safe fallback. Gates include both verify checks.
- Follow-ups, not blocking: `launch.py`'s docstring saying close-out never reads docket is now stale (fix with sk-04s.16, which touches the same area). `settings show` reports `follows_settings: false`, which the reader rightly ignores.

Verdict: pass.
