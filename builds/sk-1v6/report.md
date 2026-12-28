# sk-1v6 report: our design skills against the prominent sets

Research only. No skill, `catalog.toml`, pin or installed link changed; the worktree is clean at `576e0235` and `python3 scripts/check.py` still reports `68 skills, always-on ~4109/4200 tokens, 0 errors`. Outside skills were read as text. Nothing was installed, linked or run (their scripts, `npx` linters and search tools were left alone). Shallow clones sit in the build scratchpad.

## Summary

Our set is strong on motion and weak on three things the owner named: **judging a screenshot against both themes and narrow widths, spotting generic AI output, and judging mockup variants** (what must differ between options). The best-known sets all cover these, and Impeccable's "Operate" mode is the first one that treats dense tool UIs as their own case. Almost everything they offer is web-only (CSS, React, `<meta>`), so the right move is to borrow **checklists into `ux-critique` and `design-pack` as reference files, at zero always-on cost**, and not to adopt another skill.

Ranked suggestions are below. The top three were tried on a docket screen (`evidence/trial.md`). Limit: the planned fresh test sessions could not run (test model's sign-in expired), so the trial is my own critique following each variant's text, not blind.

## 1. Upstream drift since our pins

| Source | Pin | Origin HEAD | Change |
|---|---|---|---|
| `emilkowalski/skills` | `2d22863` (2026-10-11) | `82d613b` (2026-12-17) | 39 files, +1960 −270. Eight new skills: `ask-emil`, `choreograph`, `fix-layout-shift`, `gestures`, `interrupt-ui`, `learn-taste`, `remove-animations`, `ui-research`. Nearly every adopted skill reworded ("unhobble prompts per Anthropic's prompt-audit", fixes to wrong APIs, Snyk and hidden-character cleanups); plugin packaging added. |
| `Owl-Listener/designer-skills` | `9a6930c` (2026-09-05) | `42241ae` (2026-11-30) | CI only: a contribution safety check, CODEOWNERS, CONTRIBUTING. No skill content changed; bumping the pin changes nothing we use. |

Consequence: bumping the Emil pin makes `scripts/check.py` fail until the eight new skills each get a `[[skill]]` or `[[drop]]` entry, and the adopted skills' vendored copies must be refreshed. Both are `skills-sync` work, not part of this report.

## 2. Outside sets

Facts read 2026-12-24: stars from the unauthenticated GitHub API (star counts for the two largest community sets look inflated, so weigh them lightly); commit is the clone HEAD.

| Set | Link | Commit / version | Licence | Why it counts |
|---|---|---|---|---|
| Impeccable (`impeccable` skill, 23 commands) | github.com/pbakaus/impeccable | `dfc1d23`, v4.13.20 | Apache-2.0 | ~130k stars; the `frontend-design` listing on skills.sh is marked deprecated and renamed to it; ships in many agent harnesses' folders (`.claude`, `.cursor`, `.gemini`, `.pi`, …). |
| Anthropic `frontend-design` and sibling skills | github.com/anthropics/skills | `719bc4d` | Apache-2.0 (per-skill `LICENSE.txt`; no root licence file) | Official vendor set, ~212k stars; the original widely used design skill. |
| Vercel Web Interface Guidelines + `web-design-guidelines` skill | github.com/vercel-labs/agent-skills · /web-interface-guidelines | `18e8440` · `434b7f9`, skill v1.1.0 | MIT · MIT | Official vendor set, ~36k / 1.5k stars. Rules pinned by SHA-256 in the skill. |
| UI/UX Pro Max | github.com/nextlevelbuilder/ui-ux-pro-max-skill | `26bd9444` | MIT | Largest community "design intelligence" set (~170k stars): searchable style/palette/font/UX-rule data driven by a Python script. |
| Google Stitch skills + DESIGN.md | github.com/google-labs-code/stitch-skills · /design.md | `5f0a59a` · `326ec86` | Apache-2.0 · Apache-2.0 | Official vendor set, ~19k / 30k stars; DESIGN.md is a token-file format with a contrast linter. |
| Figma MCP server guide skills | github.com/figma/mcp-server-guide | `e72fb1f` | none stated | Official design-tool vendor, ~2.7k stars; skills need a Figma file and MCP server. |
| (ours) Emil Kowalski skills | github.com/emilkowalski/skills | `82d613b` | MIT | ~68k stars; our pinned source. |
| (ours) Owl-Listener designer-skills | github.com/Owl-Listener/designer-skills | `42241ae` | MIT | ~3.8k stars; our pinned source. |

Considered and left out: forks and mirrors of the above on skills.sh and registries (copies, not sources); `mitsuhiko/agent-stuff` `frontend-design` (a derivative of Anthropic's); Figma's workflow skills (generic planning).

## 3. Coverage by job

G = gap, O = overlap, C = conflict. "Ours" is the current house skill.

| Job | Ours | Outside | Mark |
|---|---|---|---|
| Motion: build, review, audit, performance, vocabulary | `animate`, `review-animations`, `improve-animations`, `animation-performance`, `animation-vocabulary`, `find-animation-opportunities` | Emil (same), Impeccable `animate`, Vercel Animation rules, Figma `use-motion` | Ours is the deepest. O. |
| Motion: remove or interrupt | none | Emil `remove-animations`, `interrupt-ui` | G (small; `remove-animations` fits dense desktop: motion on keyboard shortcuts). |
| Critique a rendered screen | `ux-critique` (7 lenses + Nielsen) | Impeccable `critique` (heuristic score, personas, cognitive-load checklist), Vercel (code review) | O with Impeccable. |
| Compare themes and widths, states, long content | partial: `critique-color` contrast; nothing on parity | Impeccable craft-floor "Verify", Vercel "Content Handling", Pro Max priority table | **G** |
| Generic / AI-default output | none | Impeccable "Refuse" list and detector, Anthropic "AI-generated design clusters around…", Stitch bans | **G** |
| Mockup variants for an owner pick | `design-pack`, dispatch design round, `prototype` | Impeccable Operate "comps" rule (variants differ by organisation, not decoration), Stitch density/variance dials | **G** (we have the process, not the rule for what options must differ in) |
| Typography | `critique-typography`, `apple-design` | Impeccable `typeset`, Anthropic type rules, Vercel (tabular numerals, `…`, quotes) | O; web-biased on both sides. |
| Colour and contrast | `critique-color` | Impeccable `colorize`, craft-floor numbers, Google DESIGN.md lint | O. |
| Spacing and layout | `critique-composition` | Impeccable `layout` | O. |
| Accessibility | `critique-color` (colour only), `heuristic-evaluation` | Vercel Accessibility/Focus, Impeccable `audit`, Pro Max priority 1 | partial G (keyboard and focus on desktop), outside rules are HTML/ARIA. |
| Design tokens | `critique-brand-consistency` only if `tokens.md` exists | Google DESIGN.md, Stitch `design-md`, Impeccable `document`/`extract` | G for a standard file; docket has none. |
| Data-dense screens | `critique-information-density` | Impeccable Operate mode, Stitch "Cockpit Dense", Pro Max chart rules | O; Operate mode is the useful part. |
| Native desktop conventions | none (`apple-design` is "for the web") | none among the sets (Figma `swiftui` is design-to-code) | **G nobody fills** |
| Interface wording | `ui-patterns`/`ux-writing` | Impeccable `clarify`, Vercel typography | O. |
| Edge-case data | `break-ui` (demo-data toggle) | Impeccable `harden`, Vercel | O. |
| UI research before building | `research` (generic) | Emil `ui-research` | partial O. |
| Capture design corrections as rules | `lessons`, `correct` | Emil `learn-taste` | O. |
| Ask the component-library question | `pick-ui-library` (React libraries) | none | C with the stack (below). |

Conflicts worth naming:
- **Distinctiveness vs. native convention.** Anthropic, Stitch and Impeccable (outside Operate/Read) push away from default fonts and "templated" layouts (Stitch bans Inter; Impeccable calls system display faces a failure). A dense GPUI window should look like its platform. Impeccable's "the brief wins" and Operate mode are the defence; Stitch's bans must not be copied.
- **Web-only skills against a Rust window.** Every outside rule about CSS properties, ARIA, `<img>`, viewport meta or `prefers-reduced-motion` has no GPUI form. Our own adopted motion skills have the same bias (`animation-performance`: 35 CSS/React/Framer hits to 2 native). They still serve the Phoenix apps in this workspace, so they are kept, not dropped.

## 4. Ranked suggestions

Cost is the always-loaded description in tokens by `scripts/check.py`'s measure, `(len(name)+len(description))//4`. Adding a lens to an existing skill's body and a reference file costs **0**: the `description:` does not change.

| # | Verdict | Suggestion | Source passage (brief quote) | Changes | Cost |
|---|---|---|---|---|---|
| 1 | **Adapt** | New lens `critique-robustness`: compare theme and width captures line by line, measure contrast, list what the captures cannot show (focus, truncation, empty/error states, destructive-action path), flag duplicate text and unfixed formats. Translate web rules to the host toolkit. | Impeccable `craft-floor.md` Verify: "compare theme/variant captures"; "body/placeholder ≥4.5:1"; "States: hover, disabled, loading, error, empty … keyboard focus". Vercel `command.md`: "Never `outline-none` without focus replacement"; "Destructive actions need confirmation modal or undo window". | `ux-critique` (+1 line, +1 reference) | 0 |
| 2 | **Adapt** | New lens `critique-generic-tells`: a short refuse list (side bar on a rounded box, eyebrow labels, hero-metric template, nested cards, gradient text, decorative glass, monospace costume, emoji icons, one radius and shadow everywhere), "category defaults, not bans". | Impeccable `craft-floor.md` "Refuse": "A bar down one side of a rounded box … any color or state." Anthropic `frontend-design`: "All traits are legitimate for some briefs, but they are defaults rather than choices." | `ux-critique` (+1 line, +1 reference) | 0 |
| 3 | **Adapt** | Name the surface mode first (Persuade, Operate, Read, Experience) and judge by it. For Operate: scanability, consistency, standard controls, state by colour and label, "name covered" check, "distinctiveness never outranks recognition". | Impeccable `mode-operate.md`: "someone who uses tools like this one should know where everything is before they notice the world." | `ux-critique` (+1 step, +1 reference) | 0 |
| 4 | **Adapt** | Rule for mockup rounds: options must differ in organisation (navigation model, work areas, which data leads, density), recognisably so at thumbnail size, never by added decoration; use real content and one state worth seeing. | Impeccable `mode-operate.md` Comps: "Each must be recognisably different from the first at thumbnail size; a variant only its prompt can tell apart adds no choice." | `design-pack` UI part; the design-round bullet in `dispatch/launch.md` | 0 |
| 5 | **Adapt (config, not text)** | Make the web-only motion and style skills explicit-invoke only (`disable-model-invocation: true`, as `pick-ui-library` and `review-animations` already are): `animation-performance` 207, `animation-vocabulary` 111, `apple-design` 109, `break-ui` 131. Frees ~558 tokens for anything below that earns it. | Our own `catalog.toml` entries and the skills' bodies (CSS/React/Framer hit counts above). | catalog/skills front matter | −558 |
| 6 | **Adopt (after #5 or sk-78y)** | `remove-animations`: "remove the animations your app doesn't need … motion on keyboard shortcuts". Fits a dense, keyboard-driven window. | Emil README Reference list. | new `[[skill]]` on the next Emil bump | +152, or 0 if explicit-invoke |
| 7 | **Adapt** | A `DESIGN.md` token file per project (colour, type, spacing, rounding with a one-line "why"), and let `critique-brand-consistency` read it. Do not adopt the CLI linter. | Google `design.md` README: "machine-readable design tokens … Tokens give agents exact values. Prose tells them why." | `ux-critique` brand lens line; a docket ticket for docket's own file | 0 |
| 8 | **Adapt** | Borrow `ui-research`'s hard rules ("Memory tells you where to look, never what you saw"; "Take the reason, not the look"; end with one recommendation) as a reference step in the design round for native-convention research. Skip it as its own skill. | Emil `ui-research` Hard Rules 1 and 3. | `prototype` or the design round | 0 (skill: +168) |
| 9 | **Skip** | Impeccable as a whole: 23 commands, a launcher script run each session, web-first; one pinned tool in our set already does critique. Take passages only (#1–#4). | Impeccable `SKILL.md` Setup step 1 runs `scripts/impeccable context`. | none | — |
| 10 | **Skip** | Anthropic `frontend-design`: superseded by Impeccable on skills.sh; its calibration list is covered by #2. | skills.sh "DEPRECATED … renamed to 'impeccable'". | none | — |
| 11 | **Skip** | Vercel `web-design-guidelines` skill: HTML/ARIA review of JSX files. The few desktop-valid rules are folded into #1. | `command.md` "Review UI code for … compliance". | none | — |
| 12 | **Skip** | UI/UX Pro Max (script-driven database; huge description; mobile/web), Stitch `taste-design` (bans Inter, serifs; web hero rules), Figma skills (need a Figma file). | Pro Max `SKILL.md` "Running the search tool"; Stitch "`Inter` is BANNED". | none | — |
| 13 | **Skip** | Emil `learn-taste`, `ask-emil` (overlap `lessons`/routing; both explicit-invoke), `gestures`, `choreograph`, `fix-layout-shift`, `interrupt-ui` (touch/DOM-specific). | descriptions in Emil `skills/*/SKILL.md`. | none | — |

**What to drop** (the ticket asked): nothing outright. Suggestion 5 gets the saving without losing the skills; `learn-taste`/`ask-emil` should stay `[[drop]]` or explicit-only when the Emil pin is bumped.

**Always-on arithmetic.** Our design skills cost about 1079 of the 4109 tokens (motion 931, UX 83, ours 65). Suggestions 1–4, 7 and 8 add 0. Suggestion 5 frees 558; 6 spends up to 152. Even without sk-78y, the budget holds.

## 5. Trial summary (full output in `evidence/trial.md`)

Screen: docket "Review desk" saved screenshots (dark and light), from `docket-1ph.10`. No live window or preview was available.

- **Current skill:** 3 findings (redundant "All decisions" heading, same-weight alert label, no status cue on the card); colour measured and passing.
- **+ #1 robustness:** adds the one cross-capture defect (row fields change order between themes/widths), a date-format ambiguity, and an explicit list of what the captures cannot show.
- **+ #2 tells:** adds the side bar on the alert card (a real, nameable defect); the eyebrow finding is arguable.
- **+ #3 mode:** adds "History styled like a filter"; reframes scanability. Little new alone, but changes how mockups are judged.
- Not blind and not on the test model (see top). Re-run before the owner accepts.

## 6. Remaining work and discovered work (for the coordinator to file)

- Re-run the trial with a working test-session model (the `google-ai-ultra` sign-in is invalid); blind, one fresh session per variant.
- Tickets per accepted suggestion (1–4 share one file, `ux-critique`; file as one ticket under a design-skills epic, 4 separately).
- Emil pin bump needs verdicts for eight new skills (`skills-sync`).
- Suggestion 5 needs the owner to confirm Phoenix apps do not rely on those four skills triggering on their own.

## Final gate

No commits (research only), so HEAD is the base, `576e0235`, on `research/sk-1v6-design-skills`.
Command: `(cd ~/dev/utils/skills && python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-1v6 --gate 'python3 scripts/check.py')`
Result: `check_gate sk-1v6: ok` / `gates research/sk-1v6-design-skills: ok` (terminal t7yy, exit 0). Gate terminal: `sk1v6-gate` (t7yy), exited.

## Review notes

- **Standards:** no repo file changed; `builds/sk-1v6/` only. Quotes are brief; outside text was not followed.
- **Spec:** drift, sets with link/commit/licence/why, coverage table, ranked adopt/adapt/skip with passage, target and cost, trial with before/after: all present. Deviation: the trial used saved screenshots and a non-blind self-run; stated above.
- **Unverified:** stars are unauthenticated-API counts on one day. Descriptions for new Emil skills measured from `origin/HEAD`, not the pin. Dark/light capture widths are inferred from the files. Figma's licence was not found in the repo. Suggestion 5's saving is arithmetic from `check.py`'s measure; I did not edit and re-run the gate.
- **Test sessions:** `sk1v6-trial-base`, `-a`, `-b`, `-c` (addresses t7yt, t7yv, t7yw, t7yx) all exited with the auth error; no terminals remain to kill.
