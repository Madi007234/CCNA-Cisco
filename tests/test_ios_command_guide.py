"""Check that each IOS topic is useful as a standalone reference."""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CommandGuideTests(unittest.TestCase):
    def setUp(self):
        text = (ROOT / "docs/ios-command-reference.md").read_text(encoding="utf-8")
        self.topics = dict((heading, body)
                           for heading, body in re.findall(r"^## ([^\n]+)\n(.*?)(?=^## |\Z)", text, re.M | re.S))

    def test_topics_include_command_tables_and_commented_examples(self):
        self.assertGreaterEqual(len(self.topics), 14)
        for heading, body in self.topics.items():
            with self.subTest(topic=heading):
                rows = re.findall(r"^\| `[^\n]+` \| [^\n]+ \| [^\n]+ \|$", body, re.M)
                self.assertGreaterEqual(len(rows), 3)
                blocks = re.findall(r"^(`{3}|~{3})[^\n]*\n(.*?)^\1\s*$", body, re.M | re.S)
                self.assertTrue(any(re.search(r"^\s*!\s+\S+", code, re.M) for _, code in blocks))
