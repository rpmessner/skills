# Review: sk-6r4.1 at 2479c276

## Standards
- No Critical or Important findings. The handoff is a declared table (`merge_queue.HANDOFF`) with a pure step, which follows state-machine-skeleton. The record is strictly validated on load. A lock refuses a second queue run.
- Minor: `queue_gate` calls `queue_approval` for rejected candidates too. A changed approval on a PR that is being sent back anyway aborts the whole queue run instead of only skipping it. That's safe, just stricter than it needs to be.
- Minor: a candidate that conflicts only because of an earlier candidate later rejected for failing checks stays rejected in that run. That's conservative: it comes back on the next `queue --gate`.

## Spec
- Each checklist item holds:
  - One trial tree runs the union of recorded commands once, with duplicates removed. On failure a binary split reuses failed prefixes and checks that the accepted prefix trees stay identical across probes.
  - A conflicting candidate is aborted, logged and left out.
  - `queue --next` requires GitHub's merge commit to equal the new remote main, its parents to be exactly the recorded tip and the pinned head, and its tree to equal the checked prefix tree. Otherwise it stops.
  - After gates, and before each offer, it rechecks the base, every remaining approval timestamp and gate plan, stops and the build branch. Any change stops it and nothing more is offered.
  - The verify-merge-approval model gains `CheckedQueue` with four caught mutants.
- The script never runs `gh pr merge`. It prints one pinned command at a time, which the coordinator runs alone through the merge guard, as agreed in the design answer.

## Risk
- GitHub pins the head, not the base. A merge landing between `--next`'s read and the coordinator's command is caught on the next `--next`, not prevented. That's documented in closeout.md step 3. The tree check relies on GitHub's merge producing the same tree as the local `git merge --no-ff`. A mismatch stops it rather than passing. `item.gate` comes from `require_gates`, so after sk-6r4.2 merges, a docs-only receipt supplies its full plan to the union. The two branches edit different `closeout.py` regions; whichever merges second needs a clean merge and a regate.

Verdict: pass.
