# Shifted, doubled and missing values

Read when designing how readings enter the table, or when one of these errors turns up.

In all three, every cell holds a value that really is printed somewhere, and row totals often still add up.

## Shifted

| Cause | What catches it | What misses it | Do this |
|---|---|---|---|
| The two leaves of a spread sit half a row apart | Neighbouring periods; row numbers on both leaves | Row totals that lie on one leaf | Align by printed row number or label, not by height on the image |
| The printed order of prefectures or items changed between volumes | The order in that volume's own table; jumps in every series at one year | Totals | Copy the printed name with each row. Never assign rows from a fixed modern list |
| A reader skipped a row and the rest moved up | Column totals; the same row in nearby periods | Row totals | Place by row label. Use order only for rows without a label between two anchored rows |
| Digits split into the next column, or quantity and value swapped | Row totals; unit price off by powers of ten | Tables with one column | Fix columns by heading and printed line |
| This-month and year-to-date columns side by side | Values that only rise within a year; annual totals | Row totals | Take the period from the heading and page, not from a label the reader wrote |
| A whole block filed under the item next to it | Unit price and unit; where the same block appears elsewhere | Totals inside the block | The block's own heading decides; confirm with nearby periods or an independent total |
| A continued block (同上, 續) joined to the wrong parent | Units; a parent already closed by its total | Unique numbering, complete months | Join physically adjacent blocks only, and only to a parent not yet closed |
| Several notices on one page, names running into the next | A first name that is not in its list; printed "and N others" | Row count | Read up to the next heading, including second columns and following pages |
| A directory prints the parent once, and the entries after it carry no name | The number of branches printed in the head-office row; branches the home prefecture says lie elsewhere | Row count; every row looks complete | An unnamed entry belongs to the last name printed before it, in reading order. Carry that name over a page break only if the list continues |
| Name and address, or name and number, boxed at slightly different heights | Address in another town or prefecture than the heading; numbers out of sequence | Row count | Put each box into the cell that was cut, and do not pair boxes by the nearest height |
| A ditto mark resolved within the wrong group | Unit price; the printed column above | Counts | Follow the printed column upwards, across item boundaries if the print does |
| A heading or parent carried past the end of its group: over a missing page, into the next prefecture or class | A group far larger than its neighbours | Row count | End it at the next heading and at a missing page |
| Digits lost because a character range left out 〇 | 五〇、〇〇〇 becoming 5 | Counts | Treat 〇, ○ and 零 as digits |

## Doubled

| Cause | What catches it | Do this |
|---|---|---|
| One printed row arrived through several engines | A unique key per observation | Merge by physical address at the single entrance |
| One thing under two names or two character forms | The same value in the same period under both | The closed list of names |
| Temporary numbers published as identities | The unique key | Keep temporary numbers out of the finished table |
| OCR returned an item twice; small two-line text read twice | `read_twice` in the ink ledger | Remove repeats by text and box together, before anything else |

The opposite error is just as easy: deleting one of two similar neighbours (罐詰 and 罎詰) as a repeat. Remove repeats by position, never by name. Allow a one-character mismatch only against a closed list, and not when the damaged name is equally close to another entry.

## Missing

| Cause | What catches it | What misses it | Do this |
|---|---|---|---|
| The last pages of a table were never listed | Checking the page after each table | Comparing periods, if all lack it; "all listed pages read" | Finish the page list first |
| Only the contents line or headline was read; the text names more places, some in the next column | Reading the notice or table to its end | The list of headlines, all of them "done" | Take entries from the text. Use the contents only to find it |
| Text pages set aside as index or adverts | Looking at excluded pages inside the main text | Looking only at pages that were sent | Exclude by layout, not by keyword alone |
| A whole-page reading dropped entries | Present before and after but not in this period; printed counts | Row totals; "page read" | Fill from a second whole-page reading, then look |
| A block with an unknown name or no total was not loaded | Counting unused blocks by source | "No pages left to read" | Load it into the as-printed table, name it later |
| Results of a queued job were only partly fetched | Sent against returned | The list of gaps in the result | Stop when they differ |
| Settings carried over from a narrower question | The list of what should be there | Checks inside the old scope | When the scope widens, recheck every inherited setting |
| A blank taken for "not printed", or filled by interpolation | A value, a gap, then a value again | Two readings that are both blank | "Not printed" needs a fully read block; if it is printed, read it |

## Order of repair

Find the cause, count the cases, change the source of the error (not files derived from it), check anything that cached the old value, rebuild, and compare with the previous version.
