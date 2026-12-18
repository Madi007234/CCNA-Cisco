"""Verify that the syllabus opens every practical task and exam."""
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1] / "course"


class PracticalAssignmentsTests(unittest.TestCase):
    def test_all_module_tasks_are_linked_in_due(self):
        course = (ROOT / "README.md").read_text(encoding="utf-8")
        task_links = []
        for table in re.findall(r"<table>.*?</table>", course, re.S):
            for row in ElementTree.fromstring(table).findall("./tbody/tr"):
                due = row.findall("td")[-1]
                for a in due.findall("a"):
                    if a.text == "Practice task":
                        target = a.get("href")
                        self.assertNotIn("#", target)
                        task_links.append(target)
        self.assertEqual(len(task_links), 49)
        self.assertEqual(len(set(task_links)), 49)
        expected_sizes = {"itn": 17, "srwe": 16, "ensa": 16}
        for book, count in expected_sizes.items():
            folder = ROOT / book / "practice"
            pages = set(folder.glob("*.md"))
            self.assertEqual(len(pages), count)
            self.assertEqual({ROOT / link for link in task_links if link.startswith(f"{book}/")}, pages)
            for page in pages:
                with self.subTest(task=page.name):
                    document = page.read_text(encoding="utf-8")
                    self.assertRegex(document, f"^# {book.upper()} [0-9]{{2}}")
                    self.assertIn("## Submission", document)
                    self.assertEqual(len(re.findall(r"^# ", document, re.M)), 1)
                    self.assertNotRegex(document, r"(?m)^## [0-9]{2}")

    def test_midterms_are_separate_and_keep_theory_commands(self):
        course = (ROOT / "README.md").read_text(encoding="utf-8")
        index = (ROOT / "assessments/midterms.md").read_text(encoding="utf-8")
        for exam in ("itn-midterm", "ensa-midterm", "inf313-midterm"):
            with self.subTest(exam=exam):
                page = (ROOT / f"assessments/{exam}.md").read_text(encoding="utf-8")
                self.assertIn(f'="assessments/{exam}.md"', course)
                self.assertIn(f"]({exam}.md)", index)
                self.assertIn(f"python3 -m ccna quiz {exam}", page)
                self.assertIn("## Practical", page)
                self.assertIn("Evidence and scoring", page)
