# sk-hcd: foreman coordinator's review (t807, 2026-12-26)

Received by hc from t807; saved verbatim below. Review only; nothing filed, nothing moved.

1. Is waiting for fm-0v5.11 right?
Yes for every step that changes a path, an output or a refusal text the runner reads. fm-0v5.11 closes on five runner skills builds from select to end with no missing-rule hold (tickets/fm-0v5.11.md, How to check), and the runner matches script text exactly (lib/foreman/runner/integration.ex @stale_gates; drive.ex "failed at gates"/"failed at merge" near :1005). A move in that window turns into holds and spoils the count.
Two things are safe sooner, because no foreman call site changes:
 a) The first half of each docket move: docket ships its command. Foreman resolves every script through one folder (config/runtime.exs:7, FOREMAN_DISPATCH_DIR) and calls nothing new until skills switches. Only the skills switch and the script deletion wait for fm-0v5.11.
 b) Row 6, if launch.py's command line stays the same: foreman has no call to model_fallback or harness code (rg in lib: none). But it is the code that failed in the first drive, so not before sk-0kq.12 (PR 385) merges.

2. Call sites per row (foreman lib; tests use the stub test/fixtures/runner/dispatch.py and literal command strings in test/foreman/runner_test.exs, which change with them).
 Row 1: instruct.py at repo_facts.ex:268 (status --json), hold.ex:452, hold.ex:609 (timeout key :604), and the recovery packet text at hold.ex:859 that tells an agent to run `instruct.py outcome`. repo_facts.ex:12 parses the instruction note's wire format directly, so docket must keep that format or return it in JSON. file-design-question.py at drive.ex:797. ask.py: no call.
 Row 2: go-state.py at commands.ex:63 (classed as may-act, though it is a read) and its abandonment list read at repo_facts.ex:229.
 Row 3: none. The runner already reads `docket capacity --json` itself (repo_facts.ex:78, :348-359) and only calls `launch.py prepare/go`. Condition: launch.py keeps refusing a start without a grant, with the same exit and text.
 Row 4: closeout.py records at drive.ex:1128; retire at :824, :1070, :1095 and hold.ex:425; install at :1034. If record/document publishing becomes a docket command, :1128 changes and the rest stay. closeout.py and loop_record.py are protectedPaths (factory.yaml:674-675): the new homes must be added there, which changes the table digest, so each such move costs a foreman pin bump, release rebuild and watcher restart. Batch them.
 Row 5: tally at commands.ex:81, parsed in lib/foreman/tally.ex (copy at test/fixtures/runner/tally/loop_record.py). validate_result.py at drive.ex:467, hold.ex:168, question.ex:94, question.ex:294 (comment packet.ex:73). repo_factory.py: no foreman call.
 Row 6: none.

3. Is row 5 one ticket? No, three, and I would refuse one.
 5a tally -> foreman: yes, after fm-0v5.11 (it is the measure fm-0v5.11 closes on; do not change it mid-count). It lives inside loop_record.py:1100-1255, a protected file that also writes the log, so this is a rewrite of a reader in foreman, then deleting the subcommand and foreman's fixture copy.
 5b validate_result.py -> foreman: split and later. Four skills worker files tell agents to run it (factory/workers/{reviewer,recovery,answerer,coordinator}/worker.md), and coordinator-run repos use those workers without foreman. Foreman must ship a `foreman` command first, then worker files switch; until every repo is on the runner a copy stays in skills.
 5c repo_factory.py: refuse. Its callers are launch.py and loop_record.py in skills (rg repo_factory); foreman reads the factory through the pinned checker (lib/foreman/factory_snapshot.ex:15), not through this file. Moving it would make skills depend on foreman.

4. Refuse, reorder, split.
 - Reorder: row 2 before row 1. go-state is a read; instruct and ask write owner records that the dotfiles guards protect.
 - Forwarding scripts must keep stdout JSON, exit codes and stderr text, not just the path. Each docket move gets three linked tickets: docket ships the command; foreman switches its call sites (blocked by the docket ticket); skills deletes the forwarder (blocked by the foreman ticket).
 - Rows 3 and 4 are split from each other: row 3 needs no foreman change, row 4 needs a pin bump.
 - Agree the gate runner and coordinator-start stay in skills: the runner calls gates only through closeout.py (drive.ex closeout/3 at :1352) and docket already calls coordinator-start by path.
 - Spec: docs/specs/factory-runner.md Non-goals already allows tally, validate_result.py and repo_factory.py in foreman (sk-q-a64a6cf1c1e68bb4); rows 1-4 need no spec change for foreman, only the path list at factory-runner.md:137.
