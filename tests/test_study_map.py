import re
import unittest
from pathlib import Path

from tools.build_topic_index import curriculum_subtopics, generate, headings

ROOT = Path(__file__).resolve().parents[1]


class StudyMapTests(unittest.TestCase):
    def test_every_numbered_module_has_visible_coverage(self):
        mapping = curriculum_subtopics()
        expected = set((ROOT / 'course').glob('itn/[0-9]*.md'))
        expected |= set((ROOT / 'course').glob('ensa/[0-9]*.md'))
        self.assertEqual(set(mapping), expected)
        self.assertEqual(len(expected), 31)
        self.assertIn('IP packet and hop', mapping[ROOT / 'course/itn/08-network-layer.md'])

    def test_protocol_tables_live_only_in_the_protocol_reference(self):
        course = ROOT / 'course'
        index = generate()
        catalog = (course / 'protocols/README.md').read_text(encoding='utf-8')
        curriculum = (course / 'README.md').read_text(encoding='utf-8')
        entries = {p.name for p in (course / 'protocols/catalog').glob('*.md')}
        linked = re.findall(r'^\| .*?\]\(catalog/([^)/]+\.md)\) \|', catalog, re.M)
        self.assertEqual(len(linked), len(entries))
        self.assertEqual(set(linked), entries)
        self.assertNotIn('(protocols/catalog/', curriculum)
        self.assertNotIn('(protocols/catalog/', index)
        self.assertNotIn('(protocols/README.md)', curriculum)
        self.assertNotIn('GLOSSARY.md', curriculum)
        self.assertNotIn('## Supplemental study and reference', curriculum)
        self.assertEqual(index.count('(protocols/README.md)'), 1)

    def test_srwe_curriculum_points_to_all_sixteen_modules(self):
        course = (ROOT / "course/README.md").read_text(encoding="utf-8")
        guide = (ROOT / "docs/srwe-bridge.md").read_text(encoding="utf-8")
        referenced = re.findall(r'href="\.\./docs/srwe-bridge\.md#(\d{2}-[\w-]+)"', course)
        expected = [slug for level, name, slug in headings(guide)
                    if level == 2 and re.match(r"^\d{2}[. ]", name)]
        self.assertEqual(len(expected), 16)
        self.assertEqual(referenced, expected)
        index = generate()
        for slug in expected:
            self.assertEqual(index.count(f"../docs/srwe-bridge.md#{slug})"), 1)

    def test_every_original_lecture_is_linked_in_curriculum(self):
        course = (ROOT / 'course/README.md').read_text(encoding='utf-8')
        filenames = set(re.findall(r'presentations/originals/(lecture-\d+\.pdf)"', course))
        self.assertEqual(filenames, {f'lecture-{n:02}.pdf' for n in range(1, 12)})

    def test_syllabus_tables_are_standalone_and_keep_assessments(self):
        course = (ROOT / 'course/README.md').read_text(encoding='utf-8')
        self.assertEqual(course.count("\n\n<table>\n"), 4)
        self.assertEqual(course.count('<th scope="col">Section</th>'), 4)
        self.assertEqual(len(re.findall(r"<strong>CP [1-6]</strong>", course)), 11)
        for name in ('itn', 'ensa', 'inf313'):
            with self.subTest(exam=name):
                self.assertIn(f'quiz {name}-midterm', course)
                import json
                bank = ROOT / 'course/assessments' / f'{name}-midterm.json'
                data = json.loads(bank.read_text(encoding='utf-8'))
                self.assertEqual(len(data['questions']), 10)

    def test_every_protocol_is_linked_from_a_relevant_lesson(self):
        course = ROOT / 'course'
        expected = {p.stem for p in (course / 'protocols/catalog').glob('*.md')}
        relevant = ('itn', 'ensa', 'extended')
        notes = [p for section in relevant for p in (course / section).glob('[0-9]*.md')]
        notes.append(ROOT / 'docs/srwe-bridge.md')
        found = {slug for note in notes for slug in re.findall(
            r'\]\(\.\./(?:course/)?protocols/catalog/([^\s)]+)\.md\)', note.read_text(encoding='utf-8')
        )}
        self.assertEqual(found, expected)
        switching = (course / 'extended/01-switching.md').read_text(encoding='utf-8')
        vlan = switching.split('## VLANs, trunks, and neighbor discovery', 1)[1].split('\n## ', 1)[0]
        for slug in ('dot1q', 'dtp', 'vtp', 'cdp', 'lldp'):
            self.assertIn(f'catalog/{slug}.md', vlan)
