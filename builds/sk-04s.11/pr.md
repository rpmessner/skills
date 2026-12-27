## Summary

A visible build's try-it record now counts at the publish head across clean merges of main that leave the tried files alone, so the owner isn't asked to try the same change again after an unrelated merge. A merge from main that changes a file the build changed makes the try-it stale, and publish refuses until try-it runs again. Review records and gate receipts are unchanged (sk-04s.11).

```
closeout.py
+ changed_paths(cwd, old, new)        (extracted; tested_diff uses it)
+ record_walk(cwd, a, start, stop, tried=None)   (extracted from review_covers_start)
    clean base merge → also refuse if it changes any tried path
  review_covers_start(a, reviewed, stage): tried = paths fork..reviewed, for try-it only
  publish_skips_review: stale try-it → TRY_IT_STALE "run try-it again before publishing"
closeout.md  step 6: the try-it carry rule
```

## Evidence

- TrialCarryTest:
  - a documents-only commit keeps the try-it;
  - a clean base merge leaving the tried files alone keeps it;
  - a base merge changing a tried file makes it stale;
  - a review record still carries across a base merge that changes a build file;
  - a gate receipt isn't carried across a base merge.
- verify-merge-approval check passes; the approval logic is unchanged.
- All eight repo gates pass at 09ffca3d (`builds/sk-04s.11/gates.json`).

## Merge Danger

**Door:** two-way.

**Blast Radius:** publish for visible builds that are at try-it, in every repo. Other builds take the same path as before. A stale try-it refuses publish (fails closed), and every git error counts as stale.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
