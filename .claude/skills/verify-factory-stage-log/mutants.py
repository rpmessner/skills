#!/usr/bin/env python3
"""Show that every rule can fail: break the code in memory, one way per rule,
and require a NEW finding for that rule with no failed write (config NoFaults).
No file but the generated FactoryTables.tla is written, and it is restored.
Exit 0 only when every break is caught."""
import sys

import check  # noqa: E402  (puts the dispatch scripts on sys.path)
import launch  # noqa: E402
import loop_record  # noqa: E402


def drop_row(key):
    def apply():
        saved = launch.FACTORY_STEPS.pop(key)
        return lambda: launch.FACTORY_STEPS.__setitem__(key, saved)
    return apply


def drop_edge(frm, to):
    def apply():
        real = loop_record.stage_graph

        def broken(*args, **kwargs):
            graph = real(*args, **kwargs)
            edges = dict(graph.edges)
            edges[frm] = edges[frm] - {to}
            return graph._replace(edges=edges)
        loop_record.stage_graph = broken
        return lambda: setattr(loop_record, 'stage_graph', real)
    return apply


MUTANTS = (
    ('OnGraph', 'factory.yaml loses the edge merge-approval -> review', drop_edge('merge-approval', 'review')),
    ('StartTracked', "FACTORY_STEPS loses ('launch', 'prepare')", drop_row(('launch', 'prepare'))),
    ('FixRoundTracked', "FACTORY_STEPS loses ('round', 'build')", drop_row(('round', 'build'))),
    ('PublishTracked', "FACTORY_STEPS loses ('publish', 'build')", drop_row(('publish', 'build'))),
    ('AwaitingTracked', "FACTORY_STEPS loses ('published', 'publish')", drop_row(('published', 'publish'))),
    ('ApprovedTracked', "FACTORY_STEPS loses ('approved', 'merge-approval')",
     drop_row(('approved', 'merge-approval'))),
    ('MergedTracked', "FACTORY_STEPS loses ('merged', 'integrate')", drop_row(('merged', 'integrate'))),
    ('EndTracked', "FACTORY_STEPS loses ('retired', 'close-out')", drop_row(('retired', 'close-out'))),
)


def main():
    known = check.known_findings()
    missed = 0
    try:
        for rule, what, apply in MUTANTS:
            restore = apply()
            try:
                seen = check.collect(show=lambda line: None)
            finally:
                restore()
            caught = [line for line in seen - known if line.startswith(f'NoFaults | {rule} |')]
            missed += not caught
            print(f"{'caught' if caught else 'MISSED'}  {rule}: {what}")
            if caught:
                print(f'        {sorted(caught)[0]}')
    finally:
        check.collect(show=lambda line: None)  # put FactoryTables.tla back in step with the code
    return 1 if missed else 0


if __name__ == '__main__':
    sys.exit(main())
