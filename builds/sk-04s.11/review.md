# Review: sk-04s.11 at 0a36b8dc (base 06ffe736)

## Spec
- **Critical: the wrong record was changed, and the merge invariant broke.** The ticket's "trial record" is the try-it record, the stage log's try-it entry and its head, which `reviewed_head` (closeout.py ~1286, stages review and try-it) and `review_covers_start` walk. It is not the gate receipt. This branch changes `gate_record`, `merge`, `write_documents` and `gates` so that a passing `gates.json` carries across a clean base merge that changes non-tried files. That merges new main commits with the branch untested: it violates verify-merge-approval's `ExactGates` ("a pass from before main moved is merged into the new main untested") and the house rule that a moved main needs a regate. It also drops `require(record['tip'] == head)` before the walk. `gate_record` is one of verify-merge-approval's trigger functions, and its model wasn't updated. The check passing only shows that the model doesn't see this code path.
- Fix: revert every gate receipt change (`gate_record`, `merge`, `write_documents`, the `tried` field in `gates`). Put the tried-paths rule where the try-it record is checked: a try-it recorded at head T still counts at the publish head when every commit between them is a change-documents commit, or a clean base merge that leaves the paths the build changed (against base at T) untouched. The `record_walk` refactor and `changed_paths` are fine to keep for that.

## Standards
- The `record_walk` extraction is good and reuses one definition of documents commits and clean merges.

## Risk
- As written, the branch would let untested combinations merge. Don't publish it.

Verdict: send back (Critical).
