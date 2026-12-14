"""Give docket-owner the tokens of a literal write, never shell syntax from file contents."""
import json
from pathlib import Path
import runpy
import subprocess
import sys


writes = runpy.run_path(sys.argv[1])["writes"]
request = json.load(sys.stdin)
path = Path(request["path"])
# Even a number-only edit or a truncation can change the global builds setting.
# Keep the edit text for content-sensitive records, e.g. legacy ticket front matter.
words = ["printf", "builds " + request["text"] + " .", ">"]
try:
    # A symlink can be either the owner record itself or an alias for one.
    for target in {path, path.resolve()}:
        writes([*words, str(target)], Path(request["cwd"]))
except (KeyError, ValueError, TypeError, RuntimeError, OSError, subprocess.SubprocessError):
    sys.exit("Docket: ask the owner through a docket question.")
print("allow")
