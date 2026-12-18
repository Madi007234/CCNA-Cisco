"""Run the subnet allocation checks shown in the lessons."""
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SubnettingNotesTests(unittest.TestCase):
    def test_worked_subnetting_snippets(self):
        for family, file_name in ((4, "11-ipv4-addressing.md"), (6, "12-ipv6-addressing.md")):
            with self.subTest(family=family):
                page = (ROOT / "course" / "itn" / file_name).read_text(encoding="utf-8")
                lesson = page.split(f"## IPv{family} subnetting step by step", 1)[1]
                self.assertIn(f"### IPv{family} practice tasks", lesson)
                self.assertEqual(lesson.count("<summary>Check your answers</summary>"), 1)
                snippets = re.findall(r"```python\n(.*?)\n```", lesson, re.S)
                self.assertEqual(len(snippets), 1)
                subprocess.run([sys.executable, "-I", "-c", snippets[0]], check=True, timeout=15)
