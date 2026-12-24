# sk-xr6.91 — Drop superseded finishing slot asks

Commit: `11df5fc1ca222843c7daec8c403402033eac2426` on `fix/sk-xr6.91-drop-stale-ask`, reviewed against `6bf2d4296d6d7597ceab3854a832d8de1e998051`. Clean worktree; not pushed.

## What changed

`closeout.py publish` uses Git’s push result to tell a fast-forward update from a same-head publish. When it advances an open PR, it checks Docket capacity for that build’s waiting or granted `fix_round`, `resume`, `step_up`, and `after_pick` asks. It drops them by holding the tickets on the PR and logs why. It does not call `slot launch-failed`. Other asks are left alone, including asks still needed when a publish does not move the head. The hold command is isolated for replacement by `docket-nwi.53`.

`launch.py` releases only this PR hold when starting a later round, before reading capacity and asking for a slot. Retirement after a verified merge uses the existing PR hold release. Updated `skills/dispatch/go-queue.md` and `skills/dispatch/closeout.md`.

## Evidence

The CLI regression for a waiting fix round failed on the base behaviour: `the waiting fix round survived the republish`. The later-round test first failed with `x-1 is held`, and the same-head test first failed because the ordinary review hold dropped the still-wanted ask. All three passed after the changes. The focused run also passed for a granted fix round (including retirement after merge) and for an unrelated ticket’s ask: `Ran 5 tests ... OK`. The tests ran real Git operations against a temporary bare remote and fake Docket, GitHub and Herdr commands.

## Review notes

- **Standards:** No remaining findings. The hold uses the existing factory event and checkout lock. Logging runs after the checkout lock is released. No changes to sibling fallback, resume or design-images paths. Docket contract reads are limited to `waiting` and `granted` rows’ `ticket` and `job`.
- **Spec:** No remaining findings in the brief’s scope. Fixed the two additional cases found at the CLI seam: a later round refused on this hold, and a same-head publish’s ordinary review hold dropped a wanted ask. The broader ticket mentions other ways to supersede an ask; this build follows the brief’s trigger, `publish` moving an open PR head.
- **Risk:** The key guard is that a push must advance the PR branch and the ask must belong to that build and be a finishing job. CLI tests verify the moved and same-head cases and the unrelated-ticket case. The hold and push are separate operations: if publication is interrupted or refuses after the branch push but before the Docket hold, a same-head retry does not infer that an outstanding ask was superseded. Check capacity in that case rather than launch-failing the ask. No live Docket hold/grant was exercised; verify on the next hand-resolved tip-merge. No browser checks were required.

## Final gate

`closeout.py gate` ran from the main checkout with `TMPDIR=/var/tmp` and passed on `11df5fc1ca222843c7daec8c403402033eac2426`. Herdr terminal `t7pv` exited 0; no test-session agents were started.

```text
check_gate sk-xr6.91: ok
gates fix/sk-xr6.91-drop-stale-ask: ok
```

`builds/sk-xr6.91/gates.json` records exit 0 for every command in this order:

```text
python3 scripts/check.py
python3 .claude/skills/verify-factory-stage-log/check.py
python3 .claude/skills/verify-factory-stage-log/mutants.py
python3 .claude/skills/verify-merge-approval/check.py
nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts
nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts
uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts
uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts
```
