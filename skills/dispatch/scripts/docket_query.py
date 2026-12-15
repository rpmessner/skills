"""Read optional docket commands. Only an unknown command means legacy docket."""
import json
import subprocess


def unique_keys(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('duplicate JSON key')
    return obj


def query(*args):
    command = ['docket', *args, '--json']
    result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    if result.returncode == 2 and result.stderr.startswith('error: unknown command'):
        return None
    if result.returncode:
        raise ValueError(result.stderr.strip() or f"{' '.join(command)} exited {result.returncode}")
    data = json.loads(result.stdout, object_pairs_hook=unique_keys)
    if not isinstance(data, dict):
        raise ValueError(f"invalid {' '.join(command)} result")
    return data
