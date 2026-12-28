---
id: sk-7hj
title: "Builds simplify, split commits and document public code before review"
type: feature
status: closed
priority: 2
parent: null
blocked_by: []
related: ["sk-xr6"]
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-27
close_reason: "Stopped for good, not published: owner instruction f3f641ac5b40 deletes the workflow scripts (sk-biw). Branch feat/sk-7hj-tidy-before-review at a984f3bca6ab and worktree ~/dev/utils/skills-worktrees/sk-7hj-tidy-before-review kept."
stage: "review"
---

## For you
Builds tidy up after themselves before you see them: they cut code that isn't needed, split the work into commits you can read, and document anything public. Briefs and handoffs trust the agent more.

## Why now
You asked to fit Mitchell Hashimoto's "Goated Prompts" into the process where they belong. Builders review their diff for faults today, but nothing asks them to make it smaller. Commit guidance is two words, "granular commits". In docket, ticket-state (docket-boo.1) put 1,927 of its lines of code in one commit, and settings History (docket-n0r.6) put 1,696.

## Touches
- The fixed rules every build starts with (`factory/workers/builder/worker.md`)
- The review checklist (`code-review`'s standards baseline)
- `implement`, for work done without a build session
- How briefs and handoffs are written (`dispatch/launch.md`, the briefer's rules, `handoff`)

## Leaves alone
- The build's stages, gates and who approves what
- Rules in the builder file that came from real failures, such as the Git, Herdr and process rules
- The rule that ordinary code comments are removed

## How to check
Pick the next three builds after it lands. Each report says what the simplification pass removed, or "nothing to remove". You can read each commit on its own, and none holds nearly the whole change unless the change is small.

## Risk or cost
Low to medium. Each build does two more short passes. The risk is a builder deleting a check or test that mattered, so the pass may not remove anything a ticket's checks ask for. It edits `factory/`, so you approve the pull request.

## Visual change
No

## Details
The prompts, from the owner's picture of 2026-12-27, and where each goes. Adapt the wording to house style; the quoted text is the intent.

**1. Simplification → builder rules, after the work is green and before `code-review`; also after each fix round.**
> Now do a pass through this diff and look for any simplification opportunities (result in net less code). We want to avoid overdefensive validations that are already asserted ahead of time or result in acceptable errors downstream. We want to avoid overly generalized functions or small one-time-use helpers. We want to avoid tests that are redundant or not valuable enough. There may be none. If so, just say so.

The baseline already has Speculative Generality and Middle Man. Add the missing three as smells, so the reviewer catches what the builder missed: a check already guaranteed earlier, a small helper used once, and a test that adds nothing. Never remove a test or check that a ticket names. `principles` → laziness-protocol and boundary-discipline hold the reasoning; link, don't repeat.

**2. Incremental commits → the builder's commit policy, and `implement` step 5.**
> Break this work down into incremental commits on top of each other. We don't want anything too small, but we don't want one mega commit either. We want to prioritize each commit shipping incremental work that is reviewable.

Builders plan the commits before writing code and commit as they go. Don't have them rewrite history afterwards: gates and approvals are tied to a commit, and the guards refuse destructive Git commands. Each commit builds and passes its focused tests.

**3. API and documentation → builder rules, same place as 1, only when the diff adds or changes something others call.**
> Lets do an API and documentation pass (inline) on all of this diff. Make sure its documented in idiomatic fashion, as if this were going to be released as public developer documentation. We want high quality, readable, well explained, not complicated documentation. Avoid emdashes, overuse of semicolons, jargon, etc. We also want to make sure any new/changed variable, function, class, etc. names are idiomatic Go.

Two changes for us. "Idiomatic Go" becomes idiomatic for the repo's language. And it covers public functions, modules, commands and their help, and settings, not every private function, because the baseline removes comments that only narrate code. The wording rules are `writing-for-people`'s.

**4. Handoffs → how briefs and handoffs are written.**
> This plan sounds good. Make me a handoff prompt for another highly capable, trusted agent to work on as a markdown artifact. I'll copy and paste it myself. Don't be overly defensive, trust the agent.

Dispatch already writes and delivers the brief, so the copy and paste part isn't needed. Take the last line: a brief gives the goal, the settled decisions, the boundaries and the done checks, and leaves out warnings and step-by-step instructions a capable agent doesn't need. Same line in `handoff`.

- [ ] Each of the four has one home, and other places link to it
- [ ] The builder's report has a line for the simplification pass, and "nothing to remove" is an accepted answer
- [ ] The baseline and the documentation pass don't contradict each other on doc comments
- [ ] Tested on fresh sessions per `writing-for-agents`: a diff with planted needless code gets smaller, a clean diff is left alone, and a test named by the ticket survives
- [ ] Foreman still accepts the changed worker files, or the report names the update it needs

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
- 2026-12-27 user: Foreman (t807), 2026-12-27: the runner reads only worker frontmatter (x-house.timeoutSeconds). Worker files aren't in factory.pin, so there's no pin bump. Offline checks are check_factory.py plus the briefer timeoutSeconds probe. Tell foreman only if frontmatter keys, the briefer result path or outcome words, or factory.yaml change.
- 2026-12-27 user: 2026-12-27 coordinator: stopped per owner instruction 0148f8b66ee7 (sk-biw trial). Clean commit: feat/sk-7hj-tidy-before-review a984f3bca6ab, reviewed and passed, not published. Worktree and branch kept.
