## Summary

A project with "visual changes can skip review" on, and review set to never or risky-only, no longer makes a visible change wait for review. The build goes straight to the trial, and the trial and its recording still run before publish. The skip is logged as `skipped` by settings, never as a passed review (sk-04s.8).

```
factory.yaml
  design/build → try-it   (new edge: visible change, review skipped by settings)
  x-runner, building on reported:
    [review_in_effect, review_required_or_visible] → reviewing     (guard added)
    review_not_required_and_non_visible            → writing_pr    (unchanged)
  + [review_skipped, visible, try_it_applies]       → trying

launch.py   FACTORY_STEPS ('publish visible', 'build', 'skip review') → try-it, publish
closeout.py publish_skips_review: visible changes skip only on docket's review applies=false (never|risky)
```

Docket folds the switch into its answer: review `applies` is false for a visible change only when `visual_skips_review` is on (docket-core `rules.rs:628`). Close-out reads `docket repo rules <ticket> --json` and fails closed: if docket can't answer, review runs.

## Evidence

- Tests with a fake docket: the switch on with review never → a visible build logs `skipped` review and goes through try-it to publish. Review applying → review stays. Docket failing (6 shapes in `StageRulesFailClosedTest`) → review stays. `ReviewTryItGuardRowsTest` pins both building rows.
- verify-factory-stage-log: NoFaults 918 states, OneFault 3456, no rule breaks. Mutants all caught, including dropping the build → try-it edge and the new FACTORY_STEPS row.
- All eight repo gates pass at ef4e0153 (`builds/sk-04s.8/gates.json`).

## Merge Danger

**Door:** two-way for skills; a foreman pin bump at merge. Projects not on settings, and visible changes without the switch, take today's path.

**Blast Radius:** `factory/factory.yaml` (a foreman protected path). Foreman must code `review_in_effect`, `review_skipped` and `try_it_applies` and rebuild its runner, with the guard list sent before merge. sk-04s.9 adds the matching `[review_skipped, visible, try_it_skipped]` row and `try_it_skipped`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
