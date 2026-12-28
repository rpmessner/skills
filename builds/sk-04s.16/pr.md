## Summary

A project's custom-step results keep every attempt, with timing per step, so docket can show retries as 'Finished in 42 s' and 'Stopped at the 5 min limit' instead of only the last run (sk-04s.16, for docket-n0r.8's picked design).

```
closeout.py run_custom_steps → builds/<t>/steps-<point>.json
  {point, steps}                      unchanged; steps = latest attempt
+ earlier_attempts: [[...], [...]]    oldest first; a new attempt per run; absent on first run
+ per step: ended, seconds, timed_out, limit_seconds   (time stays the start)
  malformed existing record → refuse, leave it intact
launch.py  docstring: close-out reads the saved steps, then adds current docket steps
```

## Evidence

- Red first: no history after two failures and a pass, no timing fields, no limit on a timeout, and a malformed history being overwritten.
- 23 focused CLI tests pass: retry history order, first-pass shape, exact timing, both step points, a legacy record kept, and existing `steps` readers.
- The shape matches what docket-n0r.8's builder agreed (notes on sk-04s.16).
- All eight repo gates pass (`builds/sk-04s.16/gates.json`).

## Merge Danger

**Door:** two-way. Every field is additive.

**Blast Radius:** custom-step result files in repos with custom steps. Readers of `{point, steps}` see the same data, and new fields are optional. A hand-edited, malformed result file now stops the step run instead of being silently overwritten. It edits `closeout.py`, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
