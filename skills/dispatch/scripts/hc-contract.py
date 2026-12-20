#!/usr/bin/env python3
"""Check Dispatch's live Herdr CLI contract on a throwaway terminal."""

import json
import os
import subprocess
import sys
from uuid import uuid4

from hc_version import hc_version


SHELL = 'while IFS= read -r line; do printf "received: %s\\n" "$line"; done'


def hc(*args, missing_ok=False):
    call = f'hc {args[0]}'
    env = None
    if args[0] == 'wait':
        # Check the explicit target, not messages to the terminal running this script.
        env = os.environ.copy()
        env.pop('HC_TERMINAL_ID', None)
    try:
        reply = subprocess.run(['hc', *args], capture_output=True, text=True,
                               errors='replace', timeout=5, env=env)
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError(f'{call}: {exc}') from exc
    if missing_ok and reply.returncode == 3:  # hc not_found
        return
    if reply.returncode:
        raise ValueError(f'{call}: exit {reply.returncode}: {reply.stderr.strip()}')
    return reply.stdout


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def object_reply(*args):
    try:
        reply = json.loads(hc(*args))
    except json.JSONDecodeError as exc:
        raise ValueError(f'hc {args[0]}: invalid JSON') from exc
    require(isinstance(reply, dict), f'hc {args[0]}: expected a JSON object')
    return reply


def check(name, labels, selectors):
    row = object_reply('run', '--bg', '--no-notify', '--json', '--name', name,
                       *selectors, '--', 'sh', '-c', SHELL)
    address = row.get('address')
    require(isinstance(address, str) and address and row.get('state') == 'live',
            'hc run: expected a live terminal address')
    rows = object_reply('ls', *selectors, '--json').get('terminals')
    require(isinstance(rows, list) and len(rows) == 1 and isinstance(rows[0], dict)
            and rows[0].get('address') == address and rows[0].get('name') == name
            and rows[0].get('state') == 'live', 'hc ls --label: expected the one live check terminal')
    row = object_reply('get', address, '--json')
    found_labels = row.get('labels')
    require(row.get('address') == address and row.get('state') == 'live'
            and isinstance(found_labels, dict)
            and all(found_labels.get(key) == value for key, value in labels.items()),
            'hc get: expected a live terminal with the check labels')

    hc('send', address, name)
    wait = object_reply('wait', address, '--timeout', '1', '--json')
    require(wait.get('terminal') == address and wait.get('reason') == 'timeout'
            and wait.get('ended') is False,
            f'hc wait: expected a timeout on the live terminal; got {json.dumps(wait, sort_keys=True)}')
    # A tty can echo the sent line even when the shell never receives it.
    expected = f'received: {name}'
    require(expected in hc('read', '--lines', '0', address).splitlines(),
            'hc read: missing the shell reply to hc send')
    read = object_reply('read', address, '--json')
    text = read.get('text')
    require(read.get('complete') is True and isinstance(text, str) and expected in text.splitlines(),
            'hc read --json: expected a complete screen with the shell reply')
    return address


def main():
    try:
        version = hc_version()
    except (OSError, subprocess.SubprocessError, ValueError) as exc:
        sys.exit(f'hc contract failed: hc --version: {exc}')

    name = f'hc-contract-{uuid4().hex[:16]}'
    labels = {'ticket': 'sk-d0k-check', 'scratch': '1', 'contract': name}
    selectors = [arg for key, value in labels.items() for arg in ('--label', f'{key}={value}')]
    address = None
    failures = []
    try:
        address = check(name, labels, selectors)
    except ValueError as exc:
        failures.append(str(exc))
    finally:
        # Clean up by our unique name even if run allocated a terminal but lost
        # its reply. Do not use a possibly broken response to select a victim.
        for operation in ('kill', 'rm'):
            try:
                hc(operation, name, missing_ok=address is None)
            except ValueError as exc:
                failures.append(f'{exc} (cleanup: {name})')

    if not failures:
        try:
            require(object_reply('ls', '--all', *selectors, '--json').get('terminals') == [],
                    f'hc ls --all --label: check terminal {name} still listed after cleanup')
        except ValueError as exc:
            failures.append(str(exc))
    if failures:
        sys.exit('hc contract failed: ' + '\n'.join(failures))
    print(f'{version} contract passed: run, ls --label, get, send, wait, read, kill, rm ({address} removed)')


if __name__ == '__main__':
    main()
