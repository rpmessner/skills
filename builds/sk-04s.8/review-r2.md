# Review r2: sk-04s.8 at ef4e0153

## Standards
- The guard definitions are documented once in the x-runner header. A new test pins both building rows. No findings.

## Spec
- The names match sk-04s.9's (`review_in_effect`, `review_skipped`, `try_it_applies`), and `review_required_or_visible` is no longer renamed. Building on `reported` has three disjoint rows: [review_in_effect, review_required_or_visible] → reviewing; review_not_required_and_non_visible → writing_pr; [review_skipped, visible, try_it_applies] → trying. They split on visibility and on review in effect versus skipped. sk-04s.9's try-it-skipped row is left to it. No findings.

## Risk
- Factory table change: foreman needs the new guard names and a runner rebuild at merge. The coordinator sends the list to t807 before merge. The verifier models edges, and the existing build → try-it mutant still covers the new edge.

Verdict: pass. No Critical or Important findings.
