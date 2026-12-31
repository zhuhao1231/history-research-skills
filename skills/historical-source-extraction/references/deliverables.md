# Finished tables and the data note

Read before designing the tables the user will receive. These are defaults. Follow the user's own format where they have one.

The test: someone who had no part in the project can open the file, understand it, and use it.

## Two kinds of table

| | As printed | For research |
|---|---|---|
| Purpose | Compare with the book line by line | Analysis |
| Layout | One workbook per book, one table per printed table, in the book's order | One table per kind of observation (firm, firm and year, event), across sources |
| Columns | The printed columns, plus page, image link, an identifier and remarks | What the research needs, plus unified units, categories and places |
| Values | In the printed unit | In one unit, with the printed unit and factor beside it |
| Added rows | None, unless marked | Estimated rows only if marked in a column |

For a small job, one table and a short note are enough.

- Nothing collected disappears. Data not needed now stays in the as-printed tables.
- Each dataset lives in one place, without copies.
- A research table should give one item over the whole period, with changes of name linked.
- Count columns say what was added up ("大阪＋神戶＋下關"), not just "total".

## Columns

- Keep a research column only if you can say what a researcher would do with it. Leave out task numbers, match scores, file paths, and columns with a single value.
- Name columns in one language, chosen with the user.
- Keep the source's wording and characters in the as-printed table. Use one standard form in the research table.
- Identifiers are short and never change meaning. Dates are YYYY or YYYY-MM, with the printed era year beside them.
- Value and quantity each have their own unit column. Figures with different definitions do not share a column.

## Cells

- Tell apart: printed zero, printed blank, dash, "not known", unreadable, 同上, range, qualified number.
- "The source has none" and "not read" are different. Not read is never zero and never "no".
- An estimate is marked, with its basis, and is kept out of the as-printed table. Do not fill gaps in a series from neighbouring years unless the user asks, and never across a founding, closure or merger.
- Put a recomputed total beside the printed one. If items are missing, call it a sum of the visible items.
- No "?" or "to check" in a finished table. State what is known, and list the rest under known gaps.

## Format

- Excel suits reading and checking: frozen headings, filters, sensible widths, years and identifiers stored as text. CSV suits statistics software and version control. Ask which one is needed.
- In a workbook, make the first sheet a contents page with sheet names, row counts and one line on each.
- **Every row leads back to its page:** printed page, volume and a working link to the image where one exists. Excel keeps at most 65,530 links per sheet; beyond that, use the HYPERLINK formula.

## Tables for checking by hand

People check by going down the page. Keep the book's order, link each row to its image, and give the row's position on the page. Show which readings agree and why one was chosen. Mark computed values with a colour or sign. Leave out internal numbers and the history of corrections.

## The data note

Template: [../assets/data-note.md](../assets/data-note.md). Start with what is there and which table to open. Then, for each table: what one row is, columns and units, source, coverage, known gaps. Take counts from the finished files by script. Say how pages were read, how disagreements were settled, and what was and was not checked by a person.
