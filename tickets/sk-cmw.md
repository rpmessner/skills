---
id: sk-cmw
title: "Branch settings and install commands can change without Approve in Personal and Prototyping projects"
type: bug
status: closed
priority: 2
parent: null
blocked_by: []
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-24
closed: 2026-12-25
close_reason: "Merged PR 376: protectedPaths adds docket.toml and .agents/closeout.toml; check_factory requires them; merge-types spec updated."
stage: "end"
---

## For you
A pull request that changes a project's branch settings or its after-merge install command always needs your Approve, even in Personal and Prototyping projects.

## How to check
- In a prototyping test project with a passing gate, a pull request that changes `docket.toml` reads as not approved in `docket pull show`. The same for one that adds or changes `.agents/closeout.toml`.
- A pull request that touches neither still merges by its type's rule.
- The foreman runner starts new builds after the change lands.

## Visual change
No

## Details
Found 2026-12-24 by the research in docket-d6j.1 (docket `builds/docket-d6j.1/report.md`, end of section 5), then checked in the code by owner chat.

`merge-types.protectedPaths` in `factory/factory.yaml` lists only `agents/claude-hooks/`, `pi/house-guard/`, `factory/` and `.factory/`. So where a type needs no Approve, a pull request can:
- drop `release_branches` from `docket.toml`, which is what stops agents merging into a release branch
- add or change `.agents/closeout.toml`, whose `install` command `closeout.py install` runs with `sh` after the merge

form-engine is the only project on such a type today. No tracked repo has a `.agents/closeout.toml` yet.

The report also lists docket's verdict code, `closeout.py`, `loop_record.py` and `agents/claude-hooks.json` as unprotected. Those only matter if docket, skills or dotfiles stop being production. Decide here whether to add them now.

Any edit to `factory.yaml` stops the foreman runner from starting builds until its pin is updated and it is rebuilt, so plan that step with this change.

## Notes
- 2026-12-24 docket: Backlog: Created without an approved epic
