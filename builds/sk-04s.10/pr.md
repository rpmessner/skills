## Summary

When review was skipped because a change didn't look risky, close-out asks docket again once the pull request exists. If docket now finds it risky, the build goes back to review, and merge is refused until review is recorded at that head (sk-04s.10). This must land before any project follows settings (docket-n0r.10).

```
launch.py   + review_applies_at_pull(ticket, url): docket repo rules <t> --pull <url> --json
              any failure, bad JSON, unknown version, missing/duplicate row → applies (fail closed)
closeout.py + review_due_at_pull: stage log has a risky review skip AND no review at head → ask docket
  publish (post_pull_request): due → launch.py review-start (publish -> review), stop; PR open, not ready
  approved (require_approval):  due at pinned head → refuse "review must run before Approve"
verify-merge-approval: model the recheck; 2 new mutants
```

## Evidence

- Tests with a fake docket:
  - risky at the pull → back to review;
  - not risky → publish goes on;
  - docket failing, unreadable or answering an unknown version → back to review;
  - a review recorded at head → publish;
  - a `never` skip → docket isn't asked;
  - `approved` refuses, then accepts after review.
- verify-merge-approval: check passes, mutants 37 caught, 0 missed. The two new ones drop the recheck from `approved` and from `require_approval`.
- All eight repo gates pass at 366c4146 (`builds/sk-04s.10/gates.json`).
- Follow-up filed: `stage_rules` doesn't check docket's answer version. The dotfiles coordinator was told that its merge-approval hook doesn't recheck a risky skip.

## Merge Danger

**Door:** two-way. Only builds with a risky review skip in their stage log take the new path, and no project follows settings yet.

**Blast Radius:** `closeout.py publish` and `approved` for builds with a risky review skip, in every repo. Each recheck adds one docket call, and every failure sends the build to review.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
