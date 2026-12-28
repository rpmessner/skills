# Review: sk-7hj at a984f3bc

## Standards
- No Critical or Important findings. All the new links resolve: launch.md `#fills-file`, handoff's new heading, the baseline's `#comments-and-suppressions-in-the-diff`, and both principle references. `handoff` is `adapt` and `implement` is `merge`, so editing them is allowed. No adopted (vendored) skill changed. `scripts/check.py` passed.
- Minor: launch.md drops the `Goal: outcome, not steps` bullet in favor of the handoff link. The handoff rule's "intended outcome" covers it, so it isn't lost, but the per-fill bullet list no longer names `## Goal`. Left as is.

## Spec
- Each of the four prompts has one home: simplification and the API pass are in the builder's Build loop, the commit policy is in the builder's Standing rules (`implement` links to it), and the handoff rule is in `handoff` (`launch.md` and the briefer link to it). The `Simplification:` report line accepts `nothing to remove`. The baseline adds the three missing smells and keeps a named test or check. The doc pass is limited to public surface and defers to the baseline's comment rules, so the two don't contradict. No history rewrites. The rules that came from real failures are untouched.
- Fresh sessions: 5 before and 5 after. All of them cut the planted code and kept the named test, so the gain is a consistent report line and a separate pass, not more cutting. The report says so honestly. The ticket's "check the next three builds" happens after merge.

## Risk
- Foreman: worker frontmatter is unchanged, and the briefer's result path and outcome wording are unchanged. `check_factory.py` and the timeout probe pass, per foreman's coordinator's checks. No change to factory.yaml, gates or the runner. Every build pays for two short extra passes.

Verdict: pass.
