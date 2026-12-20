import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().with_name('hc-contract.py')

# hc 0.1.23 CLI replies, restricted to the fields and commands Dispatch uses.
FAKE = '''
import json, os, sys
from pathlib import Path

args = sys.argv[1:]
record = Path(os.environ['RECORD'])
row = json.loads(record.read_text()) if record.exists() else None

def reply(**value):
    print(json.dumps(value))

if args == ['--version']:
    print('hc 0.1.23')
elif args[:2] == ['run', '--bg'] and '--json' in args:
    assert os.environ.get('HC_TERMINAL_ID') == 't8'
    labels = dict(args[i+1].split('=', 1) for i, arg in enumerate(args) if arg == '--label')
    assert labels['ticket'] == 'sk-d0k-check' and labels['scratch'] == '1'
    row = dict(address='t9', name=args[args.index('--name')+1], state='live', labels=labels,
               status=None, turn=0)
    record.write_text(json.dumps(row))
    if os.getenv('BROKEN') == 'run':
        print('unparseable launch reply')
    else:
        reply(address='t9', name=row['name'], state='live')
elif args[0] == 'ls' and '--label' in args and '--json' in args:
    labels = dict(args[i+1].split('=', 1) for i, arg in enumerate(args) if arg == '--label')
    matches = (row and (row['state'] == 'live' or '--all' in args)
               and all(row['labels'].get(key) == value for key, value in labels.items()))
    if os.getenv('BROKEN') == 'ls' and '--all' not in args:
        reply(terminals={'address': 't9'})
    else:
        reply(terminals=[dict(address='t9', name=row['name'], state=row['state'])] if matches else [])
elif args == ['get', 't9', '--json']:
    reply(**row)
elif args[:2] == ['send', 't9']:
    row['received'] = args[2]
    record.write_text(json.dumps(row))
    reply(started=None, status=None, turn=0)
elif args == ['read', '--lines', '0', 't9']:
    print(('' if os.getenv('BROKEN') == 'send' else 'received: ') + row['received'])
elif args == ['read', 't9', '--json']:
    reply(complete=True, how='screen', text='received: ' + row['received'])
elif args == ['wait', 't9', '--timeout', '1', '--json']:
    if os.getenv('BROKEN') == 'wait':
        reply(reason='exit', ended=True, terminal='t9', exit_code=0)
    elif os.getenv('BUSY_CALLER') and os.getenv('HC_TERMINAL_ID'):
        reply(reason='message', ended=False, terminal='t9', **{'from': 't7'})
    else:
        reply(reason='timeout', ended=False, terminal='t9', status=None, turn=0)
elif args == ['kill', row['name']]:
    row['state'] = 'finished'
    record.write_text(json.dumps(row))
    reply(address='t9', name=row['name'], state='finished')
elif args == ['rm', row['name']]:
    assert row['state'] == 'finished'
    record.unlink()
    reply(removed='t9')
else:
    sys.exit(f'unexpected hc arguments: {args}')
'''


class HcContractTest(unittest.TestCase):
    def run_contract(self, **overrides):
        with tempfile.TemporaryDirectory() as tmp:
            stub = Path(tmp, 'hc')
            stub.write_text(f'#!{sys.executable}\n' + FAKE)
            stub.chmod(0o755)
            record = Path(tmp, 'terminal')
            env = dict(os.environ, PATH=tmp, RECORD=str(record), HC_TERMINAL_ID='t8', **overrides)
            result = subprocess.run([sys.executable, SCRIPT], env=env, check=False,
                                    capture_output=True, text=True, timeout=10)
            self.assertFalse(record.exists(), 'the check left a terminal record behind')
            return result

    def test_hc_0_1_23_contract_passes(self):
        result = self.run_contract()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('hc 0.1.23', result.stdout)
        self.assertIn('t9', result.stdout)

    def test_caller_messages_do_not_interrupt_the_target_timeout(self):
        result = self.run_contract(BUSY_CALLER='1')
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_wait_on_finished_terminal_names_the_reply(self):
        result = self.run_contract(BROKEN='wait')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('hc wait: expected a timeout on the live terminal', result.stderr)
        self.assertIn('{"ended": true, "exit_code": 0, "reason": "exit", "terminal": "t9"}',
                      result.stderr)

    def test_wrong_label_listing_names_the_failed_call(self):
        result = self.run_contract(BROKEN='ls')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('hc ls --label', result.stderr)

    def test_launch_without_parseable_reply_still_cleans_up(self):
        result = self.run_contract(BROKEN='run')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('hc run: invalid JSON', result.stderr)

    def test_tty_echo_alone_does_not_prove_delivery(self):
        result = self.run_contract(BROKEN='send')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('missing the shell reply to hc send', result.stderr)
