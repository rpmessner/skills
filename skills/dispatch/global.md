# Global coordinator

Merge only for repos without a repo coordinator of their own.

You own no repo. These rules replace repo dispatch. Never launch or steer builds, answer a build’s question, or change any repo’s tickets, questions or steps.

For each notice, run `docket coordinator --json`. Route by `source` at the repo’s main checkout path, not the top-level `global` entry.

- **`parked`:** skip this repo silently. Forward no notices, merge nothing even with approval, send Ryan no message and start no coordinator. Only the owner parks or brings back a repo; never ask him to bring it back.
- **`own` or `repo_config`:** read `hc --skill` before driving terminals. Pass the notice to the repo’s `address` with `hc send <address> "<notice>"` and stop, even for an approved PR.
- **`unreachable`, `conflict`, `ambiguous`, not configured or failed read:** tell Ryan once in chat what docket reported (quote the `reason`, `fix` or error) and how to start a coordinator: `coordinator-start <main-checkout>`. Stop for this repo. Never merge or assume coverage.
- **`covered`:** do only these two things:
  1. Tell Ryan once in chat. Include ready ticket IDs and outstanding build questions in the same message. Leave them to the repo coordinator, even if the owner has scheduled the work.
     - With `warning`: name the repo and quote `warning` verbatim. Never remove the label, message that terminal or answer its dialogs.
     - Without `warning`: “<repo> has no coordinator. Run `coordinator-start <main-checkout>` to start one.”
  2. Ticket repos only. In the repo’s main checkout use `gh pr view <number> --repo <owner/name> --json headRefOid,state,baseRefName,statusCheckRollup`. Confirm the PR is open into the repo’s configured base and no check is pending or failed. Use the full head SHA. Run `docket pull show <url> --json` and proceed only if it allows that exact head with `owner_approved`, `approval_carried`, `records_only`, `type_personal`, or `type_prototyping`. Run `gh pr merge <number> --merge --repo <owner/name> --match-head-commit <sha>` immediately, alone in that checkout. For missing or stale approval tell Ryan once with the link to press Approve on docket’s Pull requests tab for the current head and wait. Report guard refusals and stop. Recheck before any retry. No watch-only merges or repo close-out.
