---
id: sk-9ro.7
title: "devserve: register GW2 once it has a first commit, by following the recipe"
type: task
status: open
priority: 3
parent: sk-9ro
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-13
closed: null
close_reason: null
---

## Context
Split from sk-9ro.5 at its close (2026-12-13). We Go Next is registered and proven. GW2 could not be: its repo has no commits, so it has no worktree to preview from. A proposed GW2 stanza (ports 4130-4139) is in builds/sk-9ro.5/apps.toml. This also carries sk-9ro.5's unmet line: the 'Add a Phoenix app' recipe in skills/devserve/configuration.md has only been followed by the build that wrote it.

Waits on the owner making GW2's first commit (his repo, his call).

## Acceptance
- [ ] A session that did not write the recipe follows it to register GW2; what it had to guess is fixed in the recipe
- [ ] In a GW2 worktree, devserve up prints a URL in 4130-4139 and the page loads; devserve down --drop-db leaves no unit and no database
- [ ] The entry is in the dotfiles-managed apps.toml (handed to its coordinator)

## Notes
- 2026-12-13 user: Owner set Go 2026-12-13. GW2 state: no commits on main, 12 untracked top-level entries, no remote; runtime.exs reads PORT (default 4002) and reads DATABASE_URL only in prod. First commit is the owner's call: sk-q question filed. Then one build: follow the recipe, add DATABASE_URL/PREVIEW handling in dev on a GW2 branch, prove up/down.
