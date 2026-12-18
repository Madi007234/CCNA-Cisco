"""Keep the home page compact and its routes valid."""
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"!?\[[^]\n]+\]\(([^)\s]+)\)")


class NavigationTests(unittest.TestCase):
    def test_local_home_and_reference_links_resolve(self):
        for name in ("README.md", "docs/reference.md", "docs/install.md"):
            page = ROOT / name
            for link in LINK.findall(page.read_text(encoding="utf-8")):
                url = urlsplit(link)
                if url.scheme or not url.path:
                    continue
                with self.subTest(page=name, link=link):
                    target = (page.parent / unquote(url.path)).resolve()
                    self.assertTrue(target.is_relative_to(ROOT))
                    self.assertTrue(target.is_file(), str(target))

    def test_home_has_distinct_actions_and_a_protocol_entry(self):
        page = (ROOT / "README.md").read_text(encoding="utf-8")
        links = [x for x in LINK.findall(page) if not x.endswith(".svg")]
        paths = [x.partition("#")[0] for x in links]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertLessEqual(len(paths), 8)
        if not page.startswith("# CCNA Cisco\n"):
            self.assertRegex(page, r"course/README\.md#|labs/|course/(?:itn|ensa|extended)/|docs/")
            return
        start_table = page.split("## Start here", 1)[1].split("### ", 1)[0]
        self.assertIn("](course/protocols/README.md)", start_table)
        self.assertNotIn("GLOSSARY.md", page)
        entries = [line for line in start_table.splitlines() if line.startswith("| **")]
        self.assertEqual(len(entries), 6)
        self.assertIn("](docs/ios-command-reference.md)", entries[4])
        self.assertIn("](https://madi007234.github.io/CCNA-Cisco/subnetting/)", entries[5])
        self.assertNotIn("](docs/reference.md)", page)

    def test_section_cells_span_their_group(self):
        course = (ROOT / "course/README.md").read_text(encoding="utf-8")
        tables = [ElementTree.fromstring(table) for table in re.findall(r"<table>.*?</table>", course, re.S)]
        self.assertEqual(len(tables), 3)
        self.assertEqual([sum(len(body.findall("tr")) for body in table.findall("tbody"))
                          for table in tables], [25, 16, 24])
        for table in tables:
            self.assertEqual(len(table.findall("./thead/tr/th")), 5)
            groups = table.findall("tbody")
            for body in groups:
                rows = body.findall("tr")
                section = rows[0].find("th")
                self.assertIsNotNone(section)
                self.assertEqual(int(section.get("rowspan", "1")), len(rows))
                for index, row in enumerate(rows):
                    self.assertEqual(len(row.findall("td")), 4)
                    self.assertEqual(len(row.findall("th")), int(index == 0))

    def test_packet_tracer_starters_are_linked_once_in_due(self):
        course = (ROOT / "course/README.md").read_text(encoding="utf-8")
        local = {f.name for f in (ROOT / "labs/packet-tracer").glob("*.pka")}
        downloads = re.findall(r'href="https://raw\.githubusercontent\.com/Madi007234/CCNA-Cisco/main/labs/packet-tracer/([^"]+\.pka)"', course)
        self.assertEqual(len(downloads), len(local))
        self.assertEqual(set(downloads), local)
        for row in re.findall(r"<tr>.*?</tr>", course, re.S):
            if "lab11a.pka" in row or "lab11b.pka" in row:
                self.assertIn("<strong>WLAN Configuration</strong>", row)
            if ".pka" in row:
                last_cell = row[row.rindex("<td>"):]
                self.assertEqual(row.count(".pka\">"), last_cell.count(".pka\">"))
        for heading in ("Packet Tracer starter activities", "Campus workshop", "Worked solutions"):
            self.assertNotIn(f"[{heading}]", course)

    def test_pdf_links_use_plain_lecture_label(self):
        course = (ROOT / "course/README.md").read_text(encoding="utf-8")
        references = re.findall(r'<a href="(\.\./presentations/originals/lecture-\d+\.pdf)">(.*?)</a>', course)
        self.assertEqual(len(references), 11)
        self.assertEqual({label for _, label in references}, {"Lecture"})
        self.assertNotIn("originals/badges/", course)
        for rel, _ in references:
            self.assertTrue((ROOT / "course" / rel).is_file())


if __name__ == "__main__":
    unittest.main()
