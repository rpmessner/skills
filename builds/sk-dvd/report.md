# sk-dvd report: planning maps file one owner card for a HITL next ticket

Worktree: ~/dev/utils/skills-worktrees/sk-dvd-map-owner-step (branch fix/sk-dvd-map-owner-step)
Base: ff0b51707883c408ac4204fee6842ea3036394e7
HEAD: ccc240619a05d31fa82857480abf39f458500cc2

## What changed

- `skills/wayfinder/SKILL.md`
  - New section **Owner step**. A HITL ticket (grilling, prototype, or a task whose steps only the owner does) gets one open card on the map, filed with `ask.py step <map> '<instruction>' --then '<next>'`. Before filing, reuse a card for the same ticket or withdraw a card for another ticket. Then claim. The owner marks the card done. The session withdraws it when the ticket closes or the next ticket changes. Research and AFK tasks file none.
  - Work through the map, step 2: file the card before claiming a HITL ticket. Step 4: withdraw the open card before closing.
  - Charting, step 6: if the first frontier ticket is HITL, file its card before stopping.
- `skills/orient/SKILL.md`, Gather step 3: **Map cards** paragraph. For each open `wayfinder:map` epic, if the first frontier ticket is grilling or prototype (or a task whose body says the owner acts) and the map has no open step, list the map under **Needs you** as waiting on the owner with no card. Read-only; a failed read is unknown.
- `skills/dispatch/go-queue.md`: one sentence pointing map pickups' owner card to `wayfinder` → Owner step.
- No helper script. The skill text uses the existing `ask.py step` and `docket step` verbs, which already enforce one open step per ticket.

## Deviation from the brief

`docket step done` is owner-only (`--owner`, "Owner only"). The brief says the card is marked done "when the conversation starts". The session never passes `--owner`, so the skill says the owner marks the card done and the session only withdraws. If you want the session to mark it done, that needs a docket change, which the brief puts off limits.

## Evidence

Scratch repo probe (~/…/scratchpad/probe-repo, not the real repo):
- `ask.py step probe-dii '<instruction>' --then '<next>'` filed `probe-s-0858ecf855bc878b` (state `open`, `ticket` = the map id).
- A second `ask.py step` with the same instruction reused it.
- A different instruction was refused with "already has open step … withdraw it".
- `docket step withdraw <id>` moved it to `withdrawn`. `docket step list --json` then returned `[]`. A new `ask.py step` filed cleanly.
- `docket ready` excludes in_progress tickets, so claiming a HITL ticket removes it from the frontier. This is why the skill files the card before claiming.

Not probed live: the orient Map cards check (read-only; not run against the real repo) and a live map session following the new text.

## Gates

`check.py`: 68 skills, 0 errors, always-on about 4109 of 4200 tokens (description text unchanged).

Command: `TMPDIR=/var/tmp closeout.py gate sk-dvd --gate-timeout 5400`, run in terminal t7xr. Result: `gates fix/sk-dvd-map-owner-step: ok`, exit 0, at HEAD ccc24061. Eight `--gate` commands, in order:
1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`

## Review notes

- Standards: wayfinder and orient text checked against `writing-for-agents` brevity; no new script, so no new tests. Section anchors `#owner-step` resolve to the new heading.
- Spec: each Done-when item is covered by text. Research files no card; a research pick withdraws an open card; orient flags the no-card case.
- Risk: no persistence, wire-format or public API change. Filing and withdrawal go through the existing `ask.py` and `docket step` verbs.
- Open: the withdraw step only works from the terminal that filed the card. If that terminal is gone, the text says to tell the coordinator with `hc send`.

## Remaining work

None inside scope. Coordinator decisions: the owner-only `done` deviation above, and whether to publish. No PR opened, nothing pushed.

## Commits

- 755b0d48 wayfinder: file one owner card for a HITL next ticket
- ccc24061 dispatch: point map pickups at wayfinder's owner card
