# Review: sk-04s.3 at 3e833b1

## Spec (split, as the brief allowed)
- **Shipped:**
  - the `skipped` stage event in `factory.yaml` and `loop_record.py`, which refuses stages that always run, other values and other reasons;
  - `launch.stage_rules` reads `docket repo rules`;
  - publish skips review for non-visual changes when settings say review doesn't apply (risky or never) and logs `skipped` before the move, with no review check.
- Acceptance check 4 is tested.
- Visual changes keep review.
- Unreadable rules fall back to the older routing, unchanged.
- **Split and filed** (each blocked by sk-04s.3):
  - sk-04s.8, visual review skip;
  - sk-04s.9, try-it and design skips;
  - sk-04s.10, risky send-back, also blocked by sk-04s.6;
  - sk-04s.11, trial record carry;
  - sk-04s.12, approve and install, also blocked by sk-04s.6.
- I told docket that docket-n0r.10 should wait on sk-04s.10.

## Standards and risk
- Data-driven. No new stages or edges. `FACTORY_STEPS` is unchanged, and the model check and mutants pass.
- The older routing still returns its `('', '', False)` skip. That keeps `merges_on_rule` as today for projects that haven't moved.
- A settings skip with `owner_needed` still prints the owner's Approve line. The merge path itself (`approved`) is untouched.
- `factory.yaml` changes (one event), so tell t807 at merge. Its `records.ex` reads events generically.

Result: pass.
