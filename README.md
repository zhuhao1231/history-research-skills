<p align="center">
  <a href="README.md"><img src="assets/lang-en-on.svg" width="104" height="34" alt="English (this page)"></a>
  <a href="README.zh-CN.md"><img src="assets/lang-zh-off.svg" width="104" height="34" alt="中文"></a>
  <a href="README.ja.md"><img src="assets/lang-ja-off.svg" width="104" height="34" alt="日本語"></a>
</p>

# Historical source extraction

Turns printed sources on modern Japan and China into data you can use directly, with every figure and event traced to its page.

It covers a whole data project: setting the aim and the completion criteria, listing what the source holds, cutting the pages, reading them, dealing with what OCR cannot read, cross-checking, linking years and books, and delivering the data with a note.

It is an agent skill, for Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and other tools that support skills.

```bash
npx skills add zhuhao1231/history-research-skills
```

[What it can do](#what-it-can-do) · [Overall design](#overall-design) · [Step by step](#step-by-step) · [What you get](#what-you-get) · [What is in the skill](#what-is-in-the-skill) · [Usage](#usage) · [Install](#install)

## What it can do

Whether it fits depends on how the source is printed, not on its subject:

| Form of the source | What it becomes | Main difficulty |
|---|---|---|
| Statistical tables: yearbooks, monthly returns, surveys | Values by period, place and item | Dropped cells, shifted rows, changing units and coverage, misprints |
| Directories: offices, firms, people, products | One row per entry, linkable over years | Dense vertical text, no lines between entries, 同 (ditto) everywhere |
| Nested entries: one body with its staff, branches and plants | Several tables joined by a number | Branches are easily taken for independent bodies |
| Lists of relations: correspondents, agencies, holdings, affiliation | One row per relation with both ends, ready for network analysis | Short forms and omissions; the same relation printed from both ends |
| Notices, reports, minutes | One row per event: date, party, place, content, wording | Several events in one text; publication date is not date of effect |
| Existing OCR output or data | Data that have been checked and corrected | Nobody knows where the errors are, or how many |

Use it for a whole project or for one step, such as cutting pages or finding the errors in a dataset.

## Overall design

Most errors are not misread characters. They are values put in the wrong place, entered twice, or never entered. So the design starts from two questions: **what should be there, and where does each value belong.** Reading comes after that.

![Three kinds of error. Misread: a character or digit is wrong. Missing: a row was never entered. Misplaced: a number sits in another row and the sum still agrees.](assets/errors-en.svg)

| Step | Work | Done when |
|---|---|---|
| 1. Design | What the data are for, what one row is, which fields, which volumes | An empty finished table exists and the completion criteria are written down |
| 2. Inventory | What each page is, where each table starts and ends, how many entries to expect | Every page is accounted for, including missing, repeated and advertising pages |
| 3. Trial | One page of each layout, from scan to finished table, read in several ways | The way of reading is chosen on results |
| 4. Layout | Cut into rows, columns and entries; record each cell's position on the image | Every entry has a place |
| 5. Reading | OCR first, then what is missing or doubtful | Every cell has a reading or a reason why not |
| 6. Assembly | One program places all readings, resolves ditto marks, unifies units and names | Every reading is used or listed as unplaced |
| 7. Cross-checks | Within the page, across periods, across sources | Every difference is corrected, explained, or confirmed as printed |
| 8. Linking | The same party over years and books | Links rest on more than the name; open cases are listed |
| 9. Delivery | Tables, sources, corrections, gaps, data note | Someone outside the project can use it |

**Organise by layout, not by book.** Volumes printed the same way share one method, and differences between editions are only settings. Deliver one group completely before starting the next.

**Fix the completion criteria at the start.** Four are usually enough:

1. All expected pages and entries are present.
2. Every value has its source.
3. Every difference from a printed total is explained.
4. Nothing that was right in the last version has been broken.

Do not add to them on the way. Errors found later are corrected in a new edition and do not reopen the project.

## Step by step

Each picture is one instance. The method is not limited to that kind of source.

### Inventory

- The list comes from the book, not from what has been read. If every volume lacks the same page, comparing volumes will not show it.
- With many pages, a program sorts them by layout and page number, and a person or model looks only at the exceptions. A break in the page numbers means a missing page, an inserted sheet, or a new part.
- Copy the explanatory notes: units, coverage, threshold for inclusion, survey date. They often change between editions.
- Note what the book can prove about itself: totals, running numbers, reprinted figures, the order of the contents list.

### Cutting and positioning

Cut first, read second. This separates "is something printed here" from "what does it say".

Tables with printed lines are cut along them. In a vertical directory without lines, the boundaries have to pass around the characters:

![Left: a page of a vertical directory. Right: the page cut into cells. Red lines separate 20 entries, blue lines separate 11 fields, and entry 4 is in yellow.](assets/example-factory.png)

<sub>Source: 農商務省商工局工務課 (ed.), <i>工場通覧</i> [Survey of Factories], as of the end of December 1909, 日本工業協会, p. 199. [View the original](https://dl.ndl.go.jp/pid/802718/1/140)</sub>

This page has 20 entries, 11 fields and 220 cells. Nothing is printed between the entries, and names and addresses are often squeezed into two small lines. Each boundary bends separately in each field, so it is not straight. The program marks the places where a character is still cut or could belong to either side. Here it placed 192 of 209 boundary segments correctly by itself, and 17 were moved after looking at the image.

Readings are attached to a position on the image, not to a row number. When the cutting is improved later, old readings are carried over by position and nothing has to be read again.

### When OCR is not enough

First sort the failures, because each kind has its own remedy:

- **Not read:** another crop or another engine.
- **Read but put in the wrong place:** repair the layout or the assembly. No new reading is needed.
- **Characters wrong:** a sharper scan, another engine, other evidence, or the image.

Then count them by volume, layout, field and page direction. A cluster usually has one cause, such as pages lying sideways or a field that is always skipped, and one repair clears most of it. The rest is handled in this order:

1. **Use the readings you already have:** the library's text, other engines, reprints, matched by position.
2. **Prepare the image.** Turn sideways pages, remove background and remains of lines, close wide gaps between characters, read small double lines separately.
3. **Change the size of the crop.** Try page, band and cell on pages with known answers. Long names often read better in a band, short numbers in a cell.
4. **Add an engine that fails differently.** Agreement counts only when both the engine and the crop differ.
5. **Take the figure from elsewhere in the book:** next year's reprint, the difference of two running totals, another table.
6. **Train a recogniser for one kind of cell.** This pays only for many similar cells and several thousand checked samples, for example Chinese numerals.
7. **Look at the image.**
8. **Stop** when another round brings nothing new. Record the cell as unreadable, with the reason.

### Giving images to AI

Current models can find a page, crop it and use the context. So give them the problem and the material, not a procedure.

- **Send only what needs looking at.** Group the cells that the steps above left open by page and layout, so that one image answers several questions.
- **Try a few first,** one per layout and one of them difficult, all the way into the finished table. Then send the rest.
- **Work in batches, side by side.** Size them by number of images. Tasks that do not depend on each other run at the same time, each with its own file.
- **Have a whole block copied,** with headings, row labels and total. A question about one cell easily gets the row next to it.
- **Do not show the expected total or earlier readings.** A reader who sees them makes the numbers fit.
- **Let a program take the answers in,** by position, beside the other readings. A gap is closed when it is gone from the rebuilt table.
- **Sample pages without any doubtful cell.** It is the only way to learn whether the quiet parts are right.

### Assembly

- All readings enter the same way, whether from OCR, a model, a person or older data.
- 同, 〃 and 自行 are resolved and also kept as printed. They are not carried past a missing page.
- Zero, blank, dash, "not known", unreadable and not yet read are six different things.
- What is printed is stored once and never overwritten. Corrections go into a list of their own, with the evidence.

An entry that holds several kinds of content becomes several tables joined by a number. Here one firm gives three: the firm, its officers, its offices.

![Red frame: the firm itself. Blue frame: its officers. Green frame: its three sub-branches. At the far left the next firm begins.](assets/example-company.png)

<sub>Source: 商業興信所 (ed.), <i>日本全国諸会社役員録</i> [Directory of Company Officers in Japan], No. 23, 商業興信所, 1915, part 1, p. 387. [View the original](https://dl.ndl.go.jp/pid/936473/1/288)</sub>

| Table | One row is | From the picture |
|---|---|---|
| Firms | One firm | 合資會社大西銀行, 堺市甲斐町, founded May 1881 (明治14), capital 100,000 |
| Officers | One position of one person | 大西源太郎, 同 → **取締役**, 橫濱北仲二 |
| Offices | One office | 北出張所, 堺市神明町, in charge: 平井藤次郎 |

### Cross-checks

Use whatever the source offers:

| Where | Check | Finds |
|---|---|---|
| Within a table | Row, column and grand totals; unit prices and ratios | Misreadings, swapped columns, missing rows |
| Between periods | Running totals must not fall; start + openings − closings = end; last year's figure reprinted next year | Shifted rows, running totals taken as monthly, a missing year |
| Within a directory | Printed number of entries, order of the contents list, number of branches given at the head office | Missed entries, wrong parents |
| Between directories | Present before and after, absent in between | Entries not read |
| Two sources | Both directions: in the source but not the data, in the data but not the source | Omissions, false entries, namesakes merged |
| Two records of one event | Opening and closing, renaming and succession, relations printed from both ends | The missing half, wrong dates |
| Outside statistics | Compared after the data are built | Where to look first |

**The size of a difference hints at its cause.** Equal to one row: that row is missing or doubled. Ten or a hundred times: the unit. Two neighbouring rows with opposite signs: a shift. The same difference every year: look only at the year it began.

**Correct only with two pieces of evidence.** Below, one column adds up to 11,710,000 less than its printed total, and the row total is off by the same amount. Both point to the cell in the red frame: 1,307,582 should be 13,017,582, one digit was lost in printing. The printed figure is kept and the correction recorded beside it.

![A trade table by port and region. Red frame: the misprinted 1,307,582. Blue frame: the printed column total, 49,732,204.](assets/example-trade.png)

<sub>Source: 大蔵省 (ed.), <i>外国貿易月表</i> [Monthly Return of the Foreign Trade of Japan], July 1928, 大蔵省, p. 104, trade of each port with China, January to June. [View the original](https://dl.ndl.go.jp/pid/1143018/1/56)</sub>

**A sum that agrees does not prove that all is well.** The directory below prints three branches of one bank on different pages, and the second carries no bank name. Given to the next bank, every row would still look complete. But the head office notes 管外支店三（大阪二、石川一）, three branches elsewhere, two in Osaka and one in Ishikawa, and the comparison shows the error.

![Three details from a directory. 1: the note under the head office. 2: two branches in Osaka, the second without a bank name. 3: one branch in Ishikawa.](assets/example-owada.png)

<sub>Source: 大蔵省銀行局 (ed.), <i>銀行総覧</i> [Directory of Banks], No. 32, 国光印刷, 1926, [p. 181](https://dl.ndl.go.jp/pid/986296/1/100) (1), [p. 277](https://dl.ndl.go.jp/pid/986296/1/148) (2), [p. 176](https://dl.ndl.go.jp/pid/986296/1/98) (3).</sub>

Data can also pass every check and still be unfit for use as they stand. If one year's figure is identical to the year before while related figures have moved, the compilers may have carried the old one over. It is kept as printed, with a warning in the note.

### Texts

One row is one thing that happened to one party. Contents lists and headlines often name only the first item, so read to the end of the text, into the next column or page.

![Right: the start of a notice. Left: the next column. Red frames: five post offices that begin telegraph service. Blue frame: three telegraph stations closed the same day by another notice.](assets/example-gazette.png)

<sub>Source: <i>官報</i> [Official Gazette], No. 2631, 8 October 1935, p. 223, Ministry of Communications notices 2615 and 2616. [View the original](https://dl.ndl.go.jp/pid/2959110/1/2)</sub>

The contents list names one office, the text has five. The next notice shows that three of them only took over an existing telegraph station. Reading the contents alone misses four, and reading the first notice alone counts three new places too many.

- Tell apart publication and effect, and plan, decision and execution.
- Search with the words of the time, and apply the errata one by one.
- Give each row the wording that supports it.

### Linking

- **The same name is not the same party, and a new name is not a new party.** Weigh name, address, person in charge, founding date and parent together, and compare all candidates of both years at once.
- Link the years of one series first, then different books. A whole chain carries more evidence than one entry.
- If two candidates are about equally good, leave the link open and list it.
- "No longer listed" is not "closed". It may only have fallen below the threshold.
- From dated events, the state in each year can be computed. Mark what was printed for that year and what was inferred.
- Keep place names as printed, and add the unit in one fixed year for comparison over time.

A list of relations needs both ends. Below, 自行 is the bank at the head of the list itself, and 同 stands sometimes for the place, sometimes for the bank. The three relations in blue frames are printed again from the other end. The two confirm each other, and for a network they count once.

![1: the correspondents of one bank branch, whose name is in the red frame. 2: the part ordered by place. Blue frames: three relations that are printed in both.](assets/example-exchange.png)

<sub>Source: 東京銀行集会所 (ed.), <i>内外為替取組便覧</i> [Handbook of Domestic and Foreign Exchange Relations], 東京銀行集会所, 1906, [part by bank, p. 67](https://dl.ndl.go.jp/pid/800689/1/40) (1), [part by place, p. 6](https://dl.ndl.go.jp/pid/800689/1/49) (2).</sub>

<sub>All pictures are details from openly available items in the National Diet Library Digital Collections, Japan. Coloured lines, frames and numbers were added.</sub>

## What you get

- **Tables for research:** one row per observation, with unified names, units and numbers, ready to merge and count.
- **Tables as printed:** the book's own columns and order, with old character forms, ditto marks and misprints kept.
- **Sources:** volume and page for every row, with a link where the image is online.
- **Corrections:** which cell, what is printed, what is used instead, and why.
- **Gaps and estimates:** what is missing, unreadable or estimated. Estimates can be removed in one step.
- **A data note:** source, units, coverage, method, checks, and known problems.

A small job needs less: one table and a few lines are enough.

## What is in the skill

The general method is in [SKILL.md](skills/historical-source-extraction/SKILL.md). The guides are read only when needed:

| Guide | Content |
|---|---|
| [ruled-tables](skills/historical-source-extraction/references/ruled-tables.md) | Sorting pages; cutting tables with lines and directories without them; finding ink that OCR skipped |
| [reading](skills/historical-source-extraction/references/reading.md) | What to do when OCR is not enough; giving images to models; choosing engines |
| [position-integrity](skills/historical-source-extraction/references/position-integrity.md) | Causes of shifted, doubled and missing values, and how to find them |
| [verification](skills/historical-source-extraction/references/verification.md) | Cross-checks; from a difference to its cause; accepting a finished table |
| [linking-sources](skills/historical-source-extraction/references/linking-sources.md) | Linking over years and sources; firms, networks, places |
| [text-sources](skills/historical-source-extraction/references/text-sources.md) | Events from notices and reports |
| [ndl](skills/historical-source-extraction/references/ndl.md) | Images, text and coordinates from Japan's National Diet Library |
| [deliverables](skills/historical-source-extraction/references/deliverables.md) | Designing the finished tables and the data note |

| Program | Use |
|---|---|
| `column_cut.py`, `grid_cut.py` | Cut vertical directories without lines; cut tables along printed lines |
| `read_preflight.py`, `ink_ledger.py` | Judge whether a scan is sharp enough; find text that OCR skipped |
| `ndlocr_blocks.py`, `ndlocr_batch.py` | Read with NDLOCR-Lite on your own computer |
| `paddle_vl.py` | Read with the hosted PaddleOCR service |
| `ndl_harvest.py` | Download text and coordinates from the National Diet Library |
| `pdf_extract.py`, `pdf_render.py` | Export the scans inside a PDF; render a page or part of one |
| `deliverable_audit.py` | Check a finished table and compare it with the last version |

There are also [blank templates](skills/historical-source-extraction/assets/) for the inventory, the readings, the list of names and the data note.

The skill is written in English, and you can use it in any language. The programs need Python 3.9 or later, and the skill also works without them. OCR engines are installed separately.

## Usage

After installing, give your agent the scans and say what you need:

| Task | What to say |
|---|---|
| Design a project | I want to build a prefecture panel from these yearbooks. Look at a few pages first, then propose an overall design and completion criteria. |
| Extract tables | Extract the tables on pages 30 to 45, and list what should be there first. |
| Cut a directory | Cut these vertical pages into entries, and give the position of every cell on the scan. |
| Fill OCR gaps | This OCR output lacks many rows. Find out why first, then fill them. |
| Events | From these notices, list every opening and closing, one event per row, with the wording and the page. |
| Find errors | The totals in this table do not add up. Find out where it goes wrong. |
| Link years | Link the same firms across these directories, and give the evidence for each change of name or merger. |
| Accept a dataset | Check this dataset for missing pages, duplicates and shifted values. |

## Install

**Any supported tool.** Run this line and choose where to install it. It needs Node.js.

```bash
npx skills add zhuhao1231/history-research-skills
```

**Claude Code plugin.**

```bash
claude plugin marketplace add zhuhao1231/history-research-skills
claude plugin install historical-source-extraction@history-research-skills
```

**Claude app or claude.ai.** Download [historical-source-extraction.zip](download/historical-source-extraction.zip). Turn on code execution in the settings, open **Plugins**, choose **Add**, then **Upload plugin**. If the sidebar shows **Customize** instead, go to **Skills**, click **+**, and upload it there.

**By hand.** Copy the folder [skills/historical-source-extraction](skills/historical-source-extraction/) into the skills folder of your tool.

## Before you use it

- It is for printed sources. Handwriting is outside its scope, and a clean modern page only needs ordinary OCR.
- The skill reduces errors but does not remove them. Check any figure or quotation you use in a paper against the page.
- The hosted PaddleOCR service sends your images to Baidu. For downloads from the National Diet Library, follow its [conditions of use](https://lab.ndl.go.jp/service/tsugidigi/).

## Licence and citation

[MIT](LICENSE). You may use and change it if you keep the copyright notice.

```text
Zhu, Hao (朱浩). History research skills, version 0.1.0. MIT License. https://github.com/zhuhao1231/history-research-skills
```
