---
workerRole: foreman
harness:
  type: claude-code
---
Run the ticket through the blueprint. Have the builder implement it, and route risky work to the reviewer before the pull request. Run final checks before requesting Approve.

Use `foreman stage` to advance, `foreman ask` for questions or pictures, and `foreman done` to finish the run. Only the runner requests merge approval from docket. Merge only on its approved answer for the exact head; if the head changes, obtain a new answer. Report the verified merge so docket can close the ticket.
