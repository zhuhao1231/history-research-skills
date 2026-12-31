# National Diet Library material and text with coordinates

Read when working with Japan's National Diet Library (NDL), or with any OCR output that gives a box for each piece of text.

## Getting the material

| Need | Where |
|---|---|
| Text with coordinates | [Next Digital Library API](https://lab.ndl.go.jp/service/tsugidigi/apiinfo/): `fulltext-json` (text and boxes), `layouttext` (XML). `scripts/ndl_harvest.py` downloads both |
| Page images | IIIF: `https://dl.ndl.go.jp/api/iiif/{PID}/R{frame, 7 digits}/{region}/{size}/0/default.jpg`. The region is `x,y,w,h` in pixels, `pct:x,y,w,h`, or `full` |

**Conditions.** Checked in December 2026; read the current pages before a large download.

- Next Digital Library covers items whose copyright has expired. NDL marks the data as public domain and allows use of the API without application, except for use that is both commercial and continuous. See [its page](https://lab.ndl.go.jp/service/tsugidigi/).
- Images in NDL Digital Collections marked 「インターネット公開（保護期間満了）」 may be reused without application. Others need permission. See [NDL's reuse page](https://www.ndl.go.jp/jp/use/reproduction/index.html).
- Fetch one item at a time, several seconds apart, and only what is needed. Name NDL as the source, and say if you edited the data.

If Python cannot connect to `dl.ndl.go.jp`, try `curl`.

## What the data looks like

- Frame number, IIIF `R` number and image order usually agree. The coordinates may be in a different size from the IIIF image: compare with the item's `info.json` before cropping.
- Vertical text: columns run right to left, characters top to bottom. The two halves of a spread often sit at different heights. Match them by printed row numbers, or group the rows of each half separately and pair them in order.
- One page can hold the target table and something else. Classify blocks, not pages.
- Extra digits from OCR and mixed units (円 and 厘, thousands) can disguise each other. Use a known total to settle the scale first.

## Rebuilding the table

1. Remove repeats: same text and same box.
2. From the coordinates, restore blocks, then rows, columns and fields. Clean the text afterwards.
3. For fixed fields, take the boundaries from the heading. If a continued page has a damaged heading, borrow the boundaries of its neighbour and confirm them by content.
4. When cleaning stray characters, keep the box. Deleting a fragment can take the first character of real data with it.
5. Treat name and address columns alike. Splitting only one of them misaligns the block. If a name is printed over two lines, use the side with one column per entry, often the address, as the anchor.

| Symptom | Do this |
|---|---|
| A horizontal item column came back as vertical strips | Put characters back into rows by height, then order them across |
| Units stick to names | Rebuild the row, then take the unit off the end using a closed list of units |
| Hundreds of fragments merged into one column, with no error | Test against the real column width in pixels, not the median, which bad pages also shift |
| 小計 or a branch heading became an entry | Recognise it by having no address and no numbers. Read the list of what you removed |
| Two columns inside one fragment | Crop by physical column and read again |
| First or last character missing | Check the crop, or complete it from a closed list if only one entry fits |

A stricter rule in shared code often blocks many correct splits. If text cleaning can solve it, leave the structure alone. If parsing fails, stop. Do not fall back to a poorer result without saying so.
