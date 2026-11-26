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

class EcosystemIntegrationTests(unittest.TestCase):
    def test_consumer_skill_is_part_of_kit_and_installer(self):
        from install import NAMES
        name = "immersive-ecosystem"
        self.assertIn(name, NAMES)
        self.assertIn(name, SKILLS)
        root = ROOT / "skills" / name
        skill = (root / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("../framework-improvement/references/owner-package-resolution.md", skill)
        self.assertIn("references/api-selection.md", skill)
        self.assertIn("references/application-boot.md", skill)
        self.assertIn("references/scene-provided-player.md", skill)
        self.assertIn("references/logging.md", skill)
        self.assertIn("skills/immersive-ecosystem/SKILL.md", (ROOT / "README.md").read_text(encoding="utf-8"))


if __name__ == '__main__':
    unittest.main()
