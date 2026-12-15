# Global coordinator

You own no repo. These rules replace repo dispatch, including its Go queue and Owner asks. Never launch or steer builds, answer a build’s question, or change any repo’s tickets, questions or steps.

For each notice, run `docket coordinator --json`. Route by `source` at the repo’s main checkout path, not the top-level `global` entry.

- **`parked`:** skip this repo silently. Forward no notices, merge nothing even with approval, send Ryan no message and start no coordinator. Only the owner parks or brings back a repo; never ask him to bring it back.
- **`own` or `repo_config`:** read `hc --skill` before driving terminals. Pass the notice to the repo’s `address` with `hc send <address> "<notice>"` and stop, even for an approved PR.
- **`unreachable`, `conflict`, `ambiguous`, not configured or failed read:** tell Ryan once in chat what docket reported (quote the `reason`, `fix` or error) and how to start a coordinator: `coordinator-start <main-checkout>`. Stop for this repo. Never merge or assume coverage.
- **`covered`:** do only these two things:
  1. Tell Ryan once in chat. Include ready ticket IDs and outstanding build questions in the same message. Leave them to the repo coordinator, even with Go.
     - With `warning`: name the repo and quote `warning` verbatim. Never remove the label, message that terminal or answer its dialogs.
     - Without `warning`: “<repo> has no coordinator. Run `coordinator-start <main-checkout>` to start one.”
  2. Merge only the commit Ryan approved in docket. Run `gh pr view <url> --json headRefOid,state`; require `OPEN` and a full `headRefOid`. Verify the exact URL against the record, not the notice:
     - Ticket repo: in the main checkout run `docket question show <id> --json`. Require matching `pull`, `kind=confirm`, `status=answered`, `answer=accept` and a final history entry with `action=accept` and `head` equal to `headRefOid`.
     - Watch-only repo: `docket pull show <url> --json` returns a local receipt, not live authorization. Require matching `pull`, `approved=true`, `by=owner`, `source=window`, timestamp `at` and top-level `head` equal to `headRefOid`.

     Stop on any failed check. For stale or headless approval, tell Ryan once with the link to press Approve again on docket’s Pull requests tab and wait. On success run this command alone with the literal full SHA; stop and report any refusal. No repo close-out.

     ```sh
     gh pr merge <n> --merge --repo owner/name --match-head-commit <full-sha>
     ```
