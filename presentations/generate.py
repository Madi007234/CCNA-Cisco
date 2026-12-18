#!/usr/bin/env python3
"""Build the original INF 313 PowerPoint companions from the checked-in content."""

import argparse
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches, Pt

WIDTH, HEIGHT = 13.3333, 7.5
BG, INK, MUTED = "F7F8FA", "142435", "3F5368"
GREEN, LINE, WHITE = "00675D", "DDE6ED", "FFFFFF"
TINT, NAVY = "E2F3EE", "0B3542"
STAMP = (2024, 1, 1, 0, 0, 0)


def rgb(value):
    return RGBColor.from_string(value)


def rect(slide, x, y, w, h, fill, stroke=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(fill)
    if stroke:
        shape.line.color.rgb = rgb(stroke)
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape


def label(slide, x, y, w, h, value, size=18, color=INK, bold=False):
    frame = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)).text_frame
    frame.clear()
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = Pt(0)
    frame.word_wrap = True
    for i, line in enumerate(value.splitlines() or [""]):
        p = frame.paragraphs[0] if not i else frame.add_paragraph()
        p.text = line
        p.font.name = "Aptos"
        p.font.size = Pt(size)
        p.font.bold = bold
        p.font.color.rgb = rgb(color)
        p.space_after = Pt(3)
        p.line_spacing = 1.12
    return frame


def base(prs, module, total, section):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(BG)
    rect(slide, .65, .53, .33, .08, GREEN)
    label(slide, 1.08, .44, 11, .26, f"INF 313 / PRACTICE LECTURE {module:02} / {section}", 11, GREEN, True)
    rect(slide, .65, 7.01, 12.03, .01, LINE)
    label(slide, .65, 7.14, 11.25, .21, "CCNA study companion  |  Original examples for an isolated lab", 10, MUTED)
    label(slide, 12.06, 7.12, .62, .22, f"{total:02} / 05", 10, MUTED, True)
    return slide


def cover(prs, n, data):
    slide = base(prs, n, 1, "OVERVIEW")
    rect(slide, .65, 1.19, 12.03, 2.66, NAVY)
    rect(slide, .65, 1.19, .09, 2.66, GREEN)
    title = data["title"]
    label(slide, .96, 1.52, 11.4, 1.35, title, 43 if len(title) <= 36 else 38, WHITE, True)
    label(slide, .99, 3.01, 11.05, .53, data["tagline"], 20, "D4E6EA")
    label(slide, .66, 4.15, 11.9, .38, "By the end of this exercise", 21, INK, True)
    for i, goal in enumerate(data["goals"]):
        y = 4.75 + i * .62
        rect(slide, .66, y - .02, .45, .4, TINT)
        label(slide, .77, y + .04, .3, .18, f"{i + 1:02}", 11, GREEN, True)
        label(slide, 1.28, y, 11.21, .38, goal, 18)
    return slide


def process(prs, n, data):
    slide = base(prs, n, 2, "PROCESS")
    label(slide, .65, 1.26, 12, .68, "How it works", 37, INK, True)
    label(slide, .67, 2.10, 11.9, .47, data["tagline"], 20, MUTED)
    for i, (title, detail) in enumerate(data["steps"]):
        x = .65 + i * 3.08
        rect(slide, x, 3.13, 2.79, 3.02, WHITE, LINE)
        rect(slide, x, 3.13, 2.79, .07, GREEN)
        label(slide, x + .22, 3.43, 2.34, .26, f"STEP {i + 1:02}", 12, GREEN, True)
        label(slide, x + .22, 3.91, 2.35, .95, title, 19, INK, True)
        label(slide, x + .22, 4.94, 2.35, .97, detail, 14.5, MUTED)
        if i < 3:
            arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + 2.83), Inches(4.21), Inches(.22), Inches(.18))
            arrow.fill.solid()
            arrow.fill.fore_color.rgb = rgb(GREEN)
            arrow.line.fill.background()
    return slide


def worked(prs, n, data):
    slide = base(prs, n, 3, "WORKED EXAMPLE")
    label(slide, .65, 1.29, 12.03, 1.07, data["exampleTitle"], 32, INK, True)
    for i, (term, value, context) in enumerate(data["example"]):
        y = 2.44 + i * 1.24
        rect(slide, .65, y, 12.03, 1.07, WHITE, LINE)
        rect(slide, .65, y, .059, 1.07, GREEN)
        label(slide, .86, y + .25, 2.35, .55, term, 16, GREEN, True)
        label(slide, 3.28, y + .24, 3.81, .65, value, 16, INK, True)
        label(slide, 7.36, y + .24, 5.06, .64, context, 15, MUTED)
    return slide


def lab(prs, n, data):
    slide = base(prs, n, 4, "LAB")
    label(slide, .65, 1.29, 12.03, .76, "Try it in a lab", 37, INK, True)
    for i, task in enumerate(data["lab"]):
        y = 2.30 + i * .79
        rect(slide, .67, y, .48, .47, GREEN)
        label(slide, .82, y + .08, .23, .26, str(i + 1), 16, WHITE, True)
        label(slide, 1.37, y + .02, 10.97, .56, task, 18)
    rect(slide, .66, 4.98, 12.00, 1.44, TINT)
    label(slide, .89, 5.15, 11.45, .27, "EVIDENCE TO KEEP", 12, GREEN, True)
    label(slide, .89, 5.56, 11.45, .64, data["verify"], 17, INK)
    return slide


def check(prs, n, data):
    slide = base(prs, n, 5, "SELF-CHECK")
    label(slide, .65, 1.29, 12.03, .78, "Make a prediction", 37, INK, True)
    rect(slide, .66, 2.40, 12.00, 1.40, NAVY)
    label(slide, .93, 2.64, 11.39, .86, data["question"], 24, WHITE, True)
    label(slide, .67, 4.29, 11.9, .37, "Check your reasoning", 19, GREEN, True)
    label(slide, .67, 4.84, 11.9, 1.02, data["answer"], 20)
    return slide


def normalized_pptx(prs):
    raw, out = io.BytesIO(), io.BytesIO()
    prs.save(raw)
    with ZipFile(raw) as original, ZipFile(out, "w") as result:
        for name in sorted(original.namelist()):
            record = ZipInfo(name, STAMP)
            result.writestr(record, original.read(name), compress_type=ZIP_DEFLATED)
    return out.getvalue()


def generate(root):
    data = json.loads(Path(__file__).with_name("content.json").read_text(encoding="utf-8"))
    assert len(data) == 11
    root.mkdir(parents=True, exist_ok=True)
    records = []
    for n, module in enumerate(data, 1):
        prs = Presentation()
        prs.slide_width = Inches(WIDTH)
        prs.slide_height = Inches(HEIGHT)
        props = prs.core_properties
        props.author = "INF 313 public study companion"
        props.last_modified_by = ""
        props.created = props.modified = datetime(2024, 1, 1, tzinfo=timezone.utc)
        props.title = module["title"]
        props.subject = "Original English practice presentation"
        for fn in (cover, process, worked, lab, check):
            fn(prs, n, module)
        path = root / f"{n:02}-{module['slug']}.pptx"
        path.write_bytes(normalized_pptx(prs))
        records.append((path.name, hashlib.sha256(path.read_bytes()).hexdigest()))
    (root / "SHA256SUMS.txt").write_text(
        "".join(f"{digest}  {name}\n" for name, digest in records), encoding="utf-8", newline="\n"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).parent)
    generate(parser.parse_args().output)
