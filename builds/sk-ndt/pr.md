## Summary

Stop builds from burning 60–90 minutes in multi-round `implement ↔ review` loops where each reviewer re-runs the full project gate and rejects on hypothetical edge cases.

```diff
 factory/workers/reviewer/worker.md
   + Leave full gate runs (scripts/gate.sh) to Foreman's merge stage
   + Reject only for concrete bugs, failing tests, or missing requirements

 factory/workers/builder/worker.md
   + Route to review only for genuinely risky changes
   + Cap review at one pass unless a fix introduces a new defect
```

Tickets: sk-ndt

## Evidence

No live ticket launch was exercised; verification is schema + gate load against the edited `factory/` directory.

- **Before:** `docket-skc.10` ran 12+ reviewer rounds and `docket-uba.17.6` ran 7+ reviewer rounds, each re-running `scripts/gate.sh` (7–12 min) before Foreman ran it again at merge.
- **After:**
  - `python3 scripts/check.py` → `0 errors`
  - `foreman check factory/` → `Factory is valid.`

## Merge Danger

**Door:** two-way

Reverting the two worker instruction paragraphs restores the previous review prompt immediately.

**Blast Radius:** Low

Foreman still runs every required full project check at the exact PR head before merging.
