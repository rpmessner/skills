# Review: sk-6r4.5 at 97ffeca9

## Standards
- No Critical or Important findings. `base_closeout_config` reads `.agents/closeout.toml` once from the base, never from the PR, and both `[document_gates]` and the new `[gate_preflight]` parse from it. Gate start and pass/fail logging moved from `run_gates` into `run_selected_gates`. `run_gates` now always takes `commands`, and its only other caller, the merge queue's `trial_batch`, passes them and still writes no receipt, as before. `check_install` ignores both gate sections.

## Spec
- `gate`, `publish` and `regate` (on the merged trial tree) run the base's preflight commands first, under `nice`, without a slot wrapper.
- A failure logs `gate-fail-N.log`, records the gate fail, writes no receipt and never queues. The red test showed `gate: position 2` and an admission timeout before the change.
- Preflight still runs again inside the full gate, because the commands are separate. Receipts list `preflight`, and reuse requires it to match. Document-only runs skip preflight, and undeclared repos keep today's receipt shape.
- The brief template tells builds to run the preflight before the final gate. This repo declares `python3 scripts/check.py`.
- 12 preflight tests and 4 related tests pass.

## Risk
- Preflight is unbounded by the slot, so it has to stay cheap; closeout.md says so. Once this merges, every skills gate runs `scripts/check.py` an extra time up front, about a minute.

Verdict: pass.
