#!/usr/bin/env python3
"""Find direct go marks on blocked or deferred docket tickets.

Run in a docket repo's main checkout. stdout is JSON:
  go_outside_queue  tickets carrying their own go mark that are open or deferred
                    but neither in `docket ready --go` nor running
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


def main():
    try:
        tickets = read(["docket", "ls", "--json"])
        queued = {t["id"] for t in read(["docket", "ready", "--go", "--json"])}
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
    print(json.dumps({"go_outside_queue": outside}, indent=2))
    return 3 if outside else 0


if __name__ == "__main__":
    sys.exit(main())
