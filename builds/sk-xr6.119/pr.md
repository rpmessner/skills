## Summary

When two publishes push design pictures at once, the second one now rebuilds its picture commit on the new `pr-assets` tip and lands, instead of failing after its gates passed (sk-xr6.119).

```
closeout.py
+ PICTURE_PUSH_TRANSITIONS: initial --tip moved--> retry (rebuild) --pushed--> verify
                            retry --tip moved|failed--> raise; initial --failed--> raise
+ picture_push_event(): porcelain "[rejected] (fetch first)|(non-fast-forward)" for the pr-assets ref only
  push_pictures(): returns the landed pin
  design-images: prints the landed pin
  publish: re-renders the Evidence table at the landed pin, rechecks the body, then pushes the branch
+ render_picture_body() split out of prepare_pictures()
```

## Evidence

- Red test first: with a real local bare remote advanced just before the picture push, publish failed after `gates ... ok` with `(fetch first)`.
- Green, through both commands: one retry lands a pin that holds both publishers' files, and the URLs and PR body name it. A second rejection fails. A hook rejection with misleading "fetch first" text isn't retried. A failed body recheck stops the branch push and the PR.
- Mutation checks caught printing the discarded pin, a third push, retrying a hook rejection and dropping the body recheck.
- All eight repo gates pass (`builds/sk-xr6.119/gates.json`).

## Merge Danger

**Door:** two-way. One extra ordinary push at most.

**Blast Radius:** picture publishing (`publish` with pictures, `design-images`) in every repo that uses dispatch. Docket's coordinator reported the race (docket-n0r.6 and docket-n0r.7).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
