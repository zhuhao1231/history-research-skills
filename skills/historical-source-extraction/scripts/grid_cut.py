#!/usr/bin/env python3
"""Cut a ruled table along its printed lines.

Deskew, find the horizontal rules that separate bands, find the vertical rules inside each
band, and write the grid as JSON with an overlay picture to check. Then crop: the bands you
choose are stacked for each column group at the scan's own resolution, so a reader or an OCR
engine never sees a page shrunk until the digits blur.

    python3 grid_cut.py detect IMG --out grid.json [--region x0,y0,x1,y1] [--overlay ov.jpg]
    python3 grid_cut.py crop IMG --grid grid.json --bands 1,4,5 --out-dir crops/ [--labels]

Detection uses the printed lines only and reads no characters:
- The skew angle is the median Hough angle of long horizontal segments, within 5 degrees, so
  a page full of vertical rules does not pull it off.
- A rule is a long dark run that is also nearly solid. Gaps up to --gap px are bridged, runs
  shorter than --run-h (share of region width) or --run-v (share of band height) are dropped,
  and what remains must be at least 85% (horizontal) or 90% (vertical) filled. A row of
  aligned characters can look like a line in projection, but it is only 50-70% filled.
- Vertical rules are found band by band, because one rule may be broken in some bands.
- Lengths are shares of the region, not fixed pixel counts.
- For photocopied fold-out tables with thin broken lines, try --run-h 0.08.

crop writes one image per column group, or one image for a whole --span. --labels prints
column numbers in the white margin (right to left, as vertical text is read) so that a reader
copies the numbers instead of counting. If a band named in --label-check shows a different
number of columns, that group is left unnumbered. The manifest records each column's x range.

Requires: opencv-python-headless, numpy
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np


def load_gray(path):
    g = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
    if g is None:
        raise SystemExit(f'cannot read {path}')
    return g


def dark_mask(g, delta):
    bg = float(np.median(g))
    return (g < bg - delta).astype(np.uint8)


def skew_angle(g, delta):
    b = dark_mask(g, delta) * 255
    H, W = b.shape
    h = cv2.morphologyEx(b, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_RECT, (max(40, W // 40), 1)))
    segs = cv2.HoughLinesP(h, 1, np.pi / 3600, 150, minLineLength=W // 8, maxLineGap=30)
    if segs is None:
        return 0.0
    ang = [np.degrees(np.arctan2(y2 - y1, x2 - x1)) for x1, y1, x2, y2 in segs.reshape(-1, 4)]
    ang = [a for a in ang if abs(a) < 5]
    return float(np.median(ang)) if ang else 0.0


def rotate(g, angle):
    if abs(angle) < 0.02:
        return g
    H, W = g.shape
    M = cv2.getRotationMatrix2D((W / 2, H / 2), angle, 1.0)
    return cv2.warpAffine(g, M, (W, H), flags=cv2.INTER_LINEAR, borderValue=int(np.median(g)))


def rule_runs(mask, axis, length, gap):
    """Candidate rule pixels: bridge breaks up to `gap`, tolerate 2px of residual slope
    or warp, then keep only runs at least `length` long (morphological opening).
    Border is zero-padded: OpenCV's default treats outside as foreground, which lets a
    dark margin touching the region edge (book edge, scanner backdrop) pass as a rule."""
    rect = lambda k: cv2.getStructuringElement(cv2.MORPH_RECT, k)
    kw = dict(borderType=cv2.BORDER_CONSTANT, borderValue=0)
    if axis == 'h':
        close, slope, keep = (gap + 1, 1), (1, 5), (max(10, int(length)), 1)
    else:
        close, slope, keep = (1, gap + 1), (5, 1), (1, max(10, int(length)))
    m = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, rect(close), **kw)
    m = cv2.dilate(m, rect(slope), **kw)
    return cv2.morphologyEx(m, cv2.MORPH_OPEN, rect(keep), **kw)


def clusters(idx, min_gap):
    out = []
    for i in idx:
        if out and i - out[-1][1] <= min_gap:
            out[-1][1] = i
        else:
            out.append([i, i])
    return out


def detect(g, region, delta, run_h=0.2, run_v=0.8, gap=8, fill_h=0.85, fill_v=0.9):
    """A printed rule is long AND nearly solid along its length.  Length alone is not
    enough: in densely set tables a row of glyphs (a line of 第 or 同) bridged across
    narrow column gaps also makes a long run, but it is only 50-70% filled."""
    x0, y0, x1, y1 = region
    d = dark_mask(g, delta)[y0:y1, x0:x1]
    h, w = d.shape
    hm = rule_runs(d, 'h', run_h * w, gap)
    hlines = []
    for a, b in clusters(np.where(hm.any(1))[0], 6):
        on = hm[a:b + 1].any(0)
        strip = d[max(0, a - 2):b + 3].max(0)
        if strip[on].mean() < fill_h:
            continue
        xs = np.where(on)[0]
        hlines.append({'y': int(y0 + (a + b) / 2), 'y0': int(y0 + a), 'y1': int(y0 + b),
                       'x0': int(x0 + xs.min()), 'x1': int(x0 + xs.max())})
    bands = []
    for top, bot in zip(hlines, hlines[1:]):
        a, b = top['y1'] + 3 - y0, bot['y0'] - 3 - y0
        if b - a < 8:
            continue
        vm = rule_runs(d[a:b], 'v', run_v * (b - a), 4)
        vx = []
        for p, q in clusters(np.where(vm.any(0))[0], 6):
            on = vm[:, p:q + 1].any(1)
            strip = d[a:b, max(0, p - 2):q + 3].max(1)
            if strip[on].mean() >= fill_v:
                vx.append(int(x0 + (p + q) / 2))
        bands.append({'y0': top['y'], 'y1': bot['y'], 'vlines': vx})
    return hlines, bands


def overlay(g, hlines, bands, path, scale):
    o = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)
    for L in hlines:
        cv2.line(o, (L['x0'], L['y']), (L['x1'], L['y']), (0, 0, 255), 3)
    for i, B in enumerate(bands):
        for x in B['vlines']:
            cv2.line(o, (x, B['y0']), (x, B['y1']), (255, 0, 0), 3)
        cv2.putText(o, str(i), (10, (B['y0'] + B['y1']) // 2), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 140, 0), 3)
    if scale != 1:
        o = cv2.resize(o, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA)
    cv2.imwrite(str(path), o, [cv2.IMWRITE_JPEG_QUALITY, 80])


def text_columns(cell, delta, min_gap=6, min_width=6):
    """x-runs of ink in a cell (ruling lines removed by the caller's margins)."""
    d = dark_mask(cell, delta)
    prof = d.sum(0) > max(2, d.shape[0] * 0.004)
    runs, start = [], None
    for i, v in enumerate(np.append(prof, False)):
        if v and start is None:
            start = i
        if not v and start is not None:
            runs.append([start, i])
            start = None
    merged = []
    for a, b in runs:
        if merged and a - merged[-1][1] < min_gap:
            merged[-1][1] = b
        else:
            merged.append([a, b])
    return [(a, b) for a, b in merged if b - a >= min_width]


def cmd_detect(args):
    g = load_gray(args.image)
    angle = skew_angle(g, args.delta) if args.deskew else 0.0
    g = rotate(g, angle)
    H, W = g.shape
    region = tuple(map(int, args.region.split(','))) if args.region else (0, 0, W, H)
    hlines, bands = detect(g, region, args.delta, args.run_h, args.run_v, args.gap)
    out = {'image': str(args.image), 'angle': angle, 'size': [W, H], 'region': region,
           'params': {'run_h': args.run_h, 'run_v': args.run_v, 'gap': args.gap, 'delta': args.delta},
           'hlines': hlines, 'bands': bands}
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=1))
    if args.overlay:
        overlay(g, hlines, bands, args.overlay, args.overlay_scale)
    print(f"angle={angle:.3f} hlines={len(hlines)} bands={len(bands)} "
          f"vlines/band={[len(b['vlines']) for b in bands]}")


def group_lines(grid, band_ids, tol=10):
    """Vertical rules shared by the stacked bands: a rule may be broken in one band
    (faint copy), so keep x positions present in at least half of them."""
    xs = sorted(x for i in band_ids for x in grid['bands'][i]['vlines'])
    near = []
    for x in xs:
        if near and x - near[-1][-1] <= tol:
            near[-1].append(x)
        else:
            near.append([x])
    need = max(1, len(band_ids) // 2)
    return [int(np.median(c)) for c in near if len(c) >= need]


def group_columns(g, grid, band_ids, xa, xb, m, args):
    """Text columns of one group, or [] when the check bands disagree (then the reader
    goes right-to-left without numbers and the printed total (計) is the check)."""
    delta = grid['params']['delta']
    pieces = {i: g[grid['bands'][i]['y0'] + m:grid['bands'][i]['y1'] - m, xa + m:xb - m] for i in band_ids}
    ref = args.label_band if args.label_band is not None else band_ids[0]
    cols = text_columns(pieces[ref], delta)
    counts = {i: len(text_columns(p, delta)) for i, p in pieces.items()}
    if any(counts[i] != len(cols) for i in (args.label_check or [])):
        cols = []
    return [(xa + m + a, xa + m + b) for a, b in cols], counts


def cmd_crop(args):
    grid = json.loads(Path(args.grid).read_text())
    g = rotate(load_gray(args.image), grid['angle'])
    band_ids = [int(x) for x in args.bands.split(',')]
    if max(band_ids) >= len(grid['bands']):
        raise SystemExit(f"the page has {len(grid['bands'])} bands (0 to {len(grid['bands']) - 1}); look at the overlay")
    xs = group_lines(grid, band_ids)
    m = args.margin
    groups = [(xa, xb) for xa, xb in zip(xs, xs[1:]) if xb - xa >= 2 * m + 10]
    if args.span:
        s0, s1 = map(int, args.span.split(','))
        groups = [(xa, xb) for xa, xb in groups if xa >= s0 - 5 and xb <= s1 + 5]
        units = [groups]                      # one image for the whole span
    else:
        units = [[gr] for gr in groups]       # one image per group
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    manifest = []
    for k, unit in enumerate(units):
        xa, xb = unit[0][0], unit[-1][1]
        pieces = [g[grid['bands'][i]['y0'] + m:grid['bands'][i]['y1'] - m, xa + m:xb - m] for i in band_ids]
        sep = np.full((6, xb - xa - 2 * m), 255, np.uint8)
        stack = np.vstack([p for pc in pieces for p in (pc, sep)][:-1])
        entry_groups, n = [], 0
        if args.labels:
            strip = np.full((44, stack.shape[1]), 255, np.uint8)
            for ga, gb in reversed(unit):     # vertical text: groups and columns right-to-left
                cols, counts = group_columns(g, grid, band_ids, ga, gb, m, args)
                labels = []
                for a, b in reversed(cols):
                    n += 1
                    labels.append({'label': n, 'x0': a, 'x1': b})
                    cv2.putText(strip, str(n), (max(0, (a + b) // 2 - xa - m - 10), 32),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.9, 0, 2)
                entry_groups.append({'x0': ga, 'x1': gb, 'columns_rtl': labels, 'columns_per_band': counts})
            stack = np.vstack([strip, stack])
        name = f"{Path(args.image).stem}_u{k:02d}_b{'-'.join(map(str, band_ids))}.png"
        cv2.imwrite(str(out_dir / name), stack)
        manifest.append({'file': name, 'x0': xa, 'x1': xb, 'bands': band_ids,
                         'band_y': [[grid['bands'][i]['y0'], grid['bands'][i]['y1']] for i in band_ids],
                         'groups_rtl': entry_groups or [{'x0': a, 'x1': b} for a, b in reversed(unit)]})
    (out_dir / f"{Path(args.image).stem}_crops.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1))
    print(f'{len(manifest)} crops -> {out_dir}')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    d = sub.add_parser('detect')
    d.add_argument('image')
    d.add_argument('--out', required=True)
    d.add_argument('--region', help='x0,y0,x1,y1 in deskewed pixels (e.g. one page of a spread)')
    d.add_argument('--run-h', type=float, default=0.2, help='min horizontal rule length, fraction of region width')
    d.add_argument('--run-v', type=float, default=0.8, help='min vertical rule length, fraction of band height')
    d.add_argument('--gap', type=int, default=8, help='bridge breaks in a rule up to this many px (worn copies)')
    d.add_argument('--delta', type=int, default=40, help='darker than median background by this much = ink')
    d.add_argument('--no-deskew', dest='deskew', action='store_false')
    d.add_argument('--overlay')
    d.add_argument('--overlay-scale', type=float, default=0.3)
    d.set_defaults(func=cmd_detect)
    c = sub.add_parser('crop')
    c.add_argument('image')
    c.add_argument('--grid', required=True)
    c.add_argument('--bands', required=True, help='band indices to stack; vertical rules taken from the first')
    c.add_argument('--out-dir', required=True)
    c.add_argument('--margin', type=int, default=3)
    c.add_argument('--labels', action='store_true')
    c.add_argument('--label-band', type=int, help='band id whose ink defines the columns (default: first stacked)')
    c.add_argument('--label-check', type=lambda v: [int(x) for x in v.split(',')], help='band ids that must show the same column count')
    c.add_argument('--span', help='x0,x1: one image for all groups inside (numbers continue across groups)')
    c.set_defaults(func=cmd_crop)
    args = ap.parse_args()
    args.func(args)


if __name__ == '__main__':
    main()
