# Review: sk-c63 at beaeb508

## Standards
- No findings. It changes one line of the builder's Build loop, and the frontmatter is untouched, so foreman's runner is unaffected.

## Spec
- No findings. The rule says: one `hc wait --timeout` sized for the whole gate run, with the tool timeout a little longer; use the cap and report it when a harness limits the wait; on a message, handle it before waiting again; read the log only after exit or a timeout. The probes are recorded:
  - child exit ends the wait;
  - a coordinator message 8 s into an armed wait ended it at 14.65 s with `reason: message`;
  - Pi's ceiling is 2147483.647 s;
  - Claude Code uses its documented 600000 ms.
- The real gate took one wait (28m35s). The ticket's three-build comparison is mine, after merge.

## Risk
- Prose only. sk-7hj (waiting to publish) inserts its passes right above this line in the same Build loop. Whichever merges second gets a small adjacent-hunk conflict: keep both.

Verdict: pass.
