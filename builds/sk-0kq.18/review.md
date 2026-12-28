# Review: sk-0kq.18 at 368de11b

## Spec
- `go` and `prepare` without `--model`, `--complex` or `--self` read docket's effective pick from `capacity --json` `scores`: haiku → Luna, sonnet → Sol, opus → Astra. A Jev score needs confidence ≥ 0.55 and a pinned `jev_model`. A docket override needs a printable reason. Every failure, missing key or bad shape falls to today's default. loop.md records `Model policy: jev` and a `Model reason`, which logs the top-tier reason for Astra. The first `start` uses the recorded pick, through `available_model`, so a limit still falls back. Tests cover each case.
- Minor: a `restart` of a `jev` build re-selects the factory default (`launch_model`) instead of the recorded pick, while `Model reason` still names Jev's pick. Rare, since restart is only for untouched builds. Noted for a later fix, not worth a round.

## Standards
- Small, bounded read with validation at the boundary. The docket contract audit now treats `scores` as optional, which matches docket omitting it when empty.

## Risk
- Every unpinned launch now makes one extra `docket capacity` call, with a 10 s timeout. A failure means the default. Skills tickets have no scores until they next get Go (the owner opted skills in today), so behaviour is unchanged until then.
- sk-ax0.12 moves launch.py's harness code. This change sits in `prepare` and `start` plus one helper, and carries into the package at that publish.

Verdict: pass.
