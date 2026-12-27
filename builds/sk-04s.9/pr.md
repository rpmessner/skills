## Summary

Projects can turn the try-it trial and the design round off, or limit them to risky changes. Builds then skip those stages, and the stage log records each one as `skipped` by settings, never as passed (sk-04s.9).

```
factory.yaml (x-runner)
  launching  [visible_and_not_picked, design_applies]  → designing
+ launching  [visible_and_not_picked, design_skipped]  → building
  reviewing  verdict_pass [visible, try_it_applies]    → trying
+ reviewing  verdict_pass [visible, try_it_skipped]    → writing_pr
+ building   reported [review_skipped, visible, try_it_skipped] → writing_pr   (review and try-it both skipped)
  building   reported [review_in_effect, review_required_or_visible] → reviewing

launch.py   design_skip(): visible ticket + docket design applies=false (never|risky) → log skipped, no Design line
            FACTORY_STEPS: publish visible from review ('skip try it') and from build ('skip review and skip try it')
closeout.py try_it_skip(), publish_skips_try_it(): log skipped try-it before publish
```

Every guard reads `docket repo rules <ticket> --json` → `answer.stages[]` (`applies`, `why.setting`, `why.value`). A skip needs `applies` false and a value of `never` or `risky`. Docket's `visual only` is never a skip. If docket can't answer, the stage runs.

## Evidence

- Tests with a fake docket:
  - try-it never → close-out goes on without a trial and logs `skipped` try-it;
  - design never → no design round and no Design line, including when docket reports the ticket as `unclaimed`;
  - design applying → today's refusal;
  - a malformed answer → review and try-it run;
  - `visual only` → no skip.
- Docket's `pull check-body` never requires `## Try it` (docket coordinator, `design_review/verify.rs`), so a skipped trial doesn't fail publish.
- verify-factory-stage-log: NoFaults 910 states, OneFault 3408, no rule breaks, and every mutant is caught.
- All eight repo gates pass at b75daec1 (`builds/sk-04s.9/gates.json`).

## Merge Danger

**Door:** two-way for skills; a foreman pin bump at merge. Projects not on settings take today's path: no docket answer means every stage runs.

**Blast Radius:** `factory/factory.yaml` (a foreman protected path), launch's design step, and close-out's publish. Foreman codes `design_applies`, `design_skipped`, `try_it_skipped` and the visible review-and-try-it row, and updates `VisibleDesignFirst`, `VisibleTriedBeforePublish` and `PublishOnlyReviewedHead`. The guard list was agreed with foreman's coordinator. It shares `review_in_effect`, `review_skipped` and `try_it_applies` with sk-04s.8, so whichever merges second resolves to the same rows.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
