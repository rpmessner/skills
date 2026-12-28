# sk-xr6.122 — Build report

## Changed

- `skills/dispatch/scripts/closeout.py` uses `docket slot withdraw` for superseded finishing asks when a reviewed report is published or a coordinator’s fix is published. First publish previously skipped the slot check; republish relied on a hold, which did not permanently withdraw the ask.
- Docket capacity can hide an ask while a takeover counts as a live build. On that path, publish tries withdrawal directly; only docket’s specific “no matching finishing slot ask” refusal is treated as absent. An already-published same-head retry leaves a still-needed ask alone. An interrupted publish still withdraws on retry if its head was pushed but not recorded as published.
- `skills/dispatch/closeout.md` points coordinators to the existing withdrawal procedure immediately after takeover, before they start the fix. There are no changes to grant expiry, docket, or the factory.

## Evidence

- **Red:** In `skills/dispatch/scripts`, `python3 -m unittest test_closeout.FactoryStageTest.test_first_publish_withdraws_the_waiting_round_after_review_passes test_closeout.FactoryStageTest.test_first_publish_withdraws_the_waiting_round_after_a_takeover_fix test_closeout.CloseoutTest.test_republish_drops_waiting_tip_merge_round` failed on all three stale asks after correcting the fake (a hold no longer deletes the underlying ask). The takeover test also went red with the publish fix in place but without direct withdrawal: the pending `fix_round` reappeared when the fake stopped hiding it.
- **Green:** Focused CLI run: 8 tests, `OK`, in 81.391s (`t9nr`). Covered first publish after review, takeover with hidden capacity, retry after withdrawal refusal, republish of a waiting ask and of an unused grant, a still-needed same-head round, an unrelated ticket’s ask, and a fresh round after withdrawal. Positive cases check empty `waiting` and `granted` queues or removal of the unused grant. `docket check` returned `valid: true`, with unrelated existing ticket warnings. Worktree is clean.

## Review findings

- **Standards — Ready.** Scoped to existing close-out logic and CLI tests; no launch refactor or changes to factory transitions. No Critical or Important findings. Declined unrelated cleanup.
- **Spec — Ready.** Both publication paths remove the stale ask, and the same-head live fix-round ask remains. No Critical or Important findings. Grant expiry and UI were outside scope.
- **Risk — Ready.** The load-bearing check is that cleanup distinguishes superseded work from a round still needed at the already published head; the focused CLI suite exercises both (proof level 4, fake docket/forge). It also exercises same-head recovery after a failed withdrawal and keeps the existing PR hold/release behavior. The hidden-takeover fallback depends on docket’s current exact no-match diagnostic; any other refusal fails close-out rather than being swallowed. No real production slot was queued, redeemed, or withdrawn for testing.

## Commit and final gates

Commit and passing HEAD: `b91c568acc0e113b604925e2c289999463b3e1f7`; tested against the brief’s base `6b5573010ea6ad95f593b0728f5d4c1ac856bb65` (`local_tracking_ref`).

From `~/dev/utils/skills`, in Herdr terminal `t9nt`, ran:

```sh
env TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.122 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Output: `check_gate sk-xr6.122: ok` and `gates fix/sk-xr6.122-stale-ask: ok`. Herdr exited 0; `~/dev/utils/skills/builds/sk-xr6.122/gates.json` records all eight exits as 0, in order, at the HEAD above.

No remaining build work or browser checks. No child agents started. Focused test terminals `t9n7`, `t9nb`, and `t9nr`, and final gate terminal `t9nt`, have all exited. Publication is with the coordinator.
