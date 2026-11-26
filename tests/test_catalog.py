from pathlib import Path
import unittest
ROOT = Path(__file__).resolve().parents[1]

class CatalogTests(unittest.TestCase):
    def test_skills_have_prompts(self):
        for path in (ROOT/'runtime/skills').glob('*/SKILL.md'):
            name=path.parent.name
            self.assertIn('name: '+name+'\n',path.read_text(encoding='utf-8'))
            self.assertIn('$ARGUMENTS',path.read_text(encoding='utf-8'))
            for mode in ('quick','standalone'):
                self.assertTrue((ROOT/'prompts'/mode/(name[3:]+'.md')).is_file())
    def test_example_commands_exist(self):
        import re
        names={p.parent.name for p in (ROOT/'runtime/skills').glob('*/SKILL.md')} | {'eh-inicializar'}
        for command in re.findall(r'/((?:eh-)[a-z-]+)',(ROOT/'EXAMPLES.md').read_text(encoding='utf-8')):
            self.assertIn(command,names)

if __name__ == '__main__': unittest.main()
