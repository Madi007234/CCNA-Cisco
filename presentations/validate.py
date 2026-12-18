#!/usr/bin/env python3
"""Validate the packages, digests and slide structure."""

import hashlib
from pathlib import Path
from zipfile import ZipFile

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE, MSO_SHAPE_TYPE

root = Path(__file__).parent
digests = dict(line.split("  ", 1)[::-1] for line in (root / "SHA256SUMS.txt").read_text().splitlines())
files = sorted(root.glob("*.pptx"))
assert len(digests) == len(files) == 11
for file in files:
    assert hashlib.sha256(file.read_bytes()).hexdigest() == digests[file.name], file
    with ZipFile(file) as archive:
        assert archive.testzip() is None, file
        assert not any(name.startswith(("ppt/media/", "ppt/embeddings/")) for name in archive.namelist()), file
    prs = Presentation(file)
    assert len(prs.slides) == 5, file
    diagram = prs.slides[1]
    assert sum(shape.shape_type == MSO_SHAPE_TYPE.AUTO_SHAPE
               and shape.auto_shape_type == MSO_SHAPE.RIGHT_ARROW for shape in diagram.shapes) == 3, file
    for slide in prs.slides:
        for shape in slide.shapes:
            assert 0 <= shape.left and shape.left + shape.width <= prs.slide_width, file
            assert 0 <= shape.top and shape.top + shape.height <= prs.slide_height, file
    print(f"{file.name}: 5 slides, {file.stat().st_size:,} bytes, {digests[file.name][:12]}")
print("Validated 11 PowerPoint files and 55 slides.")
