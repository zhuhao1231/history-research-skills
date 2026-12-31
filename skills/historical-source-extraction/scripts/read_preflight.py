#!/usr/bin/env python3
"""Estimate whether a scan is sharp enough to read: the height of its characters in pixels.

    python3 read_preflight.py IMG [IMG ...] [--region x0,y0,x1,y1] [--min 20]

Long printed rules are removed, strokes are merged lightly into characters, and the 75th
percentile of blob heights is taken (flat characters such as 一 and 二 pull the median down).
Use --region to measure only the table. Below --min, look for a sharper scan first: enlarging
an image raises this number without adding information, so measure the original.
It is an estimate; near the threshold, look at the page. Exit code 1 if any image fails.

Requires: opencv-python-headless, numpy
"""
from __future__ import annotations

import argparse
import sys

import cv2
import numpy as np


def char_height(path: str, region: str | None) -> tuple[float, int]:
    img = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        raise SystemExit(f'cannot read image: {path}')
    if region:
        x0, y0, x1, y1 = map(int, region.split(','))
        img = img[y0:y1, x0:x1]
    bg = float(np.median(img))
    ink = (img < bg - 40).astype(np.uint8) * 255
    h, w = ink.shape
    # remove printed rules (runs of at least 1/8 of the region)
    for k in ((max(15, w // 8), 1), (1, max(15, h // 8))):
        lines = cv2.morphologyEx(ink, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, k))
        ink = cv2.subtract(ink, lines)
    ink = cv2.dilate(ink, np.ones((2, 2), np.uint8))
    n, _, st, _ = cv2.connectedComponentsWithStats(ink, 8)
    hs = [st[i, cv2.CC_STAT_HEIGHT] for i in range(1, n)
          if 3 <= st[i, cv2.CC_STAT_WIDTH] <= w / 10 and 3 <= st[i, cv2.CC_STAT_HEIGHT] <= h / 10
          and st[i, cv2.CC_STAT_AREA] >= 6]
    if len(hs) < 30:
        return float('nan'), len(hs)
    return float(np.percentile(hs, 75)), len(hs)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('images', nargs='+')
    ap.add_argument('--region')
    ap.add_argument('--min', type=float, default=20)
    a = ap.parse_args()
    fail = 0
    for p in a.images:
        hgt, n = char_height(p, a.region)
        ok = hgt >= a.min    # too few blobs gives nan, which also fails
        fail += not ok
        print(f'{"PASS" if ok else "FAIL"}\theight ~{hgt:.0f}px ({n} blobs)\t{p}')
    return 1 if fail else 0


if __name__ == '__main__':
    sys.exit(main())
