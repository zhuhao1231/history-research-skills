#!/usr/bin/env python3
"""
Run NDLOCR-Lite on a folder of small crops, in batches that can be stopped and resumed.

    python3 ndlocr_batch.py crops/ --out readings.jsonl

Two details matter for small crops:
- --border adds a white margin (120 px). A crop cut tight to the text is often taken for noise
  and comes back empty.
- --chunk runs a few images at a time (20) and saves after each batch, so one failure does not
  lose the rest.

Each output line: {"id", "engine", "ok", "text", "error"}. A failed image has ok = false and a
reason. An image that was read but held no text has ok = true and an empty text. Keep the two
apart. Images already read are skipped on the next run.

Requires: pillow, and the `ndlocr-lite` command from https://github.com/ndl-lab/ndlocr-lite
(CC BY 4.0, installed separately).
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from PIL import Image, ImageOps

SUFFIXES = {".jpg", ".jpeg", ".png", ".tif", ".tiff"}


def already_read(path: Path) -> set[str]:
    ids: set[str] = set()
    if not path.exists():
        return ids
    lines = path.read_text(encoding="utf-8").split("\n")
    last = max((i for i, line in enumerate(lines) if line.strip()), default=-1)
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            if i == last:           # the last run stopped while writing: read this one again
                path.write_text("\n".join(lines[:i]) + ("\n" if i else ""), encoding="utf-8")
                continue
            raise
        if row["ok"]:
            ids.add(row["id"])
    return ids


def text_of(result: Path) -> str:
    blocks = json.loads(result.read_text(encoding="utf-8")).get("contents", [])
    rows = [r for b in blocks for r in (b if isinstance(b, list) else [b])]
    return "\n".join(r["text"].strip() for r in rows if (r.get("text") or "").strip())


def read_chunk(images: list[Path], exe: str, border: int) -> list[dict]:
    rows = []
    with TemporaryDirectory(prefix="ndlocr-") as tmp:
        src, dst = Path(tmp, "in"), Path(tmp, "out")
        src.mkdir(), dst.mkdir()
        errors = {}
        for n, image in enumerate(images):
            try:
                with Image.open(image) as im:
                    ImageOps.expand(im.convert("RGB"), border=border, fill="white").save(src / f"{n:04}.png")
            except OSError as err:
                errors[n] = f"cannot open image: {err}"
        if len(errors) < len(images):
            run = subprocess.run([exe, "--sourcedir", str(src), "--output", str(dst), "--enable-tcy", "--json-only"],
                                 capture_output=True, text=True)
            failure = f"ndlocr-lite exit {run.returncode}: {run.stderr.strip()[-300:]}" if run.returncode else "no result file"
        for n, image in enumerate(images):
            result = dst / f"{n:04}.json"
            ok = n not in errors and result.exists()
            rows.append({"id": image.name, "engine": "ndlocr-lite", "ok": ok,
                         "text": text_of(result) if ok else None,
                         "error": None if ok else errors.get(n) or failure})
    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("crops", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--ocr-exe", default="ndlocr-lite")
    ap.add_argument("--border", type=int, default=120)
    ap.add_argument("--chunk", type=int, default=20)
    a = ap.parse_args()
    done = already_read(a.out)
    images = sorted(p for p in a.crops.iterdir() if p.suffix.lower() in SUFFIXES)
    todo = [p for p in images if p.name not in done]
    failed = 0
    for i in range(0, len(todo), a.chunk):
        rows = read_chunk(todo[i:i + a.chunk], a.ocr_exe, a.border)
        with a.out.open("a", encoding="utf-8") as f:
            f.writelines(json.dumps(r, ensure_ascii=False) + "\n" for r in rows)
        failed += sum(not r["ok"] for r in rows)
        print(f"{min(i + a.chunk, len(todo))}/{len(todo)}", flush=True)
    print(f"images {len(images)}  read before {len(images) - len(todo)}  read now {len(todo) - failed}  failed {failed}")
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
