#!/usr/bin/env python3
"""Antigravity PreToolUse hook adapter for the shared ~/.claude/hooks/ guards (Python 3.9+).

Reads an agy PreToolUse JSON payload on stdin, runs the same checks as
pi/house-guard/index.ts (check-file.py + docket-owner.py, block-dangerous-shell.sh,
block-sensitive-commit.sh), and always exits 0 with a valid JSON decision on stdout
so agy never fails open on a hook error.
"""
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote, urlparse


TIMEOUT = 15
SHELL_HOOKS = ('block-dangerous-shell.sh', 'block-sensitive-commit.sh')
UNICODE_SPACE = re.compile(r'[\u00A0\u2000-\u200A\u202F\u205F\u3000]')


def hooks_dir():
    override = os.environ.get('HOUSE_GUARD_HOOKS_DIR')
    return Path(override) if override else Path.home() / '.claude' / 'hooks'


def check_file_script():
    return Path(__file__).resolve().with_name('check-file.py')


def normalize_target(raw):
    path = UNICODE_SPACE.sub(' ', raw)
    if path.startswith('@'):
        path = path[1:]
    if path == '~' or path.startswith('~/'):
        return str(Path.home()) + path[1:]
    if path.startswith('file://'):
        parsed = urlparse(path)
        return unquote(parsed.path)
    return path


def check_destination(request, hdir):
    hook = hdir / 'docket-owner.py'
    try:
        result = subprocess.run(
            [sys.executable, '-I', str(check_file_script()), str(hook)],
            input=json.dumps(request),
            text=True,
            capture_output=True,
            timeout=TIMEOUT,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        return f'BLOCKED: docket-owner.py: {exc}'
    if result.returncode == 0 and result.stdout.strip() == 'allow':
        return None
    detail = result.stderr.strip() or f'exit {result.returncode}'
    return f'BLOCKED: docket-owner.py: {detail}'


def check_command(command, cwd, hdir):
    refusal = check_destination({'command': command, 'cwd': cwd}, hdir)
    if refusal:
        return refusal
    payload = json.dumps({'tool_name': 'Bash', 'tool_input': {'command': command}, 'cwd': cwd})
    for name in SHELL_HOOKS:
        hook = hdir / name
        try:
            result = subprocess.run(
                [str(hook)],
                input=payload,
                text=True,
                capture_output=True,
                timeout=TIMEOUT,
            )
        except (OSError, subprocess.SubprocessError) as exc:
            return f'BLOCKED: house-guard could not run {hook} ({exc}).\nCommand: {command}'
        if result.returncode == 0:
            continue
        if result.returncode == 2:
            return result.stderr.strip() or f'BLOCKED: {hook} refused the command.'
        detail = result.stderr.strip() or f'exit {result.returncode}'
        return f'BLOCKED: house-guard could not run {hook} ({detail}).\nCommand: {command}'
    return None


def evaluate(event, hdir=None):
    if not isinstance(event, dict):
        return 'BLOCKED: house-guard received invalid PreToolUse payload.'
    tool_call = event.get('toolCall')
    if not isinstance(tool_call, dict):
        return 'BLOCKED: house-guard missing toolCall in PreToolUse payload.'
    name = tool_call.get('name')
    args = tool_call.get('args')
    if name not in ('run_command', 'write_file', 'edit_file'):
        return None
    cwd = event.get('cwd')
    if not isinstance(cwd, str) or not cwd:
        return 'BLOCKED: house-guard missing cwd in PreToolUse payload.'
    if not isinstance(args, dict):
        return f'BLOCKED: house-guard missing args for {name}.'
    hdir = hooks_dir() if hdir is None else Path(hdir)
    if name == 'run_command':
        command = args.get('CommandLine')
        if not isinstance(command, str):
            return 'BLOCKED: house-guard missing CommandLine for run_command.'
        return check_command(command, cwd, hdir)
    raw_path = args.get('Path')
    if not isinstance(raw_path, str) or not raw_path:
        return f'BLOCKED: house-guard missing Path for {name}.'
    return check_destination({'path': normalize_target(raw_path), 'cwd': cwd}, hdir)


def main():
    try:
        event = json.load(sys.stdin)
        reason = evaluate(event)
    except Exception as exc:
        reason = f'BLOCKED: house-guard internal error: {type(exc).__name__}: {exc}'
    if reason:
        print(json.dumps({'decision': 'deny', 'reason': reason}))
    else:
        print(json.dumps({'decision': 'allow'}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
