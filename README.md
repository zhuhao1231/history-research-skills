<details name="lang" open>
<summary>English</summary>

<p align="center" id="en">
  <a href="#user-content-en"><img src="assets/lang-en-on.svg" width="104" height="34" alt="English (this page)"></a>
  <a href="#user-content-zh"><img src="assets/lang-zh-off.svg" width="104" height="34" alt="中文"></a>
  <a href="#user-content-ja"><img src="assets/lang-ja-off.svg" width="104" height="34" alt="日本語"></a>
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

For pages 120 to 129 of one statistical yearbook, the list looks like this:

| Table | Title | Years | Pages | Rows expected |
|---|---|---|---|---|
| 99 | 工場数、馬力数、従業者（府県別）: factories, horsepower, workers by prefecture | 1921 | 120–121 | 47 prefectures, total |
| 100 | 各種工業戸数: establishments by industry | 1907–1921 | 122 | 15 years |
| 101 | 各種工業平均一日従業者: average daily workers by industry | 1907–1921 | 123–124 | 15 years |
| 102 | 各種工業生産高: output by industry | 1907–1921 | 125–126 | 15 years |
| 103 | 各種工業戸数（府県別）: establishments by industry and prefecture | 1921 | 127–129 | 47 prefectures, total |

With this list, a missing year or prefecture shows at once. Tables 100 and 103 have almost the same title, but one runs by year and the other by prefecture, so the title alone would mix them up. In a table that covers two pages, the left and right halves also have to be matched row by row.

<sub>Based on 内閣統計局 (ed.), <i>日本帝国統計年鑑</i> [Statistical Yearbook of the Empire of Japan], No. 42, 東京統計協会. [View the original](https://dl.ndl.go.jp/pid/974431/1/77)</sub>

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

A task can be written like this:

```text
Read the directory on this page and write it to answers/vol12_p045.csv.
Image: scans/vol12/p045.jpg, left page only.
Vertical text, right to left. One entry per column, 11 fields from top to bottom.
Copy every column from the right frame to the left frame, with the printed heading of each field.
同 stays 同. Write [blank] for a blank, [dash] for a printed dash, [?] for an unreadable character.
Where a character is unclear, give the best reading and put others in the column "alternatives".
Do not correct or complete anything. At the end, note anything unusual about the page.
```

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

**Data can pass every check and still be unfit for use as they stand.** Below are the yearbooks of two successive years. For 群馬 (Gunma), 神奈川 (Kanagawa) and 福井 (Fukui), the number of factories in 1922 (2) is exactly that of 1921 (1), and the prefectures still add up to the printed total. The note under the table (3) gives the reason: figures marked ＊ are those of 大正十年, 1921.

The figures for 1922 are on the right-hand page of the same table, grouped by number of workers (4). The groups for Gunma add up to 1,193, not 4,478. When every marked prefecture is replaced by the sum of its groups, the national total falls from 55,455 to 50,395, which is exactly the total of the groups on the right-hand page.

![Factory tables of two successive years. 1: 1921. 2: 1922, with three prefectures in red frames identical to 1921. 3: the note under the table. 4: the right-hand page of the 1922 table, grouped by number of workers, with the same three prefectures in green frames.](assets/example-yearbook.png)

<sub>Source: 内閣統計局 (ed.), <i>日本帝国統計年鑑</i> [Statistical Yearbook of the Empire of Japan], 東京統計協会, [No. 42, p. 120](https://dl.ndl.go.jp/pid/974431/1/77) (1), [No. 43, pp. 120–121](https://dl.ndl.go.jp/pid/974432/1/77) (2 to 4).</sub>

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

Three examples, all from notices in the Official Gazette (官報):

| In the source | How to link |
|---|---|
| Mie Prefecture had two post offices named 上野, one in Iga and one in Kawage District. The second was renamed 伊勢上野 in 1924 | One name, two offices |
| In November 1925 the office 丹波市 in Nara Prefecture stopped its telegraph service. The nearby office 天理教本部前 took it over, and was renamed 丹波市 the next day | The name stays, the office is another one |
| One notice of 7 December 1905 renamed 330 city offices | The names change, the offices stay |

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

A few rows of a table for research:

| Year | Prefecture | Factories | Source | Note |
|---|---|---:|---|---|
| 1921 | 群馬 | 4,478 | Yearbook No. 42, p. 120 | |
| 1922 | 群馬 | 1,193 | Yearbook No. 43, p. 121 | The 4,478 printed on p. 120 is the figure for 1921. This is the sum of the groups on p. 121 |
| 1922 | 埼玉 | 1,423 | Yearbook No. 43, p. 120 | |

One row of the list of corrections:

| Source | Cell | Printed | Used | Evidence |
|---|---|---:|---:|---|
| 外国貿易月表, July 1928, p. 104 | Exports, 神戸, 関東州 | 1,307,582 | 13,017,582 | Row total and column total are both 11,710,000 short |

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

The simplest way is to run this line and choose Codex, Claude Code or another tool. It needs Node.js.

```bash
npx skills add zhuhao1231/history-research-skills
```

### Codex

Use the line above, or install it as a plugin:

```bash
codex plugin marketplace add zhuhao1231/history-research-skills
codex plugin add historical-source-extraction@history-research-skills
```

Or ask inside Codex:

```text
$skill-installer install https://github.com/zhuhao1231/history-research-skills/tree/main/skills/historical-source-extraction
```

Then just say what you need. To call it by name, type `$` and choose historical-source-extraction. If it does not appear, restart Codex.

### Claude Code

Use the line above, or install it as a plugin:

```bash
claude plugin marketplace add zhuhao1231/history-research-skills
claude plugin install historical-source-extraction@history-research-skills
```

Then just say what you need. To call it by name, type `/` and choose historical-source-extraction.

### Claude app and claude.ai

Download [historical-source-extraction.zip](download/historical-source-extraction.zip). Turn on code execution in the settings, open **Plugins**, choose **Add**, then **Upload plugin**. If the sidebar shows **Customize** instead, go to **Skills**, click **+**, and upload it there.

### By hand

Copy the whole folder [skills/historical-source-extraction](skills/historical-source-extraction/) to one of these places:

| Tool | For all projects | For one project |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

## Before you use it

- It is for printed sources. Handwriting is outside its scope, and a clean modern page only needs ordinary OCR.
- The skill reduces errors but does not remove them. Check any figure or quotation you use in a paper against the page.
- The hosted PaddleOCR service sends your images to Baidu. For downloads from the National Diet Library, follow its [conditions of use](https://lab.ndl.go.jp/service/tsugidigi/).

## Licence and citation

[MIT](LICENSE). You may use and change it if you keep the copyright notice.

```text
Zhu, Hao (朱浩). History research skills, version 0.1.0. MIT License. https://github.com/zhuhao1231/history-research-skills
```

</details>

<details name="lang">
<summary>中文</summary>

<p align="center" id="zh">
  <a href="#user-content-en"><img src="assets/lang-en-off.svg" width="104" height="34" alt="English"></a>
  <a href="#user-content-zh"><img src="assets/lang-zh-on.svg" width="104" height="34" alt="中文（当前页面）"></a>
  <a href="#user-content-ja"><img src="assets/lang-ja-off.svg" width="104" height="34" alt="日本語"></a>
</p>

# 史料提取

把近代中日的印刷史料整理成可以直接用的数据，每个数字、每件事都能查回原书的哪一页。

它覆盖一个数据项目的全过程：定目标和结项标准，清点原书，切割版面，识读，处理 OCR 读不好的部分，交叉检验，把各年、各书连起来，最后交出数据和说明。

这是一个 AI 技能（Agent Skill），Claude Code、Codex、Cursor、Gemini CLI、GitHub Copilot 等支持技能的工具都能装。

```bash
npx skills add zhuhao1231/history-research-skills
```

[能做什么](#能做什么) · [整体设计](#整体设计) · [分步说明](#分步说明) · [最后得到什么](#最后得到什么) · [技能里的文件](#技能里的文件) · [用法](#用法) · [安装](#安装)

## 能做什么

能不能用，看的是史料的印刷形式，不看题目。下面几种形式都可以：

| 史料的形式 | 整理成什么 | 主要的难处 |
|---|---|---|
| 统计表：年鉴、月报、调查表 | 按时间、地区、项目排列的数值 | 漏格、串行、单位和范围变动、原书印错 |
| 名录：机构、企业、人物、物产 | 一个条目一行，可以逐年连接 | 竖排密集，条目之间没有印线，满页是「同」 |
| 层级条目：一个主体下面列着人员、分支、设施 | 几张用编号连接的表 | 分支容易被当成独立的主体 |
| 关系清单：往来、代理、出资、隶属 | 一行一个关系，写明两端，可以作网络分析 | 简称和省略，同一个关系从两端各印一次 |
| 公告、报告、会议记录 | 一行一件事：日期、主体、地点、内容、原文 | 一篇里有几件事，发布日期不等于生效日期 |
| 已有的 OCR 文字或数据 | 检查过、改正过的数据 | 错在哪里、有多少，事先不知道 |

整个项目可以都交给它，也可以只做其中一步，比如只切割版面，或者只查一份数据的错。

## 整体设计

大部分错误不是认错字，而是数放错了位置、录了两次，或者根本没有录进来。所以整个设计先回答两个问题：**原书里应该有什么，每个数该放在哪里。** 识读排在后面。

![三类错误。认错：字或数字读错。漏录：有的行没有录进来。错位：数字放到了别的行，合计照样对得上。](assets/errors-zh.svg)

| 步骤 | 做什么 | 做到什么程度算完成 |
|---|---|---|
| 1. 设计 | 数据用来回答什么，一行代表什么，要哪些栏，用哪些册 | 有一张空的成品表，有写明的结项标准 |
| 2. 清点 | 每一页是什么，每张表从哪页到哪页，应有多少条目 | 每一页都有着落，包括缺页、重拍页、广告页 |
| 3. 试做 | 每种版式取一页，从扫描件一直做到成品，比较几种读法 | 按结果选定读法 |
| 4. 切割定位 | 切出行、列、条目，记下每格在图上的位置 | 每个条目都有位置 |
| 5. 识读 | 先用 OCR，再处理没读到和读不准的部分 | 每格都有读数，或者写明为什么没有 |
| 6. 入表 | 用同一个程序放置所有读数，展开「同」，统一单位和名称 | 每个读数都用上了，或者列入未放置清单 |
| 7. 交叉检验 | 在页内、前后期、不同史料之间互相核对 | 每处差异都已改正、作出解释，或确认是原书所印 |
| 8. 连接 | 连接各年、各书里的同一个对象 | 连接的依据不只有名称，拿不准的列出来 |
| 9. 交付 | 成品表、出处、更正、缺漏、数据说明 | 没参加项目的人也能直接使用 |

**按版式组织，不按书组织。** 印法相同的册子用同一套方法，版次之间的差别只是设置不同。先把一组完整做到交付，再做下一组。

**结项标准开工时就定好，一般四条就够：**

1. 应有的页和条目都在。
2. 每个数都有出处。
3. 同印刷合计的每处差异都有解释。
4. 和上一版相比，原来对的没有改坏。

中途不加码。结项以后发现的错误，用勘误改正，不把整个项目推倒重来。

## 分步说明

每一步的图是一个实例，方法不限于图里的那种史料。

### 清点

- 清单从原书来，不从已经读到的内容来。如果每一册都漏了同一页，逐册比较是看不出来的。
- 页数多时，由程序按版面和页码给每一页分类，人或模型只看例外。页码断开的地方，就是缺页、插页，或者另起一部分。
- 抄下凡例：单位、收录范围、收录门槛、调查日期。这些常常随版次改变。
- 记下原书能自己证明什么：合计、编号、重印的数、目录的次序。

例如一册统计年鉴的第 120 到 129 页，清单是这样：

| 表号 | 表题 | 年份 | 页 | 应有的行 |
|---|---|---|---|---|
| 99 | 工場数、馬力数、従業者（府県別） | 1921 | 120–121 | 47 个府县、总计 |
| 100 | 各種工業戸数 | 1907–1921 | 122 | 15 年 |
| 101 | 各種工業平均一日従業者 | 1907–1921 | 123–124 | 15 年 |
| 102 | 各種工業生産高 | 1907–1921 | 125–126 | 15 年 |
| 103 | 各種工業戸数（府県別） | 1921 | 127–129 | 47 个府县、总计 |

有了它，读完一对就知道少了哪一年、哪个县。第 100 表和第 103 表的题名几乎相同，一张按年，一张按府县，只看题名会混在一起。跨页的表，左右两页还要按行对齐。

<sub>表：据内閣統計局編《日本帝国統計年鑑》第 42 回，東京統計協会。[查看原书](https://dl.ndl.go.jp/pid/974431/1/77)</sub>

### 切割和定位

先切割版面，再识读。这样「这里有没有字」和「这个字是什么」就分开了。

有印线的表沿线切开。没有印线的竖排名录，要让界线避开字走：

![左为一页竖排名录，右为切割结果。红线分开 20 个条目，蓝线分开 11 个栏目，黄色是第 4 个条目。](assets/example-factory.png)

<sub>图：農商務省商工局工務課編《工場通覧》（明治 42 年 12 月末现在），日本工業協会，第 199 页。[查看原书](https://dl.ndl.go.jp/pid/802718/1/140)</sub>

这一页有 20 个条目、11 栏、220 格，条目之间没有印线，名称和地址又常挤成两行小字。界线在各栏里分别避开字，所以不是直线。切到字的地方、两边都说得通的地方，程序会标出来。这一页 209 段列界中，程序直接切对 192 段，另外 17 段看图后移动。

每个读数都记在图上的位置，不记在行号上。以后改进切割，原来的读数可以按位置接上，不用重读。

### OCR 不够的时候

先把没读好的格分成三类，因为处理办法不同：

- **没读到：** 换裁图或换引擎。
- **读到了但放错地方：** 改切割或入表，不用重读。
- **字读错了：** 换清楚的扫描件、换引擎、找旁证，或者看图。

再按册、版式、栏目、页面方向各数一遍。集中在一处的，往往是同一个原因，比如页面横躺、某一栏总被跳过，改一处就能好一大片。剩下的按这个次序处理：

1. **用已有的读数。** 馆方的全文、别的引擎、重印的版本，按位置对上。
2. **把图处理好。** 转正横躺的页，去掉底色和线头，并拢拉开的字距，把两行小字分开读。
3. **换裁图的大小。** 整页、横带、单格都在已知答案的页上试。长名称往往整条带读更好，短数字往往单格读更好。
4. **加一个犯错方式不同的引擎。** 两个引擎不同、裁图也不同，结果又一致，才算互相印证。
5. **从原书别处取数。** 次年的重印、两个累计数之差、另一张表。
6. **训练专用的识别模型。** 同一类格子很多、又有几千个核对过的样本时才值得，比如汉字数字。
7. **看图。**
8. **停。** 再做一轮也没有新结果时，记为无法辨认，写明原因。

### 让 AI 读图

现在的模型能自己找页、裁图、看上下文，所以只交代问题和材料，不规定步骤。

- **只交真正需要看的。** 前面几步解决不了的格，按页和版式归在一起，一张图回答多个问题。
- **先试几份。** 每种版式一份，其中要有难读的页，从读图一直做到成品表，再成批发出。
- **分批，并行。** 按图的数量分批，互不依赖的任务同时做，各写各的文件。
- **读完整的一块，** 连同栏头、行名和合计。只问一格，容易读成邻行。
- **不告诉它预期的合计和原来的读数。** 看得见合计，就容易凑数。
- **由程序收回。** 答案按位置入表，和别的读数放在一起比较。重建以后成品里的缺口消失了，才算补上。
- **抽查没有疑点的页。** 没有报错的地方有没有错，只有这样才知道。

一份任务可以这样写：

```text
读这一页的名录，结果写到 answers/vol12_p045.csv。
图：scans/vol12/p045.jpg，只读左页。
竖排，从右到左，一列一个条目，每个条目从上到下 11 栏。
从右边框抄到左边框，一列不漏，每栏写上原书印的栏名。
「同」照抄。空白写 [空白]，横线写 [横线]，认不出写 [?]。
拿不准的字写最可能的一个，其他可能写进「异读」栏。
不要改正，也不要补全。最后说明这一页有没有特别的地方。
```

### 入表

- 所有读数走同一个入口，不管来自 OCR、模型、人，还是旧数据。
- 「同」「〃」「自行」展开以后，原样也保留。遇到缺页就停，不接着往下推。
- 零、空白、横线、不详、无法辨认、还没有读，是六种不同的情况，分开记。
- 原书印的只存一次，不覆盖。更正另列一张表，写明依据。

一个条目里有几类内容时，拆成几张用编号连接的表。下图一家企业拆成三张：企业本身、役员、分支机构。

![红框是企业本身的记载，蓝框是役员，绿框是三个出張所。最左边是下一家企业的开头。](assets/example-company.png)

<sub>图：商業興信所編《日本全国諸会社役員録》第 23 回，商業興信所，大正 4 年（1915），上编第 387 页。[查看原书](https://dl.ndl.go.jp/pid/936473/1/288)</sub>

| 表 | 一行是什么 | 图里的例子 |
|---|---|---|
| 企业 | 一家企业 | 合資會社大西銀行，堺市甲斐町，明治 14 年 5 月（1881）设立，资本金 100,000 |
| 役员 | 一个人的一个职务 | 大西源太郎，同 → **取締役**，橫濱北仲二 |
| 分支 | 一处机构 | 北出張所，堺市神明町，主任平井藤次郎 |

### 交叉检验

史料能提供什么核对，就用什么：

| 范围 | 核对 | 能发现 |
|---|---|---|
| 一张表内 | 行合计、列合计、总计，单价和比率 | 误读、串栏、漏行 |
| 前后期 | 累计数不应下降；年初 + 增 − 减 = 年末；次年重印的上年数 | 错行、累计数当成单月、缺一期 |
| 名录内 | 印刷的条目数、目录次序、总店注明的分支数 | 漏录、归错所属 |
| 前后名录 | 前后都有，中间没有 | 漏读的条目 |
| 两种史料 | 双向查：有史料没数据的，有数据没史料的 | 漏录、误录、同名误并 |
| 同一件事的两种记载 | 开设和废止、改称和承继、从两端各印一次的关系 | 缺掉的一半，写错的日期 |
| 外部统计 | 数据做成以后再比 | 该先看哪里 |

**差异的大小能提示原因。** 正好等于一行，多半是漏了或重了这一行；差十倍、百倍，查单位；相邻两行一正一负，多半是错位；各年差一样多，只查差异开始的那一年。

**有两条证据才改。** 下图一栏各行相加，比印刷的通计少 11,710,000，行合计也差同样多。两个合计都指向红框那一格：1,307,582 应是 13,017,582，原书少印了一位。原书的数照录，更正另记。

![一张按港口和地区排列的贸易表。红框是印错的 1,307,582，蓝框是这一栏的通计 49,732,204。](assets/example-trade.png)

<sub>图：大蔵省編《外国貿易月表》昭和 3 年 7 月（1928），大蔵省，第 104 页「対支貿易額港別表」（1 至 6 月累计）。[查看原书](https://dl.ndl.go.jp/pid/1143018/1/56)</sub>

**合计对得上，不等于没有错。** 下图的名录把一家银行在外地的三家支店印在不同的页上，其中第二家没有印银行名。如果归到后一家银行，每一行仍然完整。但总店那里注明「管外支店三（大阪二、石川一）」，一对就能发现。

![名录的三处局部。一：总店下的注记。二：大阪的两家支店，第二家没有印银行名。三：石川的一家支店。](assets/example-owada.png)

<sub>图：大蔵省銀行局編《銀行総覧》第 32 回，国光印刷，大正 15 年（1926），[第 181 页](https://dl.ndl.go.jp/pid/986296/1/100)（一）、[第 277 页](https://dl.ndl.go.jp/pid/986296/1/148)（二）、[第 176 页](https://dl.ndl.go.jp/pid/986296/1/98)（三）。</sub>

**核对全部通过，数据也可能不能直接用。** 下图是相邻两年的统计年鉴。群馬、神奈川、福井三县 1922 年的工场数（2）和 1921 年（1）一模一样，各县相加也等于印刷的总计。表下的注（3）写明了原因：标＊的是大正 10 年（1921）的数。

1922 年自己的数在同一张表的右页。那里按职工人数分组（4），群馬各组相加是 1,193，不是 4,478。把标＊各县的数都换成各组之和，全国总计从 55,455 变成 50,395，正好等于右页各组的总计。

![相邻两年的工场表。1：1921 年。2：1922 年，红框的三县和 1921 年相同。3：表下的注。4：1922 年表的右页，按职工人数分组，绿框是同样三县。](assets/example-yearbook.png)

<sub>图：内閣統計局編《日本帝国統計年鑑》，東京統計協会，[第 42 回第 120 页](https://dl.ndl.go.jp/pid/974431/1/77)（1），[第 43 回第 120 至 121 页](https://dl.ndl.go.jp/pid/974432/1/77)（2 至 4）。</sub>

### 文字史料

一行是一个主体的一件事。目次和标题常常只写第一项，所以要读到正文结束，包括下一栏、下一页。

![右为一则告示的开头，左为下一栏。红框是开始办理电信的五个邮局，蓝框是另一则告示里同日废止的三个电信所。](assets/example-gazette.png)

<sub>图：《官報》第 2631 号，昭和 10 年（1935）10 月 8 日，第 223 页，逓信省告示第 2615 号、第 2616 号。[查看原书](https://dl.ndl.go.jp/pid/2959110/1/2)</sub>

目次里只有一个局，正文却有五个。再和下一则告示对照，其中三个只是原有的电信所改由邮局承接。只读目次会漏四个，只读第一则会多算三个新地点。

- 分清发布日期和生效日期，计划、决定和实行。
- 用当时的说法找词，正误表逐条改。
- 每一行附上原文。

### 连接

- **同名不等于同一个，改名也不等于新的一个。** 名称、地址、负责人、创办日期、所属放在一起权衡，同时比较两年的全部候选。
- 先连同一种书的各年，再连不同的书。整条线索比单个条目可靠。
- 两个候选差不多时不连，列出来。
- 「名录里不再出现」不等于「停业」，可能只是低于收录门槛。
- 有日期的事件可以推算出每年的状态，并注明哪些是当年所印，哪些是推算。
- 地名保留当时的写法，另接到固定年份的行政区划，方便前后比较。

三个例子，都见于《官報》的告示：

| 史料里的情况 | 怎样连接 |
|---|---|
| 三重县有两个上野邮局，一个在伊贺，一个在河芸郡，后者 1924 年改称伊勢上野 | 名称相同，是两个局 |
| 1925 年 11 月，奈良县丹波市局停办电信，由附近的天理教本部前局接办，次日这个局改称丹波市 | 名称没有变，已经换了一个局 |
| 1905 年 12 月 7 日的一则告示，同时改了 330 个市内局的名称 | 名称变了，还是原来的局 |

关系清单要写明两端。下图里「自行」是名单最上面的银行自己，「同」有时代表地名，有时代表银行。蓝框的三笔从另一端又印了一次，两处互相印证，作网络分析时只算一笔。

![图 1 是一家银行支店的往来名单，红框是这家店的名称。图 2 按地方排列。蓝框是两处都印了的三笔往来。](assets/example-exchange.png)

<sub>图：東京銀行集会所編《内外為替取組便覧》，東京銀行集会所，明治 39 年（1906），[银行别之部第 67 页](https://dl.ndl.go.jp/pid/800689/1/40)（1）、[地方别之部第 6 页](https://dl.ndl.go.jp/pid/800689/1/49)（2）。</sub>

<sub>以上各图均取自日本国立国会图书馆数字馆藏（国立国会図書館デジタルコレクション）的公开资料，为局部截取，彩色线框和序号是后加的。</sub>

## 最后得到什么

- **研究用表：** 一行一个观察单位，名称、单位、编号都已统一，可以直接合并和统计。
- **原书表：** 照原书的栏目和次序抄录，旧字、「同」、印错的数都保留。
- **出处：** 每一行都有册和页；有网上影像的，附上链接。
- **更正清单：** 改了哪一格，原来印什么，现在用什么，依据是什么。
- **缺漏和推定清单：** 哪些没有，哪些看不清，哪些是推定的。推定的可以一次剔除。
- **数据说明：** 史料、单位、范围、做法、检查过什么、还有什么问题。

研究用表的几行：

| 年 | 府县 | 工场数 | 出处 | 说明 |
|---|---|---:|---|---|
| 1921 | 群馬 | 4,478 | 年鉴第 42 回，120 页 | |
| 1922 | 群馬 | 1,193 | 年鉴第 43 回，121 页 | 120 页印的 4,478 是 1921 年的数，这里用 121 页各组之和 |
| 1922 | 埼玉 | 1,423 | 年鉴第 43 回，120 页 | |

更正清单的一行：

| 出处 | 位置 | 原书印的 | 改用 | 依据 |
|---|---|---:|---:|---|
| 外国貿易月表 1928 年 7 月，104 页 | 輸出，神戸，関東州 | 1,307,582 | 13,017,582 | 行合计、列合计都少 11,710,000 |

小任务不需要这么多，一张表加几句说明就够。

## 技能里的文件

总的做法写在 [SKILL.md](skills/historical-source-extraction/SKILL.md)。专题说明遇到相应的情况才读：

| 文件 | 内容 |
|---|---|
| [ruled-tables](skills/historical-source-extraction/references/ruled-tables.md) | 给页面分类；切割有印线的表和没有印线的名录；找出 OCR 漏掉的墨迹 |
| [reading](skills/historical-source-extraction/references/reading.md) | OCR 不够时怎么办；怎样让模型读图；引擎的选择 |
| [position-integrity](skills/historical-source-extraction/references/position-integrity.md) | 错位、重复、漏录的原因和发现办法 |
| [verification](skills/historical-source-extraction/references/verification.md) | 交叉检验；怎样从差异找原因；验收成品 |
| [linking-sources](skills/historical-source-extraction/references/linking-sources.md) | 跨年和跨史料的连接；企业、网络、地名 |
| [text-sources](skills/historical-source-extraction/references/text-sources.md) | 从公告和报告整理事件 |
| [ndl](skills/historical-source-extraction/references/ndl.md) | 日本国会图书馆的图像、文字和坐标 |
| [deliverables](skills/historical-source-extraction/references/deliverables.md) | 成品表和数据说明的设计 |

| 程序 | 用途 |
|---|---|
| `column_cut.py`、`grid_cut.py` | 切割没有印线的竖排名录；沿印线切割表格 |
| `read_preflight.py`、`ink_ledger.py` | 判断扫描件够不够清楚；找出 OCR 漏读的文字 |
| `ndlocr_blocks.py`、`ndlocr_batch.py` | 在自己的电脑上用 NDLOCR-Lite 识读 |
| `paddle_vl.py` | 用 PaddleOCR 在线服务识读 |
| `ndl_harvest.py` | 下载日本国会图书馆的全文和坐标 |
| `pdf_extract.py`、`pdf_render.py` | 导出 PDF 里的原图；渲染一页或局部 |
| `deliverable_audit.py` | 检查成品表，并和上一版比较 |

另有史料清单、读数、名称对照、数据说明四份[空白模板](skills/historical-source-extraction/assets/)。

技能的内容用英文写，用中文提问即可。程序需要 Python 3.9 以上，不用程序也可以工作。OCR 引擎要另外安装。

## 用法

装好后，把扫描件交给 AI，说明要做什么：

| 想做的事 | 可以这样说 |
|---|---|
| 从头设计 | 我想用这套年鉴做一份府县面板，先看几页，提出整体设计和结项标准。 |
| 提取表格 | 提取第 30 到 45 页的表，先列出应该有哪些内容。 |
| 切割名录 | 把这几页竖排名录按条目切开，标出每格在原图上的位置。 |
| 补 OCR 的缺口 | 这份 OCR 结果缺了很多行，先分清是什么原因，再补。 |
| 整理事件 | 从这些公告里整理开设和废止，一件事一行，附原文和页码。 |
| 查错 | 这张表的合计对不上，找出错在哪里。 |
| 连接年份 | 把这几年名录里的同一家连起来，改名和合并要写明依据。 |
| 验收 | 检查这份数据有没有漏页、重复和错位。 |

## 安装

最简单的办法是运行下面这行，按提示选择 Codex、Claude Code 或其他工具。需要 Node.js。

```bash
npx skills add zhuhao1231/history-research-skills
```

### Codex

可以用上面那行，也可以作为插件安装：

```bash
codex plugin marketplace add zhuhao1231/history-research-skills
codex plugin add historical-source-extraction@history-research-skills
```

或者在 Codex 里直接说：

```text
$skill-installer 安装 https://github.com/zhuhao1231/history-research-skills/tree/main/skills/historical-source-extraction
```

装好以后，说明要做什么就行。想指定用它，输入 `$`，再选 historical-source-extraction。没有出现时，重新启动 Codex。

### Claude Code

可以用上面那行，也可以作为插件安装：

```bash
claude plugin marketplace add zhuhao1231/history-research-skills
claude plugin install historical-source-extraction@history-research-skills
```

装好以后，说明要做什么就行。想指定用它，输入 `/`，再选 historical-source-extraction。

### Claude 应用和 claude.ai

下载 [historical-source-extraction.zip](download/historical-source-extraction.zip)。先在设置里打开代码执行，再进入 **Plugins**，点 **Add**，选 **Upload plugin**。如果侧栏显示的是 **Customize**，就进入 **Skills**，点 **+** 上传。

### 手动安装

把 [skills/historical-source-extraction](skills/historical-source-extraction/) 整个文件夹复制到下面的位置：

| 工具 | 所有项目都能用 | 只在一个项目里用 |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

## 使用前请注意

- 适合印刷的史料。手写和草书不在范围内；清楚的现代印刷品，直接用 OCR 就可以。
- 它能减少错误，但不能保证没有错。写进论文的数字和引文，请对照原页核对。
- 使用 PaddleOCR 在线服务时，图片会传到百度的服务器。从日本国会图书馆下载，请遵守该馆的[使用条件](https://lab.ndl.go.jp/service/tsugidigi/)。

## 许可和引用

采用 [MIT 许可](LICENSE)，可以自由使用和修改，但要保留版权声明。

```text
Zhu, Hao (朱浩). History research skills, version 0.1.0. MIT License. https://github.com/zhuhao1231/history-research-skills
```

</details>

<details name="lang">
<summary>日本語</summary>

<p align="center" id="ja">
  <a href="#user-content-en"><img src="assets/lang-en-off.svg" width="104" height="34" alt="English"></a>
  <a href="#user-content-zh"><img src="assets/lang-zh-off.svg" width="104" height="34" alt="中文"></a>
  <a href="#user-content-ja"><img src="assets/lang-ja-on.svg" width="104" height="34" alt="日本語（表示中）"></a>
</p>

# 史料データ抽出

近代日本と中国の印刷史料を、そのまま使えるデータにします。どの数値も、どの出来事も、原本の何ページにあるかをたどれます。

データ作成の全過程を扱います。目的と完了条件を決め、原本の内容を一覧にし、紙面を切り分け、読み取り、OCR で読めない部分を補い、照合し、年や史料をまたいでつなぎ、データと説明書にまとめます。

AI エージェント用のスキル（Agent Skill）で、Claude Code、Codex、Cursor、Gemini CLI、GitHub Copilot など、スキルに対応するツールで動きます。

```bash
npx skills add zhuhao1231/history-research-skills
```

[できること](#できること) · [全体の設計](#全体の設計) · [各段階の説明](#各段階の説明) · [できあがるもの](#できあがるもの) · [スキルの中身](#スキルの中身) · [使い方](#使い方) · [インストール](#インストール)

## できること

使えるかどうかは、主題ではなく史料の印刷の形で決まります。

| 史料の形 | どんなデータになるか | 主な難しさ |
|---|---|---|
| 統計表：年鑑、月報、調査表 | 時期、地域、項目ごとの数値 | セルの抜け、行のずれ、単位や範囲の変化、誤植 |
| 名簿：機関、会社、人物、物産 | 一件一行。年をまたいでつなげる | 縦書きで詰まり、件の間に罫線がなく、「同」が多い |
| 入れ子の項目：本体の下に人員、支店、施設 | 番号でつないだ複数の表 | 支店が独立の会社に見えやすい |
| 関係の一覧：取引先、代理、出資、所属 | 一関係一行。両端を書き、ネットワーク分析に使える | 略記と省略。同じ関係が両端から二度印刷される |
| 告示、報告、議事録 | 一件一行。日付、主体、場所、内容、原文 | 一つの文に数件ある。公布日と施行日が違う |
| すでにある OCR 結果やデータ | 点検して直したデータ | どこがどれだけ誤っているか分からない |

全体を任せることも、紙面の切り分けや誤り探しなど、一段階だけ使うこともできます。

## 全体の設計

誤りの多くは字の読み違いではありません。数値を別の場所に入れた、二度入れた、入れ忘れた、というものです。そこで、まず二つの問いに答えます。**原本に何があるはずか。それぞれの数値はどこに入るか。** 読み取りはその後です。

![三種類の誤り。読み違い：文字や数字の誤読。入力漏れ：入力されていない行がある。ずれ：数値が別の行に入っても合計は合う。](assets/errors-ja.svg)

| 段階 | 作業 | 完了の目安 |
|---|---|---|
| 1. 設計 | 何に使うデータか、一行は何か、どの項目、どの巻を使うか | 空の完成表があり、完了条件が書いてある |
| 2. 一覧作り | 各ページの種類、各表の最初と最後のページ、あるはずの件数 | 欠落、重複撮影、広告も含め、全ページの扱いが決まっている |
| 3. 試作 | 版面ごとに一ページを、画像から完成表まで通し、読み方を比べる | 結果を見て読み方を決めた |
| 4. 切り分け | 行、列、項目に切り、各セルの画像上の位置を記録する | すべての項目に位置がある |
| 5. 読み取り | まず OCR、次に読めていない所と疑わしい所 | 全セルに読みがあるか、ない理由が書いてある |
| 6. 表への組み入れ | 一つのプログラムで全部の読みを置き、「同」を展開し、単位と名称をそろえる | すべての読みが使われたか、未配置の一覧にある |
| 7. 照合 | ページ内、前後の時期、別の史料と比べる | どの差も、直したか、説明がつくか、原本どおりと確かめた |
| 8. 接続 | 年や史料をまたいで同じ対象をつなぐ | 名称以外の根拠がある。決められないものは一覧にした |
| 9. 納品 | 完成表、出典、訂正、欠落、説明書 | 作業に加わっていない人がそのまま使える |

**本ごとではなく、版面ごとに組み立てます。** 刷り方が同じ巻には同じ方法を使い、版による違いは設定で吸収します。一組を納品まで仕上げてから、次の組に進みます。

**完了条件は始める前に決めます。** たいてい四つで足ります。

1. あるはずのページと項目がすべてある。
2. どの数値にも出典がある。
3. 印刷された合計との差は、すべて説明がつく。
4. 前の版で正しかった所を壊していない。

途中で条件を増やしません。後で見つかった誤りは訂正版で直し、作業全体をやり直しません。

## 各段階の説明

図はどれも一例です。方法は、その種類の史料に限りません。

### 一覧作り

- 一覧は原本から作ります。読めたものから作ってはいけません。どの巻でも同じページが抜けていると、巻どうしを比べても気づけません。
- ページが多いときは、プログラムが版面とページ番号で分類し、人やモデルは例外だけを見ます。番号が途切れる所は、欠落、挿入、または新しい部の始まりです。
- 凡例を写します。単位、範囲、収録の基準、調査日は、版によってよく変わります。
- 原本が自分で証明できるものを控えます。合計、通し番号、再掲の数値、目次の順序などです。

たとえば、ある統計年鑑の120〜129ページの一覧は次のようになります。

| 表番号 | 表題 | 年 | ページ | あるはずの行 |
|---|---|---|---|---|
| 99 | 工場数、馬力数、従業者（府県別） | 1921 | 120–121 | 47府県、総計 |
| 100 | 各種工業戸数 | 1907–1921 | 122 | 15年分 |
| 101 | 各種工業平均一日従業者 | 1907–1921 | 123–124 | 15年分 |
| 102 | 各種工業生産高 | 1907–1921 | 125–126 | 15年分 |
| 103 | 各種工業戸数（府県別） | 1921 | 127–129 | 47府県、総計 |

これがあれば、どの年、どの県が抜けたかがすぐ分かります。第100表と第103表は表題がほとんど同じですが、一方は年別、もう一方は府県別で、表題だけでは混ざってしまいます。二ページにわたる表は、左右を行ごとに合わせます。

<sub>表：内閣統計局編『日本帝国統計年鑑』第42回、東京統計協会による。[原本を見る](https://dl.ndl.go.jp/pid/974431/1/77)</sub>

### 切り分けと位置決め

先に切り、後で読みます。「ここに字があるか」と「その字は何か」を分けるためです。

罫線のある表は罫線で切ります。罫線のない縦書きの名簿では、境界が文字をよけて通るようにします。

![左は縦書きの名簿の一ページ、右は切り分けの結果。赤線が20件、青線が11欄を分ける。黄色は4番目の項目。](assets/example-factory.png)

<sub>図：農商務省商工局工務課編『工場通覧』明治42年12月末日現在、日本工業協会、199ページ。[原本を見る](https://dl.ndl.go.jp/pid/802718/1/140)</sub>

このページは20件、11欄、220セルです。件の間に罫線はなく、名称や住所は小さな二行に詰められています。境界は欄ごとに文字をよけるので、直線ではありません。文字を切った所や、どちらにも取れる所には印が付きます。このページでは、209か所の境界のうち192か所をプログラムが正しく切り、17か所は画像を見て動かしました。

読みは行番号ではなく、画像上の位置に結びつけます。後で切り方を改善しても、前の読みを位置で引き継げるので、読み直しは要りません。

### OCR で足りないとき

まず、読めていないセルを三つに分けます。直し方が違うからです。

- **読まれていない：** 切り出し方かエンジンを変える。
- **読めたが場所が違う：** 切り分けか組み入れを直す。読み直しは要らない。
- **字が違う：** 鮮明な画像、別のエンジン、ほかの証拠、または画像を見る。

次に、巻、版面、欄、ページの向きごとに数えます。一か所に集まるときは、横倒しのページや、いつも飛ばされる欄など、原因は一つのことが多く、一度直せば大部分が片づきます。残りは次の順に進めます。

1. **手元の読みを使う。** 図書館の全文、別のエンジン、再掲を、位置で合わせる。
2. **画像を整える。** 横倒しを直し、地色と罫線の残りを消し、広い字間を詰め、小さな二行は分けて読む。
3. **切り出す大きさを変える。** ページ、段、セルを、答えの分かるページで試す。長い名称は段ごと、短い数字はセルごとがよいことが多い。
4. **誤り方の違うエンジンを加える。** エンジンも切り出し方も違い、それでも一致したときだけ、互いの裏づけになる。
5. **原本の別の所から取る。** 翌年の再掲、二つの累計の差、別の表。
6. **専用の認識モデルを訓練する。** 同じ種類のセルが多く、確認済みの見本が数千あるときだけ引き合う。漢数字がその例。
7. **画像を見る。**
8. **やめる。** もう一巡しても増えないなら、判読不能とし、理由を書く。

### AI に画像を読ませる

今のモデルは、自分でページを探し、切り出し、前後を見て判断できます。渡すのは問題と材料で、手順は決めません。

- **見る必要のあるものだけ渡す。** 上の段階で残ったセルを、ページと版面ごとにまとめ、一枚で複数の問いに答えさせる。
- **先に数件試す。** 版面ごとに一件、難しいページも入れて、完成表まで通してから残りを出す。
- **小分けにして並行する。** 画像の枚数で分け、互いに関係のない作業は同時に進め、結果は別々のファイルに書く。
- **ひとまとまりを写させる。** 見出し、行名、合計も含める。一セルだけ聞くと、隣の行を読みやすい。
- **期待する合計や前の読みは見せない。** 見えると数字を合わせてしまう。
- **受け取りはプログラムで行う。** 位置で表に入れ、ほかの読みと比べる。作り直した表から欠けが消えて、初めて補えたとする。
- **疑わしい所のないページも抜き取る。** 問題の出ていない所が正しいかは、これでしか分からない。

依頼は、たとえば次のように書きます。

```text
このページの名簿を読み、結果を answers/vol12_p045.csv に書いてください。
画像：scans/vol12/p045.jpg、左ページだけ。
縦書き、右から左。一列が一件で、上から下へ11欄あります。
右の枠から左の枠まで、すべての列を写し、各欄に印刷された欄名を付けてください。
「同」はそのまま写します。空欄は [空欄]、横線は [横線]、読めない字は [?] とします。
迷う字は最もありそうな読みを書き、ほかの候補は「異読」欄に書いてください。
直したり補ったりしないでください。最後に、このページで気づいたことを書いてください。
```

### 表への組み入れ

- OCR、モデル、人、古いデータのどれでも、読みは同じ入口から入れます。
- 「同」「〃」「自行」は展開し、元の形も残します。欠落ページがあれば、そこで止めます。
- 零、空欄、横線、不詳、判読不能、未読は、別々のものとして記録します。
- 印刷された内容は一度だけ保存し、上書きしません。訂正は根拠とともに別の表に書きます。

一つの項目に数種類の内容があるときは、番号でつないだ複数の表に分けます。下の会社は、会社、役員、支店の三つになります。

![赤枠は会社の記載、青枠は役員、緑枠は三つの出張所。左端は次の会社の始まり。](assets/example-company.png)

<sub>図：商業興信所編『日本全国諸会社役員録』第23回、商業興信所、大正4年（1915）、上編387ページ。[原本を見る](https://dl.ndl.go.jp/pid/936473/1/288)</sub>

| 表 | 一行は何か | 図の例 |
|---|---|---|
| 会社 | 一つの会社 | 合資會社大西銀行、堺市甲斐町、明治14年5月（1881）設立、資本金100,000 |
| 役員 | 一人の一つの役職 | 大西源太郎、同 → **取締役**、橫濱北仲二 |
| 支店 | 一つの店 | 北出張所、堺市神明町、主任 平井藤次郎 |

### 照合

史料が与えてくれる手がかりは何でも使います。

| 範囲 | 照合 | 見つかるもの |
|---|---|---|
| 一つの表 | 行、列、総計。単価や比率 | 誤読、列の入れ違い、行の抜け |
| 前後の時期 | 累計は減らない。年初＋増−減＝年末。翌年に再掲された前年の数値 | 行のずれ、累計を単月と取り違え、一期の抜け |
| 名簿の中 | 印刷された件数、目次の順序、本店に注記された支店数 | 抜け、親の取り違え |
| 前後の名簿 | 前後にあって、間にない | 読み落とした項目 |
| 二つの史料 | 両方向。史料にあってデータにない、データにあって史料にない | 抜け、余分、同名の混同 |
| 一つの出来事の二つの記録 | 開設と廃止、改称と承継、両端から印刷された関係 | 欠けた片方、日付の誤り |
| 外部の統計 | データができた後で比べる | 先に見るべき所 |

**差の大きさが原因を教えます。** ちょうど一行分なら、その行の抜けか重複。十倍、百倍なら単位。隣り合う二行で正負が逆なら、ずれ。毎年同じ差なら、差が始まった年だけを調べます。

**直すのは、根拠が二つあるときだけです。** 下の表では、一つの列の和が印刷された通計より 11,710,000 少なく、行の合計も同じだけ違います。どちらも赤枠のセルを指しています。1,307,582 は 13,017,582 の誤植で、一桁落ちています。印刷された数値は残し、訂正を別に記します。

![港と地域別の貿易表。赤枠は誤植の 1,307,582、青枠はその列の通計 49,732,204。](assets/example-trade.png)

<sub>図：大蔵省編『外国貿易月表』昭和3年7月（1928）、大蔵省、104ページ「対支貿易額港別表」（1～6月累計）。[原本を見る](https://dl.ndl.go.jp/pid/1143018/1/56)</sub>

**合計が合っても、誤りがないとは言えません。** 下の名鑑では、一つの銀行の三支店が別々のページにあり、二つ目には銀行名がありません。次の銀行に付けても、どの行も整って見えます。しかし本店の所に「管外支店三（大阪二、石川一）」とあり、比べれば分かります。

![名鑑の三か所。1：本店の注記。2：大阪の二支店。二つ目には銀行名がない。3：石川の一支店。](assets/example-owada.png)

<sub>図：大蔵省銀行局編『銀行総覧』第32回、国光印刷、大正15年（1926）、[181ページ](https://dl.ndl.go.jp/pid/986296/1/100)（1）、[277ページ](https://dl.ndl.go.jp/pid/986296/1/148)（2）、[176ページ](https://dl.ndl.go.jp/pid/986296/1/98)（3）。</sub>

**照合をすべて通っても、そのままでは使えないことがあります。** 下は続く二年の統計年鑑です。群馬、神奈川、福井の1922年の工場数（2）は1921年（1）とまったく同じで、それでも各県の和は印刷された総計と合います。理由は表の下の注（3）にあります。＊の付いた数は大正10年（1921）のものです。

1922年の数は、同じ表の右ページにあります。職工数で分けた工場数（4）を足すと、群馬は4,478ではなく1,193です。＊の付いた県をすべて各組の和に置き換えると、全国の総計は55,455から50,395になり、右ページの各組の総計とちょうど一致します。

![続く二年の工場表。1：1921年。2：1922年。赤枠の三県は1921年と同じ。3：表の下の注。4：1922年の表の右ページ。職工数別で、緑枠が同じ三県。](assets/example-yearbook.png)

<sub>図：内閣統計局編『日本帝国統計年鑑』東京統計協会、[第42回120ページ](https://dl.ndl.go.jp/pid/974431/1/77)（1）、[第43回120〜121ページ](https://dl.ndl.go.jp/pid/974432/1/77)（2〜4）。</sub>

### 文章の史料

一行は、一つの主体に起きた一つの出来事です。目次や見出しは最初の一件しか書かないことが多いので、次の段や次のページまで、本文を最後まで読みます。

![右は告示の冒頭、左は次の段。赤枠は電信事務を始める五つの郵便局、青枠は別の告示で同日に廃止される三つの電信取扱所。](assets/example-gazette.png)

<sub>図：『官報』第2631号、昭和10年（1935）10月8日、223ページ、逓信省告示第2615号・第2616号。[原本を見る](https://dl.ndl.go.jp/pid/2959110/1/2)</sub>

目次には一局しかありませんが、本文には五局あります。次の告示と合わせると、そのうち三局は、もとの電信取扱所を郵便局が引き継いだだけです。目次だけでは四局を落とし、最初の告示だけでは新しい場所を三つ多く数えます。

- 公布日と施行日、計画と決定と実施を分ける。
- 当時の言い方で語を探し、正誤表は一件ずつ反映する。
- どの行にも根拠になる原文を付ける。

### 接続

- **同じ名称でも同じ対象とは限らず、改称しても別の対象とは限りません。** 名称、住所、責任者、創業日、所属を合わせて判断し、二つの年の候補を全部同時に比べます。
- まず同じ史料の各年をつなぎ、次に別の史料とつなぎます。一件ずつより、つながった列のほうが根拠が多くなります。
- 二つの候補が同じくらいなら、つながずに一覧にします。
- 「名簿に出なくなった」は「廃業」ではありません。収録の基準を下回っただけかもしれません。
- 日付のある出来事から各年の状態を計算できます。その年に印刷されたものか、推定かを書き分けます。
- 地名は当時の表記を残し、固定した年の行政区画を別に付けて、前後を比べられるようにします。

三つの例です。どれも『官報』の告示によります。

| 史料の記載 | つなぎ方 |
|---|---|
| 三重県には上野郵便局が二つあり、一つは伊賀、一つは河芸郡にあった。後者は1924年に伊勢上野と改称 | 同じ名称で、二つの局 |
| 1925年11月、奈良県の丹波市局が電信をやめ、近くの天理教本部前局が引き継いだ。この局は翌日、丹波市と改称 | 名称は同じでも、別の局 |
| 1905年12月7日の一つの告示で、市内の330局が改称 | 名称は変わっても、同じ局 |

関係の一覧では両端を書きます。下の図の「自行」は一覧の先頭の銀行自身、「同」は地名のことも銀行のこともあります。青枠の三件は、もう一方の端からも印刷されています。互いの裏づけになり、ネットワークでは一件と数えます。

![1は一つの銀行支店の取組先で、赤枠が店の名称。2は地方別の部分。青枠は両方に印刷された三つの取組。](assets/example-exchange.png)

<sub>図：東京銀行集会所編『内外為替取組便覧』東京銀行集会所、明治39年（1906）、[銀行別之部67ページ](https://dl.ndl.go.jp/pid/800689/1/40)（1）、[地方別之部6ページ](https://dl.ndl.go.jp/pid/800689/1/49)（2）。</sub>

<sub>図はいずれも国立国会図書館デジタルコレクションの公開資料です。一部を切り出し、色の線、枠、番号を加えました。</sub>

## できあがるもの

- **研究用の表：** 一行が一つの観察単位。名称、単位、番号がそろい、そのまま結合や集計ができます。
- **原本どおりの表：** 原本の欄と順序のまま。旧字、「同」、誤植も残します。
- **出典：** どの行にも巻とページ。画像が公開されていればリンクも付きます。
- **訂正の一覧：** どのセルを、何から何に、どの根拠で直したか。
- **欠落と推定の一覧：** ないもの、読めないもの、推定したもの。推定は一度に除けます。
- **データの説明書：** 史料、単位、範囲、作り方、確認したこと、残る問題。

研究用の表の数行です。

| 年 | 府県 | 工場数 | 出典 | 説明 |
|---|---|---:|---|---|
| 1921 | 群馬 | 4,478 | 年鑑第42回、120ページ | |
| 1922 | 群馬 | 1,193 | 年鑑第43回、121ページ | 120ページの4,478は1921年の数。121ページの各組の和を使う |
| 1922 | 埼玉 | 1,423 | 年鑑第43回、120ページ | |

訂正の一覧の一行です。

| 出典 | 位置 | 印刷 | 採用 | 根拠 |
|---|---|---:|---:|---|
| 外国貿易月表 1928年7月、104ページ | 輸出、神戸、関東州 | 1,307,582 | 13,017,582 | 行の合計も列の合計も11,710,000少ない |

小さな作業なら、表一つと短い説明で足ります。

## スキルの中身

全体の方法は [SKILL.md](skills/historical-source-extraction/SKILL.md) にあります。次の説明は、必要なときだけ読みます。

| 説明 | 内容 |
|---|---|
| [ruled-tables](skills/historical-source-extraction/references/ruled-tables.md) | ページの分類。罫線のある表とない名簿の切り分け。OCR が落とした文字の発見 |
| [reading](skills/historical-source-extraction/references/reading.md) | OCR で足りないときの進め方。モデルに画像を読ませる方法。エンジンの選び方 |
| [position-integrity](skills/historical-source-extraction/references/position-integrity.md) | ずれ、重複、抜けの原因と見つけ方 |
| [verification](skills/historical-source-extraction/references/verification.md) | 照合。差から原因を探す方法。完成表の検収 |
| [linking-sources](skills/historical-source-extraction/references/linking-sources.md) | 年や史料をまたぐ接続。会社、ネットワーク、地名 |
| [text-sources](skills/historical-source-extraction/references/text-sources.md) | 告示や報告から出来事を取り出す |
| [ndl](skills/historical-source-extraction/references/ndl.md) | 国立国会図書館の画像、文字、座標 |
| [deliverables](skills/historical-source-extraction/references/deliverables.md) | 完成表と説明書の設計 |

| プログラム | 用途 |
|---|---|
| `column_cut.py`、`grid_cut.py` | 罫線のない縦書き名簿の切り分け。罫線に沿った表の切り分け |
| `read_preflight.py`、`ink_ledger.py` | 画像の鮮明さの判定。OCR が落とした文字の発見 |
| `ndlocr_blocks.py`、`ndlocr_batch.py` | 自分のパソコンで NDLOCR-Lite を使って読む |
| `paddle_vl.py` | PaddleOCR のオンラインサービスで読む |
| `ndl_harvest.py` | 国立国会図書館の全文と座標のダウンロード |
| `pdf_extract.py`、`pdf_render.py` | PDF 内の画像の書き出し。ページや一部の描画 |
| `deliverable_audit.py` | 完成表の点検と、前の版との比較 |

史料の一覧、読み、名称対照、データ説明書の[空のひな形](skills/historical-source-extraction/assets/)もあります。

スキルの本文は英語ですが、日本語で指示できます。プログラムには Python 3.9 以降が必要です。プログラムを使わなくても動きます。OCR エンジンは別に入れてください。

## 使い方

インストールしたら、スキャン画像を渡して、必要なことを日本語で伝えます。

| したいこと | 伝え方の例 |
|---|---|
| 全体を設計する | この年鑑から府県パネルを作りたいです。まず数ページを見て、全体の設計と完了条件を提案してください。 |
| 表を取り出す | 30〜45ページの表をデータ化してください。まず、あるはずの項目を一覧にしてください。 |
| 名簿を切り分ける | この縦書きの名簿を一件ごとに切り分け、各セルの画像上の位置も示してください。 |
| OCR の抜けを補う | この OCR 結果は行がたくさん抜けています。先に原因を分けてから補ってください。 |
| 出来事を整理する | これらの告示から開設と廃止を、一件一行で、原文とページ付きでまとめてください。 |
| 誤りを探す | この表は合計が合いません。どこが違うのか調べてください。 |
| 年をつなぐ | 各年の名簿に載っている同じ会社をつないでください。改称や合併は根拠を示してください。 |
| 検収する | このデータに、ページの抜け、重複、ずれがないか調べてください。 |

## インストール

いちばん簡単なのは、次の1行を実行し、Codex、Claude Code などのインストール先を選ぶ方法です。Node.js が必要です。

```bash
npx skills add zhuhao1231/history-research-skills
```

### Codex

上の1行のほか、プラグインとしても入れられます。

```bash
codex plugin marketplace add zhuhao1231/history-research-skills
codex plugin add historical-source-extraction@history-research-skills
```

Codex の中で、次のように頼むこともできます。

```text
$skill-installer https://github.com/zhuhao1231/history-research-skills/tree/main/skills/historical-source-extraction をインストール
```

あとは、したいことを伝えるだけです。名前で呼び出すときは `$` を入力し、historical-source-extraction を選びます。出てこないときは Codex を再起動してください。

### Claude Code

上の1行のほか、プラグインとしても入れられます。

```bash
claude plugin marketplace add zhuhao1231/history-research-skills
claude plugin install historical-source-extraction@history-research-skills
```

あとは、したいことを伝えるだけです。名前で呼び出すときは `/` を入力し、historical-source-extraction を選びます。

### Claude アプリと claude.ai

[historical-source-extraction.zip](download/historical-source-extraction.zip) をダウンロードします。設定でコード実行を有効にし、**Plugins** を開いて **Add**、**Upload plugin** の順に選びます。サイドバーに **Customize** と表示される場合は、**Skills** の **+** からアップロードします。

### 手動

[skills/historical-source-extraction](skills/historical-source-extraction/) フォルダーを、次の場所にコピーします。

| ツール | すべてのプロジェクトで使う | 一つのプロジェクトで使う |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

## 使う前に

- 印刷された史料のためのものです。手書き文字やくずし字は対象外で、鮮明な現代の印刷物なら通常の OCR で足ります。
- 誤りを減らすためのもので、誤りがないことは保証できません。論文に使う数値や引用は原本で確認してください。
- PaddleOCR のオンラインサービスを使うと、画像が Baidu のサーバーに送信されます。国立国会図書館からのダウンロードは、同館の[利用条件](https://lab.ndl.go.jp/service/tsugidigi/)に従ってください。

## ライセンスと引用

[MIT ライセンス](LICENSE)です。著作権表示を残せば、自由に利用・改変できます。

```text
Zhu, Hao (朱浩). History research skills, version 0.1.0. MIT License. https://github.com/zhuhao1231/history-research-skills
```

</details>
