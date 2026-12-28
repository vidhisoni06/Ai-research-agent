import unittest
from unittest.mock import patch

from agents.fact_checker import check_facts
from agents.report_generator import clean_citations
from agents.research_manager import parse_plan
from agents.web_researcher import research_web


class FailureTests(unittest.TestCase):
    def test_search_failure_is_recorded(self):
        with patch("agents.web_researcher.search_web", side_effect=RuntimeError):
            sources, errors = research_web([{"web_query": "x", "question": "q"}])
        self.assertEqual((sources, len(errors)), ([], 1))

    def test_llm_failure_never_verifies(self):
        analysis = {"conflicts": [], "findings": [{
            "claim": "c",
            "evidence": [{"source_id": "S1", "quote": "hello"}]}]}
        with patch("agents.fact_checker.ask_llm", side_effect=RuntimeError):
            result = check_facts(analysis, [{"id": "S1", "content": "hello"}])
        self.assertEqual(result["findings"][0]["status"], "not checked")

    def test_bad_plan_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_plan("no json here")

    def test_fake_citation_is_removed(self):
        self.assertNotIn("[S9]", clean_citations("A [S1] B [S9]", {"S1"}))