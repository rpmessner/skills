# Review: sk-zss.7 at 441b21c

## Standards
- A small change in `closeout.py`: a `MERGE_NOTICE_TITLES` map next to `TYPED_REASONS`, a `merges_on_rule(a)` helper, and the reason passed through to `file_merge_notice`. The tests follow the existing retire and publish fixtures.

## Spec
- The notice title follows the verdict: prototyping is "Merged by the prototyping rule", personal is unchanged.
- Dedupe matches author, ticket and evidence URL, so a notice filed under the old title isn't posted again. A new test covers this.
- A no-review publish prints "The pull request merges on the project's rule instead." and logs "pull request open; the project's rule merges it". The review route is unchanged (`test_quiet_steps` exact output).

## Risk
- `MERGE_NOTICE_TITLES[reason]` can't raise: the receipt is checked against `TYPED_REASONS` first, which has the same two keys.
- The stage reason text changes only on the no-review route. Stage moves are unchanged, and the stage-log check and mutants pass.

Result: pass.
