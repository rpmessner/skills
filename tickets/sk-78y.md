---
id: sk-78y
title: "Bring useful work-fork skills changes here: build cost, Mermaid check, walkthrough sizes"
type: task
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
close_reason: "Merged PR 371: work-fork ports (build cost savings in the builder worker, Mermaid check, walkthrough sizes, autocompact flag)."
stage: "end"
---

## For you
The useful changes made only in the work fork's skills come here, without anything work-specific.

## Why now
The owner asked on 2026-12-24 which fork changes we should have. Compared fork main 6f2a5cbc with ed2d5639 here. Many of the fork's 82 own commits are ports of work already here. The ones below are not here, going by a read of this checkout.

**Take first (build cost)**
- f5933509: Claude Code builds start with `--autocompact 150000`, so later steps re-read less history.
- 688ca99f, brief template part only: batch independent reads and checks, start from named line ranges, send long output to a file.

**Take (tools)**
- 2e677344, 3843b63e, 89eb09ef: design-pack checks each Mermaid block in a real browser. `mmdc` is not installed here, so packs are only read by eye. Also picks a Playwright version whose browser is installed.
- bc70a6f7, ff2acba2, b33c8126: walkthroughs record at a chosen size, such as phone width, and can press keys.
- b7776eee: coordinator-start turns a repo name into a valid terminal name.
- dbaec518: publish waits for GitHub to show the pushed head.

**Owner decides**
- f9c73787: drop ask-sonner, migrate-to-shoehorn, scaffold-exercises, setup-pre-commit and git-guardrails-claude-code. Always-on use is about 4109 of 4200 tokens; these are about 370 by a rough count.
- 9be3f54d: state machines become binding for every feature with states, with XState v6 beta in the browser. Today it is guidance here.

**Do not take**
- The fork's model choices (Sonnet start, ask before any move to paid models): they differ from the factory settings here.
- 7afafe70 (private path check), 5e80bd66 (interview cards), linked-repo and work-branch rules, and references to work projects.

## Touches
The skills named above. Port by hand onto current main: the fork split on 2026-12-16 and is far behind, so do not merge it.

## Leaves alone
The fork itself, the factory's model settings, and dispatch behaviour not listed.

## How to check
- Each change has its fork test, adapted, and fails without the change.
- A Claude Code build's start command shows the compaction setting.
- `python3 scripts/check.py` and the dispatch suites pass.
- No work project, employer or path appears in the diff.

## Risk or cost
Low to medium. Compaction at 150,000 tokens can lose detail in a long build, so compare a few builds before and after.

## Visual change
No

## Notes
- 2026-12-24 docket: Backlog: Deferred by request
- 2026-12-24 user: Owner answer sk-q-ebf8807bcaa8b34c (2026-12-24): drop the five skills (f9c73787) and make state machines binding with XState v6 in the browser (9be3f54d). Sent to the build (t7vp) as added scope. Build restarted on claude:claude-haiku-5-5 after Codex gpt-6.2-sol hit its usage limit at the first turn (owner standing answer: Claude Code until Google/ChatGPT reset).
