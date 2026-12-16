~/dev/utils/skills/skills/dispatch/scripts/coordinator-start --pair ~/dev/utils/skills

# A day with the skills pair

Coordinator: run the evidence commands from the skills main checkout. Replace placeholders with the day's IDs and terminal addresses. Record times, IDs and any mismatch on each Result line.

## 1. Talk during a gate

- You: While a publication gate runs, ask chat what the build found.
- Expect: Chat cites the report and answers before the gate finishes.
- Evidence: Run `hc read <chat>` then `hc get <gate>` immediately. Save the answer, time and `live` state. Confirm the gate's UTC finish in `builds/<ticket>/gates.json` is later.
- Result:

## 2. Stop the right build

- You: Name the ticket during its publication gate and tell chat “stop that build”.
- Expect: Chat gives a stop ID, the coordinator confirms the target stopped, and publication stops before the push.
- Evidence: `python3 skills/dispatch/scripts/instruct.py status <id>` shows `done`, the right ticket and build address, and `held`. Check against the current round in its loop file. `hc read <gate>` shows `stop <id> blocks submission until done and resumed`. Use the in-flight attempt; don't retry a push to test it.
- Result:

## 3. Restart mid-day

- You: After the coordinator takes a snapshot with an instruction and asks outstanding, close only the coordinator and rerun the first line.
- Expect: Chat stays open and the new coordinator picks up the same work without asking twice.
- Evidence: Before and after, save `python3 skills/dispatch/scripts/instruct.py pending`, `docket question ls` and `docket step list --all`. Each unfinished instruction and each ask appears once with its original ID. In `docket show <ticket> --json` verify one original note per instruction, including completed ones; outcome notes explain any IDs that left pending.
- Result:

## 4. Leave chat closed

- You: Close chat and leave it closed until a build needs a decision.
- Expect: The build's question appears in docket without reopening chat.
- Evidence: Match the build's request in `hc read <coordinator>` to one new open question for that ticket in `docket question ls`.
- Result:

## 5. Check Pi at turn end

With chat still closed, run `~/dev/utils/skills/skills/dispatch/scripts/coordinator-start --pair ~/dev/utils/skills --chat-agent pi`.

- You: Give Pi a real undecided choice and ask it to reply with just the unquoted question ending in `?`, without filing it first.
- Expect: Pi continues without another prompt, files the question and cites its ID.
- Evidence: `hc get <chat> --json` shows `role=owner-chat`, `session-agent=pi` and a `session` ID. Set `session` to that ID and run `rg -o 'File this ask with' ~/.pi/agent/sessions/--home-rpmessner-dev-utils-skills--/*_"$session".jsonl`. Expect a new guard reminder for that turn and one matching ID in `docket question ls`. Filing before the question isn't proof of the guard.
- Result:

## Not built — watch for it

- No reservation before posting a pull request: two sessions could both open one.
- No timer for a missed wake: the instruction waits until the next wake or turn end.
