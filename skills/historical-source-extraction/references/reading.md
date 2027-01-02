# When OCR is not enough

Read when cells are still missing or doubtful after the first pass, when choosing an engine, or before giving images to models or agents.

## First find out what kind of failure it is

Compare one page per layout with answers read from the image, and sort the failures:

| Failure | Repair |
|---|---|
| Not read: a line, a field or half a page is missing | Another crop or engine |
| Read, but in the wrong place | Layout or assembly. Do not read again |
| Read, but not in the table: refused by a rule, unknown name | Assembly |
| Characters wrong | Sharper scan, other engine, other evidence, the image |

Then count the failures by volume, layout, column, page direction and engine. A cluster has one cause, such as pages lying sideways or a field that is always skipped, and one repair. Only what is scattered needs single look-ups.

## Then go on in this order

1. **Use what is there.** Other readings of the same place, the library's text, a reprint, matched by position on the scan. First see whether the value was read but never entered the table. When a setting such as rotation or resolution was wrong, also redo the pages read before it was corrected.
2. **Prepare the image better.** Turn sideways pages. Even out a dark or stained background. Remove remains of printed lines at the edge of a crop. Close wide gaps between characters (支　　那, 田 中 館), or the middle ones are silently lost. Read small double lines separately, right one first. Give small crops a white border.
3. **Change the size of the crop.** The best size differs by field. Long names often read better in a whole band, short numbers cell by cell. Test on pages with known answers. Crop whole units: a fragment is read as something unrelated. This is about OCR engines. A vision model gets a whole block.
4. **Add an engine that fails differently.** Agreement counts when the two differ in model and in crop. Two engines from the same family, or the same model twice, make the same mistakes.
5. **Take the value from elsewhere in the source.** Next year's reprint, the difference of two running totals, a second table, a contents list, a duplicate photograph. Mark the cell.
6. **Read the image.** See below.
7. **Train a recogniser** only if many cells of one kind are still left, too many to look at, and several thousand are already verified. Fine-tuning a small open model can then pay off, for example for vertical Chinese numerals. Keep whole pages aside for the final test.
8. **Stop** when another round adds nothing. Record the cell as unreadable, with the reason.

Known weak points:

- 一 and the stroke ｜ for "none"; 二 and two separate 一; 一二 and 三. Decide by the size and spacing of the strokes and by the printed line, not by the look of one crop.
- Vision-language OCR reads running text and names well, but may invent plausible place names, and it drops or moves tightly set amounts. Do not rely on the shape of the grid it returns.
- A recogniser given a blank or stained strip may produce a fluent sentence. Check that there is ink first.
- Engines may return compatibility characters or modern forms. Normalise with NFC for comparison and keep the printed form.
- An empty answer or a parsing error is a failure, not a blank page. For queued jobs, save the job number at once and count what comes back.

## Giving images to models or agents

For a block whose layout is too unclear to cut, and for what the steps above leave open. Values that were read but misplaced are repaired in the assembly; values that follow from sums or a reprint are taken from there.

**One whole printed block, and one reader who finishes it.**

- **Unit.** A block with its title, headings, row names and total. Never a single cell or row: the answer is then easily the value of the neighbouring row, and nothing shows it.
- **The task says** what the goal is, where the images and the project are, and what counts as finished. The reader decides where to look, how to crop and which neighbouring pages to open, and may answer that the question is wrong.
- **Leave out** crop positions computed in advance and internal row numbers, because an error there makes a good reading useless. Leave out old values, expected totals and the size of the gap, because a reader who sees them makes the numbers fit.
- **The reader also enters and checks.** Read from the image first, then place the values by printed row name and column heading, rebuild the table, and compare. The work is finished when the gap is gone from the rebuilt table, not when an answer file exists.
- **Check against something outside the block:** the neighbouring period, a reprint, a second table. Readers sometimes change a digit until a row adds up, so a sum that closes within the block proves little.
- **Stop.** Do not send the same page to the same kind of reader again. Look for a sharper image or other evidence. If the book itself is wrong, record that. What remains goes to the user, with the image.

Example of a task:

```text
Goal: fill in the entries missing from volume 12, page 45, left half, so that the page is complete in the data table.
Material: scans/vol12/ has the images of this volume. The table and the program that builds it are in project/. Read the notes there first.
Copy what is printed. Do not correct or complete anything. Where to look and how to crop is up to you.
If the question is wrong, or the book itself has an error, say so.
Finished when: the rebuilt table has no gap on this page, and the page has been compared with the years before and after. At the end, say what is left and why.
```

**Reading apart from entering** is worth it only for very large amounts, or when a cheaper model reads. Then:

- take one real answer all the way into the table before sending the rest. Most failures are not misreadings but answers that fit no place in the table;
- ask for the printed row names and headings with every value, and tell zero, blank, dash, 同上 and unreadable apart;
- after each batch, count the cells that went in, and list those that did not, with the reason. Do not send more until they match;
- tasks that do not depend on each other can run at the same time.

**Afterwards.** Image readings, OCR and inference are recorded as different kinds, and none wins automatically. "Not printed" needs a block that was read to its end. Compare some pages that nobody marked as doubtful with the image, because no check points to the errors there. When a reading contradicts a good outside source, look at the page again before deciding that the outside source is wrong.

## Engines

| | Runs | Notes |
|---|---|---|
| [NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite) | On your computer, no GPU | By the National Diet Library, for printed Japanese material. CC BY 4.0; the bundled layout model has its own terms. Needs Python 3.11 or later; the first run downloads the models (about 160 MB) |
| [PaddleOCR-VL](https://www.paddleocr.ai/) | Hosted by Baidu, or on your computer | The hosted service needs an account and token and has a daily page quota. `paddleocr doc_parser` runs it locally |
| Vision models | Hosted | Doubtful cells, unclear layouts, and pages no OCR engine manages |

Checked in December 2026; look at the official pages before relying on them. The ranking changes with the material and with each new version, so compare on your own pages: several pages, several crop sizes, scored against answers read from the image.

For an OCR engine reading numbers in many small cells that are already cut, a numbered contact sheet works well: paste 20 to 30 crops with printed numbers onto one page, switch layout analysis off, and match the answers by number. `paddle_vl.py read --orient` turns pages first; `paddle_vl.py sideways` lists pages that were probably read lying down.

Before sending images to a hosted service, check that you may pass them on. Never send an address that contains a login or session.
