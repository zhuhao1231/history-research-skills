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

1. **Use what is there.** Other readings of the same place, the library's text, a reprint. Match them by position on the scan. When a setting such as rotation or resolution was wrong, also redo the pages read before it was corrected.
2. **Prepare the image better.** Turn sideways pages. Even out a dark or stained background. Remove remains of printed lines at the edge of a crop. Close wide gaps between characters (支　　那, 田 中 館), or the middle ones are silently lost. Read small double lines separately, right one first. Give small crops a white border.
3. **Change the size of the crop.** The best size differs by field. Long names often read better in a whole band, short numbers cell by cell. Test on pages with known answers. Crop whole units: a fragment is read as something unrelated.
4. **Add an engine that fails differently.** Agreement counts when the two differ in model and in crop. Two engines from the same family, or the same model twice, make the same mistakes.
5. **Take the value from elsewhere in the source.** Next year's reprint, the difference of two running totals, a second table, a contents list, a duplicate photograph. Mark the cell.
6. **For many cells of one kind, adapt a recogniser.** With several thousand cells already verified, fine-tuning a small open model can pay off, for example for vertical Chinese numerals. Keep whole pages aside for the final test.
7. **Read the image.** See below.
8. **Stop** when another round adds nothing. Record the cell as unreadable, with the reason.

Known weak points:

- 一 and the stroke ｜ for "none"; 二 and two separate 一; 一二 and 三. Decide by the size and spacing of the strokes and by the printed line, not by the look of one crop.
- Vision-language OCR reads running text and names well, but may invent plausible place names, and it drops or moves tightly set amounts. Do not rely on the shape of the grid it returns.
- A recogniser given a blank or stained strip may produce a fluent sentence. Check that there is ink first.
- Engines may return compatibility characters or modern forms. Normalise with NFC for comparison and keep the printed form.
- An empty answer or a parsing error is a failure, not a blank page. For queued jobs, save the job number at once and count what comes back.

## Giving images to models or agents

Current models can find a table on a page, crop it, use the context and notice a wrong question. Give them the problem and the material, and leave the way to them. For a few cells, look yourself. For many:

1. **Collect.** Only cells that the steps above leave open. Group them by page and layout, so that one image answers many.
2. **Try a few.** Take one task per layout, including a hard page, all the way into the finished table. This shows whether the question, the format and the reader are right.
3. **Send in batches** sized by the number of images a reader handles well. Tasks that do not depend on each other can run at the same time, each with its own answer file.
4. **Take in by program.** The answer goes in at its printed position, beside the other readings. A gap is closed when it is gone from the rebuilt table.
5. **Settle conflicts by evidence.** Let the source's own sums, the neighbouring years or a second kind of reader decide. Only what remains goes to the user, with the image.
6. **Sample.** Take pages that nobody marked as doubtful, and read them without showing the earlier values. This is the only way to learn about errors that no check points to.

What a task needs:

- the problem, the image or its address, how to open the project, and where the answer goes;
- the unit to copy: a whole printed block with headings, row labels and total. A question about one cell easily gets the neighbouring row;
- the direction of reading, and an anchor line: volume, page, title;
- "copy what is printed": zero, blank, dash, 同上 and unreadable told apart, a best reading plus alternatives where unclear.

Do not include the expected total, the doubtful value or earlier readings: a reader who sees them makes the numbers fit. Checks are done afterwards by program.

A capable model needs no more than this. For a weaker or cheaper one, cut the images to its size, fix the output format, start a new session for each batch, and test it on a hard page first. Do not rely on any model's own statement of confidence.

Example of a task:

```text
Read the table on this page and write it to answers/vol12_p045.csv.
Image: scans/vol12/p045.jpg (left page only)
Vertical text, right to left. One entry per column; 11 fields from top to bottom.
Copy every column between the right frame and the left frame, with the printed heading of each field.
同 stays 同. Use [blank], [dash] and [?] for a blank, a printed dash and an unreadable character;
where a character is unclear, give the best reading and add others in the column "alternatives".
Do not correct or complete anything. Note anything unusual about the page at the end.
```

**Using the answers.** Image readings, OCR and inference are recorded as different kinds, and none wins automatically: people and models skip rows too. "Not printed" needs a block that was read to its end. When a reading contradicts a good outside source, look at the page again before deciding that the outside source is wrong.

## Engines

| | Runs | Notes |
|---|---|---|
| [NDLOCR-Lite](https://github.com/ndl-lab/ndlocr-lite) | On your computer, no GPU | By the National Diet Library, for printed Japanese material. CC BY 4.0; the bundled layout model has its own terms. The command line needs Python 3.10 or later |
| [PaddleOCR-VL](https://www.paddleocr.ai/) | Hosted by Baidu, or on your computer | The hosted service needs an account and token and has a daily page quota. `paddleocr doc_parser` runs it locally |
| Vision models | Hosted | Doubtful cells, unclear layouts, and pages no OCR engine manages |

Checked in December 2026; look at the official pages before relying on them. The ranking changes with the material and with each new version, so compare on your own pages: several pages, several crop sizes, scored against answers read from the image.

For numbers in many small cells, a numbered contact sheet works well: paste 20 to 30 crops with printed numbers onto one page, switch layout analysis off, and match the answers by number. `paddle_vl.py read --orient` turns pages first; `paddle_vl.py sideways` lists pages that were probably read lying down.

Before sending images to a hosted service, check that you may pass them on. Never send an address that contains a login or session.
