# Pages, layout and cutting

Read when a source has many pages to sort, when whole-page OCR drops or shifts cells, or when a directory has no lines between its entries. If the whole page reads completely, do not cut it.

## Going through the pages

For a few volumes, look at them. For many, let a program sort the pages and check the exceptions:

- **The unit is one side of a spread,** not the photograph. Advertisements and contents pages may face a page of text.
- **Page type** follows from what is printed on it: headings of the form, legends, density of dates or names, imprint. A keyword alone misleads. A factory may be called 索引 or いろは.
- **Page numbers** fit a line "number = position + constant" over long stretches. A break means an inserted sheet, a missing page or a new part. Numbers misread here and there do not matter.
- **Repeated photographs** are frequent. Count one, keep the other as a second reading. Neighbouring pages of a directory look alike, so compare whole lines.
- **Missing pages** are recorded with their numbers. Ditto marks and unfinished entries stop there. Across an advertisement they continue.

## Layout before reading

Find the frame, the printed lines, the columns and the start of each entry from the image, give each cell its box on the scan, and only then read. This keeps two questions apart: is something there, and what does it say.

- **Lines, ink, white space and printed labels decide the cells. OCR boxes do not.** In a grid inferred from boxes, a missed box leaves no gap and its neighbours close up. In a grid taken from the page, the cell stays empty and can be seen.
- If the page does not show where the cells are, do not force a grid. Read the whole block from the image: [reading.md](reading.md).
- **Attach every reading to the image and its box.** After a page is cut again, match old and new boxes by overlap. Row numbers change; positions do not. So nothing has to be read twice because the layout was improved.
- Editions of one form differ in settings such as line positions and column width. Keep one program and a table of settings.
- When one side of a spread is damaged, borrow the line positions of the other.
- **Decide by content what a column is.** An entry has a place, a date or 同 in the right fields. Class headings, form labels, page-edge titles and show-through look like columns too. Identify both kinds positively and list what is neither, because "drop whatever is not recognised" also drops real entries that were read badly.
- Check the number of entries against something independent: 同 and place names in the first field, printed counts, existing OCR. A page with far fewer entries than its neighbours deserves a look.

## Cutting along printed lines

```bash
python3 scripts/grid_cut.py detect page.jpg --out grid.json --overlay check.jpg [--region x0,y0,x1,y1]
python3 scripts/grid_cut.py crop page.jpg --grid grid.json --bands 0,1,2,3,4 --out-dir crops/ [--span 400,1320] [--labels]
```

- Look at one overlay for each kind of table, and at pages whose number of bands is unusual.
- Detect the two pages of a spread separately, and a fold-out sheet as one.
- Lines too faint: lower `--delta` (25 to 40). Lines broken on a photocopy: lower `--run-h` (down to 0.08).
- Keep empty columns and the total column (計). They help to check the count.

## Vertical directories without lines between entries

One factory, bank or school per column, printed rules between the fields, nothing between the columns. A straight or evenly spaced cut slices characters, because names, small double lines and figures differ in width.

```bash
python3 scripts/column_cut.py leaf.jpg --out cells.json --overlay check.jpg --bands 11
python3 scripts/column_cut.py leaf.jpg --out cells.json --overlay check.jpg --bands 11 --move 14:5:564 --crops cells/
```

- **Fields** come from rules that cross the table. Give `--bands` once you know the form, so that a page with a broken rule stops instead of shifting every field.
- **Column spacing** is measured on each page.
- **Boundaries** pass through as few characters as possible over all fields together, then bend within each field to the emptiest path. Only marks the size of a character count, since on dirty film there is ink everywhere.

The program marks characters that a boundary still crosses, and small characters that could belong to either neighbour. Look at those on the overlay, above all at names in two small lines and at fields that hold several sets for one entry. Settle them with `--move COLUMN:FIELD:X`.

## Directories in bands with running entries

A large name opens an entry, and small text follows, sometimes into the next band or page.

- Divide by bands first and read a whole band. Single entries are too small a unit.
- Entries open at the large name. Marks such as ● or a framed 創 are often misread, so recognise them by place and size.
- Put every piece somewhere: in an entry, in a heading, or on a list of unplaced pieces.

## NDLOCR-Lite on pages and blocks

```bash
python3 scripts/ndlocr_blocks.py page.jpg --out whole.json
python3 scripts/ndlocr_blocks.py page.jpg --region 660 620 2592 3670 --out block.json
python3 scripts/ndlocr_blocks.py page.jpg --rule-box 660 620 2592 3670 --rule-count 4 --out bands.json
python3 scripts/ndlocr_blocks.py page.jpg --max-field 900 900 --out tiles.json
```

Boxes are left, top, right, bottom in page pixels, also in the results. `--max-field` is the largest field that must stay in one piece. `--expect fields.json` confirms that certain fields were captured; see `--help`.

## Finding what OCR skipped

`scripts/ink_ledger.py` compares the ink on the page with the recognised lines. Every blob of print should fall in one cell and under one line.

```bash
python3 scripts/ink_ledger.py check PAGE --lines whole.json [--units UNITS.png] --overlay check.jpg
```

| Finding | Meaning |
|---|---|
| `missed` | Ink that no line covers |
| `read_twice` | Two lines cover the same ink, often small double-line text |
| `crosses_units` | One line spans two cells |
| `cut`, `outside_units` | The layout is wrong or missed something |

`UNITS.png` is a map the size of the page: 0 outside, 1..n for each cell. Read the whole cell again, not only the missing characters. The ledger shows whether everything was read, not whether it was read correctly.
