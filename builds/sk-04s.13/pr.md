## Summary

At merge, a project's own steps follow the stricter of the build's saved copy and the project's current settings (sk-04s.13, docket spec decision 38). A step added after launch runs too. A step changed or removed after launch keeps the saved version.

```
closeout.py
  custom_steps() → has_saved_steps() + saved_steps() + read_steps()
+ current_steps(): docket settings show --json v1 custom_steps; any failure → warn, []
  run_custom_steps(point): saved steps, then current steps whose names aren't saved; returns whether any ran
  execute(): a step effect that ran nothing drops out; no saved record → both step effects dropped after check_*
closeout.md  one sentence on order and fallback
```

## Evidence

- Fake-docket CLI tests (20 step tests) cover a step added after launch, a changed command, a removed step, ordering, both points, an empty saved list, and builds with no saved record or no settings. Docket failure, an unknown command, bad JSON, another version, unreadable settings and a bad list or entry all fall back to the saved steps with a warning.
- Read-only probe of the installed docket's `settings show --json` v1 shape.
- All eight repo gates pass (`builds/sk-04s.13/gates.json`).

## Merge Danger

**Door:** two-way. Unreadable current settings change nothing.

**Blast Radius:** publish and install for builds whose launch saved project steps: one extra `docket settings show` per point, with a 10 s timeout. Builds without a saved record, and projects without steps, run exactly as before.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
