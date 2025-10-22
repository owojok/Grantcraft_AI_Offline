# tests/test_analysis.py
import unittest
from unittest.mock import MagicMock, patch
from src.analysis.context import extract_proposal_context
from src.analysis.objectives import check_measurable_objectives
from src.analysis.clarity import check_passive_voice
from src.analysis.completeness import check_completeness
from src.analysis.alignment import detect_budget_scope_alignment

class TestAnalysisModules(unittest.TestCase):
    def test_extract_proposal_context(self):
        text = "This is a grant proposal for cattle rustling in Nigeria."
        context = extract_proposal_context(text)
        self.assertEqual(context["type"], "cattle_rustling")

    def test_check_measurable_objectives(self):
        nlp = MagicMock()
        text = "Our objective is to improve the situation."
        feedback = check_measurable_objectives(text, nlp)
        self.assertEqual(feedback, [])

    def test_check_passive_voice(self):
        text = "The report will be written by our team."
        feedback = check_passive_voice(text)
        self.assertIn("PASSIVE VOICE DETECTED", feedback[0])

    def test_check_completeness(self):
        text = "The project will cost ₦1,000,000 and the timeline is 6 months."
        feedback = check_completeness(text)
        self.assertIn("Budget includes numerical figures", feedback[0])
        self.assertIn("Timeline detected", feedback[1])

    @patch("os.path.exists", return_value=True)
    def test_detect_budget_scope_alignment(self, mock_exists):
        text = "Total: ₦1,000,000. This is a 6-month project with a small team."
        flag, message = detect_budget_scope_alignment(text)
        self.assertEqual(flag, "✅")

if __name__ == "__main__":
    unittest.main()
