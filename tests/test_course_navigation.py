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

    def test_home_has_five_distinct_actions(self):
        page = (ROOT / "README.md").read_text(encoding="utf-8")
        links = [x for x in LINK.findall(page) if not x.endswith(".svg")]
        paths = [x.partition("#")[0] for x in links]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertLessEqual(len(paths), 5)

    def test_pdf_titles_are_transparent_and_link_to_originals(self):
        course = (ROOT / "course/README.md").read_text(encoding="utf-8")
        slide_links = re.findall(
            r"\[!\[[^\]]+\]\(\.\./presentations/originals/badges/(lecture-\d+)\.svg\)\]"
            r"\(\.\./presentations/originals/(lecture-\d+)\.pdf\)",
            course,
        )
        self.assertEqual({title for title, _ in slide_links}, {f"lecture-{n:02}" for n in range(1, 12)})
        ns = "{http://www.w3.org/2000/svg}"
        for title, pdf in set(slide_links):
            with self.subTest(title=title):
                self.assertEqual(title, pdf)
                self.assertTrue((ROOT / f"presentations/originals/{pdf}.pdf").is_file())
                tree = ElementTree.parse(ROOT / f"presentations/originals/badges/{title}.svg")
                self.assertIsNotNone(tree.find(ns + "text"))
                self.assertTrue({node.tag for node in tree.iter()} <= {
                    ns + name for name in ("svg", "title", "style", "text")
                })


if __name__ == "__main__":
    unittest.main()
