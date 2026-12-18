"""Generate the CCNA study map from checked-in Markdown."""
from argparse import ArgumentParser
from html import unescape
from pathlib import Path
import os
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "course/TOPICS.md"
ATX = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*)|$)")
FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")
SETEXT = re.compile(r"^ {0,3}(=+|-+)\s*$")
SECTIONS = [
    ("Introduction to Networks (ITN)", ["course/itn/[0-9]*.md"]),
    ("Switching, Routing and Wireless Essentials (SRWE)", ["docs/srwe-bridge.md"]),
    ("Enterprise Networking, Security and Automation (ENSA)", ["course/ensa/[0-9]*.md"]),
    ("Extended labs", ["course/extended/[0-9]*.md"]),
    ("Technical deep dives", ["course/deep-dive/[0-9]*.md"]),
    ("INF313 lectures and handouts", ["docs/inf313-lecture-guide.md", "docs/inf313-handouts/*.md"]),
    ("Packet Tracer and hands-on practice", [
        "docs/packet-tracer.md", "docs/packet-tracer-resources.md",
        "docs/real-equipment.md", "docs/worked-solutions.md", "labs/**/README.md", "labs/guided/*.md"
    ]),
    ("Protocol walkthroughs", ["course/protocols/[0-9]*.md"]),
]


def labels(markdown):
    value = re.sub(r"!?\[([^\]]*)\]\([^)]+\)", r"\1", markdown)
    value = re.sub(r"<[^>]+>", "", value)
    value = re.sub(r"`+([^`]+)`+", r"\1", value)
    return unescape(re.sub(r"\\([^\w\s])", r"\1", value))


def headings(markdown):
    fence = None
    previous = None
    comment = False
    seen = set()
    for raw in markdown.splitlines():
        if comment or raw.lstrip().startswith("<!--"):
            comment = "-->" not in raw
            previous = None
            continue
        marker = FENCE.match(raw)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
            previous = None
            continue
        head = ATX.fullmatch(raw)
        underline = SETEXT.fullmatch(raw)
        if head:
            level = len(head[1])
            label = re.sub(r"[ \t]+#+[ \t]*$", "", (head[2] or "").strip())
        elif underline and previous:
            level = 1 if underline[1][0] == "=" else 2
            label = previous.strip()
        else:
            previous = raw if raw.strip() and re.match(r"^ {0,3}[^\s]",raw) and not re.match(r"^\s*(?:[-+*>]|\d+[.)]\s|\|)",raw) else None
            continue
        previous = None
        title = labels(label)
        anchor = re.sub(r"[^\w\-\u200c\u200d ]", "", title.lower()).replace(" ", "-")
        unique = anchor
        suffix = 0
        while unique in seen:
            suffix += 1
            unique = f"{anchor}-{suffix}"
        seen.add(unique)
        if title:
            yield level, title, unique


def link(text, path, anchor=None):
    text = text.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]")
    relative = os.path.relpath(path, OUTPUT.parent).replace(os.sep, "/")
    tail = "#" + quote(anchor, safe="-_") if anchor else ""
    return f"[{text}]({quote(relative, safe='/.-_')}{tail})"


def curriculum_subtopics():
    """Read the topic statements from the ITN and ENSA tables."""
    mapping = {}
    course = (ROOT / "course/README.md").read_text(encoding="utf-8")
    topic_cell = re.compile(
        r'<td><a href="((?:itn|ensa)/[^"]+\.md)">[^<]+</a><br\s*/?>([^<]+)</td>'
    )
    for match in topic_cell.finditer(course):
        mapping[(ROOT / "course" / unescape(match[1])).resolve()] = unescape(match[2])
    return mapping


def cell(text):
    """Escape table delimiters without changing the lesson text."""
    return text.replace("|", r"\|").replace(" · ", ", ").replace(" - ", ", ")


def topic_summary(text, entries):
    for line in text.splitlines():
        if line.startswith("**Layer and identifiers:**"):
            return line.split("**Layer and identifiers:**", 1)[1].strip()
    boilerplate = {
        "How it works", "Verify in an isolated lab", "Self-check", "Worked example",
        "Learning objectives", "Hands-on practice", "Verify and troubleshoot",
    }
    sections = [title for _, title, _ in entries[1:] if title not in boilerplate]
    return ", ".join(sections) or "Explanation, worked example, and verification."


def generate():
    coverage = curriculum_subtopics()
    syllabus = (ROOT / "course/README.md").read_text(encoding="utf-8")
    srwe_coverage = {anchor: unescape(detail) for detail, anchor in re.findall(
        r'<td><strong>[^<]+</strong><br\s*/?>([^<]+)</td>\s*'
        r'<td><a href="\.\./docs/srwe-bridge\.md#([^"]+)">',
        syllabus,
    )}
    output = [
        "# CCNA study map", "",
        "Use this page to see what each lesson covers. Open a lesson for walkthroughs, examples, and checks.", "",
        "| Where to start | When to use it |", "| --- | --- |",
        "| [Curriculum](README.md) | Follow the course in order and open the matching lecture PDFs. |",
        "| [Student quick start](../docs/student-workflow.md) | Fork the course, complete a lab, and run the checker. |",
        "| [Protocol reference](protocols/README.md) | Open the separate protocol catalog. |",
        "", "<!-- Generated by tools/build_topic_index.py. Edit the source notes and regenerate. -->", "",
    ]
    for section, patterns in SECTIONS:
        files = dict.fromkeys(path for pattern in patterns for path in sorted(ROOT.glob(pattern)))
        if not files:
            continue
        output += [f"## {section}", "", "| Topic | What you will learn |", "| --- | --- |"]
        for path in files:
            text = path.read_text(encoding="utf-8")
            entries = list(headings(text))
            if not entries:
                continue
            _, title, anchor = entries[0]
            if path == ROOT / "docs/srwe-bridge.md":
                for entry_num, (level, label, section_anchor) in enumerate(entries):
                    if level != 2 or not re.match(r"^\d{2}[. ]", label):
                        continue
                    sections = []
                    for sublevel, subtitle, _ in entries[entry_num + 1:]:
                        if sublevel <= level:
                            break
                        if sublevel == 3:
                            sections.append(subtitle)
                    detail = srwe_coverage.get(section_anchor) or ", ".join(sections)
                    detail = detail or "Explanation, worked example, and verification."
                    output.append(f"| {link(cell(label), path, section_anchor)} | {cell(detail)} |")
                continue
            topics = coverage.get(path.resolve()) or topic_summary(text, entries)
            output.append(f"| {link(cell(title), path, anchor)} | {cell(topics)} |")
        output.append("")
    return "\n".join(output)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if the committed index is stale")
    options = parser.parse_args()
    expected = generate()
    if options.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != expected:
            parser.exit(1,"course/TOPICS.md is stale. Run python tools/build_topic_index.py.\n")
    else:
        OUTPUT.write_text(expected,encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()
