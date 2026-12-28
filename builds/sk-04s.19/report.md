# sk-04s.19 build report

## What changed

`skills/dispatch/scripts/launch.py` and `skills/dispatch/scripts/closeout.py` now share `design_skip`. Launch still applies the same settings rule. Publish reads the current build's recorded skip once and uses it at admission, before push, and before opening the PR. A retired build's skip does not count, and an explicit pick still goes through approval verification. A design skip leaves visible review and try-it routing in place. No factory, docket, or settings changes.

Commit and passing HEAD: `bb06d21bd507567675eb387c9463882f0ab72aee`. Base: `03cb231e47213be7c738b73fec8695fcb15d24d2`. The worktree is clean. No push or PR was made from the build.

## Evidence

Red first: from `skills/dispatch/scripts`, `nice -n 19 python3 -m unittest test_closeout.FactoryStageTest.test_publish_reaches_gates_after_launch_skips_design` launched the design-labelled ticket successfully, then got exit 2 at publish instead of the deliberate gate's exit 1. The refusal was `design label and TICKET QUESTION PROPOSAL OPTION must agree`.

The same command passed after the fix. All five targeted CLI tests passed together. They cover the failing gate as a marker that publish got past design, refusal with the current skip absent or belonging to a retired build, review still required when it applies, try-it entered when it applies even if the design setting has since changed, and PR creation when review and try-it are both skipped by settings. PR creation used the existing fakes; no live GitHub PR was needed.

## Review notes

- **Standards:** Ready. No open findings. The existing factory stage table and settings policy are unchanged. The only new routing input distinguishes visibility from having a picture approval.
- **Spec:** Ready. Fixed the duplicate post-gate approval checks in `push` and `post_pull_request`; the full publish tests caught the latter after push. Both now use the same skip as admission. No open findings.
- **Risk:** Ready. The build's report and live design settings cannot grant a publication skip. The CLI refuses the same ticket with only the report claim or an earlier build's skip, despite live settings returning a skip. This is an executable check of the persisted decision boundary. Existing explicit-pick approval is left in place.

No remaining implementation work. No browser check was specified. No child agent or preview was started. Gate terminal `t1049` exited on its own.

## Final gates

From the main checkout, Herdr ran this command once after the commit:

```sh
cd ~/dev/utils/skills
TMPDIR=/var/tmp nice -n 19 python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-04s.19 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Exit 0. `check_gate sk-04s.19: ok` and `gates fix/sk-04s.19-design-skip-publish: ok`. The receipt at `~/dev/utils/skills/builds/sk-04s.19/gates.json` records all eight commands in order with exit 0 at the passing HEAD above. Log: `/var/tmp/sk-04s.19-design-skip-publish/gates.log`. `docket check` also returned valid with no errors and unrelated ticket warnings.
