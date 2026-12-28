# Review: sk-6r4.2 at b6ad447c

## Standards
- No Critical or Important findings. Policy parsing and receipt checks sit at their read boundaries. `closeout.toml`'s install path skips `[document_gates]` and still validates `target` and `install` when they're present.
- Minor, left as is: `fnmatchcase`'s `*` crosses `/`, so `docs/*.md` also covers nested files. That's intended for `builds/<ticket>/*.md`, and harmless elsewhere.

## Spec
- Each checklist item holds:
  - The policy is read from the base commit's `.agents/closeout.toml`, never the PR's own copy, and that file itself is never a document. No policy means full gates.
  - Test inputs are excluded by `exclude`. I grepped: no test or `scripts/check.py` reads the real repo's `docs/`, `notes/`, `research/`, `tickets/` or `builds/`.
  - The choice comes from the diff against the current base: merge-base for `gate`, base to merged tree for `regate`. Never from the report.
  - The receipt marks `docs_only: true`, lists the checks that ran, and keeps `full_gates`. That's the full plan sk-6r4.1's queue and a later regate read.

## Risk
- A short receipt can't count as a full run. `full_gate_plan` returns the plan, and `gate_record` refuses `docs_only` without a nonempty `full_gates` or the reverse. A short receipt is reused only at its own base. The merge hook doesn't read gate commands, and `verify-merge-approval` passed with the new receipt cases. A short receipt the publish then widens with an excluded file is dropped and rerun in full. Approval is unchanged.

Verdict: pass.
