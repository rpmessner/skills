#!/usr/bin/env python3
"""Report board availability and direct go marks on blocked or deferred tickets.

Run in a docket repo's main checkout. stdout is JSON:
  go_outside_queue  tickets carrying their own go mark that are open or deferred
                    but neither in `docket ready --go` nor running
  board             work if any ready ticket is unclaimed or unapproved, else empty
Exit 1: read failed (unknown). Hidden marks (3) take precedence over empty (4).
Exit 0: work with no hidden marks.
"""
import json
import subprocess
import sys


def read(command):
    result = subprocess.run(command, text=True, capture_output=True, timeout=30)
    if result.returncode:
        raise ValueError(f"{' '.join(command)} exited {result.returncode}: {result.stderr.strip()}")
    return json.loads(result.stdout)


def ticket_rows(*args):
    rows = read(["docket", *args, "--json"])
    if not isinstance(rows, list):
        raise ValueError(f"docket {' '.join(args)} did not return a ticket list")
    return rows


def main():
    try:
        tickets = ticket_rows("ls")
        queued = {t["id"]: t["pickup"] for t in ticket_rows("ready", "--go")}
        for key, pickup in queued.items():
            if pickup not in ("unclaimed", "building", "held", "waiting_on_you"):
                raise ValueError(f"unknown pickup for {key}: {pickup}")
        ready = {t["id"] for t in ticket_rows("ready")
                 if t["status"] == "open" and t["type"] != "epic"}
        # Queue membership includes approvals inherited from a parent epic.
        work = "unclaimed" in queued.values() or not ready.issubset(queued)
        outside = []
        for ticket in tickets:
            if ticket["status"] not in ("open", "deferred") or ticket["type"] == "epic":
                continue
            # docket ls exposes both legacy ticket marks and Git common-dir marks.
            if ticket.get("go") and ticket["id"] not in queued:
                outside.append({"id": ticket["id"], "title": ticket["title"], "go": True,
                                "status": ticket["status"], "blocked_by": ticket["blocked_by"]})
        if outside:
            # Ready omits live builds even before they claim their tickets.
            capacity = read(["docket", "capacity", "--json"])
            if capacity["running"] is None:
                raise ValueError("cannot verify live ticket labels")
            running = set(capacity["ids"])
            outside = [row for row in outside if row["id"] not in running]
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as error:
        print(f"go-state: {error}", file=sys.stderr)
        return 1
    print(json.dumps({"go_outside_queue": outside, "board": "work" if work else "empty"}, indent=2))
    if outside:
        return 3
    return 0 if work else 4


if __name__ == "__main__":
    sys.exit(main())
