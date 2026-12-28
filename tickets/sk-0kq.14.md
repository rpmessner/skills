---
id: sk-0kq.14
title: "Builds start on Codex Sol, with agy and the Codex CLI in the automatic fallback list"
type: feature
status: closed
priority: 2
parent: sk-0kq
blocked_by: ["sk-0kq.12"]
related: []
supersedes: []
discovered_from: sk-0kq.4
labels: []
created: 2026-12-25
closed: 2026-12-27
close_reason: "Merged in PR 414: new builds go on GPT Sol first, with the updated fallback order"
stage: "end"
---

## For you
New builds start on Codex Sol in Pi, as you decided on December 24. When that runs out they move to agy, then the other accounts in your order. agy and the Codex CLI join the automatic fallback list, so you no longer have to pick them by hand.

## Why now
You answered sk-q-2660861815867eea with "use recommends" (sk-0kq.4), but that ticket was planning only and nothing was filed to make the change. The factory still starts builds on Haiku through the paid Anthropic API, which is marked out of credit, and its fallback list has no agy or Codex CLI entry.

## Touches
- `factory/workers/builder/worker.md`: the builder becomes Pi `openai-codex/gpt-6.2-sol`.
- `x-house.models.fallback` in `factory/factory.yaml`, in this order: Codex CLI `gpt-6.2-sol` (same Codex quota as Pi), agy Gemini, agy's Claude and GPT pool, Pi `google-ai-ultra`, Claude Code Sonnet 5.5, then Pi Anthropic Haiku and Sonnet.
- `skills/dispatch/scripts/model_fallback.py` and `launch.py` wherever they assume the old list, such as host checks for agy and Codex entries.
- `skills/dispatch/models.md`: the builder default, the fallback order and the line saying Codex entries are not in the list.
- Tests.

## Leaves alone
- Complex slices, stuck reviews and the Claude Max reserve (separate ticket).
- The step from Sol to Astra at fix round 2.
- The seven runner agents, which sk-0kq.12 moves.
- Coordinators and chats, still being planned on sk-0kq.
- Tracking the $100 monthly API cap.

## How to check
- `python3 skills/dispatch/scripts/launch.py model show` prints Pi Codex Sol as the default and the fallback list in the order above.
- In a scratch state folder, marking each entry limited in turn makes the next launch pick the following one, across all four harnesses.
- Every model named is listed by its own harness.
- `python3 scripts/check.py` and the dispatch tests pass.
- The first real Codex CLI build has its first file edits checked: an edit to a docket owner record is blocked and an ordinary edit is allowed (still open from sk-xr6.93).

## Risk or cost
Medium. Builds use Codex quota first and paid API credit last. Pi Sol and the Codex CLI share a quota, so both may run out together. Changing `factory.yaml` pauses foreman's runner until its pin is updated: tell the foreman coordinator when this merges.

## Visual change
No

## Notes
- Limit marks in `~/.local/state/dispatch/limited.json` are often stale: several agy marks and the Codex Sol mark had no usable end time on 2026-12-25. Confirm each account works before clearing its mark, or builds will skip it. How recorded reset times end a limit is being decided in sk-0kq.5.
- sk-0kq.12 also edits `launch.py` and `models.md`; build on it once merged.
- 2026-12-26 user: [instruction 3f31bba81f50] Owner, 2026-12-26: "we can start using gpt/google models in pi builds again, try not to use the top tier models for builds unless we absolutely need it". This applies now, in every project, before this ticket lands. (1) New builds go to Pi on mid-tier or cheaper GPT or Google models: Sol for normal work, Luna for mechanical chores, or a Google model below its top tier. Stop pinning claude: models by default; Claude Code stays the fallback when these are limited, and builds never wait for a limit. (2) Do not use top-tier models (Astra, Opus, Fable, or the top Google model) unless the build truly needs one, such as the same problem coming back after fix rounds on a lower tier; log the reason. This also covers --complex and the automatic Sol to Astra step at fix round 2: if round 2 is not for the same problem, keep it on Sol with round --model. (3) The limit marks for Codex and Google in limited.json look old. Confirm each account works, then clear its mark with launch.py reset-limit; leave marks that are still true. (4) Leave running builds on the model they have. (5) Tell the docket, form-engine, foreman and dotfiles coordinators, and put the top-tier rule in models.md, in this ticket if it still fits or in sk-0kq.16.
- 2026-12-26 user: Remaining live check after merge: the first real Codex CLI build's first edits (an owner-record edit blocked, an ordinary edit allowed), open since sk-xr6.93. The coordinator checks it on the first Codex CLI build.
- 2026-12-26 user: [instruction 3f31bba81f50 acting] coordinator applying: model pins on new launches, limit checks, peer notices, models.md rule
- 2026-12-26 user: [instruction d824976a8b1f] Owner, 2026-12-26: "we're already haflway through gemini api credits, let's prefer gpt models". This narrows instruction 3f31bba81f50, in every project, from now. (1) New builds go on GPT: Sol for normal work, Luna for mechanical chores. Do not choose a Google model for a new build, fix round or agent while GPT is available. (2) When GPT is limited, use Claude Code next and Google (Pi or agy) last. Never wait for a limit. The Claude Code before Google order is owner-chat's reading of the owner's words, not a quote. (3) Top-tier models still need a real reason, logged. (4) Change the fallback order in sk-0kq.14 to match before it merges, and its text; if it has already merged, make it a small follow-up. (5) Tell the docket, foreman, dotfiles and form-engine coordinators. Builds already running stay as they are. (6) Owner-chat found no logged build on a Google model, so the credits may be going elsewhere: check whether anything dispatch or foreman starts (runner agents, reviews, research) calls a paid Gemini API key, and report what you find here.
- 2026-12-26 user: [instruction d824976a8b1f acting] reordering sk-0kq.14 fallback, notifying peers, checking Gemini key use
- 2026-12-26 user: [instruction e7903137f4f1] Correction to d824976a8b1f, points 1, 2 and 4. The owner confirmed that the credits running down are "the pi useage of google models", and said "the actual agy allowance is still full" (2026-12-26). So: GPT stays first for new builds. agy keeps the place in the fallback list already agreed for sk-0kq.14; do not move it to last. Only Google models through Pi (google-ai-ultra) go last, or out of the list if they are not in it. agy builds use its mid-tier models unless a build truly needs more. Check the agy limit marks in limited.json against the real allowance before clearing any, so that builds do not skip agy by mistake. Pass this on to the other coordinators with the earlier rule.
- 2026-12-26 user: [instruction e7903137f4f1 acting] correcting sk-0kq.14 round order; checking agy marks; notifying peers
- 2026-12-26 user: [instruction e7903137f4f1 done] sk-0kq.14 build told the corrected order (agy after GPT, Pi Google last); agy marks in limited.json all ended after a successful probe today; peers t805 t807 t803 t801 told
- 2026-12-26 user: [instruction d824976a8b1f done] sk-0kq.14 a21195bb reorders fallback (corrected by e7903137f4f1); peers told; Gemini key report sent to owner-chat
- 2026-12-26 user: [instruction 3f31bba81f50 done] limit marks verified and cleared; peers told; top-tier rule in models.md at sk-0kq.14 a21195bb; new launches pinned to Sol
- 2026-12-27 user: sk-0kq.14 https://github.com/rpmessner/skills/pull/414 054ca208a1d036be2ea9d30564a0bc67fb543991 breaks; log: ~/dev/utils/skills/builds/sk-0kq.14/gate-fail-1.log
