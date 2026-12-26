# Review: sk-xr6.106 at 1de9f34

## Spec
- Two world rows leave `awaiting_approve` on `approval_gates_stale`, the event for an `approved` refusal saying "missing gates" or "gates ran against another base":
  - regate passes → `merging` (`approved`, `run_guarded_merge`);
  - regate fails → `reviewing` (a fix round, as row 30).
- Both need `approve_names_current_head`; a regate never changes the head. This answers the runner's 2026-12-25 `missing-rule` holds on sk-cmw and sk-gmv.5.
- `check.py` requires both rows. TLC can't see them, because row 27 already covers the stage edge.
- `mutants.py` drops both rows, drops the fail row, and removes the regate guard. All three are caught.

## Standards
- Follows rows 29 and 30 (shared regate result, guard names). `check_factory` accepts it.

## Risk
- `factory.yaml` changes, so foreman's runner pauses until its pin updates. Foreman also has to implement the event (detected from the refusal text), the regate guard and the effect mapping. Tell t807 at merge.

Result: pass.
