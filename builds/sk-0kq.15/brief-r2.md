# Brief: sk-0kq.15

## This build
- Ticket: sk-0kq.15
- Coordinator: Herdr terminal t82n
- Worktree: ~/dev/utils/skills-worktrees/sk-0kq.15-readme-harnesses on docs/sk-0kq.15-readme-harnesses
- Main checkout (ticket repo): ~/dev/utils/skills
- Build name (launch owner): sk-0kq.15-readme-harnesses
- Base: 508cecbd0bac19857c1ea7065589338e2b47c8af
- Report: ~/dev/utils/skills/builds/sk-0kq.15/report-r2.md
- Test-session model: google-ai-ultra/gemini-4-neon

## Goal
The README and `CLAUDE.md` say which agents the house skills support today. Builds run on Claude Code, Pi, agy and Codex. Coordinators and chats run on Claude Code or Pi (sk-0kq.15).


## This round
Review of bbbe82a found that the agy probe listed 38 skills, but `~/.agents/skills` holds 76 links (`ls ~/.agents/skills | wc -l`). So "agy reads the same set" isn't shown yet.

1. **Compare the lists.** Rerun one fresh agy session the same way, ask for the full list of skill names it can see (by name only, all of them), and diff that against `ls ~/.agents/skills`. Name the missing skills, then find the pattern:
   - a description over a length limit;
   - front matter agy rejects;
   - links into a folder it won't follow;
   - a cap on how many it loads;
   - or the session truncating its own answer.

   Check one missing skill directly: ask agy to load it by name. Quote what it says.
2. **README:**
   - If agy really sees all 76, keep the sentence.
   - If it sees only some, say so plainly in the install section (for example "agy loads N of them; see sk-…") and drop "all read the same set" for agy. The table row stays: builds run on agy.
3. **Move the probe wording out of the README.** "A fresh agy session listed…" and "from its documentation, not a probe" are evidence for the PR, not reader facts. In the README, state only what each harness reads.
4. Report the cause, or the closest you got, as discovered work. Don't change `link.py` or agy settings.

Report as `report-r2.md`. Gate `python3 scripts/check.py` again.

## Read first
- `docket show sk-0kq.15`.
- `README.md`: the title, the opening, the "Build one slice" row, the `dispatch` line, the install section and the house-guard sentence. Also `CLAUDE.md` line 1.
- The real lists:
  - `HARNESSES` in `skills/dispatch/scripts/model_fallback.py`;
  - the `--agent` and `--chat-agent` choices in `coordinator-start` (`rg -n "chat-agent|--agent" skills/dispatch/scripts/`);
  - the hook adapters under `pi/house-guard/` (agy and Codex);
  - `scripts/link.py` for which folders get linked.


## Tickets
sk-0kq.15

## Skills
- `writing-for-people` for the prose. No code.
- **Verify agy:** start one fresh agy session in a Herdr terminal labelled `scratch=1` and `ticket=sk-0kq.15` (use the agy command `launch.py` builds, cwd a scratch folder under `/var/tmp/`). Ask it to list the skills it can see, quote its answer, and stop it.
  - The README's agy sentence must match. If agy can't see the house skills, say so plainly in the README and in the report; linking them is a separate ticket.
- **Check Codex** the same way, or from Codex's docs and `link.py`, and say which.


## Decisions already made
- A second copy for a "before" comparison is built outside the worktree (under `/var/tmp/<build name>/` or the build's scratch folder), never under its `.pi/`.
- Add one short table: harness × builds / coordinators / chats.
- Keep model names and the fallback order out; they live in the factory and `models.md`.


## Scope and boundaries
- **Allowed:** `README.md`, `CLAUDE.md`.
- **Off limits:** scripts, `link.py` behaviour, agy's own skill folder.
- **Sibling work:** sk-04s.2 (`launch.py`). Main just took PR 387's README step.


## Browser checks
None.


## Design
None: nothing a user sees changes.

## Done when
- The table matches the code lists, and the agy sentence matches the live probe.
- Gates, run with `closeout.py gate sk-0kq.15 --gate-timeout 5400`:
  1. `python3 scripts/check.py`
- After the final commit, record the listed gates for the paths you touched: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-0kq.15 --gate '<command>')`. Repeat `--gate` in order, one per command, no secrets. It runs in ~/dev/utils/skills-worktrees/sk-0kq.15-readme-harnesses. Report the exact command list and passing HEAD. If a gate fails, fix it and repeat at the new HEAD.
