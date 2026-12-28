"""A fake GitHub and docket for one pull request. The real guard runs unchanged.

Each read of something that can change is a yield point: before it answers, the
explorer in check.py may let the world change. The model follows docket's pull
show verdict and GitHub's pinned merge of an open pull request.
"""
import importlib.util
import json
from pathlib import Path
import subprocess

HOOK = Path.home() / '.claude/hooks/merge-approval.py'

A, B = 'a' * 40, 'b' * 40
HEADS = (A, B)
NAME = {A: 'A', B: 'B'}
OWNER_REPO, NUMBER = 'o/r', '7'
URL = f'https://github.com/{OWNER_REPO}/pull/{NUMBER}'
BASE = 'main'
AT = '2026-12-19T10:00:00.123456789Z'
BLOCKERS = ['t-2', 'other-1.3']
TYPED_REASONS = ('type_personal', 'type_prototyping')
SETTINGS = 'settings_allowed'
PERMITS = (*TYPED_REASONS, SETTINGS)


class Unmodelled(Exception):
    """The code made a call the fake world has no answer for."""


class Start(tuple):
    """Pull state, receipts, records eligibility, carry, checkout policy and blockers."""
    __slots__ = ()
    (live, open, base, receipts, green, records, clean_merge, policy, blockers, typed) = (
        property(lambda s, i=i: s[i]) for i in range(10))

    def words(self):
        def names(heads):
            return ', '.join(NAME[h] for h in sorted(heads)) or 'none'
        return (f"start: head {NAME[self.live]}, {'open' if self.open else 'closed'} into {self.base}; "
                f"owner approved: {names(self.receipts)}; checks pass on: {names(self.green)}; "
                f"records only: {names(self.records)}; B can carry A: {self.clean_merge}; "
                f"{self.policy} checkout; blockers: {self.blockers}; A's typed rule: {self.typed or 'none'}")


def starts():
    subsets = [frozenset(s) for s in ((), (A,), (B,), HEADS)]
    empty = subsets[0]
    shapes = [(A, empty, False, 'open', 'none'), (A, subsets[1], False, 'recorded', 'open'),
              (A, subsets[2], False, 'unrecorded', 'none'), (B, empty, True, 'open', 'none'),
              (B, empty, True, 'recorded', 'unreadable')]
    ordinary = [Start((head, is_open, base, receipts, green, records, clean_merge, policy, blockers, None))
                for is_open in (True, False) for base in (BASE, 'release')
                for receipts in subsets for green in subsets
                for head, records, clean_merge, policy, blockers in shapes]
    typed = [Start((head, True, BASE, empty, frozenset(HEADS), empty, False, 'recorded', blockers, reason))
             for reason in PERMITS for head in HEADS for blockers in ('none', 'open')]
    return ordinary + typed


class World:
    def __init__(self, start, folder, pick=None, budget=0):
        self.folder = folder
        self.pick, self.budget = pick, budget
        self.live, self.open, self.base = start.live, start.open, start.base
        self.receipts, self.green, self.records = set(start.receipts), set(start.green), start.records
        self.clean_merge, self.policy, self.blockers = start.clean_merge, start.policy, start.blockers
        self.typed = start.typed
        self.was_allowed = set()
        self.merged = None
        self.trace = [start.words()]
        self.changes = 0
        self.reads = 0
        self.docket_answer = None

    def actions(self):
        other = B if self.live == A else A
        acts = [(f'a push moves the head to {NAME[other]}', lambda: setattr(self, 'live', other))]
        for h in HEADS:
            if h not in self.receipts:
                acts.append((f'the owner presses Approve for {NAME[h]}', lambda h=h: self.receipts.add(h)))
            if h in self.green:
                acts.append((f'checks stop passing on {NAME[h]}', lambda h=h: self.green.discard(h)))
            else:
                acts.append((f'checks pass on {NAME[h]}', lambda h=h: self.green.add(h)))
        if self.merged is None:
            acts.append((f"the pull request is {'closed' if self.open else 'reopened'}",
                         lambda: setattr(self, 'open', not self.open)))
        if self.blockers == 'unreadable':
            acts.append(('a foreign blocker becomes readable (open)', lambda: setattr(self, 'blockers', 'open')))
        if self.blockers == 'open':
            acts.append(('the ticket blockers close', lambda: setattr(self, 'blockers', 'none')))
        new_base = 'release' if self.base == BASE else BASE
        acts.append((f'the pull request is retargeted to {new_base}', lambda: setattr(self, 'base', new_base)))
        return acts

    def read(self, what):
        """A yield point. The start states cover every change before the first read."""
        self.reads += 1
        while self.pick and self.reads > 1 and self.budget:
            acts = self.actions()
            choice = self.pick(len(acts) + 1)
            if not choice:
                break
            label, apply = acts[choice - 1]
            apply()
            self.budget -= 1
            self.changes += 1
            self.trace.append('  world: ' + label)
        return lambda answer: self.trace.append(f'{what} -> {answer}')

    def state(self):
        return 'MERGED' if self.merged else 'OPEN' if self.open else 'CLOSED'

    def pull_show(self):
        if self.docket_answer is not None:
            if isinstance(self.docket_answer, Exception):
                raise self.docket_answer
            return self.docket_answer
        self.read('docket pull show (live head)')
        head, state, base, green = self.live, self.state(), self.base, self.live in self.green
        say = self.read('docket pull show (approval records)')
        if state != 'OPEN':
            reason = 'closed'
        elif self.policy == 'unrecorded':
            reason = 'unrecorded'
        elif self.policy == 'recorded' and base != BASE:
            reason = 'wrong_target'
        elif head in self.receipts:
            reason = 'owner_approved'
        elif base == BASE and head == B and self.clean_merge and A in self.receipts:
            reason = 'approval_carried'
        else:
            reason = 'stale' if self.receipts else 'missing'
        if reason in ('missing', 'stale') and base == BASE and head == A and self.typed:
            reason = self.typed
        # A work-branch project may allow records-only files even for an unrecorded pull.
        if reason in ('missing', 'stale', 'unrecorded') and base == BASE and head in self.records:
            reason = 'records_only' if green else 'checks_pending'
        say(f'head {NAME[head]}, {reason} before blocker check')
        if reason in ('owner_approved', 'approval_carried', *PERMITS):
            say = self.read('docket pull show (blockers)')
            reason = {'open': 'blocked', 'unreadable': 'unavailable'}.get(self.blockers, reason)
            say(reason)
        owner = reason in ('owner_approved', 'approval_carried')
        record = dict(version=1, pull=URL, head=head, approved=owner or reason in ('records_only', *PERMITS),
                      approved_at=AT if owner else None, reason=reason)
        if reason == 'approval_carried':
            record['approved_head'] = A
        if reason == 'blocked':
            record['blockers'] = BLOCKERS
        if record['approved']:
            self.was_allowed.add(head)
        encoded = json.dumps(record).encode()
        if reason == 'unavailable':
            raise subprocess.CalledProcessError(1, 'docket', output=encoded)
        return encoded

    def merge(self, pin):
        say = self.read(f'gh pr merge --match-head-commit {NAME.get(pin, pin)}')
        if self.state() == 'OPEN' and self.live == pin:
            self.merged = pin
            say('merged')
        else:
            say('GitHub refuses: head or state changed')

    def call(self, args):
        args = list(args)
        if args == ['docket', 'pull', 'checkout', URL, '--json']:
            return json.dumps(dict(checkout=str(self.folder), reason='tracked')).encode()
        if args == ['docket', 'pull', 'show', URL, '--json']:
            return self.pull_show()
        raise Unmodelled(' '.join(args))


class Patched:
    """Route subprocess reads to the current world while the guard runs."""
    world = None

    def __enter__(self):
        self.saved = subprocess.check_output
        subprocess.check_output = lambda args, **kw: Patched.world.call(args)
        return self

    def __exit__(self, *exc):
        subprocess.check_output = self.saved


def load_hook(path=HOOK, edit=None):
    """Import the guard by path, optionally replacing one exact piece of source in memory."""
    path = Path(path)
    source = path.read_text()
    if edit:
        old, new = edit
        if source.count(old) != 1:
            raise Unmodelled(f'{path.name}: expected exactly one {old!r}')
        source = source.replace(old, new)
    spec = importlib.util.spec_from_file_location('merge_approval_under_check', path)
    module = importlib.util.module_from_spec(spec)
    exec(compile(source, str(path), 'exec'), module.__dict__)
    return module
