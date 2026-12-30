---
id: sk-vew
title: "Build scripts use docket's answers, not its wording"
type: task
status: closed
priority: 2
parent: null
blocked_by: ["docket-z06"]
related: []
supersedes: []
discovered_from: null
labels: []
created: 2026-12-27
closed: 2026-12-28
close_reason: "Only the contract v2 declaration was in scope (instruction f3f641ac5b40 item 4): merged in PR 428 (714c1932) and declared on this machine. The rest (shared caller, typed refusals) is dropped: the scripts are deleted in sk-biw."
---

## For you
The build scripts talk to docket in one place and act on its answers, so a wording change in docket stops breaking them.

## Why now
Refusals are recognised by matching English text in `closeout.py`, `launch.py`, `instruct.py` and `docket_query.py`, each in its own way.

## Touches
- How the dispatch scripts call docket
- `docket_contract.py`, which declares the version they support

## Leaves alone
- What the scripts decide
- Calls to Git, GitHub and Herdr
- The paused code moves (sk-ax0)

## How to check
A test fails if a script calls docket outside the shared caller, or uses a command the contract doesn't list.

## Risk or cost
Medium. It edits `closeout.py` and `launch.py`, so build it when few other builds are changing them.

## Visual change
No

## Details
Build on `docket_query.py`, which already exists.

- [ ] One shared caller runs docket, reads the JSON and returns the answer or a typed refusal
- [ ] No script compares docket's message text
- [ ] A test compares every docket call in the scripts with the contract
- [ ] The older-docket fallbacks that no installed machine needs are removed, not carried over
- [ ] Declares the new contract version after its tests pass

## Notes
- 2026-12-27 docket: Backlog: Deferred by request
- 2026-12-27 user: 2026-12-27 from the docket coordinator (t805): docket-z06 (in its final gate) raises docket's consumer contract to version 2, with refusal codes under --json and a promised list of every command, field and code the scripts use. The launcher must declare {"version":2} in ~/.config/docket/consumer-contract/launcher.json after its tests pass; until then docket's scheduled updater won't install. docket-z06's report will list what the launcher must check and which stderr matches to switch to codes (slot withdraw, as in sk-xr6.122, and the unknown-command probes). Dotfiles has the matching guard-hook declaration. This is sk-vew's job; build it against version 2.
- 2026-12-27 user: 2026-12-27 from the docket coordinator (t805): docket-z06 passed review and is publishing (branch feat/docket-z06-script-contract, head 6374103a). Spec for this ticket: ~/dev/utils/docket/builds/docket-z06/report.md, sections 'Before declaring version 2' and 'Caller migration'. In short: build a candidate docket from that branch in a scratch checkout, never replacing the installed one. Require contract version 2. Only code no_matching_ask means an absent finishing ask (slot withdraw, sk-xr6.122); only unknown_command triggers the optional-command fallback. Keep the v1 stderr fallback and the existing verdict readers for pull show, the design commands and check. Then write {"version":2} to ~/.config/docket/consumer-contract/launcher.json. Codes: invalid_arguments, not_found, owner_only, not_allowed, docket_failed, ask_conflict, no_matching_ask, unknown_command, no_action.
- 2026-12-27 user: [instruction a7267231854c] Correction to 0148f8b66ee7: owner-chat listed sk-vew as parked, but the plan the owner approved does not name it. The plan keeps Triage going, and Triage needs docket-z06 and docket-8xg.1. So do the smallest part of sk-vew once docket-z06 merges: the dispatch scripts declare docket contract version 2, and go-state.py accepts the new "paused" status instead of failing (your note on sk-xr6.124). Nothing else from sk-vew: moving the scripts onto refusal codes stays unstarted until the owner decides after the sk-biw trial. dotfiles dot-ze0 is the matching change for the guards and also goes ahead; please tell t803. Tell t805 when both are merged.
- 2026-12-27 user: [instruction a7267231854c acting] waiting for docket-z06 to merge; then a minimal build: contract v2 declaration plus go-state accepting the 'paused' pickup
- 2026-12-27 user: 2026-12-27 coordinator: per instruction a7267231854c, scope cut to the smallest part: dispatch scripts declare docket contract v2, and go-state.py accepts the 'paused' pickup (from sk-xr6.124). Moving the scripts onto refusal codes stays unstarted until the owner decides after the sk-biw trial. Starts when docket-z06 merges.
- 2026-12-28 user: 2026-12-28 coordinator: t805 says docket-8xg.1 will raise the contract to v3 soon after v2. Waiting for v3 and declaring once, unless docket's install needs v2 declared first. sk-vew is moot if the sk-biw steps 2-4 PR deletes docket_contract.py first; 8xg.1 is one of the builds that PR waits on.
- 2026-12-28 user: 2026-12-28 coordinator: v2 declaration in PR 428 (71a7eab6), reviewed. After merge: declare from the main checkout with the verified candidate docket on PATH, then tell t805.
- 2026-12-28 user: 2026-12-28 dotfiles t803: dot-ze0 merged (dotfiles PR 178, 08a4d99); guard-hook declared v2. Only the skills launcher declaration (PR 428) remains before docket installs.
- 2026-12-28 user: [instruction a7267231854c done] PR 428 merged 714c1932, launcher.json declares v2; dot-ze0 merged (dotfiles PR 178); t805 told both are in
