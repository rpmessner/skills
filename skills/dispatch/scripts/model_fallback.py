"""Host-local usage limits and evidence from the visible Pi screen."""
from datetime import datetime, timedelta, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tempfile


STATE = Path(os.getenv('XDG_STATE_HOME') or Path.home()/'.local/state') / 'dispatch'
DEFAULT_ORDER = ['openai-codex/gpt-6.3-astra', 'anthropic/claude-opus-5-5']
MODEL = r'[\w.-]+/[\w./:+-]+'


def catalog():
    listing = subprocess.check_output(['pi', '--list-models'], text=True, stderr=subprocess.PIPE, timeout=15)
    return {f'{parts[0]}/{parts[1]}' for line in listing.splitlines()
            if not line.startswith('No models') and len(parts := line.split()) >= 2
            and parts[:2] != ['provider', 'model'] and re.fullmatch(MODEL, f'{parts[0]}/{parts[1]}')}


def timestamp(value):
    if not isinstance(value, str):
        raise ValueError('invalid usage reset timestamp')
    normalized = re.sub(r'(\.\d+)(?=[Z+-]|$)', lambda m: m[1][:7].ljust(7, '0'), value)
    stamp = datetime.fromisoformat(normalized.replace('Z', '+00:00'))
    if stamp.tzinfo is None:
        raise ValueError('usage reset needs a timezone')
    return stamp


def reset_time(error):
    absolute = re.search(r'(?i)reset(?:s| at|s at|_at)?[:= ]+([0-9-]+T[0-9:.]+(?:Z|[+-]\d\d:\d\d))', error)
    if absolute:
        return timestamp(absolute[1]).isoformat()
    relative = re.search(r'(?i)(?:resets? in|try again in|retry after) ~?(\d+) (seconds?|minutes?|hours?)\b', error)
    if relative:
        unit = relative[2].lower().rstrip('s') + 's'
        return (datetime.now(timezone.utc) + timedelta(**{unit: int(relative[1])})).isoformat()


def limits():
    try:
        marks = json.loads((STATE/'limited.json').read_text())
    except FileNotFoundError:
        return {}
    if not isinstance(marks, dict):
        raise ValueError('invalid limited.json')
    now = datetime.now(timezone.utc)
    active = {}
    for name, mark in marks.items():
        if not isinstance(name, str) or not isinstance(mark, dict) or 'until' not in mark:
            raise ValueError('invalid limited.json')
        if mark['until'] is None or timestamp(mark['until']) > now:
            active[name] = mark
    return active


def update(model, error=None):
    if not re.fullmatch(MODEL, model):
        raise ValueError('expected provider/model')
    STATE.mkdir(parents=True, exist_ok=True)
    # Coordinators in different repos share marks, not their checkout locks.
    with (STATE/'limited.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        marks = limits()
        if error is None:
            marks.pop(model, None)
        else:
            marks[model] = dict(reason=error, until=reset_time(error))
        with tempfile.TemporaryDirectory(dir=STATE) as tmp:
            path = Path(tmp)/'limited.json'
            path.write_text(json.dumps(marks, indent=2) + '\n')
            path.replace(STATE/path.name)
        return marks


def choose(ticket, listed, marks, current=None):
    try:
        order = (STATE/'fallback').read_text().splitlines()
    except FileNotFoundError:
        order = DEFAULT_ORDER
    order = list(dict.fromkeys(s for line in order if (s := line.strip()) and not s.startswith('#')))
    if current in order:
        index = order.index(current) + 1
        order = order[index:] + order[:index]
    candidates = []
    for model in order:
        if not re.fullmatch(MODEL, model) or model not in listed:
            print(f'launch: skipping unlisted fallback {model}', file=sys.stderr)
        elif model != current and model not in marks:
            candidates.append(model)
    if candidates:
        return candidates[0]
    question = shlex.join(['docket', 'question', 'new', '--ticket', ticket, '--kind', 'choice',
                           '--title', 'Build model limit', '--ask', 'No available fallback. How should we proceed?',
                           '--option', 'Wait for reset', '--option', 'Choose another model', '--recommend', 'Wait for reset'])
    raise ValueError(f'no unlimited fallback; propose once: {question}')


# Pi renders the error above the editor, then the model in its status line.
# Never search scrollback, prompts, command echoes or the launch argv for a model.
FOOTER = re.compile(r'^(?:Current model: (\S+)|(?:.*\s{2,})?(?:\(([^() ]+)\) )?(\S+) • (?:off|minimal|low|medium|high|xhigh|max))$')
LIMIT = re.compile(r"(?:HTTP(?:/\d[.\d]*)? )?429\b|(?:rate[ _-]?limit(?:ed|_error)?|too many requests)\b|"
                   r"(?:you(?:'ve| have)? (?:hit|reached|exceeded) (?:your |the |a )?)?(?:extra[ -])?usage[ _-]limit\b|"
                   r"extra[ -]usage (?:is )?(?:disabled|exhausted|not enabled)", re.I)


def screen(address, listed):
    view = subprocess.check_output(['hc', 'read', '--lines', '0', address], text=True, timeout=10)
    lines = [line.strip() for line in view.splitlines() if line.strip()]
    rules = [i for i, line in enumerate(lines) if line.startswith('────')]
    if rules:
        # The editor sits between the two rules. An unfinished draft is not idle.
        if len(rules) < 2 or rules[-2] != rules[-1] - 1:
            raise ValueError('cannot verify empty Pi editor')
        body, footer = lines[:rules[-2]], lines[rules[-1]+1:]
    else:
        # Compact displays put the current model last, above optional Bifrost status.
        end = -2 if lines and 'Bifrost ·' in lines[-1] else -1
        body, footer = lines[:end], lines[end:]
    match = FOOTER.fullmatch(footer[0]) if footer else None
    if not match:
        raise ValueError('cannot verify current Pi model; inspect terminal')
    explicit, provider, name = match.groups()
    model = explicit or (f'{provider}/{name}' if provider else name)
    if '/' not in model:
        names = [item for item in listed if item.partition('/')[2] == model]
        if len(names) != 1:
            raise ValueError('ambiguous current Pi model')
        model = names[0]
    if not re.fullmatch(MODEL, model):
        raise ValueError('invalid current Pi model')
    bifrost = []
    for line in footer:
        if 'Bifrost ·' in line:
            tokens = re.findall(r'(?:^|\s{2,})(Bifrost · (?:on|off|pinned|auto))(?=$|\s{2,})', line)
            if len(tokens) != 1:
                raise ValueError('ambiguous Bifrost status')
            bifrost.extend(tokens)
    if len(bifrost) > 1:
        raise ValueError('ambiguous Bifrost status')
    return model, bifrost, body


# Pi prints this hint below a provider error; it is not later output.
PI_HINT = re.compile(r'If this looks like a pi bug, use /bug\b.*', re.I)


def refusal(body, native=None):
    """Return the limit error from hc's native error message, else from the screen's last line."""
    # Pi's own error text is not screen prose, and a wrapped screen error is split across lines.
    if isinstance(native, str) and LIMIT.search(native):
        return f'Error: {native.strip()}'
    if body and PI_HINT.fullmatch(body[-1]):
        body = body[:-1]
    if body and not (len(body) > 1 and re.search(r'(?i)\b(?:example|quote|sample|fixture)\b|```', body[-2])):
        error = body[-1]
        match = re.fullmatch(r'(?:Provider )?Error: (.+)', error, re.I)
        if match and LIMIT.search(match[1]):
            return error
    raise ValueError('no current provider limit error; inspect terminal')
