#!/usr/bin/env python3
"""Show that every rule can fail: load the guard with one check removed in memory.
Exit 0 only when every break is caught."""
import argparse
import sys

import check
import world as w

# rule, what the break is, exact source text, replacement
MUTANTS = (
    ('ApprovedMerge', 'the guard no longer compares docket\'s head with the pin',
     "    if record['head'] != pin:", '    if False:'),
    ('ApprovedMerge', 'the guard no longer needs approved true and an allowed reason',
     "    if record['approved'] is not True or ", '    if False and '),
    ('ExactRecord', 'the guard takes a docket-allowed verdict with approved_at set',
     "    if docket_allowed and record.get('approved_at') is not None:", '    if False:'),
    ('ExactRecord', 'the guard takes version true',
     "type(record['version']) is not int or ", ''),
    ('ExactRecord', 'the guard no longer validates approved_at',
     " or not valid_approved_at(record.get('approved_at'))", ''),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hook', default=w.HOOK, help='the merge-approval.py to mutate')
    args = parser.parse_args()
    missed = 0
    for rule, what, old, new in MUTANTS:
        try:
            hook = w.load_hook(args.hook, edit=(old, new))
            done = check.collect(hook, rules=(rule,))
            caught = sorted(problem for found, problem in done.found if found == rule)
        except w.Unmodelled as exc:
            print(f'MISSED  {rule}: {what}\n        could not run: {exc}')
            missed += 1
            continue
        missed += not caught
        print(f"{'caught' if caught else 'MISSED'}  {rule}: {what}")
        if caught:
            print(f'        {check.plain(caught[0])[:150]}')
    return 1 if missed else 0


if __name__ == '__main__':
    sys.exit(main())
