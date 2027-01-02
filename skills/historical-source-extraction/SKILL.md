---
name: historical-source-extraction
description: Turns printed historical sources, especially those of modern Japan and China, into data in which every value can be traced to its page. For statistical tables, directories and lists, notices and reports, and records of relations between people, firms or places. Covers the whole job, including planning and completion criteria, listing what the source holds, cutting pages, OCR, what to do when OCR is not enough, giving images to models or agents, placing values, cross-checking, linking years and sources, and writing the data note. Use when the user wants data from historical scans or texts, has OCR output with errors or totals that do not add up, or wants an extracted dataset checked. Also for requests such as 提取史料数据, 识别统计表, 切割竖排名录, 整理名录, 从公告整理事件, 核对数据, 史料の表をデータ化, 統計書のOCR, 名鑑をデータベースにする, 告示の整理. Not needed for a clean modern page or for plain transcription.
license: MIT (see LICENSE.txt)
compatibility: The instructions need no installation. The scripts need Python 3.9 or later and a few packages, listed at the top of each script. OCR engines are installed separately.
metadata:
  author: "Hao Zhu (朱浩)"
  version: "0.2.1"
---

# Extracting data from historical sources

The aim is a table a researcher can use directly and trace back to the page, cell by cell.

**Most errors are not misread digits. They are values put in the wrong place, entered twice, or never entered.** A shifted row still adds up. So two questions come first: what should be there, and where does each value belong.

These are working principles, not a procedure to be followed to the letter. Choose the shortest way that meets the completion criteria, and leave out what the material does not need.

- **A clean modern page, or a few small tables:** read it, check the totals, stop.
- **Only a transcription is wanted:** use an OCR tool.
- **Many pages, dense or vertical layouts, ditto marks, several years or sources, names that change:** go on.

Write to the user in their own language. Keep source terms in the original script (同上, 名鑑, 円).

## The whole job

| Step | Work | Done when | Read (in `references/`) |
|---|---|---|---|
| 1. Design | What the data are for, what one row is, which fields, which volumes, completion criteria | The empty finished table exists, and the criteria are written down |  |
| 2. Inventory | Type of every page; every table or section with its first and last page; expected entries and fields | Each printed page is accounted for, including missing, repeated and advertising pages | [ruled-tables](references/ruled-tables.md) |
| 3. Trial | One real page of each layout, from scan to finished table; compare a few ways of reading | The way of reading is chosen on results, not on reputation | [ndl](references/ndl.md) |
| 4. Layout | Cut into rows, columns, entries; give each cell its position on the page | Every entry has a place, before any text is trusted | [ruled-tables](references/ruled-tables.md) |
| 5. Reading | OCR or image reading; then only what is still missing or doubtful | Every cell has a reading or a reason why not | [reading](references/reading.md) |
| 6. Assembly | One program puts all readings in place, resolves ditto marks, units and names | Every reading is used, replaced or listed as unplaced | [position-integrity](references/position-integrity.md), [linking-sources](references/linking-sources.md), [text-sources](references/text-sources.md) |
| 7. Cross-checks | Within the page, across pages, years and sources | Every difference is explained, corrected or recorded as the book's own | [verification](references/verification.md) |
| 8. Linking | The same firm, person, place or item over years and sources | Links rest on more than the name; open cases are listed | [linking-sources](references/linking-sources.md) |
| 9. Delivery | Tables, sources, corrections, gaps, data note | Someone outside the project can use it, and the criteria of step 1 are met | [deliverables](references/deliverables.md) |

Any step can be done on its own. If the user brings existing data to be checked, start at step 7. When a check fails, go back to the step that caused it, repair that step for all the data, and continue.

**Organise by layout, not by book.** Volumes printed the same way share one method; differences between editions are settings of it. Deliver one group of volumes completely before the next is polished.

**Completion criteria** are finite, set at the start, and counted in cells of the finished table. For most projects four are enough: all expected pages and entries are present; every value has its source; every difference from a printed total is explained; nothing that was right in the last version has been broken. Errors found later go into a corrected edition and do not reopen the project.

## 1–3. Before the bulk of the work

- **Take the list from the book, not from what was read.** Follow each table until the next page is clearly a different one. If every volume lacks the same page, comparing volumes will not show it. Template: [assets/inventory.csv](assets/inventory.csv). How to go through the pages of a large source: [references/ruled-tables.md](references/ruled-tables.md).
- **Copy the explanatory notes** (凡例): units, coverage, threshold for inclusion, date of the survey, meaning of marks. They change between editions.
- **Note what the source can prove about itself:** totals, running numbers, figures printed twice, a contents list in the same order as the text.
- **Look for readings that already exist:** published datasets, an earlier transcription, text supplied by the library. A library's machine-read text is for finding pages and for comparison, not for building the table: [references/ndl.md](references/ndl.md).
- **If the scans are inside a PDF,** export them unchanged with `pdfimages -all` (poppler). Rendering the page again changes the pixels.
- **Keep one list of names** ([assets/names.csv](assets/names.csv)) that maps each printed form to one item, place or firm. Add new forms there, so that they do not turn into new series.
- If characters are under about 20 px tall (`scripts/read_preflight.py`), find a sharper scan. Enlarging adds nothing. The script measures height only, so look at one crop for blur and stains.

## 4–5. Layout and reading

Read the largest unit that comes back complete: a page, a table, a band. Cut smaller only where that fails.

| Material | Start with |
|---|---|
| Ordinary table or horizontal text | Whole-page OCR, or read the image |
| Ruled table in which cells are dropped | Cut along the printed lines: [references/ruled-tables.md](references/ruled-tables.md) |
| Vertical directory without lines between entries | Cut around the characters, `scripts/column_cut.py`: same reference |
| Unclear layout in which rows and columns cannot be fixed | Do not force a grid. Read the whole block from the image: [references/reading.md](references/reading.md) |
| Notices, reports, minutes | One row per event: [references/text-sources.md](references/text-sources.md) |

**Fix rows and columns from the page itself:** printed lines, ink, white space, printed row names and numbers. Do not infer them from the boxes that OCR returns. A missed box leaves no gap, the pieces after it slip into other rows, and the totals may still agree. Put text that comes with positions into cells that are already fixed.

**When OCR is not enough,** go in this order: group the failures and find their cause; use readings already at hand; change the crop; add an engine that fails differently; take the value from a second place in the source; read the image. Training a recogniser comes last, if too many cells of one kind are still left. For reading images, give the model one whole printed block and a goal, leave the way to it, and let it enter and check what it read. Details: [references/reading.md](references/reading.md).

## 6. Putting the table together

- **One entrance.** Every reading, from any engine, person or older dataset, goes through one program that settles place, period, unit and name.
- **Position first.** A reading belongs to a place on the scan, not to a row number, which changes when a page is cut again. What a model read from an image goes in by the printed row name and column heading.
- **Choose by evidence:** certain position, clear print, agreement between independent readings, the source's own sums. The newest reading is not better for being new. When a block has several readings, prefer one whole block to a mixture.
- **Keep readings, corrections and results apart.** What is printed is stored once and never overwritten. Corrections are a list with the reason and source. The table is computed from both.
- **Resolve ditto marks and keep the original.** Follow the printed column, and stop at a missing page.
- **Blank, zero, dash, "not known", "same as above", unreadable and not read** are different facts.
- **Record what is printed, even when the book is wrong.** Put the corrected value beside it. Mark every estimate with its basis.
- **Count.** Sent against returned, used against unused, on every run.

Causes of shifted, doubled and missing values, and what catches each: [references/position-integrity.md](references/position-integrity.md).

## 7. Cross-checks

Use what the material offers: row and column totals, running totals, repeated figures, printed counts, neighbouring years, parents and branches, openings and closings, a second source. Read the finished table yourself as well. The catalogue, the diagnosis of differences and the acceptance of a finished table: [references/verification.md](references/verification.md).

When something is wrong:

1. Check the position before the reading.
2. Follow two or three real cells from the page to the table and find the step that broke them.
3. Look for the same error in all the data, repair that step, and rebuild.
4. Compare cell by cell with the last saved version.

## 8. Linking

A shared name is not a shared identity, and a changed name is not a new one. Company entries, networks, places, matching over years, yearly series from dated events: [references/linking-sources.md](references/linking-sources.md).

## 9. Delivery

Give a table as printed and a table for research, a source for every row, the corrections, the gaps, and a data note: [references/deliverables.md](references/deliverables.md), [assets/data-note.md](assets/data-note.md). Say what was checked and what was not. Contradictions within or between sources are findings; list them apart from OCR errors.

## When a project never seems to finish

The usual reasons: the page list was incomplete; names were open-ended, so each source added spellings to merge; a later source got its own route into the table; the newest reading replaced good ones; problems were cleared in bulk as "error in the book"; conditions were added every round. The remedies are the list from the book, one list of names, one entrance, the comparison with the last version, and the criteria of step 1.

Do not read again because a sum is off, let one model vote several times, or rebuild everything after each small fix. Collect the fixes, try them on a copy, then rebuild.

## Scripts

| Script | Use |
|---|---|
| `read_preflight.py` | Measure character height |
| `grid_cut.py`, `column_cut.py` | Cut along printed lines; cut vertical columns that have no lines between them |
| `ink_ledger.py` | Find ink that OCR skipped |
| `ndlocr_blocks.py`, `ndlocr_batch.py` | NDLOCR-Lite on pages and blocks, or on many small crops (local) |
| `paddle_vl.py` | PaddleOCR-VL, hosted (sends images to Baidu; needs an account) |
| `ndl_harvest.py` | List items and download their machine-read text from NDL's Next Digital Library |
| `deliverable_audit.py` | Check a finished table |

`--help` explains each. Ask the user before sending images to an outside service or starting a large download.
