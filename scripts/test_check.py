from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO_FILE = '''source: rpmessner/skills
path: factory
workers:
  include:
    - coordinator
x-house:
  repo:
    owner: rpmessner
    name: skills
  differences:
    - stage: work
      note: Run the gate.
'''


class SourceCheckTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.script = root / 'scripts/check.py'
        self.script.parent.mkdir()
        self.script.symlink_to(Path(__file__).resolve().with_name('check.py'))
        self.source = root / 'upstream skills'
        catalog = f'''[sources.example]
repo = "https://example.org/skills"
path = "{self.source}"
'''
        index = []
        for name in ('one', 'two'):
            folder = root / 'skills' / name
            folder.mkdir(parents=True)
            (folder / 'SKILL.md').write_text(f'---\nname: {name}\ndescription: Test\n---\n')
            index.append(f'- [{name}](skills/{name}/SKILL.md) Test')
            catalog += f'''[[skill]]
name = "{name}"
job = "Test"
mode = "adopt"
from = ["example:{name}"]
'''
        (root / 'catalog.toml').write_text(catalog)
        (root / 'README.md').write_text('\n'.join(index))
        factory = root / 'factory'
        (factory / 'workers' / 'coordinator').mkdir(parents=True)
        (factory / 'factory.yaml').write_text(
            'schemaVersion: "0.2.0"\n'
            'name: test\n'
            'repositories:\n'
            '  - owner: acme\n'
            '    name: app\n'
            'workerDefaults: {}\n'
            'blueprint:\n'
            '  worker: coordinator\n'
            '  start:\n'
            '    to: work\n'
            '  stages:\n'
            '    work:\n'
            '      worker: coordinator\n'
            '      prompt: Do work.\n'
            '      to: end\n'
        )
        (factory / 'workers' / 'coordinator' / 'worker.md').write_text(
            '---\nworkerRole: foreman\nharness:\n  type: claude-code\n---\nCoordinate.\n'
        )
        self.factory = factory
        self.repo_file = root / '.factory/imports/house.yaml'
        self.repo_file.parent.mkdir(parents=True)
        self.repo_file.write_text(REPO_FILE)

    def sources_present(self):
        for name in ('one', 'two'):
            (self.source / name).mkdir(parents=True)

    def check(self):
        return subprocess.run([sys.executable, '-I', str(self.script)],
                              capture_output=True, text=True)

    def test_missing_source_prints_one_clone_command(self):
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(result.stdout.count('FAIL'), 1, result.stdout)
        line, summary = result.stdout.splitlines()
        self.assertIn('example:', line)
        self.assertIn(f"git clone https://example.org/skills '{self.source}'", line)
        self.assertIn('1 errors', summary)

    def test_present_source_prints_only_summary(self):
        for name in ('one', 'two'):
            (self.source / name).mkdir(parents=True)
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(len(result.stdout.splitlines()), 1)
        self.assertIn('0 errors', result.stdout)

    def test_failing_factory_fails_gate(self):
        for name in ('one', 'two'):
            (self.source / name).mkdir(parents=True)
        (self.factory / 'factory.yaml').write_text(
            (self.factory / 'factory.yaml').read_text() + 'bogusKey: true\n'
        )
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('FAIL factory:', result.stdout)
        self.assertIn('bogusKey', result.stdout)

    def test_missing_repo_factory_file_fails_gate(self):
        self.sources_present()
        self.repo_file.unlink()
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("FAIL factory: missing this repo's factory file", result.stdout)

    def test_invalid_repo_factory_file_fails_gate(self):
        self.sources_present()
        self.repo_file.write_text(REPO_FILE.replace('stage: work', 'stage: deploy'))
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("stage 'deploy' is not a shared factory stage", result.stdout)

    def test_repo_factory_file_must_name_skills(self):
        self.sources_present()
        self.repo_file.write_text(REPO_FILE.replace('name: skills', 'name: docket'))
        result = self.check()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('x-house.repo must name this repo, rpmessner/skills', result.stdout)
