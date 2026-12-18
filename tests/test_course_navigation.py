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

    def test_topology_is_local_svg(self):
        tree = ElementTree.parse(ROOT / "docs/assets/course-topology.svg")
        ns = "{http://www.w3.org/2000/svg}"
        self.assertEqual(tree.getroot().tag, ns + "svg")
        self.assertIsNotNone(tree.find(ns + "title"))
        self.assertFalse(any(node.tag == ns + "script" for node in tree.iter()))


if __name__ == "__main__":
    unittest.main()
