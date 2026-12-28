## Summary

A project's cheap checks (format, lint) run before a gate waits for a slot, so a lint slip fails in a minute instead of after an hour or more in the queue (sk-6r4.5). Tonight docket-nwi.70 and docket-boo.14 each waited 1.5 hours or more, then failed in the first minute on Clippy.

```
.agents/closeout.toml  + [gate_preflight] commands = ["python3 scripts/check.py"]   (read from the base)
closeout.py
+ base_closeout_config(): one read from the base commit for [document_gates] and [gate_preflight]
+ run_selected_gates(): preflight commands first (nice, no slot) → then the full gates
  failure → gate-fail log, gate fail logged, no receipt, never queues
+ receipt: preflight list; reuse requires it to match; docs-only runs skip preflight
brief-template.md  + Done when: run the project's preflight before the final gate
```

## Evidence

- Red first: a failing preflight went into the slot queue (`gate: position 2`) and timed out on admission.
- 12 preflight CLI tests pass:
  - a fast exit with its log and no queue entry;
  - a passing preflight queues as before;
  - no declaration leaves things unchanged;
  - regate runs preflight on the merged tree;
  - the declaration comes from the base;
  - install ignores it.
- Four related tests also pass.
- All eight repo gates pass (`builds/sk-6r4.5/gates.json`).

## Merge Danger

**Door:** two-way. Remove `[gate_preflight]` to turn it off.

**Blast Radius:** `gate`, `publish` and `regate` in repos that declare `[gate_preflight]`, which is only this repo until docket adds one. Every skills gate now runs `scripts/check.py` once more up front, about a minute. The full gate commands and slot queue are unchanged. It edits `closeout.py`, which is why this needs your Approve.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
