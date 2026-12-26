# Review: sk-0kq.15

## Round 1 (bbbe82a)
- The table matches the code:
  - `HARNESSES = ('pi','agy','claude','codex')`;
  - `coordinator-start --agent/--chat-agent` offers `('claude','pi')`;
  - `pi/house-guard/` holds `agy-hook.py` and `codex-hook.py`.
- **Finding:** agy's probe listed 38 skills against 76 links, so "all read the same set" wasn't shown. The probe wording also belonged in the PR, not the README. Sent back.

## Round 2 (3f70d98)
- The 38 came from reading only the visible screen; the full list is 51.
- The 32 missing names:
  - 26 carry `disable-model-invocation: true`;
  - 5 are dangling links whose targets were removed from `skills/`;
  - 1 was a parsing artifact.
- agy reads a flagged skill by path when told to.

## Coordinator fix (9b041c2)
- `disable-model-invocation` hides a skill from Claude Code's own list too; that's what the flag means. So the README shouldn't single agy out.
- Reworded: all four read the same set, and flagged skills such as `implement` and `tight-spec` run only when you name them. The claim is narrowed to Claude Code and agy, the two checked. The drifting "26 of them" count is gone.

## Risk
- Docs only. Codex reading `~/.agents/skills/` comes from its documentation, not a probe; that's in the PR evidence.

## Discovered
- Five dangling links in `~/.agents/skills` (`ask-sonner`, `git-guardrails-claude-code`, `migrate-to-shoehorn`, `scaffold-exercises`, `setup-pre-commit`). `scripts/link.py --apply` prunes links into this repo that no longer exist. Owner action, not a ticket.

Result: pass.
