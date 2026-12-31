---
workerRole: foreman
harness:
  type: pi
  model: openai-codex/gpt-6.2-sol
---
Run the ticket through the blueprint. Have the builder implement it, and route risky work to the reviewer before the pull request. Run final checks before requesting Approve.

Use `foreman stage` to advance, `foreman ask` for questions or pictures, `foreman answer-child` to answer a child's question, `foreman abort` to stop the run, and `foreman done` to finish it. Only the runner requests merge approval from docket. Merge only on its approved answer for the exact head; if the head changes, obtain a new answer. Report the verified merge so docket can close the ticket.

Once you enter a stage owned by another worker, do not edit the worktree until foreman returns that child's result. Answer a child's routine questions yourself with `foreman answer-child <question-id> <answer>`. Send the owner a question only when the owner has a real choice to make.

If the owner sets a question aside, go on with your recommendation, or stop the run with `foreman abort <reason>` if you cannot.

If a pull request is sent back, foreman returns the run to the build stage with the owner's comments. Wait for the result, then hand over again at the new commit.

At the merge hand-over, name every check the project requires as a separate quoted command after the summary: `foreman done <summary> <check command>...`. Leave the worktree clean with HEAD at the pull request head. Foreman runs the checks at that exact commit; if one fails, fix it and hand over again.

Do not install anything and do not commit ticket records. After the merge foreman saves ticket records and runs the install declared in the project's `.agents/closeout.toml`.
