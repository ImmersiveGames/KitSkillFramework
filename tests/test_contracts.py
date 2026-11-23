"""Static contract checks. Run the scenarios in README in a fresh Codex session."""
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class WorkflowContractTests(unittest.TestCase):
    def test_accepted_adr_is_reused(self):
        evolve = (ROOT / "skills/framework-evolve/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Reutilize o ADR aceito quando ele cobrir a mudança", evolve)

    def test_unapproved_stable_break_stops_implementation(self):
        evolve = (ROOT / "skills/framework-evolve/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Interrompa a implementação até a aprovação aplicável", evolve)
        self.assertIn("Quebra Stable exige decisão explícita aprovada", evolve)

    def test_read_only_stops_before_writes(self):
        evolve = (ROOT / "skills/framework-evolve/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("encerre sem escrita", evolve)
        self.assertIn("sem gravar ADR", evolve)

    def test_manual_evidence_and_required_provenance(self):
        contract = (ROOT / "skills/framework-closeout/references/delivery-evidence.md").read_text(encoding="utf-8")
        self.assertIn("Preserve evidência manual sem SHA como manual", contract)
        self.assertIn("mantenha o gate pendente enquanto faltar a prova requerida", contract)
