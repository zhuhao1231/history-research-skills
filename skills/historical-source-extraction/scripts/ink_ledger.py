#!/usr/bin/env python3
"""Ink ledger: every blob of printed ink on the page must belong to exactly one layout unit and
be covered by exactly one recognised line. It shows where OCR skipped, doubled or mixed text.
It reads no characters and needs no answer key, and it cannot tell whether a character was
read correctly.

    python3 ink_ledger.py check PAGE.jpg --lines OCR.json [--units UNITS.png] [--overlay OUT.jpg] [--json OUT.json]

--lines   recognised line boxes in page pixels: NDLOCR-Lite XML (LINE elements) or JSON, the
          coordjson of NDL's Next Digital Library, the output of ndlocr_blocks.py, or a JSON
          list of {x, y, w, h, text}.
--units   optional 16-bit PNG the size of the page: 0 outside, 1..n for each cell or entry.
          Your own layout script makes it.

Findings:
  missed         ink that no line covers           -> crop the whole unit and read it again
  read_twice     the same ink in two lines         -> remove one, or read again
  crosses_units  one line spans two or more units  -> cut by unit and read again
  cut            one blob lies across two units    -> the unit boundary is wrong or letters touch
  outside_units  printed ink in no unit            -> the layout script missed a unit

As a library: ledger = build(gray, lines, units); report(ledger); unit_crop(gray, ledger, id).
unit_crop keeps or blanks whole blobs instead of cutting along pixel lines, so it neither
slices characters nor lets in the neighbouring cell.

Requires: opencv-python-headless, numpy
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from html import unescape
from pathlib import Path

import cv2
import numpy as np

COVER_PASS = 0.97      # least share of a unit's ink that lines must cover


# ---------- input ----------

def load_lines(path: Path) -> list[dict]:
    """Return [{x, y, w, h, text}] in page pixels."""
    raw = path.read_text(encoding='utf-8')
    if path.suffix == '.xml':
        out = []
        for m in re.finditer(r'<LINE\b([^>]*)/?>', raw):
            a = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
            out.append({'x': int(a['X']), 'y': int(a['Y']), 'w': int(a['WIDTH']), 'h': int(a['HEIGHT']),
                        'text': unescape(a.get('STRING', ''))})
        return out
    data = json.loads(raw)
    if isinstance(data, dict) and 'tiles' in data:         # written by ndlocr_blocks.py
        return block_lines(data['tiles'])
    items = data.get('coordjson', data) if isinstance(data, dict) else data
    if isinstance(items, str):
        items = json.loads(items)
    if isinstance(items, dict):
        items = items.get('contents', [])
    if isinstance(data, dict) and 'contents' in data:      # NDLOCR-Lite JSON: contents is a list of blocks
        items = [r for b in data['contents'] for r in (b if isinstance(b, list) else [b])]
    if items and 'w' in items[0]:                       # already {x, y, w, h, text}
        return [{k: (int(it[k]) if k != 'text' else it[k]) for k in ('x', 'y', 'w', 'h', 'text')} for it in items]
    out = []
    for it in items:   # polygon boxes: [[x0, y0], [x1, y1], ...]
        box = it.get('boundingBox') or it.get('box')
        xs = [p[0] for p in box]
        ys = [p[1] for p in box]
        out.append({'x': min(xs), 'y': min(ys), 'w': max(xs) - min(xs), 'h': max(ys) - min(ys),
                    'text': it.get('text') or it.get('contents') or ''})
    return out


def block_lines(tiles: list[dict]) -> list[dict]:
    """Lines from ndlocr_blocks.py. Where tiles overlap, a line read in two of them counts once:
    the longer reading stays."""
    found = []
    for n, tile in enumerate(tiles):
        for r in tile['readings']:
            xs, ys = zip(*r['boundingBox'])
            found.append((n, {'x': min(xs), 'y': min(ys), 'w': max(xs) - min(xs), 'h': max(ys) - min(ys),
                              'text': r.get('text') or ''}))
    found.sort(key=lambda f: -f[1]['w'] * f[1]['h'])
    kept = []
    for n, a in found:
        for m, b in kept:
            w = min(a['x'] + a['w'], b['x'] + b['w']) - max(a['x'], b['x'])
            h = min(a['y'] + a['h'], b['y'] + b['h']) - max(a['y'], b['y'])
            if m != n and w > 0 and h > 0 and 2 * w * h > a['w'] * a['h']:
                break
        else:
            kept.append((n, a))
    return [a for _, a in kept]


# ---------- ink ----------

def ink_mask(gray: np.ndarray, char: float, delta: int = 40) -> np.ndarray:
    """Threshold against a local background, estimated by closing a reduced copy, so that uneven microfilm works."""
    s = 4
    small = cv2.resize(gray, (gray.shape[1] // s, gray.shape[0] // s), interpolation=cv2.INTER_AREA)
    k = max(3, int(char * 2 / s) | 1)
    bg = cv2.morphologyEx(small, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_RECT, (k, k)))
    bg = cv2.resize(bg, (gray.shape[1], gray.shape[0]), interpolation=cv2.INTER_LINEAR)
    return (gray.astype(np.int16) < bg.astype(np.int16) - delta).astype(np.uint8)


def rule_mask(ink: np.ndarray, char: float) -> np.ndarray:
    L = int(char * 4)
    h = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((1, L), np.uint8))
    v = cv2.morphologyEx(ink, cv2.MORPH_OPEN, np.ones((L, 1), np.uint8))
    return cv2.dilate(h | v, np.ones((3, 3), np.uint8))


def char_size(lines: list[dict]) -> float:
    s = [min(l['w'], l['h']) for l in lines if len(l['text']) >= 3 and min(l['w'], l['h']) > 8]
    if not s:
        raise ValueError('too few recognised lines to estimate the character size; pass --char')
    return float(np.median(s))


# ---------- ledger ----------

def build(gray: np.ndarray, lines: list[dict], units: np.ndarray | None = None, char: float | None = None) -> dict:
    char = char or char_size(lines)
    ink = ink_mask(gray, char)
    rules = rule_mask(ink, char)
    text = ink & (1 - rules)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(text, connectivity=8)
    area = stats[:, cv2.CC_STAT_AREA]
    cw, ch = stats[:, cv2.CC_STAT_WIDTH], stats[:, cv2.CC_STAT_HEIGHT]
    big = (cw > 6 * char) & (ch > 6 * char)                                   # plates, seals, advert frames
    thin = (np.minimum(cw, ch) < 0.35 * char) & (np.maximum(cw, ch) > 2 * char)  # broken rules, creases
    H, W = gray.shape
    # printed area: the lines plus 3 characters, or the extent of the unit map; page edges and scanner bed stay out
    if units is not None:
        ys, xs = np.nonzero(units)
        area_box = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    else:
        g = 3 * char
        area_box = (min(l['x'] for l in lines) - g, min(l['y'] for l in lines) - g,
                    max(l['x'] + l['w'] for l in lines) + g, max(l['y'] + l['h'] for l in lines) + g)
    cx = stats[:, cv2.CC_STAT_LEFT] + cw / 2
    cy = stats[:, cv2.CC_STAT_TOP] + ch / 2
    inside = (cx >= area_box[0]) & (cx < area_box[2]) & (cy >= area_box[1]) & (cy < area_box[3])
    keep = (area >= max(4, 0.01 * char * char)) & ~big & ~thin & inside
    keep[0] = False

    m = int(0.15 * char)
    cover = np.zeros((H, W), np.uint16)            # lines covering this pixel
    for l in lines:
        x0, y0 = max(0, l['x'] - m), max(0, l['y'] - m)
        cover[y0:l['y'] + l['h'] + m, x0:l['x'] + l['w'] + m] += 1
    ids = lab.ravel()
    sel = keep[ids]
    tot = np.bincount(ids[sel], minlength=n)
    covered = np.bincount(ids[sel], weights=(cover.ravel()[sel] > 0), minlength=n)
    comp_cov = np.divide(covered, np.maximum(tot, 1))

    comp_unit = np.zeros(n, np.int64)
    comp_split = np.zeros(n, bool)
    if units is not None:
        assert units.shape == gray.shape, (units.shape, gray.shape)
        u = units.ravel().astype(np.int64)
        pairs = np.unique(np.stack([ids[sel], u[sel]]), axis=1, return_counts=True)
        best: dict[int, tuple[int, int]] = {}
        share: dict[int, list[int]] = {}
        for (c, k), cnt in zip(pairs[0].T, pairs[1]):
            if k:                                   # 0 = rule or outside: not a second owner
                share.setdefault(c, []).append(cnt)
            if k and cnt > best.get(c, (0, 0))[1]:
                best[c] = (k, cnt)
        for c, (k, _) in best.items():
            comp_unit[c] = k
        for c, cnts in share.items():
            cnts = sorted(cnts, reverse=True)
            comp_split[c] = len(cnts) > 1 and cnts[1] >= max(0.1 * tot[c], 0.02 * char * char)

    return {'char': char, 'area_box': [int(v) for v in area_box], 'labels': lab, 'stats': stats, 'keep': keep, 'cov': comp_cov,
            'unit': comp_unit, 'split': comp_split, 'lines': lines, 'units': units, 'shape': (H, W)}


def _regions(ledger: dict, comps: np.ndarray) -> list[dict]:
    """Merge neighbouring problem blobs (closer than 0.6 character) into regions."""
    lab, stats, char = ledger['labels'], ledger['stats'], ledger['char']
    if not len(comps):
        return []
    mask = np.isin(lab, comps).astype(np.uint8)
    k = max(3, int(0.6 * char))
    grown = cv2.dilate(mask, np.ones((k, k), np.uint8))
    n, rl, rs, _ = cv2.connectedComponentsWithStats(grown, connectivity=8)
    ink = np.bincount(rl[mask > 0], minlength=n)
    out = []
    for r in range(1, n):
        x, y, w, h = rs[r, :4]
        bw, bh = max(1, w - k), max(1, h - k)
        if ink[r] < 0.08 * char * char or max(bw, bh) < 0.4 * char:   # stray dots
            continue
        if min(bw, bh) > 3 * char and ink[r] < 0.06 * bw * bh:          # noise or stains: large and sparse
            continue
        out.append({'bbox': [int(x + k // 2), int(y + k // 2), int(w - k), int(h - k)],
                    'ink_px': int(ink[r]), 'chars_est': round(max(w, h) / char, 1)})
    return out


def report(ledger: dict) -> dict:
    keep, cov, stats, char = ledger['keep'], ledger['cov'], ledger['stats'], ledger['char']
    area = stats[:, cv2.CC_STAT_AREA]
    text_ink = int(area[keep].sum())
    # only blobs of real stroke size start a 'missed' region; lone voicing marks, stops and specks do not
    miss = np.flatnonzero(keep & (cov < 0.5) & (area >= 0.04 * char * char))
    out = {'char_px': round(char, 1), 'text_ink_px': text_ink,
           'covered_ink_share': round(float(area[keep & (cov >= 0.5)].sum()) / max(1, text_ink), 4),
           'missed': _regions(ledger, miss)}

    # read twice: two lines share much of their ink and neither contains the other (a line plus its own segments is containment)
    lines = ledger['lines']
    idx = np.flatnonzero(keep)
    cx = stats[idx, cv2.CC_STAT_LEFT] + stats[idx, cv2.CC_STAT_WIDTH] / 2
    cy = stats[idx, cv2.CC_STAT_TOP] + stats[idx, cv2.CC_STAT_HEIGHT] / 2
    sets = []                                  # each line claims blobs by their centres
    for l in lines:
        hit = (cx >= l['x']) & (cx < l['x'] + l['w']) & (cy >= l['y']) & (cy < l['y'] + l['h'])
        sets.append(set(idx[hit].tolist()))
    dup = []
    order = sorted(range(len(lines)), key=lambda i: lines[i]['x'])
    for a_i, i in enumerate(order):
        for j in order[a_i + 1:]:
            if lines[j]['x'] > lines[i]['x'] + lines[i]['w']:
                break
            a, b = sets[i], sets[j]
            inter = len(a & b)
            if inter and inter >= 0.3 * min(len(a), len(b)) and not (a <= b or b <= a):
                dup.append([i, j])
    out['read_twice'] = [{'lines': p, 'text': [lines[k]['text'] for k in p]} for p in dup]

    if ledger['units'] is not None:
        unit = ledger['unit']
        cross = []
        for i, s in enumerate(sets):
            per: dict[int, int] = {}
            for c in s:
                if unit[c]:
                    per[unit[c]] = per.get(unit[c], 0) + int(area[c])
            tot = sum(per.values())
            big = [k for k, v in per.items() if v >= 0.15 * tot]
            if len(big) > 1:
                cross.append({'line': i, 'units': sorted(int(k) for k in big), 'text': lines[i]['text']})
        out['crosses_units'] = cross
        # a unit passes when nearly all its ink is covered and no line or blob crosses its edge; crop the rest with unit_crop and read again
        n_units = int(ledger['units'].max())
        ink_u = np.bincount(unit[keep], weights=area[keep], minlength=n_units + 1)
        cov_u = np.bincount(unit[keep & (cov >= 0.5)], weights=area[keep & (cov >= 0.5)], minlength=n_units + 1)
        bad = {k for c in cross for k in c['units']} | set(unit[keep & ledger['split']].tolist())
        for p in dup:
            bad |= {int(unit[c]) for c in sets[p[0]] & sets[p[1]]}
        units_rep = []
        for k in range(1, n_units + 1):
            share = cov_u[k] / ink_u[k] if ink_u[k] else 1.0
            units_rep.append({'unit': k, 'ink_px': int(ink_u[k]), 'covered': round(float(share), 3),
                              'pass': bool(share >= COVER_PASS and k not in bad)})
        out['units'] = units_rep
        out['cut'] = _regions(ledger, np.flatnonzero(keep & ledger['split']))
        out['outside_units'] = _regions(ledger, np.flatnonzero(keep & (unit == 0)))
    return out


def unit_crop(gray: np.ndarray, ledger: dict, unit_id: int, pad: int = 120) -> tuple[np.ndarray, list[int]]:
    """Crop holding only this unit's whole blobs, with a white border, and its box on the page."""
    lab, keep = ledger['labels'], ledger['keep']
    mine = keep & (ledger['unit'] == unit_id)
    m = mine[lab].astype(np.uint8)
    others = (keep & (ledger['unit'] != unit_id))[lab].astype(np.uint8)
    halo = cv2.dilate(m, np.ones((3, 3), np.uint8)) & (1 - others)   # keep the soft edge of the strokes
    ys, xs = np.nonzero(m)
    if not len(xs):
        return np.full((2 * pad, 2 * pad), 255, np.uint8), [0, 0, 0, 0]
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    crop = np.where(halo[y0:y1, x0:x1] > 0, gray[y0:y1, x0:x1], 255).astype(np.uint8)
    return cv2.copyMakeBorder(crop, pad, pad, pad, pad, cv2.BORDER_CONSTANT, value=255), [int(x0), int(y0), int(x1 - x0), int(y1 - y0)]


def overlay(gray: np.ndarray, ledger: dict, rep: dict, path: Path, scale: float = 0.35) -> None:
    img = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)
    t = max(2, int(ledger['char'] / 12))
    for l in ledger['lines']:
        cv2.rectangle(img, (l['x'], l['y']), (l['x'] + l['w'], l['y'] + l['h']), (0, 170, 0), t)
    for key, color in (('missed', (0, 0, 255)), ('cut', (255, 0, 255)), ('outside_units', (0, 140, 255))):
        for r in rep.get(key, []):
            x, y, w, h = r['bbox']
            cv2.rectangle(img, (x - t * 2, y - t * 2), (x + w + t * 2, y + h + t * 2), color, t * 2)
    for key in ('read_twice', 'crosses_units'):
        for r in rep.get(key, []):
            for i in r.get('lines', [r.get('line')]):
                l = ledger['lines'][i]
                cv2.rectangle(img, (l['x'], l['y']), (l['x'] + l['w'], l['y'] + l['h']), (255, 80, 0), t * 2)
    cv2.imwrite(str(path), cv2.resize(img, None, fx=scale, fy=scale, interpolation=cv2.INTER_AREA),
                [cv2.IMWRITE_JPEG_QUALITY, 80])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    c = sub.add_parser('check')
    c.add_argument('page')
    c.add_argument('--lines', required=True)
    c.add_argument('--units')
    c.add_argument('--char', type=float)
    c.add_argument('--overlay')
    c.add_argument('--json')
    a = ap.parse_args()
    gray = cv2.imread(a.page, cv2.IMREAD_GRAYSCALE)
    if gray is None:
        sys.exit(f'cannot read image: {a.page}')
    units = cv2.imread(a.units, cv2.IMREAD_UNCHANGED) if a.units else None
    ledger = build(gray, load_lines(Path(a.lines)), units, a.char)
    rep = report(ledger)
    if a.overlay:
        overlay(gray, ledger, rep, Path(a.overlay))
    s = json.dumps(rep, ensure_ascii=False, indent=1)
    if a.json:
        Path(a.json).write_text(s, encoding='utf-8')
    summary = {k: (len(v) if isinstance(v, list) else v) for k, v in rep.items()}
    if 'units' in rep:
        summary['units'] = f"{sum(u['pass'] for u in rep['units'])}/{len(rep['units'])} pass"
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
