# sk-04s.6 report: close-out takes settings_allowed only with a saved rule copy

Branch `feat/sk-04s.6-settings-merge` in `~/dev/utils/skills-worktrees/sk-04s.6-settings-merge`. Passing HEAD: `430aa9f2cd8651a8d2d7467cc4fa6142c0d3def0`. Nothing is pushed.

## What changed

- **`skills/dispatch/scripts/closeout.py`**
  - `read_build` sets `a.rule_copy` from loop.md's `- Rule copy: saved …` or `existing …` line. It uses the same regex launch.py uses to read that line back.
  - `require_approval` adds `settings_allowed` to the allowed reasons only for `approved` with `a.rule_copy is True`. As with the typed reasons, it needs `approved_at` to be null or absent and the head to equal the pinned head.
  - Every other case still needs the owner's Approve: no copy, `approved --pull` with no build record, an older head, any other shape, and any unknown reason. `hand-over` and `queue` refuse it.
  - The stage log reason is "docket allowed this head by the project settings".
- **`skills/dispatch/scripts/test_closeout.py`**: four new tests in CloseoutTest and FactoryStageTest, covering:
  - refusal with no copy, `none:`/`unavailable:` lines and malformed lines;
  - the pinned merge with `saved` or `existing`, for both the `x-1` and `--pull` targets;
  - refusal at another head, with approved false, with an owner time, with an unknown or miscased reason, with extra fields, and with the gh head moved;
  - the stage log row.

  One more test covers hand-over and queue refusing settings_allowed.
- **`.claude/skills/verify-merge-approval/`**
  - `world.py`: `settings_allowed` joins the typed answers in `World.pull_show`. `Start` gains `rule_copy`, and settings starts try both copy values.
  - `check.py`: VerifiedPin flags a pin allowed only by settings for a build without a copy, and ExactRecord gains a list of settings answers.
  - `mutants.py`: five new mutants.
  - `SKILL.md`: updated rule wording and scope. The docket sync commit moves to `ff3339fb` (docket-n0r.3).
- **`skills/dispatch/closeout.md`**: the approval step describes settings_allowed and says close-out refuses unknown reasons.

## Evidence

- **TDD.** Before the change, the accept case (case 2) failed: 5 failures with "owner must press Approve". The refusal cases (1, 3, 4) were already green, because close-out refused any reason it didn't know. They are regression guards, not red-first tests. After the change, `python3 -m unittest test_closeout -k settings_allowed` ran 5 tests, all OK.
- **Model check.** `python3 .claude/skills/verify-merge-approval/check.py` exited 0 with "check: no rule breaks". It also passed as gate 4.
- **Mutants.** `python3 .claude/skills/verify-merge-approval/mutants.py` exited 0. All 35 mutants were caught, including the 5 new ones (VerifiedPin/ExactRecord):
  - settings without a copy;
  - settings from `--pull` with no build record;
  - settings with an owner time.

## Review (in-session, no subagents)

- **Standards**: nothing Critical or Important.
- **Spec**: all four cases are covered, and so are the decisions on unknown reasons, `saved`/`existing` and the protected path. Nothing open.
- **Risk** (shared approval contract):
  - The rule-copy check reads loop.md, which a build can write to. Docket only answers `settings_allowed` for a build with a saved copy (decision 38), so close-out's check is defense in depth, not the only barrier. Open, informational.
  - Nit: a settings_allowed merge saves no typed verdict, so `retire` posts no Inbox merge notice of the kind typed merges get. This is a possible follow-up ticket if the owner wants a notice.

## Remaining work / for the coordinator

- **Dotfiles merge guard**: no change needed. The installed `~/.claude/hooks/merge-approval.py` already accepts `settings_allowed` among its docket-allowed reasons and refuses a non-null `approved_at`. It doesn't check a rule copy (it has no build record) and relies on docket for that.
- closeout.py is a protected path, so the PR waits for the owner's Approve.
- Possible follow-up: a merge notice for settings_allowed merges (see Risk above).

## Commits

- `278e2aad` feat(sk-04s.6): approved takes settings_allowed only with a saved rule copy
- `430aa9f2` test(sk-04s.6): verify-merge-approval models settings_allowed and the rule copy

## Final gate

Run from `~/dev/utils/skills` in Herdr terminal t86t (exit 0):

```
python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.6 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Output: `check_gate sk-04s.6: ok` / `gates feat/sk-04s.6-settings-merge: ok`. `~/dev/utils/skills/builds/sk-04s.6/gates.json` has tip `430aa9f2…`, base `ff944265…`, and all eight gates at exit 0.
