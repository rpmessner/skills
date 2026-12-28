"""retire --review on a research build: note-only branches are archived, anything else is refused."""
import json
import unittest

import test_closeout

NOTE = 'notes/research/results.md'
SOURCES = 'notes/research/sources.md'


class ResearchRetireTest(test_closeout.CloseoutTest):
    def commit_in_tree(self, path, text):
        target = self.tree / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)
        self.git(self.tree, 'add', path)
        self.git(self.tree, 'commit', '-qm', f'research: {path}')

    def main_copy(self, path, text):
        # docket review report copies the note into the main checkout; retire compares against that copy.
        target = self.repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text)

    def accepted_research_build(self):
        self.build_without_pr()
        self.research_report()
        question, = json.loads(self.env['ANSWERS'])
        question.update(status='answered', answer={'review': {'decision': 'accept', 'comments': []}})
        self.env['ANSWERS'] = json.dumps([question])
        self.status.write_text('closed')

    def test_note_only_commits_identical_to_main_copy_archive_the_branch(self):
        self.accepted_research_build()
        self.commit_in_tree(NOTE, 'findings\n')
        self.commit_in_tree(SOURCES, 'sources\n')
        self.main_copy(NOTE, 'findings\n')
        self.main_copy(SOURCES, 'sources\n')
        out = self.cli('retire', 'x-1', '--review')
        self.assertIn('archived as archive/feat/demo', out)
        self.assertFalse(self.tree.exists())
        branches = [line.strip('* ') for line in self.git(self.repo, 'branch').splitlines()]
        self.assertIn('archive/feat/demo', branches)
        self.assertNotIn('feat/demo', branches)

    def test_commit_touching_code_is_refused_by_name(self):
        self.accepted_research_build()
        self.commit_in_tree(NOTE, 'findings\n')
        self.commit_in_tree('code', 'new\n')
        self.main_copy(NOTE, 'findings\n')
        out = self.cli('retire', 'x-1', '--review', code=2)
        self.assertIn('code is not a research note', out)
        self.assertTrue(self.tree.exists())
        self.assertIn('feat/demo', self.git(self.repo, 'branch'))

    def test_note_differing_from_main_copy_is_refused_by_name(self):
        self.accepted_research_build()
        self.commit_in_tree(NOTE, 'findings the owner never saw\n')
        self.main_copy(NOTE, 'findings\n')
        out = self.cli('retire', 'x-1', '--review', code=2)
        self.assertIn(f'note {NOTE} differs from the main checkout copy', out)
        self.assertTrue(self.tree.exists())
        self.assertIn('feat/demo', self.git(self.repo, 'branch'))

    def test_no_commits_still_retires_without_changes(self):
        self.accepted_research_build()
        out = self.cli('retire', 'x-1', '--review')
        self.assert_retired_without_changes(out)


# Inherited CloseoutTest cases belong to test_closeout; run only this module's own tests here.
for _name in [n for n in vars(test_closeout.CloseoutTest) if n.startswith('test_') and n not in vars(ResearchRetireTest)]:
    setattr(ResearchRetireTest, _name, None)

if __name__ == '__main__':
    unittest.main()
