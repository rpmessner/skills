# sk-xr6.119 build report

## Changed

- `skills/dispatch/scripts/closeout.py`: `publish` and `design-images` now retry a rejected `pr-assets` push once when Git reports `fetch first` or `non-fast-forward` for that ref. The retry builds on the new remote tip using the original reviewed blobs. A second rejection or unrelated push failure surfaces Git’s error without another attempt.
- Verification uses the pin that landed. `design-images` prints that pin; `publish` regenerates its evidence links and rechecks the resulting PR body before pushing the product branch. Other pushes and picture verification are unchanged.
- Commit and passing HEAD: `63ff62740ed4d5343aec025625d604169bdac0ca`. Worktree is clean.

## Evidence

- RED: `PYTHONPATH=skills/dispatch/scripts python3 -m unittest -v test_closeout.CloseoutTest.test_picture_publish_retries_and_posts_the_landed_pin` reproduced the original failure after `gates feat/demo: ok`: Git rejected `pr-assets` with `(fetch first)`.
- Mutation checks failed as expected when printing the discarded pin, allowing a third push, retrying a hook rejection, or omitting the final-body recheck.
- GREEN: eight focused CLI regressions passed. The fixture uses a real local bare remote and advances it immediately before the picture push. Both CLI paths published a pin containing both publishers’ files. Tests also covered a second `(non-fast-forward)` rejection, a hook rejection containing misleading `fetch first` text, and a failed body recheck that stopped the product branch and PR publication.

## Review notes

- **Standards — Ready.** No findings. The transition table distinguishes initial and retry outcomes and keeps error classification and Git effects separate. `git diff --check` passed against the brief’s base.
- **Spec — Ready.** No findings. Both commands use the shared bounded retry. Final URLs and the rechecked PR body name the verified pin, and unrelated pushes are untouched.
- **Risk — Ready.** No findings. The safety fact is that both pushes remain ordinary non-forcing Git updates; a rejected attempt cannot overwrite the competing tip, and a rebuild starts from that tip. Proven against a real bare remote through both CLI paths (level 4). A live GitHub race was not run; `gh` and docket responses were stubbed. Other errors, including remote-hook rejections, fail closed rather than retrying.

## Final gate

One run from `~/dev/utils/skills`, via Herdr `t99k`:

```sh
nice -n 19 env TMPDIR=/var/tmp python3 ~/dev/utils/skills/skills/dispatch/scripts/closeout.py gate sk-xr6.119 --gate-timeout 5400 \
  --gate 'python3 scripts/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/check.py' \
  --gate 'python3 .claude/skills/verify-factory-stage-log/mutants.py' \
  --gate 'python3 .claude/skills/verify-merge-approval/check.py' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts' \
  --gate 'uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts'
```

Exit 0; `~/dev/utils/skills/builds/sk-xr6.119/gates.json` records all eight exits as 0 on the passing HEAD above. Terminal output:

```text
check_gate sk-xr6.119: ok
gates fix/sk-xr6.119-picture-race: ok
```

No test agent sessions or preview were started. Build work is complete; branch publication and ticket close-out remain with the coordinator.
