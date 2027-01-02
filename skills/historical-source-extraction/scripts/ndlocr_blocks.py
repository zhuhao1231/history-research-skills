#!/usr/bin/env python3
"""Run NDLOCR-Lite on a whole page, on chosen blocks, on the bands between printed rules, or on
overlapping tiles, and return every box in the coordinates of the original page.

    python3 ndlocr_blocks.py page.jpg --out whole.json
    python3 ndlocr_blocks.py page.jpg --region 660 620 2592 3670 --out block.json
    python3 ndlocr_blocks.py page.jpg --rule-box 660 620 2592 3670 --rule-count 4 --out bands.json
    python3 ndlocr_blocks.py page.jpg --max-field 900 900 --out tiles.json

--expect fields.json checks that named fields were captured, by position and content. --refine
crops the incomplete ones again once. A pass says those fields were captured, not that the
whole table was.

Requires: pillow; opencv-python-headless and numpy for --rule-box; the `ndlocr-lite` command
from https://github.com/ndl-lab/ndlocr-lite (CC BY 4.0, installed separately).
"""
import argparse
import gzip
import json
from hashlib import sha256
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory
from unicodedata import normalize

from PIL import Image

OCR = 'ndlocr-lite'
TILE = 2048
MARGIN = 24


def starts(length, size, overlap):
    if length <= size:
        return [0]
    end = length - size
    return list(range(0, end, size - overlap)) + [end]


def page_tiles(width, height, field_width, field_height):
    overlaps = field_width + 2 * MARGIN, field_height + 2 * MARGIN
    if min(field_width, field_height) <= 0 or any(n >= TILE for n in overlaps):
        raise ValueError('the largest field must be smaller than a tile minus its margins')
    return [(x, y, min(width, x + TILE), min(height, y + TILE))
            for y in starts(height, TILE, overlaps[1])
            for x in starts(width, TILE, overlaps[0])]


def restore(reading, tile, region, max_field):
    left, top, right, bottom = tile
    x0, y0, x1, y1 = region
    points = [(x + left, y + top) for x, y in reading['boundingBox']]
    x, y = min(p[0] for p in points), min(p[1] for p in points)
    r, b = max(p[0] for p in points), max(p[1] for p in points)
    distances = [d for d, internal in ((x-left, left > x0), (y-top, top > y0),
                                       (right-r, right < x1), (bottom-b, bottom < y1)) if internal]
    internal_margin = min(distances, default=None)
    return dict(reading, boundingBox=points, internal_margin=internal_margin,
                within_field_size=None if not max_field else r-x <= max_field[0] and b-y <= max_field[1])


def ruled_fields(image, regions, expected_rules):
    from grid_cut import detect
    import numpy as np

    pixels = np.asarray(image.convert('L'))
    fields = []
    for region in regions:
        rules, _ = detect(pixels, region, 40)
        if len(rules) != expected_rules:
            raise ValueError(f'{region}: found {len(rules)} printed rules, expected {expected_rules}')
        x0, _, x1, _ = region
        if any(rule['x1'] - rule['x0'] < .9 * (x1 - x0) for rule in rules):
            raise ValueError(f'{region}: a rule does not cross the whole band')
        fields.extend((x0, a['y1'] + 1, x1, b['y0']) for a, b in zip(rules, rules[1:]))
    return fields


def contains(outer, inner):
    return (outer[0] <= inner[0] <= inner[2] <= outer[2]
            and outer[1] <= inner[1] <= inner[3] <= outer[3])


def intersects(a, b):
    return min(a[2], b[2]) > max(a[0], b[0]) and min(a[3], b[3]) > max(a[1], b[1])


def bounds(reading):
    x, y = zip(*reading['boundingBox'])
    return min(x), min(y), max(x), max(y)


def compact(text):
    return ''.join(normalize('NFKC', text).split())


def ordered_text(fragments, direction):
    """Group fragments in the same printed lane before ordering within the lane."""
    # Vertical pages order columns right to left, then glyphs from top to bottom.
    lane_axis, inner_axis, sign = (0, 1, -1) if direction == 'vertical' else (1, 0, 1)
    lanes = []
    for box, text in sorted(fragments, key=lambda r: sign * (r[0][lane_axis] + r[0][lane_axis + 2])):
        start, stop = box[lane_axis], box[lane_axis + 2]
        for lo, hi, lane in lanes:
            overlap = min(hi, stop) - max(lo, start)
            if 2 * overlap >= min(hi - lo, stop - start):
                lane.append((box, text))
                break
        else:
            lanes.append((start, stop, [(box, text)]))
    return ''.join(text for _, _, lane in lanes
                   for _, text in sorted(lane, key=lambda r: r[0][inner_axis]))


def check_content(receipt, requirements):
    """Judge specified content using whole readings at the intended source positions."""
    page = (0, 0, *receipt['page_size'])
    views = [(t['tile'], list(dict.fromkeys((bounds(r), text) for r in t['readings']
                                           if (text := compact(r['text']))))) for t in receipt['tiles']]
    found, identifiers = [], set()
    for target in requirements:
        identifier, box = target['id'], target['bbox']
        direction = target.get('direction', 'horizontal')
        if (not isinstance(identifier, str) or not identifier or identifier in identifiers or direction not in ('horizontal', 'vertical') or
                len(box) != 4 or not contains(page, box) or box[0] == box[2] or box[1] == box[3]):
            raise ValueError(f'invalid or duplicate target: {target}')
        identifiers.add(identifier)
        if ('text' in target) == ('pattern' in target) or not (target.get('text') or target.get('pattern')):
            raise ValueError(f'{identifier}: supply one nonempty text or pattern')
        pattern = re.compile(re.escape(compact(target['text'])) if 'text' in target else target['pattern'])
        context = target.get('context', box)
        if len(context) != 4 or not contains(page, context) or not contains(context, box):
            raise ValueError(f'{identifier}: context must contain bbox within the original page')

        observations, matches = [], set()
        covered, merged = False, False
        for tile, readings in views:
            if not intersects(tile, box):
                continue
            local = [(b, t) for b, t in readings if intersects(box, b)]
            sufficient = contains(tile, context)
            covered |= sufficient
            inside = [(b, t) for b, t in local if contains(box, b) and contains(tile, b)]
            if sufficient:
                merged |= any(not contains(box, b) for b, _ in local)
            text = ordered_text(inside, direction)
            if local:
                observations.append(dict(tile=tile, covered=sufficient, text=text, readings=local))
            if sufficient and text and pattern.fullmatch(text):
                matches.add(text)

        if len(matches) == 1:
            result = 'complete'
        elif len(matches) > 1:
            result = 'conflicting_text'
        elif not covered:
            result = 'cut_off'
        elif merged:
            result = 'merged_across_field'
        elif any(a == b for a, b in zip(box, page)):
            result = 'at_source_edge'
        else:
            result = 'content_missing' if not observations else 'content_incomplete'
        row = dict(id=identifier, bbox=box, status=result, matches=sorted(matches), observations=observations)
        if result not in ('complete', 'at_source_edge'):
            if result == 'merged_across_field':
                # Isolate the physical field from OCR text merged across its edges.
                retry = context
            else:
                # Keep all supplied context and put artificial edges beyond a glyph's width.
                x, y, right, bottom = context
                glyphs = [min(b[2] - b[0], b[3] - b[1]) for o in observations for b, _ in o['readings']]
                pad = max(MARGIN, min(glyphs, default=min(box[2] - box[0], box[3] - box[1])))
                retry = (max(0, x-pad), max(0, y-pad), min(page[2], right+pad), min(page[3], bottom+pad))
            row['recrop_bbox'] = retry
        found.append(row)
    return found


def raw_readings(data):
    return [reading for block in data['contents']
            for reading in (block if isinstance(block, list) else [block])]


def recognize(image, max_field, fields, executable):
    tiles = []
    for i, (x0, y0, x1, y1) in enumerate(fields):
        boxes = page_tiles(x1-x0, y1-y0, *max_field) if max_field else [(0, 0, x1-x0, y1-y0)]
        tiles.extend(((x0+a, y0+b, x0+c, y0+d), i) for a, b, c, d in boxes)
    with TemporaryDirectory(prefix='ndlocr-blocks-') as tmp:
        work = Path(tmp)
        (work / 'input').mkdir()
        (work / 'output').mkdir()
        for i, (tile, _) in enumerate(tiles):
            image.crop(tile).save(work / 'input' / f'{i:02}.png', compress_level=1)
        subprocess.run([executable, '--sourcedir', work / 'input', '--output', work / 'output', '--enable-tcy', '--json-only'],
                       check=True)
        receipts = []
        for i, (tile, field) in enumerate(tiles):
            data = json.loads((work / 'output' / f'{i:02}.json').read_text())
            readings = [restore(r, tile, fields[field], max_field) for r in raw_readings(data)]
            receipts.append(dict(field=field, tile=tile, readings=readings))
    return dict(page_size=image.size, max_field=max_field, interior_margin=MARGIN, fields=fields, tiles=receipts)


def read_json(path):
    open_file = gzip.open if path.suffix == '.gz' else open
    with open_file(path, 'rt', encoding='utf-8') as stream:
        return json.load(stream)


def write_receipt(output, receipt):
    output.write_text(json.dumps(receipt, ensure_ascii=False) + '\n', encoding='utf-8')


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('image', type=Path)
    p.add_argument('--max-field', type=int, nargs=2, metavar=('WIDTH', 'HEIGHT'), help='size of the largest field that must stay whole when cutting overlapping tiles')
    p.add_argument('--out', type=Path, required=True)
    areas = p.add_mutually_exclusive_group()
    areas.add_argument('--region', type=int, nargs=4, action='append', metavar=('LEFT', 'TOP', 'RIGHT', 'BOTTOM'))
    areas.add_argument('--rule-box', type=int, nargs=4, action='append', metavar=('LEFT', 'TOP', 'RIGHT', 'BOTTOM'))
    p.add_argument('--rule-count', type=int, help='number of printed horizontal rules in each rule-box')
    p.add_argument('--ocr-exe', default=OCR, help='path to the ndlocr-lite command (default: found on PATH)')
    p.add_argument('--expect', type=Path, help='JSON list of required fields with native page bboxes and a text or pattern')
    p.add_argument('--review-existing', type=Path, help='check an existing receipt without running OCR')
    p.add_argument('--refine', action='store_true', help='try the content-directed recrops once for incomplete fields')
    args = p.parse_args()
    if bool(args.rule_box) != bool(args.rule_count):
        p.error('give --rule-box and --rule-count together')
    if (args.review_existing or args.refine) and not args.expect:
        p.error('--review-existing and --refine require --expect')
    if args.review_existing and (args.region or args.rule_box or args.max_field):
        p.error('crop options do not apply to --review-existing')
    requirements = read_json(args.expect) if args.expect else None
    image_hash = sha256()
    with args.image.open('rb') as source:
        for chunk in iter(lambda: source.read(1 << 20), b''):
            image_hash.update(chunk)
    digest = image_hash.hexdigest()
    with Image.open(args.image) as image:
        width, height = image.size
        regions = args.region or args.rule_box or [(0, 0, width, height)]
        if any(not (0 <= x0 < x1 <= width and 0 <= y0 < y1 <= height) for x0, y0, x1, y1 in regions):
            p.error('regions must lie inside the image')
        fields = ruled_fields(image, regions, args.rule_count) if args.rule_box else regions
        if args.review_existing:
            receipt = read_json(args.review_existing)
            if 'contents' in receipt:
                meta = receipt['imginfo']
                size = [meta['img_width'], meta['img_height']]
                if meta['img_name'] != args.image.name:
                    p.error('the plain NDLOCR receipt must name the original whole-page image')
                tile = [0, 0, *size]
                receipt = dict(page_size=size, fields=[tile],
                               tiles=[dict(tile=tile, field=0, readings=raw_readings(receipt))])
            if list(image.size) != receipt['page_size'] or receipt.get('source_sha256', digest) != digest:
                p.error('receipt does not correspond to the original image')
        else:
            receipt = recognize(image, args.max_field, fields, args.ocr_exe)
        receipt['source_sha256'] = digest
        if requirements is not None:
            checks = check_content(receipt, requirements)
            if args.refine:
                existing = {tuple(t['tile']) for t in receipt['tiles']}
                retries = list(dict.fromkeys(tuple(c['recrop_bbox']) for c in checks if 'recrop_bbox' in c))
                if retry_boxes := [b for b in retries if b not in existing]:
                    retry = recognize(image, None, retry_boxes, args.ocr_exe)
                    start = len(receipt.get('fields', []))
                    receipt.setdefault('fields', []).extend(retry_boxes)
                    receipt['tiles'].extend(dict(t, field=start+t['field']) for t in retry['tiles'])
                    checks = check_content(receipt, requirements)
            receipt['content_checks'] = checks
        write_receipt(args.out, receipt)


if __name__ == '__main__':
    main()
