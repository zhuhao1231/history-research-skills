# Cross-checks and acceptance

Read when choosing checks, explaining differences, accepting a finished table, or changing a rule.

A check points to places worth looking at. It does not decide, and silence does not prove anything. Before filtering, record the totals (rows, numbers, zeros, blanks, repeated keys), so that a check does not look only at the good part.

## Which checks the material offers

**Within one table**

- Rows and columns against the printed totals, up to the grand total. If the row and the column of one cell are off by the same amount, that cell is wrong and the sums give its value.
- When several cells are doubtful, solve the table as a whole: among the readings at hand, take the set that satisfies the most printed sums. A wrong set can close as well, so this only shows which cells to look at on the page.
- Unit price, average, share and other fixed relations between two columns.
- A printed total can be misread or misprinted too. First establish whether the listed items are complete, how figures were rounded, and in what unit. A total computed from the items cannot confirm the items.
- When a column does not add up, it does not show by itself whether an item or the total is wrong. Look for the same total in another table, such as the one by commodity or by country, and for the item in the periods before and after.

**Between periods**

- Running totals must not fall, and this month must not exceed the year to date. The difference between two of them is the month, if item, definition and unit are the same at both ends.
- The same figure is often printed again next year, as "same period last year".
- State at the start + openings − closings = state at the end. From one year's full list and the next year's list of changes, a year whose volume is missing can be rebuilt; the following full list then checks it.
- A list or panel: present before and after, but not in between.
- A figure exactly equal to last year's while related figures moved may have been carried over by the compilers. Look for a mark beside it and a note under the table, then for a breakdown elsewhere in the same table that holds the current figure.

**Within a directory or list**

- Entries per section against the printed counts.
- Contents list or index against the text, aligned in order. This finds missed entries and wrong headings.
- Parents and dependants: every parent in the branch list also stands in the main list; the number of branches equals the number the book prints. A directory ordered by prefecture may give it in the branch list of the home prefecture, for example 管外支店三（大阪二、石川一）, three branches outside the prefecture.
- An entry that lacks everything its kind normally has (no founding date, no capital) is often part of the entry before it.

**Between two sources of the same thing**

- Compare in both directions: what is in the source and not in the data, and what is in the data and not in the source.
- Match by identity first, then compare place, amount and dates. This finds namesakes joined by mistake.
- Two directories by different publishers: link each over the years by itself, then join whole chains.
- One event reported by two documents: a closing that names its successor implies an opening the day after; a notice on one service mentions another.
- A relation printed from both ends, once under each party.
- Two sources copied from the same original count as one.

**With outside statistics**

Compare after the data are built, and use the difference to decide where to look. If it also decided a reading, say so, because the comparison is then no longer independent. Compare coverage, date and definition before looking for errors.

## What a difference tells

| Difference | Look first for |
|---|---|
| Equal to one row, or to one entry | That row was missed or counted twice |
| Twice the value of one cell | A lost minus sign |
| 1, 2, 5, or these times a power of ten | One misread digit |
| Ten, a hundred, a thousand times | Unit or scale; digits moved to the next column |
| Two neighbouring rows or columns, opposite signs | Values swapped or shifted |
| Two neighbouring months, opposite signs | One running total misread |
| Same sign in many tables of one kind | The book's total covers more or less than the listed items |
| Same size year after year | One event, wrongly dated or missed. Study the year in which the difference changed, not every cell |
| Small, both signs, no pattern | Single misreadings |

A national total can agree while errors in different places cancel out. Compare at the lowest level that has a printed figure.

Give each difference one of these endings, with its evidence: misread, corrected; printed so in the book, kept; different definition or date; not resolved. Once settled, it is not raised again unless new evidence appears. "Different definition" needs a look at the explanatory notes, not a guess.

**What justifies a correction.** First establish which figure is wrong, the item or the total. Then: two sums that point to the same cell and value; or the same value read at a second printed place; or a total confirmed elsewhere, while the running totals before and after rule out the printed item; or, for a misreading, the image. One sum that is off only says where to look. A difference alone is never entered as a value. Agreement among repeated readings of one poor image does not count against two sums.

## What a check cannot see

| Check | Does not see |
|---|---|
| Row totals | A block under the wrong name, a wrong period, two rows swapped, the two halves of a spread one row apart |
| Column totals | Two columns swapped as a whole |
| Expected list against result | Values in the wrong place |
| Unit price | Both columns off by the same factor |
| Reprint in the next volume | A wrong item name: both volumes can be filed under the same wrong heading |
| Comparing periods | An error in every period |
| Any program | What nobody thought to check. Read some finished tables from heading to total |

If a value falls far outside its series, first look for an error. If the page confirms it, keep it: foundings, mergers and changed definitions are real.

**Not listed does not mean it did not exist.** Directories leave out some kinds of entry and have a survey date. Record "not listed", not a closing date or a zero.

## Checking a finished table

Reshape it to long form (series, period, value) and run `scripts/deliverable_audit.py`.

| Look for | Usually means |
|---|---|
| Values that only rise within a year | Running totals taken as monthly |
| The same value in the same period under two names | Unlinked names, or misfiled |
| Unit price ten or more times off its median | Scale not converted, or converted twice, or columns swapped |
| Many series starting or ending in the same year | A change of headings not linked |
| Gaps in a total that is printed every period | A missing page |
| Repeated key | Two spellings each made a row |
| Two neighbouring months off in opposite directions | One running total misread |
| Changes from the last version | What this round broke |

Correct the source of the error, never the finished table.

**Two kinds of sample, reported apart.** Pages chosen because something looked wrong show what kinds of errors exist. Pages drawn at random, whole and in every layout, show how many are left. Report omissions, misplacements, wrong values and wrong marks separately, each with its denominator. A sample that was used to improve the rules can no longer measure them.

Text columns need a check as well: compare names of places and items with a list valid at the time. Check every table that is delivered, not only the main one.

Whoever did the work does not accept it alone. The user, a separate session, or a program that does not use the first one's output can do it.

## After changing a rule or a program

Rebuild everything it covers and compare with the last saved version by printed position. List cells lost, added and changed separately, because the net count hides losses. Read some of each. If a fix does not reach the result, look for an old cache or copy.
