# Images and text from the National Diet Library

Read when working with material of Japan's National Diet Library (NDL).

## Getting the material

| Need | Where |
|---|---|
| Page images | IIIF: `https://dl.ndl.go.jp/api/iiif/{PID}/R{frame, 7 digits}/{region}/{size}/0/default.jpg`. The region is `x,y,w,h` in pixels, `pct:x,y,w,h`, or `full` |
| Machine-read text | [Next Digital Library API](https://lab.ndl.go.jp/service/tsugidigi/apiinfo/), `fulltext-json`. `scripts/ndl_harvest.py` lists items by keyword and downloads it |

**Conditions.** Checked in December 2026; read the current pages before a large download.

- Next Digital Library covers items whose copyright has expired. NDL marks the data as public domain and allows use of the API without application, except for use that is both commercial and continuous. See [its page](https://lab.ndl.go.jp/service/tsugidigi/).
- Images in NDL Digital Collections marked 「インターネット公開（保護期間満了）」 may be reused without application. Others need permission. See [NDL's reuse page](https://www.ndl.go.jp/jp/use/reproduction/index.html).
- Fetch one item at a time, several seconds apart, and only what is needed. Name NDL as the source, and say if you edited the data.

If Python cannot connect to `dl.ndl.go.jp`, try `curl`.

## What the machine-read text is good for

1. **Finding pages.** Search it for headings and names to learn which frames hold the table or notice, then work from the images. Search several forms of a word, and look at the pages around a hit, because headings are misread too. No hit does not mean the page is not there.
2. **A second reading.** Once rows and columns are fixed from the page, put its text boxes into those cells and compare with your own reading. Agreement supports a value; a difference shows where to look.
3. **Counting.** The number of columns or entries it found is a check on your own cutting.

**Do not build the rows and columns from its boxes.** A missed box leaves no gap, names and numbers stand at slightly different heights, and on a tilted page one column falls apart into two. Values then end up in the wrong row, and row totals may still agree. Fix the cells from the page first: [ruled-tables.md](ruled-tables.md), [reading.md](reading.md).

Frame number, IIIF `R` number and image order usually agree. The boxes in the text may refer to another image size than the IIIF image. Compare with the width and height in `https://dl.ndl.go.jp/api/iiif/{PID}/manifest.json` before using one to find a place on the page.
