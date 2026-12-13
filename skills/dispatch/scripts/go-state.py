#!/usr/bin/env python3
"""Find approved or claimed docket tickets that `docket ready --go` does not show.

Run in a docket repo's main checkout. stdout is JSON:
  stale_claims      in_progress tickets with no live terminal labelled ticket=<id>
  go_outside_queue  tickets carrying their own go mark that are open or deferred
                    but absent from `docket ready --go` (blocked or deferred)
Exit 0: nothing found. 3: something found. 1: a read failed (state unknown).
"""
import json
import subprocess
import sys


def read(command):
    result = subprocess.run(command, text=True, capture_output=True, timeout=30)
    if result.returncode:
        raise ValueError(f"{' '.join(command)} exited {result.returncode}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def live_build(ticket_id):
    listing = read(["hc", "ls", "--label", f"ticket={ticket_id}", "--json"])
    return any(t.get("state") == "live" for t in listing["terminals"])


def main():
    try:
        tickets = read(["docket", "ls", "--json"])
        queued = {t["id"] for t in read(["docket", "ready", "--go", "--json"])}
        stale, outside = [], []
        for ticket in tickets:
            status = ticket["status"]
            if status == "closed" or ticket["type"] == "epic":
                continue
            marked = bool(ticket.get("go"))
            row = {"id": ticket["id"], "title": ticket["title"], "go": marked}
            if status == "in_progress":
                if not live_build(ticket["id"]):
                    stale.append(row)
            elif marked and ticket["id"] not in queued:
                outside.append({**row, "status": status, "blocked_by": ticket["blocked_by"]})
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as error:
        print(f"go-state: {error}", file=sys.stderr)
        return 1
    print(json.dumps({"stale_claims": stale, "go_outside_queue": outside}, indent=2))
    return 3 if stale or outside else 0


if __name__ == "__main__":
    sys.exit(main())
