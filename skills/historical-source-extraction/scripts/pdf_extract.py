#!/usr/bin/env python3
"""Export the page images inside a scanned PDF without re-encoding them, with a checksum list.

A scanned PDF usually holds one JPEG or JPEG 2000 image per page. Rendering it again changes
the pixels; this script copies the images out as they are and writes a manifest:

    pdf, pdf_sha256, pdf_page (from 1), image, image_sha256, width, height, enc

    python3 pdf_extract.py SRC.pdf --out-dir images/vol1/ [--manifest m.tsv]

It stops if the PDF does not hold exactly one image per page. Look at the file then, and use
pdf_render.py for the pages you need.

Requires: poppler (pdfimages)
"""
import argparse
import csv
import hashlib
import subprocess
from pathlib import Path


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('pdf')
    ap.add_argument('--out-dir', required=True)
    ap.add_argument('--manifest')
    args = ap.parse_args()
    pdf, out = Path(args.pdf), Path(args.out_dir)
    out.mkdir(parents=True, exist_ok=True)
    listing = subprocess.run(['pdfimages', '-list', str(pdf)], capture_output=True, text=True, check=True).stdout
    rows = [l.split() for l in listing.splitlines()[2:] if l.strip()]
    pages = [int(r[0]) for r in rows]
    if pages != list(range(1, len(pages) + 1)):
        raise SystemExit(f'{pdf}: not one image per page: {pages}')
    subprocess.run(['pdfimages', '-all', str(pdf), str(out / 'p')], check=True)
    files = sorted(f for f in out.iterdir() if f.name.startswith('p-'))
    if len(files) != len(rows):
        raise SystemExit(f'{pdf}: {len(rows)} images listed, {len(files)} written')
    pdf_sha = sha256(pdf)
    manifest = Path(args.manifest) if args.manifest else out / 'manifest.tsv'
    with open(manifest, 'w', newline='') as fh:
        w = csv.writer(fh, delimiter='\t')
        w.writerow(['pdf', 'pdf_sha256', 'pdf_page', 'image', 'image_sha256', 'width', 'height', 'enc'])
        for r, f in zip(rows, files):
            w.writerow([pdf.name, pdf_sha, r[0], f.name, sha256(f), r[3], r[4], r[8]])
    print(f'{len(files)} pages -> {out} ; manifest {manifest}')


if __name__ == '__main__':
    main()
