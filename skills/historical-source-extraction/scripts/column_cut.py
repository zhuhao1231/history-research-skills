#!/usr/bin/env python3
"""Cut a vertical directory into entries when no lines are printed between them.

Many Japanese and Chinese directories print one factory, bank or school per column, with
horizontal rules between the fields and nothing between the columns. This program finds the
column boundaries from the characters, bends each boundary to fit every field, and gives each
cell a position on the original scan.

    python3 column_cut.py IMG --out cells.json --overlay check.jpg [--region x0,y0,x1,y1]
                              [--bands 11] [--pitch 70,95] [--crops DIR]

How it works
- Fields: horizontal rules that cross most of the table (--span) are the field lines.
  Shorter marks, broken smears and underlines are left out. Give --bands when you know how
  many fields the form has: the program stops if it finds another number.
- Spacing: the usual distance between columns comes from the page itself, by comparing the ink
  profile with itself shifted sideways. --pitch limits the search for a known edition.
- Boundaries: the set of cuts that passes through the fewest characters and stays closest to
  the usual spacing, over all fields together. Only marks the size of a character count, so
  specks, stains and show-through on dirty film do not attract or repel a cut.
- Each boundary is then moved a little, field by field, to the emptiest path nearby. Names,
  addresses in small double lines and figures have different widths.
- Columns are numbered from the right, as vertical text is read.
- A column with characters in fewer than two fields is reported in "doubtful", not dropped.

Two lists show where to look first: "characters_cut" (a boundary still passes through a mark)
and "undecided" (a line of small characters could belong to either neighbour, as in owners'
names set in two lines). Settle these on the image and record the decision with --move. The program does not read characters, and it does not know whether
a column is an entry, a heading or a note: decide that after reading, from the content.

Requires: opencv-python-headless, numpy
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import cv2
import numpy as np

from grid_cut import clusters, dark_mask, load_gray, rotate, rule_runs, skew_angle  # same folder


def outer_lines(g, region, delta, span, gap):
    """First pass: any horizontal rule crossing at least `span` of the region."""
    x0, y0, x1, y1 = region
    m = rule_runs(dark_mask(g, delta)[y0:y1, x0:x1], 'h', 0.12 * (x1 - x0), gap)
    ys = [(a, b) for a, b in clusters(np.where(m.mean(1) > 0.3)[0], 5) if m[a:b + 1].any(0).mean() >= span]
    if len(ys) < 2:
        raise SystemExit('fewer than two rules cross the table; lower --span or --delta')
    return int(y0 + ys[0][0]), int(y0 + ys[-1][1])


def side_lines(g, region, delta, top, bottom):
    """Left and right frame where printed (solid over the table height), else the region edge."""
    x0, _, x1, _ = region
    d = cv2.dilate(dark_mask(g, delta)[top:bottom, x0:x1], np.ones((1, 9), np.uint8))
    xs = [(int(x0 + a), int(x0 + b)) for a, b in clusters(np.where(d.mean(0) > 0.92)[0], 6)]
    mid = (x0 + x1) / 2
    left = [b for a, b in xs if b < mid]
    right = [a for a, b in xs if a > mid]
    return (min(left) if left else x0), (max(right) if right else x1)


def field_lines(g, delta, left, right, top, bottom, parts=8, warp=6):
    """Rules that are solid from side to side. The width is taken in parts and the darkest row
    near each place counts, so a slightly bent rule still shows, while a smear next to a rule
    or a row of characters does not."""
    m = 0.03 * (right - left)
    d = dark_mask(g, delta)[:, int(left + m):int(right - m)].astype(np.float32)
    t0, t1 = max(0, top - 10), min(len(d), bottom + 11)
    dens = np.stack([p.mean(1) for p in np.array_split(d[t0:t1], parts, axis=1)], 1)
    near = cv2.dilate(dens, np.ones((2 * warp + 1, 1), np.uint8))
    solid = (np.median(near, 1) > 0.85) & (near.min(1) > 0.6)
    out = []
    for a, b in clusters(np.where(solid)[0], 3):
        core = np.where(dens[a:b + 1].mean(1) > 0.6 * dens[a:b + 1].mean(1).max())[0] + a
        out.append((int(t0 + core.min()), int(t0 + core.max())))
    return out


def glyph_boxes(band, delta, em):
    """Character-sized connected marks: x, y, w, h, and the ink of marks that ran together.
    Specks, thin webs of film dirt and long rules are left out."""
    m = dark_mask(band, delta)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, connectivity=8)
    keep, joined = [], np.zeros(band.shape[1], np.float32)
    for i, (x, y, w, h, area) in enumerate(st[1:n], 1):
        if area < 0.03 * em * em or max(w, h) < 0.25 * em or w > 3 * em or area < 0.12 * w * h:
            continue
        if w > 1.5 * em:                           # several characters touching: use their ink
            joined[x:x + w] += (lab[y:y + h, x:x + w] == i).sum(0)
        else:
            keep.append((int(x), int(y), int(w), int(h)))
    return keep, joined


def find_pitch(profiles, lo, hi):
    """The shift at which the profiles agree best, skipping the slope at very small shifts."""
    score = np.zeros(hi + 2)
    for p in profiles:
        q = p - p.mean()
        s = float((q * q).sum())
        if s <= 0:
            continue
        for k in range(1, hi + 2):
            score[k] += float((q[:-k] * q[k:]).sum()) / s
    peaks = [k for k in range(max(2, lo), hi + 1) if score[k] >= score[k - 1] and score[k] >= score[k + 1]]
    if not peaks:
        raise SystemExit('no regular spacing found; give --pitch')
    return max(peaks, key=lambda k: score[k])


def crossing(marks, width):
    """For each x, height of the characters whose inside lies on x (edges cost less)."""
    boxes, joined = marks
    c = np.append(joined, 0.0).astype(float)
    for x, _, w, h in boxes:
        ramp = np.minimum(np.arange(w) + 1, np.arange(w)[::-1] + 1) / max(1, w / 2)
        c[x:x + w] += h * np.minimum(1, 0.25 + ramp)
    return c


def choose_cuts(cost, pitch, x0, x1, tol, stiff):
    """Shortest path from the left edge to the right edge with steps near one pitch."""
    lo, hi = int(pitch * (1 - tol)), int(pitch * (1 + tol))
    slack = int(0.3 * pitch)
    best = np.full(x1 + 1, np.inf)
    prev = np.full(x1 + 1, -1)
    best[x0:x0 + slack] = 0
    for x in range(x0 + lo, x1 + 1):
        a, b = max(x0, x - hi), x - lo + 1
        if b <= a:
            continue
        step = x - np.arange(a, b)
        v = best[a:b] + stiff * ((step - pitch) / pitch) ** 2
        j = int(np.argmin(v))
        if np.isfinite(v[j]) and v[j] + cost[x] < best[x]:
            best[x], prev[x] = v[j] + cost[x], a + j
    tail = range(max(x0, x1 - slack), x1 + 1)
    x = min(tail, key=lambda t: best[t])
    path = []
    while x >= 0:
        path.append(int(x))
        x = int(prev[x])
    return path[::-1]


def bend(cost, cuts, pitch, reach=0.33, apart=0.6, stay=0.12):
    """Move every inner cut of one field by at most `reach` pitches so that together they pass
    through the least ink, with at least `apart` pitches between neighbours."""
    k = int(reach * pitch)
    off = np.arange(-k, k + 1)
    n = len(cuts)
    score = np.full((n, len(off)), np.inf)
    score[0, k] = score[-1, k] = 0
    for i in range(1, n - 1):
        xs = np.clip(cuts[i] + off, 0, len(cost) - 1)
        score[i] = cost[xs] + stay * np.abs(off)
    back = np.zeros((n, len(off)), int)
    for i in range(1, n):
        room = (cuts[i] + off)[:, None] - (cuts[i - 1] + off)[None, :]
        v = np.where(room >= apart * pitch, score[i - 1][None, :], np.inf)
        back[i] = v.argmin(1)
        score[i] += v.min(1)
    j, out = k, [0] * n
    for i in range(n - 1, -1, -1):
        out[i] = int(cuts[i] + off[j])
        j = back[i][j]
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('image')
    ap.add_argument('--out', required=True)
    ap.add_argument('--overlay')
    ap.add_argument('--crops', help='folder for one image per cell')
    ap.add_argument('--region', help='x0,y0,x1,y1 in deskewed pixels, e.g. one leaf of a spread')
    ap.add_argument('--bands', type=int, help='number of fields the form should have; stop if different')
    ap.add_argument('--pitch', help='lowest,highest distance between columns in px')
    ap.add_argument('--em', type=float, help='character size in px (default: about half the pitch)')
    ap.add_argument('--span', type=float, default=0.75, help='share of the region a field line must cross')
    ap.add_argument('--gap', type=int, default=12)
    ap.add_argument('--delta', type=int, default=40)
    ap.add_argument('--move', action='append', metavar='COLUMN:FIELD:X',
                    help='after looking at the page, put the left boundary of a cell at x (deskewed px); repeatable')
    ap.add_argument('--no-deskew', dest='deskew', action='store_false')
    args = ap.parse_args()

    raw = load_gray(args.image)
    angle = skew_angle(raw, args.delta) if args.deskew else 0.0
    g = rotate(raw, angle)
    H, W = g.shape
    region = tuple(map(int, args.region.split(','))) if args.region else (0, 0, W, H)
    top, bottom = outer_lines(g, region, args.delta, args.span, args.gap)
    left, right = side_lines(g, region, args.delta, top, bottom)
    rules = field_lines(g, args.delta, left, right, top, bottom)
    left, right = left + 3, right - 3
    bands = [(a[1] + 3, b[0] - 3) for a, b in zip(rules, rules[1:]) if b[0] - a[1] > 20]
    print(f'angle={angle:.3f} fields={len(bands)}')
    if args.bands and len(bands) != args.bands:
        raise SystemExit(f'expected {args.bands} fields, found {len(bands)}: field lines at {rules}')
    if not bands:
        raise SystemExit('no field lines found; lower --span or --delta')
    lo, hi = map(int, args.pitch.split(',')) if args.pitch else (int((right - left) / 60), int((right - left) / 8))

    strips = [g[a:b, left:right] for a, b in bands]
    em = args.em or lo * 0.55
    boxes = [glyph_boxes(s, args.delta, em) for s in strips]
    profs = [cv2.GaussianBlur((crossing(b, right - left) > 0).astype(np.float32).reshape(1, -1), (0, 0), 3).ravel()
             for b in boxes]
    pitch = find_pitch(profs, max(lo, 10), hi)
    if not args.em:
        em = pitch * 0.55
        boxes = [glyph_boxes(s, args.delta, em) for s in strips]

    # one cost over all fields; small shifts allowed, since each field is refined afterwards
    r = max(2, int(0.12 * pitch))
    cost = np.zeros(right - left + 1)
    for b in boxes:
        c = crossing(b, right - left) / em
        cost += cv2.erode(c.reshape(1, -1).astype(np.float32), np.ones((1, 2 * r + 1), np.uint8), borderType=cv2.BORDER_REPLICATE).ravel()
    cuts = choose_cuts(cost, pitch, 0, right - left, 0.35, 12.0)

    if cuts[0] < 0.35 * pitch:                     # the outer cells run to the frame
        cuts[0] = 0
    if right - left - cuts[-1] < 0.35 * pitch:
        cuts[-1] = right - left

    # bend the cuts within each field to the emptiest path nearby, neighbours kept apart
    per_field = [bend(crossing(b, right - left), cuts, pitch) for b in boxes]
    lines = [[row[n] for row in per_field] for n in range(len(cuts))]
    # places where a whole line of characters could belong to either neighbour
    undecided = []
    for n in range(1, len(cuts) - 1):
        for f, b in enumerate(boxes):
            c, x = crossing(b, right - left), lines[n][f]
            for q in range(max(0, cuts[n] - int(0.45 * pitch)), min(right - left, cuts[n] + int(0.45 * pitch)) + 1):
                lo_x, hi_x = min(x, q), max(x, q)
                between = [m for m in b[0] if lo_x <= m[0] + m[2] / 2 <= hi_x]
                if c[q] <= c[x] + 0.25 * em and sum(m[3] for m in between) > 2 * em:
                    undecided.append((n, f, left + q))
                    break
    ncol = len(cuts) - 1
    for mv in args.move or []:
        col, f, x = map(int, mv.split(':'))
        lines[ncol - col][f - 1] = x - left
    undecided = [{'left_of_column': ncol - n, 'field': f + 1, 'other_x': int(x)} for n, f, x in undecided
                 if not any(mv.startswith(f'{ncol - n}:{f + 1}:') for mv in args.move or [])]
    cutting = [{'boundary': n, 'field': f + 1, 'box': [left + q[0], bands[f][0] + q[1], q[2], q[3]]}
               for n in range(1, len(cuts) - 1) for f, b in enumerate(boxes) for q in b[0]
               if q[0] + 0.2 * q[2] < lines[n][f] < q[0] + 0.8 * q[2]]
    back = cv2.getRotationMatrix2D((W / 2, H / 2), -angle, 1.0) if abs(angle) >= 0.02 else np.eye(3)[:2]
    cells, doubtful = [], []
    for i in range(ncol):
        col, filled = ncol - i, 0
        for f, (a, b) in enumerate(bands):
            xa, xb = left + lines[i][f], left + lines[i + 1][f]
            ink = any(xa <= left + q[0] + q[2] / 2 < xb for q in boxes[f][0])
            filled += ink
            pts = np.array([[xa, a, 1], [xb, a, 1], [xb, b, 1], [xa, b, 1]]) @ back.T
            cells.append({'column': col, 'field': f + 1, 'ink': bool(ink), 'deskewed': [xa, a, xb, b],
                          'original': [[round(float(u), 1), round(float(v), 1)] for u, v in pts]})
        if filled < 2:
            doubtful.append(col)
    cells.sort(key=lambda c: (c['column'], c['field']))
    out = {'image': str(args.image), 'angle': angle, 'pitch': pitch, 'table': [left, bands[0][0], right, bands[-1][1]],
           'columns': ncol, 'fields': len(bands), 'doubtful': doubtful, 'undecided': undecided, 'moved_by_hand': args.move or [], 'characters_cut': cutting, 'cells': cells}
    Path(args.out).write_text(json.dumps(out, ensure_ascii=False, indent=1))
    print(f'pitch={pitch}px columns={ncol} cells={len(cells)} characters cut={len(cutting)} undecided={len(undecided)} doubtful={doubtful}')

    if args.overlay:
        o = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)
        for f, (a, b) in enumerate(bands):
            for n in range(ncol + 1):
                x = left + lines[n][f]
                cv2.line(o, (x, a), (x, b), (40, 40, 220), 3)
            cv2.line(o, (left, a), (right, a), (200, 110, 0), 3)
            cv2.line(o, (left, b), (right, b), (200, 110, 0), 3)
        for q in cutting:
            x, y, w, h = q['box']
            cv2.rectangle(o, (x, y), (x + w, y + h), (0, 150, 0), 3)
        for u in undecided:
            a, b = bands[u['field'] - 1]
            cv2.line(o, (u['other_x'], a), (u['other_x'], b), (0, 160, 230), 2)
        for i in range(ncol):
            xc = left + (lines[i][0] + lines[i + 1][0]) // 2
            cv2.putText(o, str(ncol - i), (xc - 18, max(30, bands[0][0] - 25)), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (40, 40, 220), 3)
        cv2.imwrite(args.overlay, o, [cv2.IMWRITE_JPEG_QUALITY, 88])
    if args.crops:
        d = Path(args.crops)
        d.mkdir(parents=True, exist_ok=True)
        for c in cells:
            xa, a, xb, b = c['deskewed']
            cv2.imwrite(str(d / f"{Path(args.image).stem}_c{c['column']:02d}_f{c['field']:02d}.png"), g[a:b, xa:xb])


if __name__ == '__main__':
    main()
