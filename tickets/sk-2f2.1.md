---
id: sk-2f2.1
title: "Port the three pstack changes the sk-l6u review recommends"
type: task
status: in_progress
priority: 3
parent: sk-2f2
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-13
closed: null
close_reason: null
---

reports/2026-12-13-pstack-review.md compared pstack 850d7f2..4dd1d05 with the five merged house skills. Port: principles (premise test, pre-run decision threshold, crash recovery by evidence), diagnosing-bugs (is the triggering state legal; clearing state is evidence, not a fix), tdd (judge assertions by the public contract). Skip: tight-spec, implement, and the two principle cuts. The report has the exact replacement text and a check for each.

## Acceptance
- [ ] Each port applied as the report words it, or the difference explained
- [ ] For each port, the report's check run with and without the new wording (the report asks for at least five runs per condition); drop a port whose baseline never shows the failure
- [ ] Provenance comments and catalog.toml updated; scripts/check.py passes
