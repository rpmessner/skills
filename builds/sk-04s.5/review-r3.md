# Review r3: sk-04s.5 at c79172b3

## Spec
- Fixed: launch records `- Custom steps: saved N` or `unreadable (...)`. Close-out runs steps only for `saved`, refuses `unreadable` and `saved` with a missing or unreadable file, and leaves loops without the line (every build launched before this change) running no steps. Tests cover a pre-feature loop at publish and at install, and a round that first gets the rule copy.
- A build without a rule copy gets no line and runs no steps. That's correct: such a project isn't on settings, so it has no steps.

## Standards
- The shadowed variable was caught and fixed in c79172b3. No findings.

## Risk
- Live builds launched before this merges have no line and keep publishing as today.

Verdict: pass. No Critical or Important findings.
