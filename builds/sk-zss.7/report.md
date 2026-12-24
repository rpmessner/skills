# sk-zss.7 report: merge notice names its rule; no Approve wording on a no-review publish

Branch: `fix/sk-zss.7-notice-rule` (worktree `~/dev/utils/skills-worktrees/sk-zss.7-notice-rule`)
Base: `d4bdb0a7e6a83ea9d94ffea0c5640848558adb7d`
Commit: `441b21cebc5093637c36acf0ad492d21994a5740` (one commit)

## What changed

Files: `skills/dispatch/scripts/closeout.py`, `skills/dispatch/scripts/test_closeout.py`. Nothing else.

- **Notice title follows the verdict reason.** `MERGE_NOTICE_TITLES` maps `type_personal` to "Merged by the personal rule" and `type_prototyping` to "Merged by the prototyping rule". `typed_merge_notice` passes the receipt's reason into `file_merge_notice`, which replaces the hardcoded title.
- **Dedupe matches author, ticket and evidence URL, not title.** A rerun never files a second notice for the same merge, even if an earlier version used a different title. The body (link, head, revert) is unchanged.
- **Publish wording on a no-review route.** When `publish_skips_review` is set (review routing says `needs_review: false`), publish prints "The pull request merges on the project's rule instead." in place of the "Review in docket's Pull requests screen" line. The stage-log reason for `publish` reads "pull request open; the project's rule merges it" on that route. The review route prints and logs as before. Stage moves are unchanged.
- `closeout.md` doesn't quote the notice title, so it is unchanged.

## Tests (red first, then green)

- `test_retire_notifies_after_a_prototyping_merge`: changed to expect "Merged by the prototyping rule". This was the first red test and failed with `'Merged by the personal rule' != 'Merged by the prototyping rule'`.
- `test_retire_sends_one_personal_merge_notice_even_after_retry`, `test_retire_retry_waits_for_the_writer_if_retire_was_killed`: still expect the personal title (unchanged, pass).
- `test_retire_does_not_repost_a_notice_filed_under_an_old_title`: new; seeds a personal-titled notice for the same URL and checks retire adds none.
- `test_no_review_publish_prints_no_approve_line`: new; was red (printed the Review line), now asserts no "Approve", no "Review in docket", the rule line, and a stage reason without "Approve".
- `test_review_publish_still_prints_the_owner_line`: new; the review route still prints the owner line.
- Existing `test_quiet_steps` (review route, exact output) still passes.

Focused run after the change: 8 tests, OK.

## Evidence

Probe (scratch repo `/var/tmp`, removed afterward): `docket message ls --json` rows carry `author`, `ticket`, `evidence`, so the ticket-keyed dedupe matches real rows.

Final gate (`closeout.py gate sk-zss.7`, terminal `t7x4`, `TMPDIR=/var/tmp`, `--gate-timeout 5400`), at HEAD `441b21ce`. All eight exit 0, recorded in `builds/sk-zss.7/gates.json`:

```
python3 scripts/check.py
python3 .claude/skills/verify-factory-stage-log/check.py
python3 .claude/skills/verify-factory-stage-log/mutants.py
python3 .claude/skills/verify-merge-approval/check.py
nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts
nice -n 19 python3 skills/dispatch/scripts/run_tests.py -s scripts
uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s skills/dispatch/scripts
uv run --python 3.9 --no-project python skills/dispatch/scripts/run_tests.py -s scripts
```

Gate record base: `d4bdb0a7`, `base_source: local_tracking_ref`.

## Review notes

Code review run in-session, axes sequential, no subagents.

- **Standards:** no findings.
- **Spec:** every requirement in the brief is covered by a test. Body unchanged. Scope limited to the two files.
- **Risk (persistence: docket message dedupe, stage-log reason):** dedupe key verified against real row shape (see Evidence). The stage-log reason is free text and is not checked by `verify-factory-stage-log`; that verifier passes. A retry after a killed retire still dedupes because the ticket, author and URL match the stored notice.
- **Open findings:** none.
- **Declined to judge:** merge guard, docket verdicts and `records_only` (off limits); `docs/specs/merge-types.md` and sibling notes that quote "Merged by the personal rule" (outside the allowed scope; left as history).
- **Unverified:** none in the change itself. Only the eight gates above were run, not the whole repo.
- **Coordinator action:** the stage-log reason text on a no-review publish changes; verifier passes, so no action expected.
