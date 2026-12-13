---
id: sk-8d0.1
title: "pi house-guard: agents cannot act as the docket owner"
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

## Context
Owner decision 2026-12-13 (docket question docket-q-05daa6d7841d9180, option A; research in docket pull request 76): guard Claude Code and pi against agents acting as the docket owner: the owner flag on any docket verb, direct writes to the go, build-limit and question-answer records, and driving the owner window. The Claude-hook side is dotfiles ticket dot-s3c. This ticket is the pi side.

pi/house-guard/index.ts runs exactly two hooks from ~/.claude/hooks on each pi bash call (block-dangerous-shell.sh, block-sensitive-commit.sh). If dot-s3c adds its rule inside one of those, pi gets it for free and this ticket is tests only; if it adds a new hook file, house-guard must run it too. pi can also write files without bash (its edit and write tools): check whether a direct write to <git common dir>/docket/go/, the build-limit file or a question record is reachable that way, and guard it if so.

Waits on dot-s3c merging (external; no local blocker to record).

## Acceptance
- [ ] Through the real house-guard entry point, in fixture repos: a docket verb with the owner flag is refused; a write to a go mark, the build limit or a question's answer is refused; a command that drives the owner window (docket ui send go/ungo and the like) is refused; ordinary docket verbs (ready, show, note, close, question new) pass
- [ ] The pi edit/write path to those records is covered or shown unreachable, with evidence
- [ ] node pi/house-guard/test.ts prints all ok, and each new case fails when its expectation is inverted
- [ ] Fails closed: if the hook that carries the rule cannot run, the call is blocked
