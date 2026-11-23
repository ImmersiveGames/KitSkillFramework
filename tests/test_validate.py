import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from validate import ROOT, SKILLS, validate


class FrameworkEvolutionKitStructureTests(unittest.TestCase):
    def test_expected_skills_exist_and_are_valid(self):
        self.assertEqual([], validate(ROOT))

    def test_minimal_scope(self):
        actual = sorted(p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md'))
        self.assertEqual(sorted(SKILLS), actual)

    def test_no_unity_runtime_generated(self):
        self.assertFalse((ROOT / 'Runtime').exists())
        self.assertFalse((ROOT / 'Editor').exists())
        self.assertFalse((ROOT / 'package.json').exists())




class AdoptionGuardrailTests(unittest.TestCase):
    def test_audit_can_review_uninstalled_kit_source(self):
        prompt = (ROOT / "docs" / "archive" / "PROMPT-AUDITORIA-LOCAL.md").read_text(encoding="utf-8")
        self.assertIn("a partir de sua fonte", prompt)
        self.assertIn("Não exija que", prompt)
        self.assertIn("Source review", prompt)
        self.assertIn("Codex discovery", prompt)

    def test_environment_drift_is_not_autocorrected(self):
        prompt = (ROOT / "docs" / "archive" / "PROMPT-AUDITORIA-LOCAL.md").read_text(encoding="utf-8")
        self.assertIn("não corrigir automaticamente", prompt)
        self.assertIn("não assumir equivalência", prompt)

if __name__ == '__main__':
    unittest.main()
