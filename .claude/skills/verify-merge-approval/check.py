#!/usr/bin/env python3
"""Run the real merge guard against a fake GitHub and docket.

  ApprovedMerge  a merge the guard lets through lands only on a commit docket allowed
  ExactRecord    the guard takes only the exact approval record docket documents
"""
import argparse
import itertools
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import world as w  # noqa: E402
from world import A, B, URL  # noqa: E402

RULES = ('ApprovedMerge', 'ExactRecord')
ABSENT = object()


def schedules(run):
    """Call run(pick) once for every sequence of answers pick(n) in range(n) can give."""
    path = []
    while True:
        at = [0]

        def pick(n):
            if at[0] == len(path):
                path.append([0, n])
            at[0] += 1
            return path[at[0] - 1][0]
        yield run(pick)
        while path and path[-1][0] + 1 >= path[-1][1]:
            path.pop()
        if not path:
            return
        path[-1][0] += 1


class Checker:
    def __init__(self, hook, folder, changes):
        self.hook, self.folder, self.changes = hook, folder, changes
        self.found = {}   # (rule, problem) -> world with the fewest changes
        self.counts = {}

    def report(self, rule, problem, world):
        best = self.found.get((rule, problem))
        if best is None or world.changes < best.changes:
            self.found[rule, problem] = world

    def count(self, row, accepted):
        runs, yes = self.counts.get(row, (0, 0))
        self.counts[row] = runs + 1, yes + bool(accepted)

    def guard(self, world, command):
        """Run the merge guard on one command. True when it lets the command through."""
        w.Patched.world = world
        world.trace.append(f'an agent runs: {command}')
        try:
            self.hook.checker(command, str(self.folder))(shlex.split(command), False)
        except SystemExit as exc:
            world.trace.append(f'the merge guard refuses: {str(exc.code).splitlines()[0]}')
            return False
        world.trace.append('the merge guard lets it through')
        return True

    def approved_merge(self):
        forms = (f'gh pr merge {w.NUMBER} --merge --repo {w.OWNER_REPO} --match-head-commit {{}}',
                 f'gh pr merge {URL} --merge --match-head-commit {{}}')

        def run(start, command, pin, pick):
            world = w.World(start, self.folder, pick, self.changes)
            if self.guard(world, command):
                world.merge(pin)
            self.count('ApprovedMerge  gh pr merge, any pin', world.merged)
            if world.merged and world.merged not in world.was_allowed:
                self.report('ApprovedMerge', 'a merge lands without an allowing verdict from docket', world)
        for start, form, pin in itertools.product(w.starts(), forms, w.HEADS):
            for _ in schedules(lambda pick: run(start, form.format(pin), pin, pick)):
                pass

    def exact_answer(self, label, answer, exact, *, may_refuse=False):
        good = w.Start((A, True, w.BASE, frozenset({A}), frozenset({A}), frozenset(), False, 'open', 'none', None))
        world = w.World(good, self.folder)
        world.docket_answer = answer
        command = f'gh pr merge {w.NUMBER} --merge --repo {w.OWNER_REPO} --match-head-commit {A}'
        accepted = self.guard(world, command)
        self.count('ExactRecord    the merge guard', accepted)
        if accepted and not exact:
            world.trace.insert(1, f'the answer is {label}')
            self.report('ExactRecord', f'the merge guard takes {label}', world)
        if exact and not accepted and not may_refuse:
            raise w.Unmodelled(f'the merge guard refuses {label}, which ExactRecord says it should take')

    def exact_record(self):
        fields = dict(
            version=[1, 2, '1', True, 1.0, ABSENT],
            pull=[URL, URL + '0', ABSENT],
            head=[A, B, A[:39], A.upper(), None, ABSENT],
            approved=[True, False, 'true', 1, ABSENT],
            reason=['owner_approved', 'records_only', 'stale', None, ABSENT],
            approved_at=[ABSENT, None, w.AT, 'yesterday', 5],
            note=[ABSENT, 'extra'])
        ok = dict(version=1, pull=URL, head=A, approved=True, reason='owner_approved')
        records = dict(ok, reason='records_only')
        for values in itertools.product(*fields.values()):
            record = {k: v for k, v in zip(fields, values) if v is not ABSENT}
            # 1.0 == 1 and 1 == True in Python: compare the JSON text, not the values.
            core = json.dumps({k: v for k, v in record.items() if k != 'approved_at'}, sort_keys=True)
            exact = (core == json.dumps(ok, sort_keys=True) and record.get('approved_at') in (None, w.AT)) \
                or (core == json.dumps(records, sort_keys=True) and record.get('approved_at') is None)
            text = json.dumps(record)
            self.exact_answer(text, text.encode(), exact)
        for reason in w.TYPED_REASONS:
            verdict = dict(ok, reason=reason)
            for change, exact in (({}, True), (dict(approved_at=None), True), (dict(approved_at=w.AT), False),
                                  (dict(head=B), False), (dict(pull=URL + '0'), False),
                                  (dict(approved=False), False), (dict(reason='type_unknown'), False),
                                  (dict(approved_head=B), False)):
                text = json.dumps(dict(verdict, **change))
                self.exact_answer(text, text.encode(), exact)
        # The guard has no build record; it relies on docket for settings_allowed.
        settings = dict(ok, reason=w.SETTINGS)
        for change, exact in (({}, True), (dict(approved_at=None), True), (dict(approved_at=w.AT), False),
                              (dict(head=B), False), (dict(pull=URL + '0'), False), (dict(approved=False), False),
                              (dict(reason='settings_unknown'), False), (dict(reason='Settings_allowed'), False),
                              (dict(approved_head=B), False), (dict(why='approve=never'), False)):
            text = json.dumps(dict(settings, **change))
            self.exact_answer(text, text.encode(), exact)
        carried = dict(ok, reason='approval_carried', approved_head=B, approved_at=w.AT)
        variants = [carried, dict(carried, approved_at=None), {k: v for k, v in carried.items() if k != 'approved_at'}]
        invalid = [dict(carried, approved_head=s) for s in (None, '', B[:39], B.upper(), 'g' * 40, True)]
        invalid += [{k: v for k, v in carried.items() if k != key}
                    for key in ('version', 'pull', 'head', 'approved', 'reason', 'approved_head')]
        invalid += [dict(carried, **change) for change in (
            dict(version=True), dict(pull=URL + '0'), dict(head=B, approved_head=A), dict(head=A.upper()),
            dict(approved=False), dict(approved='true'), dict(approved_at='yesterday'), dict(extra=True))]
        invalid += [dict(record, approved_head=B) for record in (ok, records)]
        invalid += [dict(ok, approved=False, reason=reason, approved_at=None)
                    for reason in ('unrecorded', 'wrong_target', 'work_branch_unresolved')]
        blocked = dict(ok, approved=False, reason='blocked', approved_at=None, blockers=w.BLOCKERS)
        unavailable = dict(ok, approved=False, reason='unavailable', approved_at=None)
        invalid += [blocked, dict(blocked, approved=True), dict(ok, blockers=blocked['blockers'])]
        for record, exact in [(r, True) for r in variants] + [(r, False) for r in invalid]:
            text = json.dumps(record)
            self.exact_answer(text, text.encode(), exact, may_refuse=True)
        twice = json.dumps(dict(ok, approved=False))[:-1] + ', "approved": true}'
        failures = [b'', b'not json', b'[]', b'null', b'\xff', twice.encode(),
                    subprocess.CalledProcessError(1, 'docket'), subprocess.TimeoutExpired('docket', 10),
                    FileNotFoundError('docket'),
                    subprocess.CalledProcessError(1, 'docket', output=json.dumps(blocked).encode()),
                    subprocess.CalledProcessError(1, 'docket', output=json.dumps(unavailable).encode()),
                    subprocess.CalledProcessError(1, 'docket', output=json.dumps(carried).encode())]
        for answer in failures:
            self.exact_answer(repr(answer), answer, False)

    def run(self, rules):
        for rule, part in (('ApprovedMerge', self.approved_merge), ('ExactRecord', self.exact_record)):
            if rule in rules:
                part()
        return self


def collect(hook=None, changes=2, rules=RULES):
    """Check the rules against the given (or installed) guard. Return the Checker."""
    hook = hook or w.load_hook()
    env = dict(os.environ)
    with tempfile.TemporaryDirectory() as folder:
        os.environ.clear()
        try:
            with w.Patched():
                return Checker(hook, Path(folder).resolve(), changes).run(rules)
        finally:
            os.environ.update(env)


def plain(text):
    return text.replace(A, 'A').replace(B, 'B').replace(A[:39], 'A-cut-short').replace(A.upper(), 'A-IN-CAPITALS')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--changes', type=int, default=2, help='world changes allowed in one run (default 2)')
    parser.add_argument('--hook', default=w.HOOK, help='the merge-approval.py to check')
    args = parser.parse_args()
    try:
        done = collect(w.load_hook(args.hook), args.changes)
    except w.Unmodelled as exc:
        print(f'check: could not run: {exc}\nThis is the check or the fake world out of step with the code, '
              'not a finding. See "When the change is intended" in SKILL.md.')
        return 2
    for row, (runs, yes) in done.counts.items():
        print(f'{row}: {runs:,} runs, {yes:,} accepted')
    empty = [row for row, (runs, yes) in done.counts.items() if not yes]
    if empty:
        print(f'check: nothing was ever accepted in: {"; ".join(empty)}. The check proves nothing this way.')
        return 2
    for (rule, problem), world in sorted(done.found.items(), key=lambda item: item[0]):
        print(f'\nBREAKS {rule}: {problem}')
        for line in world.trace:
            print('    ' + plain(line))
    broken = sorted({rule for rule, _ in done.found})
    print(f"\ncheck: {'breaks ' + ', '.join(broken) if broken else 'no rule breaks'} "
          f'(up to {args.changes} world changes per run)')
    return 1 if broken else 0


if __name__ == '__main__':
    sys.exit(main())
