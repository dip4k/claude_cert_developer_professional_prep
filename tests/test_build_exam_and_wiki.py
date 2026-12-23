"""Unit tests for CCDV-P scripts/build_exam_data.py and scripts/build_wiki_data.py."""

from __future__ import annotations

import unittest

from scripts.build_exam_data import build_all_exams
from scripts.build_wiki_data import build_wiki_data


class CcdvpBuildTests(unittest.TestCase):
    def test_all_exams_parse(self) -> None:
        data = build_all_exams()
        self.assertEqual(data["passingScore"], 720)
        self.assertEqual(data["totalQuestions"], 312)
        for exam in data["exams"]:
            for q in exam["questions"]:
                self.assertIn(q["domain"], data["domains"], f"{exam['id']}:{q['id']}")
                self.assertGreaterEqual(len(q["options"]), 4, f"{exam['id']}:{q['id']}")
                self.assertTrue(q["answer"], f"{exam['id']}:{q['id']}")
                self.assertTrue(q["whyCorrect"].strip(), f"{exam['id']}:{q['id']}")

    def test_wiki_bundles_all_pages_and_notebooks(self) -> None:
        data = build_wiki_data()
        self.assertEqual(data["pageCount"], 36)
        notebooks = [p for p in data["pages"].values() if p["kind"] == "notebook"]
        self.assertEqual(len(notebooks), 8)


if __name__ == "__main__":
    unittest.main()
