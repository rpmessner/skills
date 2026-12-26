# sk-78y report: port fork changes onto main

Worktree: `~/dev/utils/skills-worktrees/sk-78y-fork-ports`, branch `feat/sk-78y-fork-ports`.
Rebased onto `origin/main` (`d4bdb0a7`) after the gate had first run at the old base `ed2d5639`. The rebase was clean (`git merge-tree` showed no conflicts; `launch.py` and `test_launch.py` were touched on both sides and merged without edits).

Gate result and the passing HEAD are in "Gates" below.

## Owner decisions

- **f9c73787** (drop five skills): taken. Ported as `74727574`, with the `flow` skill fix as `70401814`.
- **9be3f54d** (binding state machines, XState v6 on the newest beta): taken, as `9766b885`.

## Fork commits

| Fork commit | Status | Here | Notes |
|---|---|---|---|
| f5933509 | Ported | `a6ba6c3b` | `claude_command` passes `--autocompact 150000`. Start command for a Claude Code build: `claude --model claude-haiku-5-5 --permission-mode auto --autocompact 150000 …`. Test: `test_claude_builds_compact_at_150000_tokens`; `test_launch.py` expectations updated. |
| 688ca99f | Partly ported | `3b0249ae` | Brief-template text does not match this repo's template (`skills/dispatch/brief-template.md` has no Standing rules section). The three savings items (batch independent reads and checks, start from named line ranges, send long output to a file) went into the builder worker body, `factory/workers/builder/worker.md`. Test: `test_builder_savings.py`. The fork's compaction bullet was not ported (the brief named three items). Model-choice and search-helper lines were not taken. |
| 2e677344, 3843b63e, 89eb09ef | Ported | `6b2a3cfd` | `skills/design-pack/scripts/check-mermaid.cjs` draws each ```` ```mermaid ```` block headless with the bundle from `--mermaid` or `MERMAID_JS`, one fresh browser per block, time limit per block; exit 0 only if all draw. Missing bundle prints "Supply --mermaid <mermaid.min.js> or set MERMAID_JS to the Mermaid bundle the reader uses." and exits 1. The fork's default bundle path under a work checkout was removed. The `~` label change was not ported. Tests: `test_check_mermaid.cjs` (4). |
| bc70a6f7, ff2acba2, b33c8126 (walkthrough part) | Ported | `5d193c01`, `e7bcb018`, `137bd65a`, `da632d00` | Shared Playwright launcher (`playwright.cjs`, 5 tests) skips versions whose browser is missing and names the missing files. Walkthrough sizing, compact caption under 600px, press keys (`parseKey`, `parseOptions`, `parseViewport`), record-at-size, and probe waits (`WALKTHROUGH_PROBE_TIMEOUT_MS`, waitEnabled, focus wait). |
| b7776eee | Ported | `2048de8b` | `coordinator-start` derives a valid `hc` terminal name (`hc_name`: lowercase, invalid characters to `-`, leading non-alphanumerics stripped, 32 max, fallback `repo`). 4 new tests. |
| dbaec518 | Ported | `6469f893` | `closeout.py` waits for GitHub to show the pushed PR head on republish (`await_pushed_head`, 30 s, 2 s poll), then fails with `wrong PR head` if it never moves. The fork's `open_pull`/`live_pull` structure does not exist here, so the logic was ported into `post_pull_request`. 3 new tests. |
| f9c73787 | Ported (owner) | `74727574`, `70401814` | Five skills dropped, now `[[drop]]` entries with reasons. `README.md` and `catalog.toml` updated. `skills/flow/SKILL.md` no longer names the dropped skills (the owner's commit changed only the setup line; I also removed the Sonner pointer, which named `ask-sonner`). `scripts/test_check.py` pinned figures updated (16480 → 14294 chars, 2469 → 2130 legacy tokens). |
| 9be3f54d | Ported (owner) | `9766b885` | `principles/state-machine-skeleton` is binding for stateful features. `tdd` and `to-tickets` mention it. Not ported: a work-specific system name, fork ticket ids, the `~` erDiagram/Mermaid 11.4.1 claim, the vendored-bundle note, and the fork's `skills/dispatch/SKILL.md` hunk (no matching Rules slot in this repo's dispatch SKILL.md). |

Not taken, per the brief's do-not-take list: 5e80bd66, 7afafe70, the linked-repo and work-branch rules, and the model choices.

Walkthrough intermediate mix-up: the first ff2 take overwrote bc70's key-step lines in an intermediate commit (ff2 branched earlier than bc70). `e392227b` restores them by taking the union in `test_panel.cjs` from the fork's main `6f2a5cbc`. The message of `c532fc19` says so.

## Commits (on top of origin/main)

```
a6ba6c3b feat(dispatch): compact Claude Code builds at 150,000 tokens
3b0249ae docs(dispatch): batch steps, start from line ranges, send long output to a file
74727574 drop five skills to keep always-on cost under budget
9766b885 principles: state machines are binding for stateful features
6b2a3cfd design-pack: check every Mermaid block in a headless browser
5d193c01 walkthrough: skip Playwright versions whose browser is not installed
e7bcb018 walkthrough: record at a chosen size and press keys
da632d00 walkthrough: wait for enabled panel buttons in the probe
137bd65a walkthrough: wait for step 2 focus before the probe clicks the panel
2048de8b coordinator-start: derive a valid hc terminal name from the repo
6469f893 publish: wait for GitHub to show the pushed PR head
4a7e1215 scripts: update house budget measures after dropping five skills
70401814 flow: stop pointing at the five dropped skills
```

Each commit names its fork commit in the body (the `flow` and budget commits name f9c73787 too). Run `git log origin/main..HEAD` for the full messages.

## Red without the change

Each ported test was run against the pre-change code first:

- launch and claude harness: 1 failure at HEAD-before, green after.
- builder savings: red, then green.
- check-mermaid: `Cannot find module`, then 4/4 pass.
- walkthrough file contract (`test_walkthrough`): 11 of 15 failing without the change; green after.
- coordinator-start: 4 new tests fail without the change; suite 83 tests OK after.
- closeout: 8 fail on the HEAD copy (3 new); green after (8/8 for republish selection).

## Privacy check

```
git diff origin/main...HEAD | grep "^+" | grep -iE "<work names, employer, work paths>"
```

One hit: JavaScript `Infinity` in `test_walkthrough.cjs` (`step2DelayMs: Infinity`), not a work reference. Commit messages were checked with `git log origin/main..HEAD --format=%B | grep -iE "infinity|employer|foreman|work"`: only generic words ("work-specific", "worker"). No work path, employer, organisation or internal URL is in the diff or the messages.

The Mermaid check was not run against a real design pack. There is none in `builds/`, so I used `builds/sk-rep/plan.md` (has a mermaid block) as a stand-in.

## Browser checks not run

Playwright has no browser installed on this machine (`~/.cache/ms-playwright` is absent) and there is no `mmdc`. The brief says not to install one. Real output of `check-mermaid.cjs` with Playwright found at `/usr/lib/node_modules/@playwright/cli/node_modules/playwright-core`:

```
Playwright is installed, but its chromium browser is missing: ~/.cache/ms-playwright/chromium_headless_shell-1259/chrome-headless-shell-linux64/chrome-headless-shell
Set WALKTHROUGH_PLAYWRIGHT to a version that has its browser; ask before installing one.
```

exit 1. With no Playwright at all: `Playwright not found…`, exit 1. The browser-gated walkthrough and design-pack tests are skipped (`WALKTHROUGH_BROWSER_TEST` unset). Node suite: 34 tests, 23 pass, 0 fail, 11 skipped.

## Operator steps and notes

- **Harness links.** `skills/ask-sonner`, `migrate-to-shoehorn`, `scaffold-exercises`, `setup-pre-commit` and `git-guardrails-claude-code` are removed from this repo. Run `scripts/link.py --apply` to prune their links in `~/.claude/skills` and `~/.agents/skills`. Not run; it changes harness dirs.
- **Stale generated table on main (for a ticket).** `.claude/skills/verify-factory-stage-log/FactoryTables.tla` is committed with a `(<<"startup fallback", "prepare">> :> <<"build">>)` row, and `origin/main` has the same row. During the first gate runs the checkout showed this row removed (`check.py` writes the file from `factory.yaml`), so the tree was dirty after the gate. On the final gate run the file was not rewritten and the tree stayed clean. I did not confirm why the output changed between runs. I left the file alone; the ticket should decide whether the generated file is committed or ignored, and why the generator's output changed.

## Gates

**Status: passing at HEAD `70401814`.** All nine commands exit 0 (receipt `builds/sk-78y/gates.json`, `tip` = `70401814`, base `ff0b5170` = origin/main at the time).

- The first gate run failed once in the `scripts` suite: two `RenderedBudgetTest` pins were stale after the drop. Fixed in `4a7e1215`; the failing run is in `builds/sk-78y/gate-fail-1.log`.
- The run at `70401814` was first started, then the disk quota on the volume holding `/tmp/claude-1000` ran out during it. Its result was discarded, and the full nine-command gate was rerun after the quota was cleared.

Gate command list, in order (`gate.sh` in the scratchpad runs these through `closeout.py gate sk-78y --gate-timeout 5400`, with `TMPDIR=/var/tmp` for the closeout call):

1. `python3 scripts/check.py`
2. `python3 .claude/skills/verify-factory-stage-log/check.py`
3. `python3 .claude/skills/verify-factory-stage-log/mutants.py`
4. `python3 .claude/skills/verify-merge-approval/check.py`
5. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
6. `nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts`
7. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts`
8. `uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts`
9. `nice -n 19 node --test skills/walkthrough/scripts/test_*.cjs skills/design-pack/scripts/test_*.cjs`

`verify-factory-stage-log/check.py` writes `FactoryTables.tla` in the checkout (see the drift note above). The final run left the tree clean.
