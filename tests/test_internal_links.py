"""Catch stale paths and section links in student-facing documentation."""
import html
import re
import unittest
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote, urlsplit

from tools.build_topic_index import headings

ROOT = Path(__file__).resolve().parents[1]
DIRECTORIES = ("course", "docs", "examples", "labs", "presentations", "quiz", "subnetting")
MARKDOWN_LINK = re.compile(r"\]\(\s*(?:<([^>]+)>|([^\s)]+))")
HTML_LINK = re.compile(r'''\b(?:href|src)\s*=\s*(["'])(.*?)\1''', re.I)
ANCHOR = re.compile(r'''\b(?:id|name)\s*=\s*(["'])(.*?)\1''', re.I)
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")


def prose(text):
    """Ignore fenced examples and HTML comments, preserve the other text."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    fence = None
    for line in text.splitlines():
        marker = FENCE.match(line)
        if marker:
            run = marker[1]
            if fence and run[0] == fence[0] and len(run) >= len(fence) and not line[marker.end():].strip():
                fence = None
            elif fence is None:
                fence = run
            continue
        if fence is None:
            yield line


@lru_cache(maxsize=None)
def anchors(path):
    source = path.read_text(encoding="utf-8")
    return {slug for _, _, slug in headings(source)} | {
        html.unescape(fragment) for _, fragment in ANCHOR.findall("\n".join(prose(source)))
    }


def internal_links(path):
    for line in prose(path.read_text(encoding="utf-8")):
        links = [left or right for left, right in MARKDOWN_LINK.findall(line)]
        links += [url for _, url in HTML_LINK.findall(line)]
        for href in links:
            url = urlsplit(html.unescape(href))
            if url.scheme or url.netloc or url.path.startswith("/"):
                continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            yield href, target, unquote(url.fragment)


class InternalLinkTests(unittest.TestCase):
    def test_relative_paths_and_markdown_anchors(self):
        documents = [ROOT / "README.md"]
        for folder in DIRECTORIES:
            documents.extend((ROOT / folder).rglob("*.md"))
        for document in sorted(documents):
            for href, target, fragment in internal_links(document):
                with self.subTest(page=str(document.relative_to(ROOT)), link=href):
                    self.assertTrue(target.is_relative_to(ROOT), "Link leaves the repository")
                    self.assertTrue(target.exists(), "File or directory does not exist")
                    if fragment and target.suffix.lower() == ".md":
                        self.assertIn(fragment, anchors(target), "Heading or anchor does not exist")
