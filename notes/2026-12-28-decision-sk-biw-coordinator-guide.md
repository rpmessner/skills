# Coordinator guide

Every new build uses this page. Don't use `launch.py` or `closeout.py` for one, and write no replacement for them: both are being deleted. A build that started on the old scripts may finish publishing with `closeout.py`, or with the steps below if that is simpler.

## Rules

1. Start only a ticket the owner approved, with a build slot docket granted.
2. One worktree and one branch per build.
3. Put the owner's questions on the board with `ask.py question`.
4. A visible change needs the owner's pick from pictures before it is built. A pick already on record counts.
5. The full checks pass once, on the final code, just before the merge.
6. Merge only when `docket pull show <url> --json` allows that exact commit.

## Start

1. Claim the ticket, redeem its grant with `docket slot redeem`, and make a worktree on a new branch from the current `origin/main`.
2. Write `builds/<ticket>/brief.md`: the builder guide, then the ticket ID, goal, worktree, branch, main checkout and your address. Add only facts the ticket lacks. Don't prescribe steps.
3. Start the agent with `hc run --bg --outlive-parent`, in the worktree, labelled `ticket=<ticket>`, `herdr.space=<build name>` and `docket.launch=<launch id>`. Use the usual mid-tier model. Return the slot with `docket slot launch-failed` only when you have proof the agent never started; never start a second one on a guess.

## Finish

1. Read the report and the diff. Send back real problems only. Get a separate review if the change is risky: saved data, merges, permissions or shared interfaces.
2. Push the branch and open a pull request with `gh`. Say in it that the full checks run just before the merge.
3. After the owner's Approve, merge the current main into the branch and run the repo's full checks once. If they pass, push that merge, confirm `docket pull show` still allows the new commit, and merge it at that commit.
4. If the checks fail or main conflicts, wake the same agent. A changed commit needs the owner's Approve again.
5. If main moves while the checks run, merge anyway only when the new commits touch no file or crate this build touches. Otherwise repeat step 3.
6. Close the ticket and remove the build's terminals and worktree, once nothing in it is unmerged.

## If something goes wrong

Tell owner-chat at once if work is lost or anything merges without approval. If a guard refuses one of these steps, don't work around it: note the exact refusal on sk-biw.
