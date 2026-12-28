# Review: sk-04s.15 at 074eff43 (base de83781e)

## Spec
- Builds: `docket_build_model()` reads `next.builds.model.id` (v1 only, `fallback.valid` spec). `prepare`, `adopt` and `start` use it only at the baseline: no `--model`, not `--complex`, not `--self`, the default policy, no recorded model switch, and not a restart after a round. `start` re-reads before launch and records a changed model. A resolved model skips `check_provider`, since docket's resolver already applies dispatch's limits and order. That matches the decision.
- Coordinators and chats: `coordinator-start` reads `next.coordinators`, `owner_chat` or `issue_chat` for a new Claude session with no `--model`. It accepts only `claude:` specs. docket's catalog offers only the claude harness for coordinators and chats (`catalog.rs`: `Kind::Coordinators | Kind::Chats => harness == "claude"`), so nothing is lost.
- Null, an unknown command, a nonzero exit, bad JSON, duplicate keys or another version → today's path. Pins, complex slices, fix rounds, stuck review and step-up are unchanged.

## Standards
- No findings. Each reader is small and local with a bounded timeout (8 s for launch, 4 s for coordinator-start), so sk-ax0.12's harness move can carry it.

## Risk
- Every unpinned launch now asks docket first. A slow or failing docket falls back to today's default within the timeout. Live check: version 1, all four roles available.
- Merge note: sk-0kq.18 (Jev pick) also changes the baseline in `prepare`. When the second of the two merges, the Jev pick must layer over the docket default. The coordinator checks that at the conflict.

Verdict: pass.
