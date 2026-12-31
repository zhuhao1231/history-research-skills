#!/usr/bin/env python3
"""
Render one PDF page, or a part of it, to PNG and print where the crop came from as JSON.

    python3 pdf_render.py book.pdf 55 overview.png --dpi 135
    python3 pdf_render.py book.pdf 55 detail.png --dpi 300 --box 0.30 0.17 0.70 0.40

--box is left, top, right, bottom as shares of the page, so a box chosen on a small overview
still fits at a higher resolution. For a scanned PDF with one image per page, export the
originals with pdf_extract.py first; use this for mixed PDFs and for a closer look.

Requires: poppler (pdfinfo, pdftoppm)
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def page_pixels(pdf: Path, page: int, dpi: int) -> tuple[int, int]:
    """Width and height of the displayed page (after rotation) at this resolution."""
    def pdfinfo(*args: str) -> str:
        return subprocess.run(["pdfinfo", *args, str(pdf)], capture_output=True, text=True, check=True).stdout

    count = int(re.search(r"^Pages:\s+(\d+)", pdfinfo(), re.M)[1])
    if not 1 <= page <= count:
        raise ValueError(f"page {page} is outside the document (1..{count})")
    info = pdfinfo("-f", str(page), "-l", str(page))
    w, h = map(float, re.search(r"^Page\s+\d+ size:\s+([\d.]+) x ([\d.]+)", info, re.M).groups())
    turned = re.search(r"^Page\s+\d+ rot:\s+(\d+)", info, re.M)
    if turned and int(turned[1]) % 180:
        w, h = h, w
    return round(w * dpi / 72), round(h * dpi / 72)


def render(pdf: Path, page: int, output: Path, dpi: int, box) -> dict:
    left, top, right, bottom = box
    if not (0 <= left < right <= 1 and 0 <= top < bottom <= 1):
        raise ValueError(f"--box needs 0 <= left < right <= 1 and 0 <= top < bottom <= 1: {box}")
    if dpi <= 0 or output.suffix.lower() != ".png":
        raise ValueError("--dpi must be positive and the output a .png file")
    w, h = page_pixels(pdf, page, dpi)
    x0, y0, x1, y1 = int(left * w), int(top * h), round(right * w), round(bottom * h)
    output.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["pdftoppm", "-png", "-singlefile", "-r", str(dpi), "-f", str(page), "-l", str(page),
                    "-x", str(x0), "-y", str(y0), "-W", str(x1 - x0), "-H", str(y1 - y0),
                    str(pdf), str(output.with_suffix(""))], check=True)
    return {"pdf": pdf.name, "sha256": sha256(pdf), "pdf_page": page, "dpi": dpi, "page_px": [w, h],
            "box_rel": list(box), "box_px": [x0, y0, x1, y1], "output": str(output)}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf", type=Path)
    ap.add_argument("page", type=int, help="page number in the PDF reader, from 1")
    ap.add_argument("output", type=Path)
    ap.add_argument("--dpi", type=int, default=180)
    ap.add_argument("--box", nargs=4, type=float, default=(0.0, 0.0, 1.0, 1.0),
                    metavar=("LEFT", "TOP", "RIGHT", "BOTTOM"))
    ap.add_argument("--overwrite", action="store_true")
    a = ap.parse_args()
    if a.output.exists() and not a.overwrite:
        ap.error(f"{a.output} exists; pass --overwrite to replace it")
    try:
        print(json.dumps(render(a.pdf, a.page, a.output, a.dpi, tuple(a.box)), ensure_ascii=False))
    except ValueError as err:
        ap.error(str(err))


if __name__ == "__main__":
    main()
