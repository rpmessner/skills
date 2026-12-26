## Summary
README and CLAUDE.md now say the house skills support Claude Code, Pi, agy and Codex. The README gets a "Supported harnesses" table (builds: all four; coordinators and chats: Claude Code and Pi). Changed: title, opening, "Build one slice" row, `dispatch` line, install section (which folder each harness reads, hook adapters for agy and Codex builds), CLAUDE.md line 1. `CLAUDE.md` is a symlink to `AGENTS.md`, so the edit is in `AGENTS.md`.

## Evidence
- Table matches code: `HARNESSES = ('pi','agy','claude','codex')` in `model_fallback.py`; `--agent` and `--chat-agent` choices are `('claude','pi')` in `coordinator-start`; `pi/house-guard/` holds `agy-hook.py` and `codex-hook.py`.
- agy probe (live, terminal t851, labelled `scratch=1`, `ticket=sk-0kq.15`, cwd `/var/tmp/sk-0kq.15-readme-harnesses/agy-probe`, killed afterwards): agy listed 38 skills from `~/.agents/skills/<name>` (e.g. `dispatch`, `flow`, `code-review`) plus 3 built-ins from `~/.gemini/antigravity-cli/builtin/skills`. So agy sees the house skills through `~/.agents/skills`; no separate linking needed. The README sentence matches.
- Codex: NOT probed. The README says its use of `~/.agents/skills/` comes from its documentation (ticket text), not a probe.
- Gate `python3 scripts/check.py`: ok (63 skills, 0 errors). Recorded at HEAD `bbbe82a3` via `closeout.py gate sk-0kq.15 --gate 'python3 scripts/check.py'`.

## Merge Danger
Docs only. Minor: PR 387 also touched the README.

## Review notes
- Standards/Spec: only README.md and AGENTS.md edited; no model names or fallback order added.
- Unverified: Codex reading `~/.agents/skills/`.
- Commits: 6393712e (README), bbbe82a3 (AGENTS.md).
