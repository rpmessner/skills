---
id: sk-9rl
title: "Global hook refuses agent commits that edit docket's lint configuration"
type: task
status: open
priority: 2
parent: sk-8d0
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-13
closed: null
close_reason: null
---

## What to build
docket spec decision 4 and acceptance check 10 (docs/specs/docket.md in the docket repo). The global commit hook, and the pi house-guard path, refuse an agent commit in docket that changes the lint configuration, while dependency-only manifest edits pass. The full proposed rule and its test list are in the docket repo at builds/docket-dnc.1/report.md, section 'Proposed global commit-hook rule': decide from the staged tree, not the working tree; protect the lint tool files, guard/, scripts/ and the lint tables and overflow checks in every Cargo.toml; allow a new crate manifest only with exact workspace lint inheritance.

Ask first: how Ryan approves a protected change (the approval path must not be something an agent can forge).

## Acceptance
- [ ] Every case in the report's 'Required hook tests' list has a test through the real hook entry point, in isolated fixture repos
- [ ] An agent commit in docket that edits a lint entry is refused; a commit that only adds a dependency passes
- [ ] The rule runs for both Claude Code and pi
- [ ] docket-dnc.1's open acceptance line is then checked and that ticket closed
