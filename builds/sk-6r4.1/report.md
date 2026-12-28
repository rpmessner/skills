# sk-6r4.1 — Combined merge queue

Commit: `2479c2767c6bbbde88a8e1d26e72fc2466ec8d0e` on `feat/sk-6r4.1-combined-queue`. Reviewed against `c584dd9c7cc887d00987d4f1a86e8efc8c7351ca`. Worktree clean; nothing pushed or merged.

## What changed

- `queue --gate` builds an approval-ordered trial batch and runs each distinct recorded check once on the combined tree. On failure it splits the batch, reuses checked prefixes, and keeps a checked set of survivors. It skips Git conflicts without running their checks. The existing ticket note names the returned PR, head and log; initiative coordinators still get notified.
- A local record holds pinned heads, approvals, gate plans and expected prefix trees. The script offers one standalone merge command at a time; it never invokes `gh pr merge`. After each coordinator merge, `queue --next` checks the remote merge identity, both parents and exact prefix tree, revalidates remaining approvals and gate plans, and refreshes the base before offering another command. It clears the record only after checking the final tree.
- Added the handoff transition table and model coverage. No changes to approval policy, `approved`, regate, stage logging, or the check commands.

## Evidence

- Failing first: `test_queue_runs_each_distinct_gate_once_on_the_combined_tree` ran zero of the two expected checks successfully under the old cumulative queue. The handoff test then failed because the queue printed all three commands at once. Both pass with the new flow.
- Focused CLI tests use a fake forge and a bare Git origin. They cover the three-merge handoff, gate deduplication on the combined tree, isolating a breaker in at most four probes in the fixture, excluding a conflicting PR, base movement during gates, changed approvals and gate plans, refusal after an unrelated same-tree base move, and refusal when the final merge has a different tree.
- Full merge-approval model: no rule breaks; `CheckedQueue` exercised 40 scenarios, with exactly the two valid continuations accepted. All four new queue mutations were caught: wrong tree, wrong first parent, changed approval timestamp, and late base movement. The separate full merge-approval mutation run was stopped during the legacy mutants; the four new mutants were then run explicitly. The listed factory mutation gate ran in full.
- `docket check` returned valid, with existing backlog warnings. `git diff --check` passed against the brief's base.

## Review notes

- **Standards:** No open Critical or Important findings. The handoff table owns save, offer and clear decisions; its transition matrix and diagram are checked together. An explicit new gate run invalidates the old handoff before rediscovery, including on discovery failure.
- **Spec:** No open Critical or Important findings. Each checklist item has CLI or model coverage. The queue preserves approval order and the standalone merge guard. The sibling's regate lines were left alone.
- **Risk:** No open Critical or Important findings within the approved design. Real Git fixture merges and mutation tests prove that the next command depends on the previous checked prefix. GitHub does not offer an expected-base pin: a race after the final read but before a standalone merge can be detected on `--next`, not prevented or undone by the queue. No live GitHub PR was merged to test this build.

No implementation work remains. Scratch terminals: preflight `t9wx` (stopped), final gate `t9x4` (exited 0). No child agent sessions.

## Final gate

All eight commands exited 0 at the commit above, in order. Receipt: `~/dev/utils/skills/builds/sk-6r4.1/gates.json`.

```sh
cd ~/dev/utils/skills
TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-6r4.1 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

```text
check_gate sk-6r4.1: ok
gates feat/sk-6r4.1-combined-queue: ok
```
