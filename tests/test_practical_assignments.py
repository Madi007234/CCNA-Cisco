"""Verify that the syllabus opens every practical task and exam."""
import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

from tools.build_topic_index import headings

ROOT = Path(__file__).resolve().parents[1] / "course"


class PracticalAssignmentsTests(unittest.TestCase):
    def test_all_module_tasks_are_linked_in_due(self):
        course = (ROOT / "README.md").read_text(encoding="utf-8")
        task_links = {}
        for table in re.findall(r"<table>.*?</table>", course, re.S):
            for row in ElementTree.fromstring(table).findall("./tbody/tr"):
                due = row.findall("td")[-1]
                for a in due.findall("a"):
                    if a.text == "Practice task":
                        path, anchor = a.get("href").split("#", 1)
                        self.assertNotIn(anchor, task_links.setdefault(path, []))
                        task_links[path].append(anchor)
        expected_sizes = {"itn/tasks.md": 17, "srwe-tasks.md": 16, "ensa/tasks.md": 16}
        self.assertEqual(set(task_links), set(expected_sizes))
        for path, count in expected_sizes.items():
            text = (ROOT / path).read_text(encoding="utf-8")
            anchor_set = {anchor for level, label, anchor in headings(text)
                          if level == 2 and re.match(r"^\d{2}[. ]", label)}
            self.assertEqual(len(anchor_set), count)
            self.assertEqual(len(task_links[path]), count)
            self.assertEqual(set(task_links[path]), anchor_set)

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
