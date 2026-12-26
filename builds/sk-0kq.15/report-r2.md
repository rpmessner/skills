## Summary
Round 2 corrects the README on agy. agy does not advertise every house skill, so "all read the same set" no longer applies to it. The README now says Claude Code, Pi and Codex read the same set, and agy leaves out skills marked `disable-model-invocation: true`. The probe wording is gone from the README. The table row is unchanged: builds run on agy.

## Evidence
- Round 1 undercount: the 38 came from reading only the visible screen. A fresh agy session (t853, `scratch=1`, `ticket=sk-0kq.15`, cwd `/var/tmp/sk-0kq.15-readme-harnesses/agy-probe`) was asked for all names on one line and returned **51**. I read it with `hc read --lines 300`.
- Diff against `ls ~/.agents/skills` (76 entries): 44 are skills from that folder, and 7 are agy built-ins or others (`agy-customizations`, `antigravity-guide`, `conversations`, `run-workflow`, `swarm_monitor`, `swarm_pane`, plus the 44th wrapped `omarchy-contribute`, which counts as present). **32 names are absent, and the cause is two things:**
  - 26 have `disable-model-invocation: true` in their front matter: `benchmark-checklist`, `correct`, `create-formal-verification-skill`, `create-verification-skill`, `handoff`, `implement`, `improve-codebase-architecture`, `information-architecture`, `maintain-formal-verification-skill`, `maintain-verification-skill`, `no-comments`, `pick-ui-library`, `retro`, `review-animations`, `show-me`, `skills-sync`, `statechart`, `teach`, `tight-spec`, `to-tickets`, `triage`, `wait-what`, `wayfinder`, `writing-beats`, `writing-fragments`, `writing-shape`. No skill with that flag appears in agy's list; every skill without it that resolves does. That count equals the 26 flagged skills in `skills/`.
  - 5 are dangling links in `~/.agents/skills` (`ask-sonner`, `git-guardrails-claude-code`, `migrate-to-shoehorn`, `scaffold-exercises`, `setup-pre-commit`), whose targets no longer exist under `skills/`. Not agy's doing.
  - (26 + 5 = 31; the 32nd is the `omarchy-contribute` wrap artifact in my parse, which agy does list.)
- Direct check, asked agy to load `tight-spec`. Its answer: "tight-spec is not in my advertised <skills> list (its frontmatter sets disable-model-invocation: true), and this harness has no dedicated skill-loader tool—skills are loaded by reading their SKILL.md with read_file. Reading ~/.agents/skills/tight-spec/SKILL.md directly from disk succeeded". So the files are visible; only the advertised list omits them.
- README: line 3 and the install section now state this. No probe language remains. `python3 scripts/check.py` passes, recorded with `closeout.py gate sk-0kq.15 --gate 'python3 scripts/check.py'` at HEAD `3f70d985`.
- Codex: still not probed; the README says only that it reads `~/.agents/skills/`.
- Terminals started and killed: t851, t853 (both mine).

## Merge Danger
Docs only. The "26" count in the README will drift as skills gain or lose the flag.

## Review notes
- Discovered work (for the coordinator to file):
  1. Cause is agy omitting `disable-model-invocation: true` skills from its advertised list. The house workflow skills (`implement`, `tight-spec`, `to-tickets`, `handoff`) are among them, so an agy build can't discover them by name; briefs should point at their paths, or the launcher should say so. I did not change link.py or agy settings.
  2. Five dangling links in `~/.agents/skills` (names above). `link.py` should prune them, or they came from an old source.
- Unverified: Codex's skill discovery; whether agy has a setting to advertise flagged skills.
- Commits: 6393712e, bbbe82a3, 3f70d985.
