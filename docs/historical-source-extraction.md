<details name="lang" open>
<summary>English</summary>

<p align="center" id="en">
  <a href="#user-content-en"><img src="../assets/lang-en-on.svg" width="104" height="34" alt="English (this page)"></a>
  <a href="#user-content-zh"><img src="../assets/lang-zh-off.svg" width="104" height="34" alt="中文"></a>
  <a href="#user-content-ja"><img src="../assets/lang-ja-off.svg" width="104" height="34" alt="日本語"></a>
</p>

[← Research skills](../README.md#user-content-en)

# Historical source extraction

Turns printed sources on modern Japan and China into data you can use directly. Every figure and every event can be traced to its page.

It is an agent skill that teaches an AI how to carry out a data project: deciding what data to make, cutting the pages, reading and checking them, and handing over the data with a note.

[Sources it can handle](#user-content-en-can) · [How to use it](#user-content-en-usage) · [The idea](#user-content-en-overall) · [Nine steps](#user-content-en-steps) · [Files in the skill](#user-content-en-files)

## <a id="en-can"></a>Sources it can handle

Whether it fits depends on how the source is printed, not on its subject:

| Form of the source | What it becomes | Main difficulty |
|---|---|---|
| Statistical tables: yearbooks, monthly returns, surveys | Values by period, place and item | Dropped cells, shifted rows, changing units and coverage, misprints |
| Directories: offices, firms, people, products | One row per entry, linkable over years | Dense vertical text, no lines between entries, 同 (ditto) everywhere |
| Nested entries: one body with its staff, branches and plants | Several tables joined by a number | Branches are easily taken for independent bodies |
| Lists of relations: correspondents, agencies, holdings, affiliation | One row per relation with both ends, ready for network analysis | Short forms and omissions; the same relation printed from both ends |
| Notices, reports, minutes | One row per event: date, party, place, content, wording | Several events in one text; publication date is not date of effect |
| Existing OCR output or data | Data that have been checked and corrected | Nobody knows where the errors are, or how many |

Handwriting is outside its scope. A clean modern page only needs ordinary OCR.

## <a id="en-usage"></a>How to use it

Install it first. For plugins, the Claude app and installing by hand, see the [home page](../README.md#user-content-en-install).

```bash
npx skills add zhuhao1231/research-skills --skill historical-source-extraction
```

Then give the scans to the AI and say what you need. It can take on a whole project or a single step:

| Task | What to say |
|---|---|
| Design a project | I want to build a prefecture panel from these yearbooks. Look at a few pages first, then propose an overall design and completion criteria. |
| Extract tables | Extract the tables on pages 30 to 45, and list what should be there first. |
| Cut a directory | Cut these vertical pages into entries, and give the position of every cell on the scan. |
| Fill what OCR missed | This OCR output lacks many rows. Find out why first, then fill them. |
| List events | From these notices, list every opening and closing, one event per row, with the wording and the page. |
| Link years | Link the same firms across these directories, and give the evidence for each change of name or merger. |
| Check existing data | The totals in this table do not add up. Find out where it goes wrong, and look for missing pages and duplicates as well. |

It reduces errors but does not remove them. Check any figure or quotation you use in a paper against the page.

## <a id="en-overall"></a>The idea

Most errors are not misread characters. They are values put in the wrong place, entered twice, or never entered.

![Three kinds of error. Misread: a character or digit is wrong. Missing: a row was never entered. Misplaced: a number sits in another row and the sum still agrees.](../assets/errors-en.svg)

So two questions have to be answered before any reading: **what should be there, and where does each value belong.** After reading, the source's own totals, reprints and neighbouring years are used to check the result. This gives nine steps:

[Design](#user-content-en-design) → [Inventory](#user-content-en-inventory) → [Trial](#user-content-en-trial) → [Cutting](#user-content-en-cutting) → [Reading](#user-content-en-reading) → [Building the tables](#user-content-en-tables) → [Checking](#user-content-en-checks) → [Linking](#user-content-en-linking) → [Delivery](#user-content-en-delivery)

When a later step finds an error, go back to the step that caused it, repair it there, and continue. If you already have a dataset and want to know whether it is right, start directly from [checking existing data](#user-content-en-audit).

## <a id="en-steps"></a>Nine steps

Each picture is one instance. The method is not limited to that kind of source.

### <a id="en-design"></a>1. Design

First ask what the data should answer. Then decide what one row is, which columns to keep and which volumes to use. In a prefecture panel, for example, one row is one prefecture in one year, and the columns are year, prefecture, factories, source and note.

**Group by layout, not by book.** Volumes printed the same way share one method, and differences between editions are only settings. Take one group all the way to delivery before starting the next.

**Write down at the start what counts as finished.** Four criteria are usually enough:

1. All expected pages and entries are present.
2. Every value has its source.
3. Every difference from a printed total is explained.
4. Nothing that was right in the last version has been broken.

Do not add to them on the way. Errors found later are corrected in a new edition and do not reopen the project.

With an empty table and these criteria in hand, the inventory can begin.

### <a id="en-inventory"></a>2. Inventory

Find out what the source contains: what every page is, where each table starts and ends, and how many entries to expect. Whether anything is missing later can only be judged against this list.

- **The list comes from the book,** not from what has been read. If every volume lacks the same page, comparing volumes will not show it.
- **With many pages, a program sorts them,** and people look only at the unusual ones. A break in the page numbers means a missing page, an inserted sheet, or a new part.
- **Copy the explanatory notes:** units, coverage, threshold for inclusion, survey date. They often change between editions.
- **Note what the book can prove about itself:** totals, running numbers, reprinted figures, the order of the contents list.

For pages 120 to 129 of one statistical yearbook, the list looks like this:

| Table | Title | Years | Pages | Rows expected |
|---|---|---|---|---|
| 99 | 工場数、馬力数、従業者（府県別）: factories, horsepower, workers by prefecture | 1921 | 120–121 | 47 prefectures, total |
| 100 | 各種工業戸数: establishments by industry | 1907–1921 | 122 | 15 years |
| 101 | 各種工業平均一日従業者: average daily workers by industry | 1907–1921 | 123–124 | 15 years |
| 102 | 各種工業生産高: output by industry | 1907–1921 | 125–126 | 15 years |
| 103 | 各種工業戸数（府県別）: establishments by industry and prefecture | 1921 | 127–129 | 47 prefectures, total |

With this list, a missing year or prefecture shows at once. Tables 100 and 103 have almost the same title, but one runs by year and the other by prefecture, so the title alone would mix them up.

<sub>Based on 内閣統計局 (ed.), <i>日本帝国統計年鑑</i> [Statistical Yearbook of the Empire of Japan], No. 42, 東京統計協会. [View the original](https://dl.ndl.go.jp/pid/974431/1/77)</sub>

The inventory is complete when every page is accounted for, including missing pages, pages photographed twice and advertisements.

### <a id="en-trial"></a>3. Trial

Before the bulk of the work, take one page of each layout from scan to data table, in several ways of reading, and choose by the result.

The trial is also the time to get the material ready:

- **Are the images sharp enough?** Measure the height of the characters. Below about 20 pixels, look for a sharper scan. Enlarging the image adds nothing. If you have only a PDF, export the original scans inside it.
- **Has someone read it already?** There may be published data or an earlier transcription. For open items of Japan's National Diet Library, a machine-read text can be downloaded along with the images. It is handy for finding the pages you need, but it cannot be turned into a table directly.

### <a id="en-cutting"></a>4. Cutting

Divide the page into rows, columns and entries, record where each cell is on the image, and only then put the text in.

**Rows and columns come from the page itself:** printed lines, ink, white space, and the printed row names and numbers. They are not inferred from the positions that OCR gives for its text. When OCR misses a piece of text, it leaves no gap, so the pieces after it can slip into other rows. The totals sometimes still agree, and nothing shows. If the cells are fixed first, a cell with missing text is empty, and you see it at once.

The layout decides the method:

| Layout | Method |
|---|---|
| The whole page already reads completely | No cutting, go on to the next step |
| A ruled table in which whole-page reading drops or shifts cells | [Cut along the lines](#user-content-en-ruled) |
| A vertical directory with no lines between entries | [Cut around the characters](#user-content-en-vertical) |
| An unclear layout in which the cells cannot be fixed | Do not force it, [have AI look at the whole block](#user-content-en-images) |

If you already have text with positions, such as a library's, put it into the cells you have fixed and treat it as one more reading. It also helps to check the number of columns.

#### <a id="en-ruled"></a>Cutting along the lines

Look for lines on the two pages of a spread separately, and treat a fold-out sheet as one. Keep empty columns and total columns, because they help to check the number of cells. If lines are faint, or broken on a photocopy, adjust the sensitivity. Look at one marked image for each kind of table, and at pages with an unusual number of cells.

#### <a id="en-vertical"></a>Cutting around the characters

Fields are cut along their printed lines. The boundaries between entries pass around the characters:

![Left: a page of a vertical directory. Right: the page cut into cells. Red lines separate 20 entries, blue lines separate 11 fields, and entry 4 is in yellow.](../assets/example-factory.png)

<sub>Source: 農商務省商工局工務課 (ed.), <i>工場通覧</i> [Survey of Factories], as of the end of December 1909, 日本工業協会, p. 199. [View the original](https://dl.ndl.go.jp/pid/802718/1/140)</sub>

This page has 20 entries, 11 fields and 220 cells, and names and addresses are often squeezed into two small lines. Each boundary bends separately in each field, so it is not straight. The program marks the places where a character is still cut or could belong to either side. Here it placed 192 of 209 boundary segments correctly by itself, and 17 were moved after looking at the image.

- Give the number of fields in advance. On a page with a broken line, the program then stops instead of shifting every field.
- Compare the number of entries with something independent, such as a printed count or the place names in the first field.
- Some directories open an entry with a large name and run on in small text, into the next band or page. There, read a whole band first and divide the entries afterwards.

After cutting, every reading is attached to a position on the image, not to a row number. The cutting can be improved later without reading again.

### <a id="en-reading"></a>5. Reading

Read everything once in the way chosen in the trial, then deal with the cells that failed. There are three kinds, each with its own remedy:

- **Not read:** another crop or another engine.
- **Read but put in the wrong place:** repair the cutting or the program that builds the table. Nothing has to be read again.
- **Characters wrong:** a sharper scan, another engine, other evidence, or the image.

Then count them by volume, layout, field and page direction. A cluster usually has one cause, such as pages lying sideways or a field that is always skipped, and one repair clears most of it. The rest is handled in this order:

1. **Use the readings you already have:** the library's text, other engines, reprints, matched by position.
2. **Prepare the image.** Turn sideways pages, remove background and remains of lines, close wide gaps between characters, read small double lines separately.
3. **Change the size of the crop.** Try page, band and cell on pages with known answers. Long names often read better in a band, short numbers in a cell.
4. **Add an engine that fails differently.** Agreement counts only when both the engine and the crop differ.
5. **Take the figure from elsewhere in the book:** next year's reprint, the difference of two running totals, another table.
6. **Have AI look at the image,** as described below.
7. **Train a recogniser for one kind of cell.** This pays only when too many similar cells are left to look at one by one and several thousand checked samples exist, for example vertical Chinese numerals.
8. **Stop** when another round brings nothing new. Record the cell as unreadable, with the reason.

The step is finished when every cell has a reading or a reason why it has none.

#### <a id="en-images"></a>Having AI look at images

There are two occasions for this: a whole block whose layout is too unclear to cut, and whatever is still missing after the steps above.

- **Hand over one whole block,** with its title, headings, row names and total, never a single cell or row. Asked about one cell, an AI easily gives the value of the next row, and nobody notices.
- **State the goal, not the steps.** Give it the images and the related files, and say what counts as finished. It decides where to look, how to crop and whether to open the neighbouring pages, and it may say that the question itself is wrong. Do not hand over crop positions computed in advance or internal numbers. If those are wrong, even a perfect reading finds no place in the table.
- **Read from the image first, compare with existing values afterwards.** An AI that is told the old value or the size of the gap tends to make the numbers fit.
- **Whoever reads also enters and checks.** Values are placed by the printed row name and heading. A gap is closed when it is gone from the rebuilt table, not when an answer has been handed in.
- **Check against something outside the block,** such as the neighbouring month or year, next year's reprint or another table. Totals that agree within the block do not prove the reading.
- **Do not send the same page to the same kind of model again and again.** If it cannot be read, look for a sharper image or other evidence. If the book itself is wrong, copy it and say so.

A task can be written like this:

```text
Goal: fill in the entries missing from volume 12, page 45, left half, so that the page is complete in the data table.
Material: scans/vol12/ has the images of this volume. The data table and the program that builds it are in project/. Read the notes there first.
Copy what is printed. Do not correct or complete anything. Where to look and how to crop is up to you.
If the question is wrong, or the book itself has an error, say so.
Finished when: the rebuilt table has no gap on this page, and the page has been compared with the years before and after. At the end, say what is left and why.
```

Separate reading from entering only for very large amounts, or when a cheaper model does the reading. Then take one real answer all the way into the data table before sending the rest. After each batch, count how many cells went in, and find out why the others did not.

### <a id="en-tables"></a>6. Building the tables

Put the readings into the table, resolve ditto marks, and unify units and names.

- **Everything goes through one program,** whether it comes from OCR, a model, a person or older data. Readings that find no place go on a list, so that none disappears.
- **What is printed is stored once and never overwritten.** Corrections go into a list of their own, with the evidence.
- **Ditto marks such as 同 and 〃 are resolved and also kept as printed.** They are not carried past a missing page.
- **Zero, blank, dash, "not known", unreadable and not yet read** are six different things.
- **When readings disagree,** prefer the one with a certain position, clear print, independent support, and sums that agree. Being the newest is no reason.

#### <a id="en-names"></a>Names, places and units

Keep one list that maps each printed form to one thing. List every form the book uses, such as 工場 and 工塲, or 絲 and 糸. Otherwise it turns into a new item. If a category suddenly falls to a tenth for some years, suspect a missing form before a historical change.

Keep place names as printed, and add the unit in one fixed year for comparison over time. When only a place name is printed, look first at the heading, the brackets and the neighbouring rows. A name that differs by one character is only a candidate, and often another place.

Convert values to one unit, and keep the printed unit and the factor beside them.

#### <a id="en-nested"></a>Entries with several kinds of content

They become several tables joined by a number. Here one firm gives three: the firm, its officers, its offices.

![Red frame: the firm itself. Blue frame: its officers. Green frame: its three sub-branches. At the far left the next firm begins.](../assets/example-company.png)

<sub>Source: 商業興信所 (ed.), <i>日本全国諸会社役員録</i> [Directory of Company Officers in Japan], No. 23, 商業興信所, 1915, part 1, p. 387. [View the original](https://dl.ndl.go.jp/pid/936473/1/288)</sub>

| Table | One row is | From the picture |
|---|---|---|
| Firms | One firm | 合資會社大西銀行, 堺市甲斐町, founded May 1881 (明治14), capital 100,000 |
| Officers | One position of one person | 大西源太郎, 同 → **取締役**, 橫濱北仲二 |
| Offices | One office | 北出張所, 堺市神明町, in charge: 平井藤次郎 |

- First find where an entry begins: larger type, the legal form (株式會社, 合資會社), a founding date.
- A branch belongs to the firm being read, not to the name printed nearest. Carry the firm over bands and pages.
- A "firm" without founding date, capital or officers is usually a branch cut off from the one before. List them all and look.

#### <a id="en-relations"></a>Lists of relations

One row is one relation, with both ends: the name as printed, the place as printed, and the office it was matched to. Abbreviations are resolved by their position.

![1: the correspondents of the Tokyo branch of 加島銀行, whose name is in the red frame. 2: the part ordered by place. Blue frames: three relations that are printed in both.](../assets/example-exchange.png)

<sub>Source: 東京銀行集会所 (ed.), <i>内外為替取組便覧</i> [Handbook of Domestic and Foreign Exchange Relations], 東京銀行集会所, 1906, [part by bank, p. 67](https://dl.ndl.go.jp/pid/800689/1/40) (1), [part by place, p. 6](https://dl.ndl.go.jp/pid/800689/1/49) (2).</sub>

Picture 1 lists the correspondents of the Tokyo branch of the bank 加島銀行, so 自行 ("own bank") means 加島銀行. The ditto mark 同 depends on its position: in 同同南支店, to the left of 大阪自行本店, the first 同 stands for Osaka and the second for 自行.

Picture 2 is ordered by place. The upper end of each line is the local office and the lower end its correspondent in Tokyo, as the [explanatory notes](https://dl.ndl.go.jp/pid/800689/1/2) of the book say. Here 自行 means the bank at the upper end of the same line, so 自行支店 in the blue frames is the Tokyo branch of 加島銀行. Its offices in 茨木, 池田 and 尼崎 appear in both pictures: each is one relation printed once from either end. The two confirm each other, and in a network they count once.

- If several candidates remain, list them all. If only a branch is printed, do not replace it by the head office.
- Not listed does not mean no relation. Look first at which places the book covers.

#### <a id="en-events"></a>Notices and reports

In running text, one row is one thing that happened to one party, with the wording that supports it. Contents lists and headlines often name only the first item, so read to the end of the text, into the next column or page.

![Right: the start of notice 2615. Left: the next column. Red frames: five post offices that begin telegraph service. Blue frame: three telegraph agencies closed by notice 2616.](../assets/example-gazette.png)

<sub>Source: <i>官報</i> [Official Gazette], No. 2631, 8 October 1935, p. 223, Ministry of Communications notices 2615 and 2616. [View the original](https://dl.ndl.go.jp/pid/2959110/1/2)</sub>

Notice 2615 runs from the right part into the left one: five post offices begin telegraph service on 11 October (red frames). The contents list that the National Diet Library's website gives for this issue names only one of them, 内牧郵便局. Whoever reads only that list misses four.

Then comes notice 2616: the telegraph agencies (電信取扱所) at 溝口, 下滝 and 仁豊野 close at the end of 10 October, and the post offices of the same names take over (blue frame). In these three places the service is not new, it only moves to another office. Reading the first notice alone gets this wrong.

- Tell apart publication and effect, and plan, decision and execution.
- Search with the words of the time, and apply the errata one by one.

### <a id="en-checks"></a>7. Checking

Use whatever the source offers:

| Where | Check | Finds |
|---|---|---|
| Within a table | Row, column and grand totals; unit prices and ratios | Misreadings, swapped columns, missing rows |
| Between periods | Running totals must not fall; start + openings − closings = end; last year's figure reprinted next year | Shifted rows, running totals taken as monthly, a missing year |
| Within a directory | Printed number of entries, order of the contents list, number of branches stated in the book | Missed entries, wrong parents |
| Between directories | Present before and after, absent in between | Entries not read |
| Two sources | Both directions: in the source but not the data, in the data but not the source | Omissions, false entries, namesakes merged |
| Two records of one event | Opening and closing, renaming and succession, relations printed from both ends | The missing half, wrong dates |
| Outside statistics | Compared after the data are built | Where to look first |

**The size of a difference hints at its cause.** Equal to one row: that row is missing or doubled. Ten or a hundred times: the unit. Two neighbouring rows with opposite signs: a shift. The same difference every year: look only at the year it began.

**First find out which figure is wrong, and correct it only with evidence.** When a sum does not agree, one of the items may be wrong, or the total itself may be misprinted.

The tables below give exports from each port to Kwantung (關東州) in 1928, always counted from January. This table runs one month behind the cover, so the July issue has January to June. In the table for January to June (2), the ports add up to 38,022,204, but the printed total is 49,732,204, a difference of 11,710,000. Picture 2 alone cannot decide which figure is wrong. The evidence lies outside this column.

![The Kwantung column of one trade table in three successive issues, and the table by commodity. Red frame: the misprinted figure for Kobe, 1,307,582. Blue frames: Kobe in the issues before and after. Green frames: the same total, 49,732,204, in two tables.](../assets/example-trade.png)

<sub>Source: 大蔵省 (ed.), <i>外国貿易月表</i> [Monthly Return of the Foreign Trade of Japan; catalogued as 日本外国貿易月表], 大蔵省, 1928, [June issue, p. 104](https://dl.ndl.go.jp/pid/1143009/1/54) (1), [July issue, p. 104](https://dl.ndl.go.jp/pid/1143018/1/56) (2), [August issue, p. 104](https://dl.ndl.go.jp/pid/1143027/1/54) (3), [July issue, p. 101](https://dl.ndl.go.jp/pid/1143018/1/54) (4).</sub>

- **The total is right.** Another table in the same issue, by commodity (4), gives the same total for exports to Kwantung, 49,732,204.
- **The error is in Kobe.** A running total should not fall. Kobe already had 9,789,606 for January to May (1) and has 15,813,010 for January to July (3), but only 1,307,582 is printed for January to June. No other port falls.
- **It should be 13,017,582.** The other ports add up to 36,714,622 (38,022,204 less 1,307,582), and the total less that sum gives this figure. It differs from the printed 1,307,582 by a single extra 1, and lies between the figures before and after.

So one digit 1 was lost in printing. The printed figure is kept and the correction recorded beside it.

**Every row can look complete and still belong to the wrong parent.** The directory below lists branches by prefecture and prints a bank's name only beside its first branch there. 大和田銀行 has two branches in Osaka (2). The second, 福島支店, has no bank name beside it and is easily given to the next bank, 高岡銀行, while every row still looks complete.

![Three details from a directory. All red frames belong to 大和田銀行. 1: the note in the list of branches in Fukui. 2: two branches in Osaka, the second without a bank name. 3: one branch in Ishikawa.](../assets/example-owada.png)

<sub>Source: 大蔵省銀行局 (ed.), <i>銀行総覧</i> [Directory of Banks], No. 32, 国光印刷, 1926, [p. 181](https://dl.ndl.go.jp/pid/986296/1/100) (1), [p. 277](https://dl.ndl.go.jp/pid/986296/1/148) (2), [p. 176](https://dl.ndl.go.jp/pid/986296/1/98) (3).</sub>

Another entry in the book allows a check. The bank has its head office in Fukui. In the list of branches in Fukui, its last line reads 管外支店三（大阪二、石川一） (1): three branches outside the prefecture, two in Osaka and one in Ishikawa. Compared with the lists for Osaka (2) and Ishikawa (3), this shows that 福島支店 belongs to it as well.

**A figure can be copied correctly and still be unfit for use as it stands.** Below are the yearbooks of two successive years, with 群馬 (Gunma) in red frames and 埼玉 (Saitama) in blue for comparison. The number of factories in Gunma in 1922 (2) is 4,478, exactly that of 1921 (1). The note under the table (3) gives the reason: figures marked ＊ are those of 大正十年, 1921, and they also include some factories with fewer than five workers.

![Factory tables of two successive years, with Gunma in red frames and Saitama in blue. 1: 1921. 2: 1922, with ＊ beside Gunma. 3: the note under the table. 4: the right-hand page of the 1922 table, grouped by number of workers.](../assets/example-yearbook.png)

<sub>Source: 内閣統計局 (ed.), <i>日本帝国統計年鑑</i> [Statistical Yearbook of the Empire of Japan], 東京統計協会, [No. 42, p. 120](https://dl.ndl.go.jp/pid/974431/1/77) (1), [No. 43, pp. 120–121](https://dl.ndl.go.jp/pid/974432/1/77) (2 to 4).</sub>

The figure for 1922 can be worked out from the right-hand page (4). It groups the factories with five or more workers by size. It prints no names, only the numbers of the left-hand page, 11 for Gunma and 12 for Saitama:

- **Gunma:** 484 + 339 + 155 + 154 + 47 + 11 + 3 = 1,193, not the 4,478 of the left-hand page.
- **Saitama:** 777 + 486 + 69 + 41 + 38 + 10 + 2 = 1,423, the same as the total on the left-hand page, which shows that the calculation is right.

So 1,193 is used for Gunma in 1922. The two years also differ in coverage. Saitama, too, goes from 3,031 to 1,423, and this must not be read as the loss of half its factories.

Every difference ends with a conclusion: corrected, printed so in the book, a different definition, or not resolved. Repair the step that went wrong, not the data table, and then compare cell by cell with the last version. Also take some pages without any reported error and compare them with the image. Errors that no check points to are found only in this way.

#### <a id="en-audit"></a>Checking existing data

Start here if you are given old data, someone else's data, or OCR output whose totals do not add up.

First note the numbers of rows, zeros, blanks and repeated keys, so that later checks do not look only at the good part. Then lay the data out over time and look for these patterns:

| What you see | What it usually is |
|---|---|
| Values that only rise within a year | Running totals taken as monthly |
| The same value under two names in one period | One item written under two names |
| A unit price ten or more times off | A unit not converted, or columns swapped |
| Many series that start or stop in the same year | A heading changed that year and was not linked |
| Two neighbouring months, one too high and one too low | One running total misread |

Then draw two samples and keep them apart. Doubtful pages show what kinds of errors there are. Whole pages drawn at random show how many are left. Whoever made the data should not accept it alone. Use another person, a separate session or another program.

### <a id="en-linking"></a>8. Linking

Link the same firm, person or place over years and books, and give it one number.

- **The same name is not the same party, and a new name is not a new party.** Weigh name, address, person in charge, founding date and parent together, and compare all candidates of both years at once.
- Link the years of one series first, then different books. A whole chain carries more evidence than one entry.
- If two candidates are about equally good, leave the link open and list it.
- "No longer listed" is not "closed". It may only have fallen below the threshold.
- From dated events, the state in each year can be computed. Mark what was printed for that year and what was inferred.

Two notices give an example. The post office 丹波市郵便局 stops mail delivery, telegraph and telephone at the end of 20 November 1925, and 天理教本部前郵便局 takes them over (1). From 21 November both offices have new names (2).

![Two notices. 1: No. 1730, with 丹波市郵便局, which stops these services, in a red frame and 天理教本部前郵便局, which takes them over, in a blue one. 2: No. 1731, with the old and new names of both offices.](../assets/example-rename.png)

<sub>Source: <i>官報</i> [Official Gazette], No. 3971, 18 November 1925, Ministry of Communications notices 1730 (1) and 1731 (2), [p. 435](https://dl.ndl.go.jp/pid/2956121/1/3), [p. 436](https://dl.ndl.go.jp/pid/2956121/1/4).</sub>

| Until 20 November | From 21 November | How to link |
|---|---|---|
| 丹波市郵便局 | 丹波市本町郵便局 | The same office under a new name, without telegraph service |
| 天理教本部前郵便局 | 丹波市郵便局 | The same office under a new name, now with the telegraph service |

The name 丹波市郵便局 exists before and after, but it stands for two different offices. Linking by name alone would make them one.

### <a id="en-delivery"></a>9. Delivery

Someone outside the project should be able to use what is handed over:

- **Tables for research:** one row per observation, with unified names, units and numbers, ready to merge and count.
- **Tables as printed:** the book's own columns and order, with old character forms, ditto marks and misprints kept, for comparison.
- **Sources:** volume and page for every row, with a link where the image is online.
- **Corrections:** which cell, what is printed, what is used instead, and why.
- **Gaps and estimates:** what is missing, unreadable or estimated. Estimates stay out of the tables as printed and can be removed in one step.
- **A data note:** first what there is and which table to open, then source, units, coverage, method, checks and known problems. A program takes its figures from the data tables.

A few rows of a table for research:

| Year | Prefecture | Factories | Source | Note |
|---|---|---:|---|---|
| 1921 | 群馬 | 4,478 | Yearbook No. 42, p. 120 | Includes some factories with fewer than five workers |
| 1921 | 埼玉 | 3,031 | Yearbook No. 42, p. 120 | Includes some factories with fewer than five workers |
| 1922 | 群馬 | 1,193 | Yearbook No. 43, p. 121 | Five or more workers. The 4,478 printed on p. 120 is the figure for 1921. This is the sum of the groups on p. 121 |
| 1922 | 埼玉 | 1,423 | Yearbook No. 43, p. 120 | Five or more workers |

One row of the list of corrections:

| Source | Cell | Printed | Used | Evidence |
|---|---|---:|---:|---|
| 外国貿易月表, July 1928 issue, p. 104 | January to June, exports, 神戸, 關東州 | 1,307,582 | 13,017,582 | Kobe already had 9,789,606 for January to May, and a running total should not fall. The commodity table on p. 101 confirms the column total. The total less the other ports gives exactly the figure used |

Finally, go back to the criteria written down in the design. When each is met, the project is finished. A small job needs less: one table and a few lines are enough.

<sub>All pictures are details from openly available items in the National Diet Library Digital Collections, Japan. Coloured lines, frames and numbers were added.</sub>

## <a id="en-files"></a>Files in the skill

The general method is in [SKILL.md](../skills/historical-source-extraction/SKILL.md). The AI reads the guides below when it reaches the step and needs them:

| Step | Guide | Content |
|---|---|---|
| 2, 4, 5 | [ruled-tables](../skills/historical-source-extraction/references/ruled-tables.md) | Sorting pages; cutting tables with lines and directories without them; finding text that OCR skipped |
| 3 | [ndl](../skills/historical-source-extraction/references/ndl.md) | Images and text from Japan's National Diet Library: getting and using them |
| 5 | [reading](../skills/historical-source-extraction/references/reading.md) | What to do when OCR is not enough; having models look at images; choosing engines |
| 6 | [position-integrity](../skills/historical-source-extraction/references/position-integrity.md) | Causes of shifted, doubled and missing values, and how to find them |
| 6 | [text-sources](../skills/historical-source-extraction/references/text-sources.md) | Events from notices and reports |
| 6, 8 | [linking-sources](../skills/historical-source-extraction/references/linking-sources.md) | Firms, lists of relations, places; linking over years and sources |
| 7 | [verification](../skills/historical-source-extraction/references/verification.md) | Checks of every kind; from a difference to its cause; accepting a dataset |
| 9 | [deliverables](../skills/historical-source-extraction/references/deliverables.md) | Designing the data tables and the data note |

Programs are included, but the skill also works without them:

| Step | Program | Use |
|---|---|---|
| 3 | `ndl_harvest.py` | Find and download the text of National Diet Library items |
| 3 | `read_preflight.py` | Measure the characters and judge whether a scan is sharp enough |
| 4 | `grid_cut.py`, `column_cut.py` | Cut tables along printed lines; cut vertical directories without lines |
| 5 | `ink_ledger.py` | Find text that OCR skipped |
| 5 | `ndlocr_blocks.py`, `ndlocr_batch.py` | Read with NDLOCR-Lite on your own computer |
| 5 | `paddle_vl.py` | Read with the hosted PaddleOCR service, which sends your images to Baidu |
| 7 | `deliverable_audit.py` | Check a data table and compare it with the last version |

There are also [blank templates](../skills/historical-source-extraction/assets/) for the inventory, the readings, the list of names and the data note.

The skill is written in English, and you can use it in any language. The programs need Python 3.9 or later, and OCR engines are installed separately. For downloads from the National Diet Library, follow its [conditions of use](https://lab.ndl.go.jp/service/tsugidigi/).

## Licence and citation

[MIT](../LICENSE). You may use and change it if you keep the copyright notice.

```text
Zhu, Hao (朱浩). Research skills: Historical source extraction, version 0.2.1. MIT License. https://github.com/zhuhao1231/research-skills
```

</details>

<details name="lang">
<summary>中文</summary>

<p align="center" id="zh">
  <a href="#user-content-en"><img src="../assets/lang-en-off.svg" width="104" height="34" alt="English"></a>
  <a href="#user-content-zh"><img src="../assets/lang-zh-on.svg" width="104" height="34" alt="中文（当前页面）"></a>
  <a href="#user-content-ja"><img src="../assets/lang-ja-off.svg" width="104" height="34" alt="日本語"></a>
</p>

[← 研究技能](../README.md#user-content-zh)

# 史料提取

把近代中日的印刷史料整理成可以直接用的数据，每个数字、每件事都能查回原书的哪一页。

它是一个 AI 技能（Agent Skill），教 AI 怎样完成一个数据项目：从确定要做什么数据，到切割版面、识读、检验，最后交出数据和说明。

[能处理的史料](#user-content-zh-can) · [怎么用](#user-content-zh-usage) · [整体思路](#user-content-zh-overall) · [九个步骤](#user-content-zh-steps) · [技能里的文件](#user-content-zh-files)

## <a id="zh-can"></a>能处理的史料

能不能用，看史料印成什么样子，不看它讲什么题目：

| 史料的形式 | 整理成什么 | 主要的难处 |
|---|---|---|
| 统计表：年鉴、月报、调查表 | 按时间、地区、项目排列的数值 | 漏格、串行、单位和范围变动、原书印错 |
| 名录：机构、企业、人物、物产 | 一个条目一行，可以逐年连接 | 竖排密集，条目之间没有印线，满页是「同」 |
| 层级条目：一个主体下面列着人员、分支、设施 | 几张用编号连接的表 | 分支容易被当成独立的主体 |
| 关系清单：往来、代理、出资、隶属 | 一行一个关系，写明两端，可以作网络分析 | 简称和省略，同一个关系从两端各印一次 |
| 公告、报告、会议记录 | 一行一件事：日期、主体、地点、内容、原文 | 一篇里有几件事，发布日期不等于生效日期 |
| 已有的 OCR 文字或数据 | 检查过、改正过的数据 | 错在哪里、有多少，事先不知道 |

手写和草书不在范围内。清楚的现代印刷品，直接用 OCR 就可以。

## <a id="zh-usage"></a>怎么用

先安装。插件、Claude 应用和手动安装的办法见[首页](../README.md#user-content-zh-install)。

```bash
npx skills add zhuhao1231/research-skills --skill historical-source-extraction
```

然后把扫描件交给 AI，说明要做什么。整个项目可以都交给它，也可以只做其中一步：

| 想做的事 | 可以这样说 |
|---|---|
| 从头设计 | 我想用这套年鉴做一份府县面板，先看几页，提出整体设计和完成标准。 |
| 提取表格 | 提取第 30 到 45 页的表，先列出应该有哪些内容。 |
| 切割名录 | 把这几页竖排名录按条目切开，标出每格在原图上的位置。 |
| 补 OCR 漏掉的部分 | 这份 OCR 结果缺了很多行，先分清是什么原因，再补。 |
| 整理事件 | 从这些公告里整理开设和废止，一件事一行，附原文和页码。 |
| 连接年份 | 把这几年名录里的同一家连起来，改名和合并要写明依据。 |
| 检查已有的数据 | 这张表的合计对不上，找出错在哪里，再看看有没有漏页和重复。 |

它能减少错误，但不能保证没有错。写进论文的数字和引文，请对照原页核对。

## <a id="zh-overall"></a>整体思路

大部分错误不是认错字，而是数放错了位置、录了两次，或者根本没有录进来。

![三类错误。认错：字或数字读错。漏录：有的行没有录进来。错位：数字放到了别的行，合计照样对得上。](../assets/errors-zh.svg)

所以在识读以前，要先回答两个问题：**原书里应该有什么，每个数该放在哪里。** 识读以后，再用史料自己的合计、重印和前后年份来检验。整个项目按这个思路分成九步：

[设计](#user-content-zh-design) → [清点](#user-content-zh-inventory) → [试做](#user-content-zh-trial) → [切割](#user-content-zh-cutting) → [识读](#user-content-zh-reading) → [整理成表](#user-content-zh-tables) → [检验](#user-content-zh-checks) → [连接](#user-content-zh-linking) → [交付](#user-content-zh-delivery)

后面的步骤发现了错误，就回到出错的那一步改正，再往下走。如果手里已经有一份数据，想知道它对不对，可以直接从[检查已有的数据](#user-content-zh-audit)开始。

## <a id="zh-steps"></a>九个步骤

每一步的图都是一个实例，方法不限于图里的那种史料。

### <a id="zh-design"></a>1. 设计

先问这份数据要回答什么，再定一行代表什么、要哪些栏、用哪些册。例如做一份府县面板，一行就是一个府县的一年，栏目是年、府县、工场数、出处和说明。

**按版式分组，不按书分组。** 印法相同的册子用同一套方法，版次之间的差别只是设置不同。先把一组从头做到交付，再做下一组。

**开工时就写下什么算完成。** 一般四条就够：

1. 应有的页和条目都在。
2. 每个数都有出处。
3. 同印刷合计的每处差异都有解释。
4. 和上一版相比，原来对的没有改坏。

标准定下以后，中途不再增加。完成以后发现的错误，用勘误改正，不把整个项目推倒重来。

有了一张空的数据表和这几条标准，就可以开始清点。

### <a id="zh-inventory"></a>2. 清点

弄清原书里有什么，列成清单：每一页是什么，每张表从哪页到哪页，应有多少条目。以后有没有漏，都靠它来判断。

- **清单从原书来，** 不从已经读到的内容来。如果每一册都漏了同一页，逐册比较是看不出来的。
- **页数多时，由程序给每一页分类，** 人只看特殊的页。页码断开的地方，就是缺页、插页，或者另起一部分。
- **抄下凡例：** 单位、收录范围、收录门槛、调查日期。这些常常随版次改变。
- **记下原书能自己证明什么：** 合计、编号、重印的数、目录的次序。

例如一册统计年鉴的第 120 到 129 页，清单是这样：

| 表号 | 表题 | 年份 | 页 | 应有的行 |
|---|---|---|---|---|
| 99 | 工場数、馬力数、従業者（府県別） | 1921 | 120–121 | 47 个府县、总计 |
| 100 | 各種工業戸数 | 1907–1921 | 122 | 15 年 |
| 101 | 各種工業平均一日従業者 | 1907–1921 | 123–124 | 15 年 |
| 102 | 各種工業生産高 | 1907–1921 | 125–126 | 15 年 |
| 103 | 各種工業戸数（府県別） | 1921 | 127–129 | 47 个府县、总计 |

有了它，读完一对就知道少了哪一年、哪个县。第 100 表和第 103 表的题名几乎相同，一张按年，一张按府县，只看题名会混在一起。

<sub>表：据内閣統計局編《日本帝国統計年鑑》第 42 回，東京統計協会。[查看原书](https://dl.ndl.go.jp/pid/974431/1/77)</sub>

每一页都有着落，连缺页、重拍页、广告页也写清楚，清点才算完。

### <a id="zh-trial"></a>3. 试做

大批开工以前，每种版式先取一页，从扫描件一直做到数据表，比较几种读法，按结果选定一种。

试做时顺便把材料备好：

- **图够不够清楚。** 量一下字高，低于 20 像素左右，就换更清楚的扫描件。把图放大没有用。手头只有 PDF 时，导出里面原来的扫描图。
- **有没有现成的识读结果。** 比如发表过的数据、别人的抄录。日本国会图书馆的公开资料，除了图像，还可以下载机器识读的全文，用来查内容在哪几页很方便，但不能直接拿来做成表。

### <a id="zh-cutting"></a>4. 切割

把版面切成行、栏、条目，记下每一格在图上的位置，再把字放进去。

**行和栏按页面本身来定，** 看印线、墨迹、空白，以及印出来的行名和编号，不按 OCR 给出的文字位置去推。OCR 漏掉一个字，不会留下空位，后面的字就可能错到别的行里，合计有时照样对得上，看不出来。先定好格子，漏了字的那一格就是空的，一眼能看到。

用哪种办法，看版面：

| 版面 | 办法 |
|---|---|
| 整页识读就能读完整 | 不用切，直接到下一步 |
| 有印线的表，整页识读却漏格、串格 | [沿印线切割](#user-content-zh-ruled) |
| 竖排名录，条目之间没有印线 | [避开字切割](#user-content-zh-vertical) |
| 版面不清楚，定不下格子 | 不硬切，[让 AI 看整块](#user-content-zh-images) |

手头已有带位置的文字时，比如馆方的全文，放进定好的格子里，当作另一份识读结果。它还可以用来核对栏数。

#### <a id="zh-ruled"></a>沿印线切割

左右两页分开找线，折页的大表当成一张。空栏和合计栏也留着，用来核对格数。印线太淡，或者复印件上断了线，可以调整灵敏度。每种表抽一张标了线的图看一下，格数不寻常的页也看一下。

#### <a id="zh-vertical"></a>避开字切割

栏与栏之间照印线切开，条目之间的界线避开字走：

![左为一页竖排名录，右为切割结果。红线分开 20 个条目，蓝线分开 11 个栏目，黄色是第 4 个条目。](../assets/example-factory.png)

<sub>图：農商務省商工局工務課編《工場通覧》（明治 42 年 12 月末现在），日本工業協会，第 199 页。[查看原书](https://dl.ndl.go.jp/pid/802718/1/140)</sub>

这一页有 20 个条目、11 栏、220 格，名称和地址常挤成两行小字。界线在各栏里分别避开字，所以不是直线。切到字的地方、两边都说得通的地方，程序会标出来。这一页 209 段列界中，程序直接切对 192 段，另外 17 段看图后移动。

- 栏数事先写定。哪一页印线断了，程序会停下来，不会整页错开一栏。
- 条目数要和别的东西对一下，比如印刷的条目数，或者第一栏的地名数。
- 有的名录用大字开头，小字接着排到下一段、下一页。这种先整段读，再分条目。

切好以后，识读的结果都跟着图上的位置走，不跟着行号走。以后改进切割，不用重读。

### <a id="zh-reading"></a>5. 识读

先用试做时选定的办法读一遍，再处理没读好的格。没读好有三种，处理办法不同：

- **没读到：** 换裁图或换引擎。
- **读到了但放错地方：** 改切割或制表的程序，不用重读。
- **字读错了：** 换清楚的扫描件、换引擎、找旁证，或者看图。

再按册、版式、栏目、页面方向各数一遍。集中在一处的，往往是同一个原因，比如页面横躺、某一栏总被跳过，改一处就能好一大片。剩下的按这个次序处理：

1. **用已有的结果。** 馆方的全文、别的引擎、重印的版本，按位置对上。
2. **把图处理好。** 转正横躺的页，去掉底色和线头，并拢拉开的字距，把两行小字分开读。
3. **换裁图的大小。** 整页、横带、单格都在已知答案的页上试。长名称往往整条带读更好，短数字往往单格读更好。
4. **加一个犯错方式不同的引擎。** 两个引擎不同、裁图也不同，结果又一致，才算互相印证。
5. **从原书别处取数。** 次年的重印、两个累计数之差、另一张表。
6. **让 AI 看图。** 办法见下面。
7. **训练专用的识别模型。** 只在剩下的同类格子很多、逐一看图太费时，又有几千个核对过的样本时才值得，比如竖排的汉字数字。
8. **停。** 再做一轮也没有新结果时，记为无法辨认，写明原因。

每一格都有了结果，或者写明了为什么没有，这一步就完成了。

#### <a id="zh-images"></a>让 AI 看图

两种时候让 AI 看图：版面不清楚、切不开的整块；前面几种办法都用过，还缺的地方。

- **一次交一整块，** 连同标题、栏头、行名和合计，不问单格、单行。只问一格，AI 很容易读成邻行的数，而且看不出来。
- **交代目标，不规定步骤。** 给它图、相关的文件，说明怎样算完成。看哪里、怎么裁、要不要翻前后页，由它决定；问题本身问错了，也让它直接说。不给事先算好的裁图位置和内部编号，这些一旦有错，读得再准也放不进表里。
- **先照图读完，再和已有的数比。** 事先告诉它原来的数或差多少，它容易凑数。
- **谁读的，谁放进表里，谁检查。** 按印出来的行名和栏头放。重新制表以后缺口不见了，才算补上；只交回一份答案，不算。
- **用这一块以外的东西核对，** 比如相邻的年月、次年的重印、另一张表。块内的合计对得上，还不足以证明读对了。
- **同一页不反复交给同一种模型。** 看不清，就换更清楚的图或别的证据；原书印错的，照录并注明。

一份任务可以这样写：

```text
目标：补上名录第 12 册第 45 页左半页缺的条目，让这一页完整进入数据表。
材料：scans/vol12/ 是这一册的图，数据表和制表程序在 project/，先看那里的说明。
照原书抄，不改正，不补全。看哪里、怎么裁图，由你决定。
问题问错了，或者原书本身有误，直接说明。
完成：重新制表以后这一页没有缺口，并且和前后年的名录比过。还剩什么、为什么，写在最后。
```

数量很大，或者要用便宜的模型来读时，才把看图和入表分开做。这时先拿一份真的答案一直做到数据表里，再发其余的；每批回来都数一数放进去多少格，没放进去的是什么原因。

### <a id="zh-tables"></a>6. 整理成表

把识读的结果放进表里，展开「同」，统一单位和名称。

- **所有结果走同一个程序，** 不管来自 OCR、模型、人，还是旧数据。没有放进表里的，另列一张清单，这样一个也不会不知去向。
- **原书印的只存一次，不覆盖。** 更正另列一张表，写明依据。
- **「同」「〃」这类省略展开以后，原样也保留。** 遇到缺页就停，不接着往下推。
- **零、空白、横线、不详、无法辨认、还没有读，** 是六种不同的情况，分开记。
- **几个结果不一致时，** 看哪个位置确定、印刷清楚、有独立的证据支持、和合计对得上。不因为一个结果最新就用它。

#### <a id="zh-names"></a>名称、地名和单位

用一张名称表，把每种印法对到同一个对象。书里用过的写法都要登记，如「工場」和「工塲」、「絲」和「糸」，不然会变成新的一条。某一类在几年里突然只剩一成，先查是不是漏了写法，再考虑是不是历史变化。

地名保留当时的写法，另接到固定年份的行政区划，方便前后比较。只印了地名时，先看标题、括号和前后行。差一个字的只是候选，往往是另一个地方。

数值换算成统一的单位，原来的单位和倍数留在旁边。

#### <a id="zh-nested"></a>一个条目里有几类内容

拆成几张用编号连接的表。下图一家企业拆成三张：企业本身、役员、分支机构。

![红框是企业本身的记载，蓝框是役员，绿框是三个出張所。最左边是下一家企业的开头。](../assets/example-company.png)

<sub>图：商業興信所編《日本全国諸会社役員録》第 23 回，商業興信所，大正 4 年（1915），上编第 387 页。[查看原书](https://dl.ndl.go.jp/pid/936473/1/288)</sub>

| 表 | 一行是什么 | 图里的例子 |
|---|---|---|
| 企业 | 一家企业 | 合資會社大西銀行，堺市甲斐町，明治 14 年 5 月（1881）设立，资本金 100,000 |
| 役员 | 一个人的一个职务 | 大西源太郎，同 → **取締役**，橫濱北仲二 |
| 分支 | 一处机构 | 北出張所，堺市神明町，主任平井藤次郎 |

- 先找条目从哪里开始：较大的字、公司形式（株式會社、合資會社）、创办日期。
- 分支归到正在读的那家企业，不归到印得最近的那个名字。换段、换页时接着往下带。
- 没有创办日期、资本金和役员的「企业」，多半是从上一家断开的分支，全部列出来看。

#### <a id="zh-relations"></a>关系清单

一行写一个关系，两端都要写明：印刷的名称、印刷的地名、对上的是哪一家。省略的写法要按位置还原。

![图 1 是加島銀行東京支店的往来名单，红框是这家店的名称。图 2 按地方排列。蓝框是两处都印了的三个关系。](../assets/example-exchange.png)

<sub>图：東京銀行集会所編《内外為替取組便覧》，東京銀行集会所，明治 39 年（1906），[银行别之部第 67 页](https://dl.ndl.go.jp/pid/800689/1/40)（1）、[地方别之部第 6 页](https://dl.ndl.go.jp/pid/800689/1/49)（2）。</sub>

图 1 是加島銀行東京支店的往来名单，「自行」就是加島銀行。「同」要看位置：「大阪自行本店」左边的「同同南支店」，前一个「同」是大阪，后一个是自行。

图 2 按地方排列，每行上端是当地的店，下端是它在东京的往来行，这在书前的[凡例](https://dl.ndl.go.jp/pid/800689/1/2)里有说明。这里的「自行」指同一行上端的银行，所以蓝框里的「自行支店」就是加島銀行东京支店。茨木、池田、尼崎三处的出張店两张图里都有，是同一个关系从两端各印了一次。它们可以互相印证，作网络分析时只算一次。

- 有几个候选就都列出来。只印了支店，不换成总店。
- 名单上没有，不等于没有往来。先看这本书收录了哪些地方。

#### <a id="zh-events"></a>公告和报告

成段的文字，一行写一个主体的一件事，附上原文。目录和标题常常只写第一项，所以要读到正文结束，包括下一栏、下一页。

![右为第 2615 号告示的开头，左为下一栏。红框是开始办理电信的五个邮局，蓝框是第 2616 号告示废止的三个电信取扱所。](../assets/example-gazette.png)

<sub>图：《官報》第 2631 号，昭和 10 年（1935）10 月 8 日，第 223 页，逓信省告示第 2615 号、第 2616 号。[查看原书](https://dl.ndl.go.jp/pid/2959110/1/2)</sub>

第 2615 号告示从右边印到左边，五个邮局从 10 月 11 日起办理电信（红框）。国会图书馆网站为这一期编的目录，只写了其中的内牧郵便局，只看目录就会漏掉四个。

再看第 2616 号：溝口、下滝、仁豊野三处的电信取扱所办到 10 月 10 日为止，由同名的邮局承接（蓝框）。所以这三处不是新开办，而是换了经办的地方，只读前一则就会弄错。

- 分清发布日期和生效日期，计划、决定和实行。
- 用当时的说法找词，正误表逐条改。

### <a id="zh-checks"></a>7. 检验

史料能提供什么核对，就用什么：

| 范围 | 核对 | 能发现 |
|---|---|---|
| 一张表内 | 行合计、列合计、总计，单价和比率 | 误读、串栏、漏行 |
| 前后期 | 累计数不应下降；年初 + 增 − 减 = 年末；次年重印的上年数 | 错行、累计数当成单月、缺一期 |
| 名录内 | 印刷的条目数、目录次序、书里注明的分支数 | 漏录、归错所属 |
| 前后名录 | 前后都有，中间没有 | 漏读的条目 |
| 两种史料 | 双向查：有史料没数据的，有数据没史料的 | 漏录、误录、同名误并 |
| 同一件事的两种记载 | 开设和废止、改称和承继、从两端各印一次的关系 | 缺掉的一半，写错的日期 |
| 外部统计 | 数据做成以后再比 | 该先看哪里 |

**差异的大小能提示原因。** 正好等于一行，多半是漏了或重了这一行；差十倍、百倍，查单位；相邻两行一正一负，多半是错位；各年差一样多，只查差异开始的那一年。

**先弄清错的是哪一个数，有证据才改。** 合计对不上，可能是某一项错了，也可能是合计自己印错了。

下图是 1928 年各港对关东州的出口额，每一期都从 1 月累计起。这张表比封面的月份晚一个月，7 月号登的是 1 至 6 月。1 至 6 月的表（2）里，各港相加是 38,022,204，印刷的合计是 49,732,204，差 11,710,000。只看图 2 定不了是哪个数错，证据要到这一栏以外去找。

![同一张贸易表连续三期中关东州的一栏，和同一册里按商品分的表。红框是印错的神户 1,307,582，蓝框是前后两期的神户，绿框是两张表里相同的合计 49,732,204。](../assets/example-trade.png)

<sub>图：大蔵省編《外国貿易月表》（馆藏题名《日本外国貿易月表》），大蔵省，昭和 3 年（1928），[6 月号第 104 页](https://dl.ndl.go.jp/pid/1143009/1/54)（1）、[7 月号第 104 页](https://dl.ndl.go.jp/pid/1143018/1/56)（2）、[8 月号第 104 页](https://dl.ndl.go.jp/pid/1143027/1/54)（3）、[7 月号第 101 页](https://dl.ndl.go.jp/pid/1143018/1/54)（4）。</sub>

- **合计没有错。** 同一册里还有一张按商品分的表（4），关东州的出口总额也是 49,732,204。
- **错在神户。** 累计数不应该下降。神户 1 至 5 月已有 9,789,606（1），1 至 7 月是 15,813,010（3），中间的 1 至 6 月却只印着 1,307,582。其他各港都没有下降。
- **应该是 13,017,582。** 其他各港相加是 36,714,622（38,022,204 减去 1,307,582），合计减去它，就得到这个数。它比印出来的 1,307,582 只多一个「1」，也正好落在前后两期之间。

可见是排印时漏了一个「1」。原书的数照录，更正另记。

**每一行看起来都完整，也可能归错了。** 下图的名录按府县排列支店，银行名只印在它的第一家支店旁边。大和田銀行在大阪有两家支店（2），第二家福島支店旁边没有银行名，很容易归到后面的高岡銀行，而每一行看起来仍然完整。

![名录的三处局部，红框都属于大和田銀行。1：福井县支店名单里的注记。2：大阪的两家支店，第二家没有印银行名。3：石川的一家支店。](../assets/example-owada.png)

<sub>图：大蔵省銀行局編《銀行総覧》第 32 回，国光印刷，大正 15 年（1926），[第 181 页](https://dl.ndl.go.jp/pid/986296/1/100)（1）、[第 277 页](https://dl.ndl.go.jp/pid/986296/1/148)（2）、[第 176 页](https://dl.ndl.go.jp/pid/986296/1/98)（3）。</sub>

书里有别的记载可以核对。大和田銀行的总店在福井县，福井县的支店名单里，它的最后一行注明「管外支店三（大阪二、石川一）」（1），就是说县外有三家支店，大阪两家，石川一家。同大阪（2）、石川（3）的名单一对，就知道福島支店也是它的。

**数字抄得没有错，也可能不能直接用。** 下图是相邻两年的统计年鉴，红框是群馬，蓝框是用来对照的埼玉。群馬 1922 年的工场总数（2）是 4,478，和 1921 年（1）完全相同。表下的注（3）说明了原因：标＊的是大正 10 年（1921）的数，而且把一部分职工不满五人的工场也算在内。

![相邻两年的工场表，红框是群馬，蓝框是埼玉。1：1921 年。2：1922 年，群馬标有＊。3：表下的注。4：1922 年表的右页，按职工人数分组。](../assets/example-yearbook.png)

<sub>图：内閣統計局編《日本帝国統計年鑑》，東京統計協会，[第 42 回第 120 页](https://dl.ndl.go.jp/pid/974431/1/77)（1），[第 43 回第 120 至 121 页](https://dl.ndl.go.jp/pid/974432/1/77)（2 至 4）。</sub>

1922 年的数可以从右页（4）算出来。右页把五人以上的工场按职工人数分组，不印县名，只印左页的编号，群馬是 11，埼玉是 12：

- **群馬：** 484 + 339 + 155 + 154 + 47 + 11 + 3 = 1,193，不是左页的 4,478。
- **埼玉：** 777 + 486 + 69 + 41 + 38 + 10 + 2 = 1,423，和左页的总数相同，说明这样算是对的。

所以群馬 1922 年用 1,193。两年的收录范围也不同，埼玉同样从 3,031 变成 1,423，不能当成工场减少了一半。

每处差异最后都要有结论：已经改正、原书如此、口径不同，或者没有解决。改正时改出错的那一步，不直接改数据表，改完和上一版逐格比较。没有报错的页也抽几页，对着原图看一遍，没查出来的错只有这样才能发现。

#### <a id="zh-audit"></a>检查已有的数据

拿到一份旧数据、别人的数据，或者合计对不上的 OCR 结果时，从这里开始。

先记下行数、零、空白和重复的编号，免得后面只看到好的部分。再把数据按时间排开，看有没有这些样子：

| 看到什么 | 多半是什么 |
|---|---|
| 一年里只升不降 | 累计数当成了单月 |
| 同一期，两个名称的数完全相同 | 同一项写成了两个名字 |
| 单价和平时差十倍以上 | 单位没有换算，或者串了栏 |
| 很多序列在同一年开始或中断 | 那一年改了栏目名，没有接上 |
| 相邻两个月，一个多一个少 | 有一个累计数读错了 |

然后抽两种样本，分开看。有疑点的页，用来看有哪些错；随机抽的整页，用来看还剩多少错。做数据的人不独自验收，另找人、另开一次对话，或者用另一个程序来查。

### <a id="zh-linking"></a>8. 连接

把各年、各书里的同一家企业、同一个人、同一个地方连起来，用同一个编号。

- **同名不等于同一个，改名也不等于新的一个。** 名称、地址、负责人、创办日期、所属放在一起权衡，同时比较两年的全部候选。
- 先连同一种书的各年，再连不同的书。整条线索比单个条目可靠。
- 两个候选差不多时不连，列出来。
- 「名录里不再出现」不等于「停业」，可能只是低于收录门槛。
- 有日期的事件可以推算出每年的状态，并注明哪些是当年所印，哪些是推算。

例如下面两则告示。丹波市郵便局的投递、电信和电话办到 1925 年 11 月 20 日为止，由天理教本部前郵便局接办（1）。从 21 日起，两个局都改了名称（2）。

![两则告示。1：第 1730 号，红框是停办业务的丹波市郵便局，蓝框是接办的天理教本部前郵便局。2：第 1731 号，两个局的原名和新名。](../assets/example-rename.png)

<sub>图：《官報》第 3971 号，大正 14 年（1925）11 月 18 日，逓信省告示第 1730 号（1）、第 1731 号（2），[第 435 页](https://dl.ndl.go.jp/pid/2956121/1/3)、[第 436 页](https://dl.ndl.go.jp/pid/2956121/1/4)。</sub>

| 到 11 月 20 日 | 从 11 月 21 日起 | 怎样连接 |
|---|---|---|
| 丹波市郵便局 | 丹波市本町郵便局 | 同一个局，改了名称，不再办理电信 |
| 天理教本部前郵便局 | 丹波市郵便局 | 同一个局，改了名称，接办了电信 |

「丹波市郵便局」这个名称前后都有，指的却是两个局。只按名称连接，就会把它们当成一个。

### <a id="zh-delivery"></a>9. 交付

交出的东西，没参加项目的人也能直接使用：

- **研究用表：** 一行一个观察单位，名称、单位、编号都已统一，可以直接合并和统计。
- **原书表：** 照原书的栏目和次序抄录，旧字、「同」、印错的数都保留，用来对照。
- **出处：** 每一行都有册和页；有网上影像的，附上链接。
- **更正清单：** 改了哪一格，原来印什么，现在用什么，依据是什么。
- **缺漏和推定清单：** 哪些没有，哪些看不清，哪些是推定的。推定的数不放进原书表，可以一次剔除。
- **数据说明：** 先写有什么、该打开哪张表，再写史料、单位、范围、做法、检查过什么、还有什么问题。里面的数字由程序从数据表里取，不手抄。

研究用表的几行：

| 年 | 府县 | 工场数 | 出处 | 说明 |
|---|---|---:|---|---|
| 1921 | 群馬 | 4,478 | 年鉴第 42 回，120 页 | 含一部分不满五人的工场 |
| 1921 | 埼玉 | 3,031 | 年鉴第 42 回，120 页 | 含一部分不满五人的工场 |
| 1922 | 群馬 | 1,193 | 年鉴第 43 回，121 页 | 五人以上。120 页印的 4,478 是 1921 年的数，这里用 121 页各组之和 |
| 1922 | 埼玉 | 1,423 | 年鉴第 43 回，120 页 | 五人以上 |

更正清单的一行：

| 出处 | 位置 | 原书印的 | 改用 | 依据 |
|---|---|---:|---:|---|
| 外国貿易月表 1928 年 7 月号，104 页 | 1 至 6 月累计，輸出，神戸，關東州 | 1,307,582 | 13,017,582 | 神户 1 至 5 月已有 9,789,606，累计数不应下降；101 页的商品表证明合计没有错；合计减去其他各港，正好是改用的数 |

最后对照设计时写下的标准，一条条都做到了，项目就完成了。小任务不需要这么多，一张表加几句说明就够。

<sub>以上各图均取自日本国立国会图书馆数字馆藏（国立国会図書館デジタルコレクション）的公开资料，为局部截取，彩色线框和序号是后加的。</sub>

## <a id="zh-files"></a>技能里的文件

总的做法写在 [SKILL.md](../skills/historical-source-extraction/SKILL.md)。下面的专题说明，AI 做到那一步、需要时才读：

| 步骤 | 说明 | 内容 |
|---|---|---|
| 2、4、5 | [ruled-tables](../skills/historical-source-extraction/references/ruled-tables.md) | 给页面分类；切割有印线的表和没有印线的名录；找出 OCR 漏掉的字迹 |
| 3 | [ndl](../skills/historical-source-extraction/references/ndl.md) | 日本国会图书馆的图像和全文：怎样取、怎样用 |
| 5 | [reading](../skills/historical-source-extraction/references/reading.md) | OCR 不够时怎么办；怎样让模型看图；引擎的选择 |
| 6 | [position-integrity](../skills/historical-source-extraction/references/position-integrity.md) | 错位、重复、漏录的原因和发现办法 |
| 6 | [text-sources](../skills/historical-source-extraction/references/text-sources.md) | 从公告和报告整理事件 |
| 6、8 | [linking-sources](../skills/historical-source-extraction/references/linking-sources.md) | 企业、关系清单、地名；跨年和跨史料的连接 |
| 7 | [verification](../skills/historical-source-extraction/references/verification.md) | 各种核对；怎样从差异找原因；验收 |
| 9 | [deliverables](../skills/historical-source-extraction/references/deliverables.md) | 数据表和数据说明的设计 |

附带的程序，不用也可以工作：

| 步骤 | 程序 | 用途 |
|---|---|---|
| 3 | `ndl_harvest.py` | 查找并下载日本国会图书馆的全文 |
| 3 | `read_preflight.py` | 量字高，判断扫描件够不够清楚 |
| 4 | `grid_cut.py`、`column_cut.py` | 沿印线切割表格；切割没有印线的竖排名录 |
| 5 | `ink_ledger.py` | 找出 OCR 漏读的字迹 |
| 5 | `ndlocr_blocks.py`、`ndlocr_batch.py` | 在自己的电脑上用 NDLOCR-Lite 识读 |
| 5 | `paddle_vl.py` | 用 PaddleOCR 在线服务识读，图片会传到百度的服务器 |
| 7 | `deliverable_audit.py` | 检查数据表，并和上一版比较 |

另有史料清单、识读结果、名称对照、数据说明四份[空白模板](../skills/historical-source-extraction/assets/)。

技能的内容用英文写，用中文提问即可。程序需要 Python 3.9 以上，OCR 引擎要另外安装。从日本国会图书馆下载，请遵守该馆的[使用条件](https://lab.ndl.go.jp/service/tsugidigi/)。

## 许可和引用

采用 [MIT 许可](../LICENSE)，可以自由使用和修改，但要保留版权声明。

```text
Zhu, Hao (朱浩). Research skills: Historical source extraction, version 0.2.1. MIT License. https://github.com/zhuhao1231/research-skills
```

</details>

<details name="lang">
<summary>日本語</summary>

<p align="center" id="ja">
  <a href="#user-content-en"><img src="../assets/lang-en-off.svg" width="104" height="34" alt="English"></a>
  <a href="#user-content-zh"><img src="../assets/lang-zh-off.svg" width="104" height="34" alt="中文"></a>
  <a href="#user-content-ja"><img src="../assets/lang-ja-on.svg" width="104" height="34" alt="日本語（表示中）"></a>
</p>

[← 研究スキル](../README.md#user-content-ja)

# 史料データ抽出

近代日本と中国の印刷史料を、そのまま使えるデータにします。どの数値も、どの出来事も、原本の何ページにあるかをたどれます。

AI エージェント用のスキル（Agent Skill）で、データ作りの進め方を AI に教えます。どんなデータを作るかを決め、紙面を切り分け、読み取り、確かめ、最後にデータと説明書にまとめます。

[扱える史料](#user-content-ja-can) · [使い方](#user-content-ja-usage) · [考え方](#user-content-ja-overall) · [九つの段階](#user-content-ja-steps) · [スキルの中身](#user-content-ja-files)

## <a id="ja-can"></a>扱える史料

使えるかどうかは、主題ではなく史料の印刷の形で決まります。

| 史料の形 | どんなデータになるか | 主な難しさ |
|---|---|---|
| 統計表：年鑑、月報、調査表 | 時期、地域、項目ごとの数値 | セルの抜け、行のずれ、単位や範囲の変化、誤植 |
| 名簿：機関、会社、人物、物産 | 一件一行。年をまたいでつなげる | 縦書きで詰まり、件の間に罫線がなく、「同」が多い |
| 入れ子の項目：本体の下に人員、支店、施設 | 番号でつないだ複数の表 | 支店が独立の会社に見えやすい |
| 関係の一覧：取引先、代理、出資、所属 | 一関係一行。両端を書き、ネットワーク分析に使える | 略記と省略。同じ関係が両端から二度印刷される |
| 告示、報告、議事録 | 一件一行。日付、主体、場所、内容、原文 | 一つの文に数件ある。公布日と施行日が違う |
| すでにある OCR 結果やデータ | 点検して直したデータ | どこがどれだけ誤っているか分からない |

手書きやくずし字は対象外です。鮮明な現代の印刷物なら、普通の OCR で足ります。

## <a id="ja-usage"></a>使い方

まずインストールします。プラグイン、Claude アプリ、手動で入れる方法は[トップページ](../README.md#user-content-ja-install)にあります。

```bash
npx skills add zhuhao1231/research-skills --skill historical-source-extraction
```

次に、スキャン画像を AI に渡し、したいことを伝えます。全体を任せることも、一つの段階だけ頼むこともできます。

| したいこと | 伝え方の例 |
|---|---|
| 全体を設計する | この年鑑から府県パネルを作りたいです。まず数ページを見て、全体の設計と完了条件を提案してください。 |
| 表を取り出す | 30〜45ページの表をデータ化してください。まず、あるはずの項目を一覧にしてください。 |
| 名簿を切り分ける | この縦書きの名簿を一件ごとに切り分け、各セルの画像上の位置も示してください。 |
| OCR の抜けを補う | この OCR 結果は行がたくさん抜けています。先に原因を分けてから補ってください。 |
| 出来事を整理する | これらの告示から開設と廃止を、一件一行で、原文とページ付きでまとめてください。 |
| 年をつなぐ | 各年の名簿に載っている同じ会社をつないでください。改称や合併には根拠を付けてください。 |
| すでにあるデータを調べる | この表は合計が合いません。どこが違うのか調べ、ページの抜けや重複も見てください。 |

誤りは減らせますが、なくなるとは限りません。論文に使う数値と引用は、原本のページで確かめてください。

## <a id="ja-overall"></a>考え方

誤りの多くは字の読み違いではありません。数値を別の場所に入れた、二度入れた、入れ忘れた、というものです。

![三種類の誤り。読み違い：文字や数字の誤読。入力漏れ：入力されていない行がある。ずれ：数値が別の行に入っても合計は合う。](../assets/errors-ja.svg)

そこで、読み取る前に二つの問いに答えます。**原本に何があるはずか。それぞれの数値はどこに入るか。** 読み取った後は、史料にある合計や再掲、前後の年を使って確かめます。この考え方に沿って、作業は九つの段階に分かれます。

[設計](#user-content-ja-design) → [一覧作り](#user-content-ja-inventory) → [試作](#user-content-ja-trial) → [切り分け](#user-content-ja-cutting) → [読み取り](#user-content-ja-reading) → [表作り](#user-content-ja-tables) → [検証](#user-content-ja-checks) → [接続](#user-content-ja-linking) → [納品](#user-content-ja-delivery)

後の段階で誤りが見つかったら、誤りの出た段階に戻って直し、また先へ進みます。すでにデータがあり、正しいかどうかを知りたいだけなら、[すでにあるデータを調べる](#user-content-ja-audit)から始められます。

## <a id="ja-steps"></a>九つの段階

図はどれも一例です。方法は、その種類の史料に限りません。

### <a id="ja-design"></a>1. 設計

まず、何に答えるデータかを決めます。次に、一行は何か、どの欄が要るか、どの巻を使うかを決めます。たとえば府県パネルなら、一行は一つの府県の一年で、欄は年、府県、工場数、出典、説明です。

**本ごとではなく、版面ごとに分けます。** 刷り方が同じ巻には同じ方法を使い、版による違いは設定で吸収します。一組を納品まで仕上げてから、次の組に進みます。

**何をもって完了とするかを、始めるときに書いておきます。** たいてい四つで足ります。

1. あるはずのページと項目がすべてある。
2. どの数値にも出典がある。
3. 印刷された合計との差は、すべて説明がつく。
4. 前の版で正しかった所を壊していない。

決めた後は、途中で条件を増やしません。完了後に見つかった誤りは訂正版で直し、作業全体をやり直しません。

空の表とこの条件がそろえば、一覧作りに進めます。

### <a id="ja-inventory"></a>2. 一覧作り

原本に何があるかを調べ、一覧にします。各ページが何か、各表が何ページから何ページまでか、何件あるはずか。後で抜けがあるかどうかは、この一覧で判断します。

- **一覧は原本から作ります。** 読めたものから作ってはいけません。どの巻でも同じページが抜けていると、巻どうしを比べても気づけません。
- **ページが多いときは、プログラムが分類し、** 人は変わったページだけを見ます。ページ番号が途切れる所は、欠落、挿入、または新しい部の始まりです。
- **凡例を写します。** 単位、範囲、収録の基準、調査日は、版によってよく変わります。
- **原本が自分で証明できるものを控えます。** 合計、通し番号、再掲の数値、目次の順序などです。

たとえば、ある統計年鑑の120〜129ページの一覧は次のようになります。

| 表番号 | 表題 | 年 | ページ | あるはずの行 |
|---|---|---|---|---|
| 99 | 工場数、馬力数、従業者（府県別） | 1921 | 120–121 | 47府県、総計 |
| 100 | 各種工業戸数 | 1907–1921 | 122 | 15年分 |
| 101 | 各種工業平均一日従業者 | 1907–1921 | 123–124 | 15年分 |
| 102 | 各種工業生産高 | 1907–1921 | 125–126 | 15年分 |
| 103 | 各種工業戸数（府県別） | 1921 | 127–129 | 47府県、総計 |

これがあれば、どの年、どの県が抜けたかがすぐ分かります。第100表と第103表は表題がほとんど同じですが、一方は年別、もう一方は府県別で、表題だけでは混ざってしまいます。

<sub>表：内閣統計局編『日本帝国統計年鑑』第42回、東京統計協会による。[原本を見る](https://dl.ndl.go.jp/pid/974431/1/77)</sub>

欠落したページ、二度撮影されたページ、広告まで、すべてのページの扱いが決まれば完成です。

### <a id="ja-trial"></a>3. 試作

本格的に始める前に、版面ごとに一ページを、画像からデータの表まで何通りかの読み方で通し、結果を見て一つに決めます。

このとき、材料も整えます。

- **画像は十分に鮮明か。** 文字の高さを測り、20 ピクセルほどより小さければ、もっと鮮明な画像を探します。拡大しても意味はありません。PDF しかないときは、中にある元のスキャン画像を書き出します。
- **すでに読まれていないか。** 発表されたデータや、ほかの人の翻刻などです。国立国会図書館の公開資料なら、画像のほか、機械で読んだ全文もダウンロードできます。必要な内容が何ページにあるかを探すのに便利ですが、そのまま表にはできません。

### <a id="ja-cutting"></a>4. 切り分け

紙面を行、欄、件に分け、各セルの画像上の位置を記録してから、文字を入れます。

**行と欄は、紙面そのものから決めます。** 罫線、墨、余白、印刷された行名や番号を見ます。OCR が返す文字の位置から推し量ることはしません。OCR が文字を一つ落としても、そこに空きは残らず、後の文字が別の行にずれることがあります。それでも合計が合うことがあり、気づけません。先にセルを決めておけば、文字の抜けたセルは空のまま残り、ひと目で分かります。

方法は版面で決まります。

| 版面 | 方法 |
|---|---|
| ページ全体で問題なく読める | 切らずに次の段階へ |
| 罫線のある表で、ページ全体ではセルが抜けたりずれたりする | [罫線に沿って切る](#user-content-ja-ruled) |
| 縦書きの名簿で、件の間に罫線がない | [文字をよけて切る](#user-content-ja-vertical) |
| 版面がはっきりせず、セルを決められない | 無理に切らず、[まとまりごと AI に見せる](#user-content-ja-images) |

図書館の全文など、位置の付いた文字がすでにあれば、決めたセルに入れて、もう一つの読み取り結果として扱います。欄の数の確認にも使えます。

#### <a id="ja-ruled"></a>罫線に沿って切る

見開きは左右を別々に調べ、折り込みの大きな表は一枚として扱います。空の欄や合計の欄も、セルの数を確かめるために残します。罫線が薄いときや、複写で切れているときは、感度を調整します。表の種類ごとに、線を書き込んだ画像を一枚見ます。セルの数がほかと違うページも見ます。

#### <a id="ja-vertical"></a>文字をよけて切る

欄の間は罫線に沿って切り、件の間の境界は文字をよけて通します。

![左は縦書きの名簿の一ページ、右は切り分けの結果。赤線が20件、青線が11欄を分ける。黄色は4番目の項目。](../assets/example-factory.png)

<sub>図：農商務省商工局工務課編『工場通覧』明治42年12月末日現在、日本工業協会、199ページ。[原本を見る](https://dl.ndl.go.jp/pid/802718/1/140)</sub>

このページは20件、11欄、220セルで、名称や住所は小さな二行に詰められていることが多いです。境界は欄ごとに文字をよけるので、直線ではありません。文字を切った所や、どちらにも取れる所には印が付きます。このページでは、209か所の境界のうち192か所をプログラムが正しく切り、17か所は画像を見て動かしました。

- 欄の数は先に決めておきます。罫線の切れたページでは、全体が一欄ずれる代わりに、プログラムが止まります。
- 件数は、印刷された件数や最初の欄の地名の数など、別のものと比べます。
- 大きな文字で始まり、小さな文字が次の段やページまで続く名簿もあります。その場合は段ごとに読み、後から件に分けます。

切り分けた後は、読み取った結果が行番号ではなく画像上の位置に結びつきます。後で切り方を改善しても、読み直しは要りません。

### <a id="ja-reading"></a>5. 読み取り

まず試作で決めた方法で全体を読み、次に、うまく読めなかったセルを直します。三種類あり、直し方が違います。

- **読まれていない：** 切り出し方かエンジンを変える。
- **読めたが場所が違う：** 切り分けか、表を作るプログラムを直す。読み直しは要らない。
- **字が違う：** 鮮明な画像、別のエンジン、ほかの証拠、または画像を見る。

次に、巻、版面、欄、ページの向きごとに数えます。一か所に集まるときは、横倒しのページや、いつも飛ばされる欄など、原因は一つのことが多く、一度直せば大部分が片づきます。残りは次の順に進めます。

1. **手元の結果を使う。** 図書館の全文、別のエンジン、再掲を、位置で合わせる。
2. **画像を整える。** 横倒しを直し、地色と罫線の残りを消し、広い字間を詰め、小さな二行は分けて読む。
3. **切り出す大きさを変える。** ページ、段、セルを、答えの分かるページで試す。長い名称は段ごと、短い数字はセルごとがよいことが多い。
4. **誤り方の違うエンジンを加える。** エンジンも切り出し方も違い、それでも一致したときだけ、互いの裏づけになる。
5. **原本の別の所から取る。** 翌年の再掲、二つの累計の差、別の表。
6. **AI に画像を見せる。** 方法は下に書きます。
7. **専用の認識モデルを訓練する。** 同じ種類のセルが大量に残り、一つずつ見るには時間がかかりすぎ、確認済みの見本が数千あるときだけ引き合う。縦書きの漢数字がその例。
8. **やめる。** もう一巡しても増えないなら、判読不能とし、理由を書く。

すべてのセルに結果があるか、ない理由が書いてあれば、この段階は終わりです。

#### <a id="ja-images"></a>AI に画像を見せる

AI に画像を見せるのは、二つの場合です。版面がはっきりせず、切り分けられないまとまりと、ここまでの方法を使ってもまだ欠けている所です。

- **ひとまとまりを丸ごと渡す。** 表題、見出し、行名、合計も含めます。一つのセルや一行だけを聞くと、隣の行の数値を答えやすく、しかも気づけません。
- **手順ではなく、目標を伝える。** 画像と関係するファイルを渡し、どうなれば完了かを書きます。どこを見るか、どう切り出すか、前後のページを開くかは AI が決めます。問いそのものが間違っていれば、そう言わせます。前もって計算した切り出し位置や内部の番号は渡しません。それが誤っていると、正しく読めても表に入りません。
- **先に画像から読み、後で今ある数値と比べる。** 前の数値や不足の大きさを先に教えると、数字を合わせてしまいがちです。
- **読んだものが、表に入れ、確かめる。** 印刷された行名と見出しに従って入れます。作り直した表から欠けが消えて、初めて補えたとします。答えを出しただけでは完了ではありません。
- **そのまとまりの外にあるもので確かめる。** 前後の月や年、翌年の再掲、別の表などです。まとまりの中で合計が合っても、正しく読めた証拠には足りません。
- **同じページを、同じ種類のモデルに何度も渡さない。** 読めなければ、もっと鮮明な画像か別の証拠を探します。原本の誤りは、そのまま写して注記します。

依頼は、たとえば次のように書きます。

```text
目標：名簿の第12冊45ページ左半分で抜けている項目を補い、このページをデータの表にすべて入れる。
材料：scans/vol12/ がこの冊の画像。データの表と、表を作るプログラムは project/ にある。まず、そこの説明を読む。
印刷のとおりに写し、訂正も補完もしない。どこを見るか、どう切り出すかは任せる。
問いが間違っているとき、原本に誤りがあるときは、そう伝える。
完了：作り直した表でこのページに欠けがなく、前後の年の名簿とも比べてある。残ったものとその理由を最後に書く。
```

量がとても多いときや、安いモデルに読ませるときだけ、読み取りと組み入れを分けます。その場合は、本物の答えを一つ、データの表に入るところまで通してから、残りを出します。一回分が戻るたびに、入ったセルの数を数え、入らなかったものは理由を調べます。

### <a id="ja-tables"></a>6. 表作り

読み取った結果を表に入れ、「同」を展開し、単位と名称をそろえます。

- **OCR、モデル、人、古いデータのどれでも、同じプログラムを通します。** 表に入らなかったものは別に一覧にし、行方の分からないものを出しません。
- **印刷された内容は一度だけ保存し、上書きしません。** 訂正は根拠とともに別の表に書きます。
- **「同」「〃」などの省略は展開し、元の形も残します。** 欠落ページがあれば、そこで止めます。
- **零、空欄、横線、不詳、判読不能、未読**は、別々のものとして記録します。
- **結果が食い違うときは、** 位置が確かで、印刷が鮮明で、独立した証拠があり、合計とも合うものを選びます。新しいというだけでは選びません。

#### <a id="ja-names"></a>名称、地名、単位

名称の一覧を一つ作り、印刷された形をそれぞれ一つの対象に対応させます。「工場」と「工塲」、「絲」と「糸」など、本で使われた形はすべて載せます。そうしないと別の項目になります。ある種類が数年だけ一割に減ったら、歴史の変化を考える前に、形の漏れを疑います。

地名は当時の表記を残し、固定した年の行政区画を別に付けて、前後を比べられるようにします。地名だけが印刷されているときは、見出し、括弧、前後の行を先に見ます。一字違いは候補にすぎず、別の場所のことが多いです。

数値は一つの単位に換算し、元の単位と倍率を横に残します。

#### <a id="ja-nested"></a>一つの項目に数種類の内容があるとき

番号でつないだ複数の表に分けます。下の会社は、会社、役員、支店の三つになります。

![赤枠は会社の記載、青枠は役員、緑枠は三つの出張所。左端は次の会社の始まり。](../assets/example-company.png)

<sub>図：商業興信所編『日本全国諸会社役員録』第23回、商業興信所、大正4年（1915）、上編387ページ。[原本を見る](https://dl.ndl.go.jp/pid/936473/1/288)</sub>

| 表 | 一行は何か | 図の例 |
|---|---|---|
| 会社 | 一つの会社 | 合資會社大西銀行、堺市甲斐町、明治14年5月（1881）設立、資本金100,000 |
| 役員 | 一人の一つの役職 | 大西源太郎、同 → **取締役**、橫濱北仲二 |
| 支店 | 一つの店 | 北出張所、堺市神明町、主任 平井藤次郎 |

- まず、項目の始まりを見つけます。大きな文字、会社の形態（株式會社、合資會社）、創業日が目印です。
- 支店は、いま読んでいる会社に付けます。いちばん近くに印刷された名前ではありません。段やページが変わっても引き継ぎます。
- 創業日も資本金も役員もない「会社」は、前の会社から切れた支店のことが多いので、すべて書き出して見ます。

#### <a id="ja-relations"></a>関係の一覧

一行が一つの関係で、両端を書きます。印刷された名称、印刷された地名、対応させた店です。略した書き方は、位置から元に戻します。

![1は加島銀行東京支店の取組先で、赤枠が店の名称。2は地方別の部分。青枠は両方に印刷された三つの関係。](../assets/example-exchange.png)

<sub>図：東京銀行集会所編『内外為替取組便覧』東京銀行集会所、明治39年（1906）、[銀行別之部67ページ](https://dl.ndl.go.jp/pid/800689/1/40)（1）、[地方別之部6ページ](https://dl.ndl.go.jp/pid/800689/1/49)（2）。</sub>

図の1は加島銀行東京支店の取組先の一覧で、「自行」は加島銀行です。「同」は位置によって変わります。「大阪自行本店」の左の「同同南支店」では、初めの「同」が大阪、次の「同」が自行です。

図の2は地方別で、各行の上の端が現地の店、下の端が東京での取組先です。これは本の[凡例](https://dl.ndl.go.jp/pid/800689/1/2)に書かれています。ここの「自行」は同じ行の上の端にある銀行を指すので、青枠の「自行支店」は加島銀行東京支店です。茨木、池田、尼崎の出張店はどちらの図にもあり、同じ関係が両端から一度ずつ印刷されたものです。互いの裏づけになり、ネットワークでは一件と数えます。

- 候補がいくつか残れば、すべて書きます。支店だけが印刷されているとき、本店に置き換えません。
- 一覧にないことは、関係がなかったことを意味しません。先に、その本がどの地域を収めているかを見ます。

#### <a id="ja-events"></a>告示と報告

文章の史料では、一つの主体に起きた一つの出来事を一行に書き、原文を付けます。目次や見出しは最初の一件しか書かないことが多いので、次の段や次のページまで、本文を最後まで読みます。

![右は告示第2615号の冒頭、左は次の段。赤枠は電信事務を始める五つの郵便局、青枠は告示第2616号で廃止される三つの電信取扱所。](../assets/example-gazette.png)

<sub>図：『官報』第2631号、昭和10年（1935）10月8日、223ページ、逓信省告示第2615号・第2616号。[原本を見る](https://dl.ndl.go.jp/pid/2959110/1/2)</sub>

告示第2615号は右から左の段へ続き、五つの郵便局が10月11日から電信事務を始めます（赤枠）。国立国会図書館のサイトにあるこの号の目次には、そのうち内牧郵便局しか書かれていません。目次だけを見ると、四局を落とします。

次の第2616号では、溝口、下滝、仁豊野の電信取扱所が10月10日限りで廃止され、同じ名前の郵便局が引き継ぎます（青枠）。この三か所は新しく始まったのではなく、扱う所が変わっただけです。前の告示だけを読むと、ここを間違えます。

- 公布日と施行日、計画と決定と実施を分けます。
- 当時の言い方で語を探し、正誤表は一件ずつ反映します。

### <a id="ja-checks"></a>7. 検証

史料が与えてくれる手がかりは何でも使います。

| 範囲 | 照合 | 見つかるもの |
|---|---|---|
| 一つの表 | 行、列、総計。単価や比率 | 誤読、列の入れ違い、行の抜け |
| 前後の時期 | 累計は減らない。年初＋増−減＝年末。翌年に再掲された前年の数値 | 行のずれ、累計を単月と取り違え、一期の抜け |
| 名簿の中 | 印刷された件数、目次の順序、本に注記された支店数 | 抜け、親の取り違え |
| 前後の名簿 | 前後にあって、間にない | 読み落とした項目 |
| 二つの史料 | 両方向。史料にあってデータにない、データにあって史料にない | 抜け、余分、同名の混同 |
| 一つの出来事の二つの記録 | 開設と廃止、改称と承継、両端から印刷された関係 | 欠けた片方、日付の誤り |
| 外部の統計 | データができた後で比べる | 先に見るべき所 |

**差の大きさが原因を教えます。** ちょうど一行分なら、その行の抜けか重複。十倍、百倍なら単位。隣り合う二行で正負が逆なら、ずれ。毎年同じ差なら、差が始まった年だけを調べます。

**まず、どの数値が誤っているかを確かめ、根拠があるときだけ直します。** 合計が合わないとき、項目の一つが誤っていることも、合計そのものが誤植のこともあります。

下の図は1928年の各港から關東州への輸出額で、どの号も1月からの累計です。この表は表紙の月より一か月遅れで、7月号には1～6月が載っています。1～6月の表（2）では、各港の和は 38,022,204 ですが、印刷された合計は 49,732,204 で、11,710,000 の差があります。図の2だけでは決められないので、根拠はこの列の外で探します。

![続く三号の同じ貿易表の關東州の列と、商品別の表。赤枠は誤植の神戸 1,307,582、青枠は前後の号の神戸、緑枠は二つの表で一致する合計 49,732,204。](../assets/example-trade.png)

<sub>図：大蔵省編『外国貿易月表』（図書館の書名は『日本外国貿易月表』）大蔵省、昭和3年（1928）、[6月号104ページ](https://dl.ndl.go.jp/pid/1143009/1/54)（1）、[7月号104ページ](https://dl.ndl.go.jp/pid/1143018/1/56)（2）、[8月号104ページ](https://dl.ndl.go.jp/pid/1143027/1/54)（3）、[7月号101ページ](https://dl.ndl.go.jp/pid/1143018/1/54)（4）。</sub>

- **合計は正しい。** 同じ号にある商品別の表（4）でも、關東州への輸出総額は 49,732,204 です。
- **誤りは神戸にある。** 累計は減らないはずです。神戸は1～5月ですでに 9,789,606（1）、1～7月は 15,813,010（3）なのに、間の1～6月は 1,307,582 としか印刷されていません。ほかの港はどこも減っていません。
- **正しくは 13,017,582。** ほかの港の和は 36,714,622（38,022,204 から 1,307,582 を引いた数）で、合計からこれを引くと、この数値になります。印刷された 1,307,582 より「1」が一つ多いだけで、前後の号の間にも収まります。

つまり、印刷のときに「1」が一つ抜けたのです。印刷された数値は残し、訂正を別に記します。

**どの行も整って見えても、所属を取り違えていることがあります。** 下の名鑑は支店を府県別に並べ、銀行名は最初の支店の横にだけ印刷しています。大和田銀行は大阪に二つの支店があり（2）、二つ目の福島支店には銀行名がありません。次の高岡銀行に付けてしまいやすく、それでもどの行も整って見えます。

![名鑑の三か所。赤枠はどれも大和田銀行。1：福井県の支店の一覧にある注記。2：大阪の二支店。二つ目には銀行名がない。3：石川の一支店。](../assets/example-owada.png)

<sub>図：大蔵省銀行局編『銀行総覧』第32回、国光印刷、大正15年（1926）、[181ページ](https://dl.ndl.go.jp/pid/986296/1/100)（1）、[277ページ](https://dl.ndl.go.jp/pid/986296/1/148)（2）、[176ページ](https://dl.ndl.go.jp/pid/986296/1/98)（3）。</sub>

この本には、確かめられる記載がほかにあります。大和田銀行の本店は福井県にあり、福井県の支店の一覧では、最後の行に「管外支店三（大阪二、石川一）」とあります（1）。県外の支店は三つで、大阪に二つ、石川に一つという意味です。大阪（2）と石川（3）の一覧と比べれば、福島支店もこの銀行のものと分かります。

**正しく写した数値でも、そのままでは使えないことがあります。** 下は続く二年の統計年鑑で、赤枠が群馬、青枠が比較のための埼玉です。群馬の1922年の工場総数（2）は4,478で、1921年（1）とまったく同じです。理由は表の下の注（3）にあります。＊の付いた数は大正10年（1921）のもので、しかも職工五人未満の工場を一部含みます。

![続く二年の工場表。赤枠は群馬、青枠は埼玉。1：1921年。2：1922年。群馬に＊がある。3：表の下の注。4：1922年の表の右ページ。職工数別。](../assets/example-yearbook.png)

<sub>図：内閣統計局編『日本帝国統計年鑑』東京統計協会、[第42回120ページ](https://dl.ndl.go.jp/pid/974431/1/77)（1）、[第43回120〜121ページ](https://dl.ndl.go.jp/pid/974432/1/77)（2〜4）。</sub>

1922年の数は、右ページ（4）から計算できます。右ページは五人以上の工場を職工数で分けています。県名はなく、左ページの番号だけがあり、群馬は11、埼玉は12です。

- **群馬：** 484 + 339 + 155 + 154 + 47 + 11 + 3 = 1,193。左ページの4,478とは違います。
- **埼玉：** 777 + 486 + 69 + 41 + 38 + 10 + 2 = 1,423。左ページの総数と同じで、この計算が正しいと分かります。

そこで、群馬の1922年には1,193を使います。二つの年は収録の範囲も違います。埼玉も3,031から1,423に変わっていて、工場が半分に減ったと読んではいけません。

どの差にも、最後は結論を付けます。訂正した、原本どおり、定義が違う、未解決、のどれかです。データの表を直接直すのではなく、誤りの出た段階を直し、前の版とセルごとに比べます。誤りの出ていないページもいくつか選び、画像と照らし合わせます。どの検証にもかからない誤りは、こうしないと見つかりません。

#### <a id="ja-audit"></a>すでにあるデータを調べる

古いデータやほかの人のデータ、合計の合わない OCR 結果を渡されたときは、ここから始めます。

まず、行数、零、空欄、重複した番号の数を控えます。後の点検が、よい部分だけを見ることを防げます。次に、時期の順に並べ、次の形がないかを見ます。

| 見えるもの | たいていの原因 |
|---|---|
| 一年の中で増える一方 | 累計を単月と取り違えた |
| 同じ時期に、二つの名称の数値がまったく同じ | 一つの項目を二つの名前で書いた |
| 単価がふだんと十倍以上違う | 単位を換算していない、または列が入れ替わった |
| 多くの系列が同じ年に始まる、または途切れる | その年に見出しが変わり、つながっていない |
| 隣り合う二か月で、一方が多く一方が少ない | 累計の一つを読み違えた |

その後、二種類の標本を分けて取ります。疑わしいページからは誤りの種類が、無作為に選んだページ全体からは残りの数が分かります。作った人だけで検収せず、別の人、別の会話、または別のプログラムで確かめます。

### <a id="ja-linking"></a>8. 接続

各年、各書に出てくる同じ会社、同じ人、同じ場所をつなぎ、一つの番号を付けます。

- **同じ名称でも同じ対象とは限らず、改称しても別の対象とは限りません。** 名称、住所、責任者、創業日、所属を合わせて判断し、二つの年の候補を全部同時に比べます。
- まず同じ史料の各年をつなぎ、次に別の史料とつなぎます。一件ずつより、つながった列のほうが根拠が多くなります。
- 二つの候補が同じくらいなら、つながずに一覧にします。
- 「名簿に出なくなった」は「廃業」ではありません。収録の基準を下回っただけかもしれません。
- 日付のある出来事から各年の状態を計算できます。その年に印刷されたものか、推定かを書き分けます。

たとえば、次の二つの告示です。丹波市郵便局は郵便物の集配、電信、電話の事務を1925年11月20日限りでやめ、天理教本部前郵便局が引き継ぎます（1）。21日から、二つの局はどちらも改称します（2）。

![二つの告示。1：第1730号。赤枠は事務をやめる丹波市郵便局、青枠は引き継ぐ天理教本部前郵便局。2：第1731号。二つの局の元の名称と新しい名称。](../assets/example-rename.png)

<sub>図：『官報』第3971号、大正14年（1925）11月18日、逓信省告示第1730号（1）、第1731号（2）、[435ページ](https://dl.ndl.go.jp/pid/2956121/1/3)、[436ページ](https://dl.ndl.go.jp/pid/2956121/1/4)。</sub>

| 11月20日まで | 11月21日から | つなぎ方 |
|---|---|---|
| 丹波市郵便局 | 丹波市本町郵便局 | 同じ局が改称した。電信は扱わなくなった |
| 天理教本部前郵便局 | 丹波市郵便局 | 同じ局が改称した。電信を引き継いだ |

「丹波市郵便局」という名称は前にも後にもありますが、指しているのは二つの別の局です。名称だけでつなぐと、一つの局になってしまいます。

### <a id="ja-delivery"></a>9. 納品

作業に加わっていない人でも、そのまま使えるものを渡します。

- **研究用の表：** 一行が一つの観察単位。名称、単位、番号がそろい、そのまま結合や集計ができます。
- **原本どおりの表：** 原本の欄と順序のまま。旧字、「同」、誤植も残し、照らし合わせに使います。
- **出典：** どの行にも巻とページ。画像が公開されていればリンクも付きます。
- **訂正の一覧：** どのセルを、何から何に、どの根拠で直したか。
- **欠落と推定の一覧：** ないもの、読めないもの、推定したもの。推定は原本どおりの表には入れず、一度に除けます。
- **データの説明書：** まず何があり、どの表を開けばよいか。次に史料、単位、範囲、作り方、確認したこと、残る問題。数値は手で写さず、プログラムでデータの表から取ります。

研究用の表の数行です。

| 年 | 府県 | 工場数 | 出典 | 説明 |
|---|---|---:|---|---|
| 1921 | 群馬 | 4,478 | 年鑑第42回、120ページ | 五人未満の工場を一部含む |
| 1921 | 埼玉 | 3,031 | 年鑑第42回、120ページ | 五人未満の工場を一部含む |
| 1922 | 群馬 | 1,193 | 年鑑第43回、121ページ | 五人以上。120ページの4,478は1921年の数。121ページの各組の和を使う |
| 1922 | 埼玉 | 1,423 | 年鑑第43回、120ページ | 五人以上 |

訂正の一覧の一行です。

| 出典 | 位置 | 印刷 | 採用 | 根拠 |
|---|---|---:|---:|---|
| 外国貿易月表 1928年7月号、104ページ | 1～6月累計、輸出、神戸、關東州 | 1,307,582 | 13,017,582 | 神戸は1～5月ですでに 9,789,606 で、累計は減らないはず。101ページの商品別の表から合計は正しいと分かる。合計からほかの港を引くと、採用した数値になる |

最後に、設計で書いた条件に戻ります。すべて満たしていれば完了です。小さな作業なら、表一つと短い説明で足ります。

<sub>図はいずれも国立国会図書館デジタルコレクションの公開資料です。一部を切り出し、色の線、枠、番号を加えました。</sub>

## <a id="ja-files"></a>スキルの中身

全体の方法は [SKILL.md](../skills/historical-source-extraction/SKILL.md) にあります。次の説明は、AI がその段階で必要になったときだけ読みます。

| 段階 | 説明 | 内容 |
|---|---|---|
| 2、4、5 | [ruled-tables](../skills/historical-source-extraction/references/ruled-tables.md) | ページの分類。罫線のある表とない名簿の切り分け。OCR が落とした文字の発見 |
| 3 | [ndl](../skills/historical-source-extraction/references/ndl.md) | 国立国会図書館の画像と全文：入手と使い方 |
| 5 | [reading](../skills/historical-source-extraction/references/reading.md) | OCR で足りないときの進め方。モデルに画像を見せる方法。エンジンの選び方 |
| 6 | [position-integrity](../skills/historical-source-extraction/references/position-integrity.md) | ずれ、重複、抜けの原因と見つけ方 |
| 6 | [text-sources](../skills/historical-source-extraction/references/text-sources.md) | 告示や報告から出来事を取り出す |
| 6、8 | [linking-sources](../skills/historical-source-extraction/references/linking-sources.md) | 会社、関係の一覧、地名。年や史料をまたぐ接続 |
| 7 | [verification](../skills/historical-source-extraction/references/verification.md) | さまざまな確かめ方。差から原因を探す方法。検収 |
| 9 | [deliverables](../skills/historical-source-extraction/references/deliverables.md) | データの表と説明書の設計 |

プログラムも付いていますが、使わなくても動きます。

| 段階 | プログラム | 用途 |
|---|---|---|
| 3 | `ndl_harvest.py` | 国立国会図書館の全文の検索とダウンロード |
| 3 | `read_preflight.py` | 文字の高さを測り、画像の鮮明さを判定 |
| 4 | `grid_cut.py`、`column_cut.py` | 罫線に沿った表の切り分け。罫線のない縦書き名簿の切り分け |
| 5 | `ink_ledger.py` | OCR が落とした文字の発見 |
| 5 | `ndlocr_blocks.py`、`ndlocr_batch.py` | 自分のパソコンで NDLOCR-Lite を使って読む |
| 5 | `paddle_vl.py` | PaddleOCR のオンラインサービスで読む。画像は Baidu のサーバーに送られる |
| 7 | `deliverable_audit.py` | データの表の点検と、前の版との比較 |

史料の一覧、読み取り結果、名称対照、データ説明書の[空のひな形](../skills/historical-source-extraction/assets/)もあります。

スキルの本文は英語ですが、日本語で指示できます。プログラムには Python 3.9 以降が必要で、OCR エンジンは別に入れます。国立国会図書館からのダウンロードは、同館の[利用条件](https://lab.ndl.go.jp/service/tsugidigi/)に従ってください。

## ライセンスと引用

[MIT ライセンス](../LICENSE)です。著作権表示を残せば、自由に利用・改変できます。

```text
Zhu, Hao (朱浩). Research skills: Historical source extraction, version 0.2.1. MIT License. https://github.com/zhuhao1231/research-skills
```

</details>
