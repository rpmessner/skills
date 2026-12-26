# sk-04s.4 report

## What changed
- `launch.py`: a third Design line form, `Agent picked: TICKET OPTION`. `check_approval` accepts it only when `docket repo rules <ticket> --json` returns `answer.design_pick == "agent"`. It never reads a design question and records no `design_approved`. The loop's Design line is the record.
- When docket can't tell, the line is refused with the usual "owner must pick a pictured option" error. That covers a docket without `repo rules`, a null `answer`, a null or other `design_pick`, a non-zero exit and bad JSON.
- "You pick" (`owner`, every template) changes nothing. The existing owner flow is unchanged and tested alongside.
- `launch.md` has an "Agent picks" paragraph. `design-pack` SKILL.md says who picks.
- `test_launch.py`: a fake `docket repo rules` stub and 5 tests (agent picks via `--self` and via brief `start`; owner setting keeps the owner question; cannot tell → ask; label and line shape checks). Red first (3 failures, 2 passing as vacuous owner-case checks), then green.

## Evidence
- Commit 52ec3bb6. Final gate, all 8 commands, one `closeout.py gate sk-04s.4 --gate-timeout 5400 --gate …` run: `gates feat/sk-04s.4-agent-design-pick: ok`, exit 0. Log: `/var/tmp/sk-04s.4-gate.log`.
- Gate commands, in order: `scripts/check.py`; `verify-factory-stage-log` check.py and mutants.py; `verify-merge-approval` check.py; `run_tests.py` for `skills/dispatch/scripts` and `scripts` (python3 and uv py3.9, 4 runs).

## Review
- Standards: the change follows the file's existing check_approval and docket_query patterns. No new abstraction.
- Spec: the record says "Agent picked", never owner approval (asserted in test). Pictures are unchanged. Unknown means ask.
- Risk: `closeout.py` calls `check_approval` and uses only `bool(approvals)`, so the marker string value is safe (read-only, not edited). The `a.marked` path also publishes the pictures, so the pick reaches the owner with the other pictures.
- Unverified: I tested against a fake docket only. I read the docket source for the real `repo rules` JSON shape (`answer.design_pick`, snake_case `agent`/`owner`).

## Discovered work (for the coordinator to file)
- `launch.py` still raises "needs design approval" when `docket ready --go` reports `needs_design` for a design-labelled ticket. If docket's ready doesn't treat an agent-pick project's ticket as startable, a real launch stops there. I left this alone: it is docket's pickup logic and the capacity checks that follow. docket may need a ready change, or a follow-up ticket here once it does.
- The design stage in `factory.yaml` has no edge change for agent picks; I didn't need one.

## Remaining
None for this ticket's checklist, apart from the discovered work above.
