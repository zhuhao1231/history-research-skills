<details name="lang" open>
<summary>English</summary>

<p align="center" id="en">
  <a href="#user-content-en"><img src="../assets/lang-en-on.svg" width="104" height="34" alt="English (this page)"></a>
  <a href="#user-content-zh"><img src="../assets/lang-zh-off.svg" width="104" height="34" alt="中文"></a>
  <a href="#user-content-ja"><img src="../assets/lang-ja-off.svg" width="104" height="34" alt="日本語"></a>
</p>

[← Research skills](../README.md#user-content-en)

# Research knowledge base

Keep, read, search and cite research material on your own computer, so that every quotation and figure in a paper can be traced to its page.

It is an agent skill that teaches an AI how to look after your material together with you, in any field. Papers, books, laws, archives, interview transcripts, field notes, reports and the documentation of datasets can all go in.

[How to use it](#user-content-en-usage) · [The idea](#user-content-en-overall) · [Setting up](#user-content-en-setup) · [Reading and notes](#user-content-en-reading) · [Searching and citing](#user-content-en-citing) · [Upkeep](#user-content-en-upkeep) · [Files in the skill](#user-content-en-files)

## <a id="en-usage"></a>How to use it

Install it first. For plugins, the Claude app and installing by hand, see the [home page](../README.md#user-content-en-install).

```bash
npx skills add zhuhao1231/research-skills --skill research-knowledge-base
```

Then give the AI access to the folder with your material and say what you need. It can set up a whole knowledge base or do a single job:

| Situation | What to say |
|---|---|
| Material is scattered, and you do not know where to put it or whether to keep it | I am writing a paper on ..., and the material is in this folder. Help me set up a knowledge base. List the files first, and do not move anything yet. |
| There is too much to read | Summarise this paper. What matters to me is whether its sample can be compared with mine. |
| Several papers disagree | Put these three side by side. Why do they reach different conclusions on the same question? |
| Ideas come in fragments | Turn what I just said into a note. Keep my meaning and add nothing. |
| You remember reading something but not where | I remember reading this claim somewhere. Find it for me, with the wording and the page. |
| The draft is nearly done and you are unsure of the citations | Check the quotations in this draft, and list what I should look up on the page. |
| Your rules for the AI keep growing | My AGENTS.md is too long. What could move elsewhere, and what could go? |
| The files have become untidy again | Check for duplicate files and broken links. Only list them. |

If you already have an arrangement, it follows yours. Interviews, patient records and unpublished data may come with promises about who can see them. Make sure an AI may read them before you put them in.

## <a id="en-overall"></a>The idea

The same material has two kinds of user with opposite strengths. An AI can comb through vast amounts of text word by word, but it starts every conversation from nothing and sounds just as confident when it is wrong. A person can ask questions and weigh evidence, but has limited time and forgets. So there are two places: **a source library for the AI to search, and a notebook for people to read and write in.**

![On the left the source library, for AI to search: full texts, list of origins, tools, working methods. On the right the notebook, for people to read and write: ideas, reading notes, paper cards and citation check, drafts. Cards, excerpts and texts to read closely connect the two.](../assets/library-en.svg)

This arrangement serves four aims:

1. You know where to find any source.
2. Any excerpt leads back to its page.
3. You can see at a glance which sentences are yours and which are the AI's.
4. After several months, or with another AI tool, the files are enough to carry on.

Everything is an ordinary Markdown or CSV file, which opens in Obsidian or any text editor.

The sections below follow the order of use: set up, take notes while reading, search and cite while writing, and tidy up along the way. Each step is useful at once, so there is no need to finish them all in one go.

## <a id="en-setup"></a>Setting up

**Start from one paper you are writing now,** not from the old files. Write a card for it: what the question is, which sources it uses, where you have looked, what you have tried, and what to do next. Later, opening that page tells you where to go on.

**Make a folder when there is something to put in it.** With much material, divide it into a source library and a notebook. With little, the notebook alone is enough. Old files are listed first: what each is, whether it is a duplicate, where it should go, whether to keep it. They move after you agree.

### <a id="en-keep"></a>What to keep

Ask three questions, in order:

| Question | If yes |
|---|---|
| Is the full text searchable online? | Save only the reference and the link |
| If not, will it be used repeatedly? | Turn it into text and keep it. Page images, sites behind a login and paper are the most worth saving |
| Is it needed only once, to extract data? | It can go once the data has been checked |

Whatever is kept goes on a list, with its origin and how long to keep it. Each source also gets a card that says what it is, what it covers, what is missing and how to see the original. "What is missing" is the most useful part, because it is the first thing to look at when a search comes back empty.

### <a id="en-rules"></a>Rules for the AI

When the rules grow too long, the AI starts to miss some of them. So divide them into two layers. Those that always apply stay on one page. Those that concern one kind of work go into the instructions for that work and are read only then. One question decides: would this rule still apply while doing something entirely unrelated?

| Rule | Where it goes |
|---|---|
| Do not delete my notes | The page that is read every time |
| Refer to interviewees by number, never by name | Instructions for handling interviews |
| Put the unit in the title of every chart | Instructions for drawing charts |

Before adding one, see whether another can go. Rules that no longer hold are deleted, and those a program can check become programs.

## <a id="en-reading"></a>Reading and notes

The AI summarises and compares, to help you decide what to read. What matters you read yourself, and the ideas are yours.

### <a id="en-summary"></a>Summarising one source

It first finds out which question you are reading for. A summary fits on one screen and says six things: what the text argues, on what evidence, its main claims with pages, its use for your question, what to be careful about, and what was and was not read. Limits the author admits are kept apart from problems the AI noticed.

For example, a work of epidemiology from 1855, read for the question "How can an effect be shown without an experiment?":

> **What it argues.** Cholera spreads through drinking water polluted by sewage. Two water companies served the same streets in south London, so their customers can be compared directly.
>
> **On what evidence.** Cholera deaths in the area in the first seven weeks of the 1854 epidemic, traced house by house to the company supplying the water. Where residents did not know, he told the two waters apart by their salt content (from p. 77).
>
> **Main claims.** The customers of the two companies lived side by side and differed neither in condition nor in occupation, and in most cases they did not know whose water they had (p. 75). In seven weeks there were 315 deaths per 10,000 houses with one company, 37 with the other, and 59 in the rest of London (Table IX, p. 86).
>
> **Use for this question.** A clear early case of a natural comparison. Cite the argument for comparability together with Table IX.
>
> **Cautions.** *The author's own:* in some districts, the supply for the last three weeks was calculated from the first four (p. 83). *Noticed while reading:* the rates count houses, not people. That the two groups were alike is stated in these pages, not shown in a table.
>
> **What was read.** Pages 74 to 86, not the rest.

<sub>Source: John Snow, *On the Mode of Communication of Cholera*, 2nd ed., London: John Churchill, 1855. [Full text](https://www.gutenberg.org/ebooks/72894)</sub>

A summary is shown to you first and saved only if you want to keep it. It helps you decide whether to read closely, and which pages. It does not replace reading. The text of anything you decide to read closely moves to the notebook, where you can mark it and write beside it.

### <a id="en-compare"></a>Comparing several sources

The order is by question, not source by source: where they differ, on what grounds, and what would settle it.

When two accounts differ, first ask whether they measure the same thing. Period, sample and definition may all be different. In the book above, the gap between the same two companies is fourteen times on p. 80 and eight to nine times on p. 86. The figures do not conflict: the first covers four weeks, the second all seven.

Also ask whether the evidence is independent. Two papers using the same data count as one basis.

### <a id="en-notes"></a>Writing down your own ideas

When you have an idea, just say it, and the AI turns it into a note. The meaning, the tone and the degree of certainty stay yours. What it thinks of itself, it tells you separately:

- **You say:** So I think the gap, maybe the gap is just because the second survey only asked people who stayed. Not sure. Need to look at that report again.
- **The note:** The gap may come only from the second survey asking just the people who stayed. Not sure. Look at the report again.
- **What the AI tells you, outside the note:** How many people left between the two surveys would help settle this.

Each source has one note. An AI summary you want to keep goes into the same note, in a block of its own with the date, the question and the pages read, so that it does not mix with what you wrote.

## <a id="en-citing"></a>Searching and citing

### <a id="en-search"></a>Searching

Your own notes and excerpts first, then the reference manager, full texts on the computer, specialist databases, and the web last. It stops when there is enough. Before a conclusion rests on a passage, the passage is opened and read.

**In different words.** Old and new spellings, scripts, abbreviations and full names, and what a thing was called in another period or another field.

**When nothing turns up, the search is checked first.** Is that year or issue covered? Does a word that must be there come up? If so, it records where it looked, for which terms, and the result. The paper can then say "not found in this collection" and not "it did not exist".

### <a id="en-excerpt"></a>Excerpts

When you find a passage you will need, keep it together with its source, page and link, and name the edition. For example, the sentence in which Darwin names natural selection:

> I have called this principle, by which each slight variation, if useful, is preserved, by the term of Natural Selection, in order to mark its relation to man's power of selection.

<sub>Source: Charles Darwin, *On the Origin of Species*, 1st ed., 1859, [p. 61](https://darwin-online.org.uk/Variorum/1859/1859-61-dns.html). In the fifth edition (1869, p. 72) the same passage goes on to say that "Survival of the Fittest" is more accurate.</sub>

### <a id="en-cite"></a>Checking citations

When a section is finished, or before the paper is submitted, every citation in it goes into a table: the sentence in the draft, the passage, a link to the page. Only the draft is checked this way, not your notes. What is required depends on what is being cited:

| What is being cited | Requirement |
|---|---|
| The text of a law, or any wording that is itself the point, such as a questionnaire item or a formal definition | Identical, including spelling and punctuation, to the edition used |
| A passage in quotation marks | Identical. Any change of spelling or punctuation is explained in a note on conventions |
| A figure or result | Value, unit, and the group, period and table it refers to all match the page |
| An argument from a book or article | In your own words, with author, year and page |

If a sentence without quotation marks follows a source too closely, the AI points it out, and you choose between rewriting and quoting.

**A program can compare the quotations.** It reads a draft in Word, Markdown or plain text, compares it word for word with the source texts you give it, and changes no files. This draft has three quotations. The sources given were Article 29 of the Meiji Constitution and the page from Darwin above. The number in front of each item is its line in the draft:

```text
    1  只差字形 / spelling only  日本臣民ハ法律ノ範囲内ニ於テ言論著作印行集会及結社ノ自由ヲ有ス  ← meiji_constitution_art29.md
       稿 draft [囲]  原 source [圍]
       稿 draft [内]  原 source [內]
       稿 draft [会]  原 source [會]
    3  对不上 / differs  each slight variation, if useful, is pre…  ← darwin_1859_p61.md p.61
       稿 draft [by the name]  原 source [by the term]
       稿 draft [Selection]  原 source [Selection,]
    4  没找到 / not found  the Survival of the Fittest is more accu…
```

The first only uses modern characters. The second has "name" where Darwin wrote "term", and a comma is missing. The third is not in the first edition at all, because it was added in the fifth.

"Exact" in the program means the same as the text you gave it. If that text was made from a scan, it may contain errors of its own. So the last look at the page is yours. Tick each item in the table once you have seen it.

## <a id="en-upkeep"></a>Upkeep

**When something is done, write the result back to a fixed place,** so that it need not be done again:

| Result | Where it goes |
|---|---|
| A passage or fact from a source | Excerpts |
| A search that found nothing | "Where I have looked" on the paper's card |
| An analysis that was tried and dropped | One line on the paper's card |
| A method worth reusing | Working methods |
| Anything that should give the same result every time | A program |

**When a folder is renamed or moved,** the AI finds every place that uses the old name, shows you the list, changes them together, and searches again to confirm nothing is left.

**Once a month, look for** duplicates, broken links, descriptions that no longer fit, and material past its keep-until date. The AI only lists them. What to do is up to you.

## <a id="en-files"></a>Files in the skill

The overall method is in [SKILL.md](../skills/research-knowledge-base/SKILL.md). The instructions below are read only at the step they belong to:

| Step | Instructions | Templates and programs |
|---|---|---|
| Setting up | [setup](../skills/research-knowledge-base/references/setup.md) | Home page, source card, paper card, rules, list of origins |
| Reading and notes | [notes](../skills/research-knowledge-base/references/notes.md) | Reading note |
| Searching and citing | [searching-and-citing](../skills/research-knowledge-base/references/searching-and-citing.md) | Excerpt, citation check, `check_quotes.py` |
| Upkeep | [upkeep](../skills/research-knowledge-base/references/upkeep.md) | |

The templates are in [assets](../skills/research-knowledge-base/assets/). The skill is written in English, and you can use it in any language. The files it makes are in yours. The quotation checker needs Python 3.9 or later and nothing else.

## Licence and citation

[MIT](../LICENSE). You may use and change it if you keep the copyright notice.

```text
Zhu, Hao (朱浩). Research skills: Research knowledge base, version 0.2.0. MIT License. https://github.com/zhuhao1231/research-skills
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

# 研究知识库

在自己的电脑上存放、阅读、检索和引用研究资料。写进论文的引文和数字，都能查回原页。

它是一个 AI 技能（Agent Skill），教 AI 怎样和你一起管理资料。适用于任何领域，论文、书、法律、档案、访谈记录、田野笔记、报告、数据集的说明文件，都可以放进来。

[怎么用](#user-content-zh-usage) · [整体思路](#user-content-zh-overall) · [搭建](#user-content-zh-setup) · [阅读和记笔记](#user-content-zh-reading) · [检索和引用](#user-content-zh-citing) · [维护](#user-content-zh-upkeep) · [技能里的文件](#user-content-zh-files)

## <a id="zh-usage"></a>怎么用

先安装。插件、Claude 应用和手动安装的办法见[首页](../README.md#user-content-zh-install)。

```bash
npx skills add zhuhao1231/research-skills --skill research-knowledge-base
```

然后让 AI 能读到你的资料文件夹，说明要做什么。可以从头搭一个知识库，也可以只做其中一件事：

| 遇到的情况 | 可以这样说 |
|---|---|
| 资料散在各处，不知道放哪、留不留 | 我在写一篇关于……的论文，资料都在这个文件夹里。帮我搭一个知识库，先列清单，别急着搬。 |
| 要读的太多 | 总结这篇论文，我关心的是它的样本能不能和我的比。 |
| 几篇论文说法不一 | 把这三篇放在一起比，它们对同一个问题为什么结论不同？ |
| 想法零碎，来不及整理 | 把我刚才说的记成笔记，照我的意思，不要加东西。 |
| 记得看过，找不到在哪 | 我记得在哪里读到过这个说法，帮我找出来，要原文和页码。 |
| 稿子快写完，不放心引用 | 核对这份稿子的引文，列出我要回原页看的。 |
| 给 AI 写的规则越来越长 | 我的 AGENTS.md 太长了，看看哪些可以移走，哪些可以删。 |
| 用久了，文件又乱了 | 查一遍有没有重复的文件和断掉的链接，只列出来。 |

已经有自己的放法，它会照你的放法做。访谈、病历、没有公开的数据，可能答应过只给哪些人看，放进来以前，先确认能不能让 AI 读。

## <a id="zh-overall"></a>整体思路

同一批资料有两种使用者，长处相反。AI 能在大量全文里逐字找，但每次对话都从头开始，写错了语气也一样肯定。人能提问题、判断轻重，但时间有限，也会忘。所以分两处放：**AI 搜的放资料库，人读和写的放笔记库。**

![左边是资料库，给 AI 搜，放全文、来源清单、工具、做法。右边是笔记库，给人读和写，放想法、读书笔记、论文卡和核查表、初稿。两边由卡片、摘录和要细读的资料相连。](../assets/library-zh.svg)

这样安排，是为了做到四点：

1. 想找一份资料，知道它在哪。
2. 任何一条摘录，都能回到原页。
3. 一眼看得出哪句是自己写的，哪句是 AI 写的。
4. 隔几个月回来，或换一个 AI 工具，照着文件就能接着做。

里面都是普通的 Markdown 和 CSV 文件，用 Obsidian 或任何文本编辑器都能打开。

下面按使用的先后来讲：先搭建，再边读边记，写作时检索和引用，平时顺手维护。每一步做完都能马上用，不必一次搭完。

## <a id="zh-setup"></a>搭建

**从正在写的一篇论文开始，** 不从整理旧文件开始。给这篇论文写一张卡：问题是什么，用哪些资料，查过哪里，试过什么，下一步做什么。以后打开这一页，就知道从哪里接着做。

**有东西要放，才建文件夹。** 资料多，分成资料库和笔记库；不多，只建笔记库就够。旧文件先列清单：是什么、有没有重复、建议放哪、要不要留。你同意以后再搬。

### <a id="zh-keep"></a>哪些资料要存

依次问三句：

| 问 | 是的话 |
|---|---|
| 网上能直接搜到全文吗？ | 只记书目和链接 |
| 搜不到，但会反复用吗？ | 转成文字长期存。只有扫描图、要登录、只有纸本的，最值得存 |
| 只为取一次数据吗？ | 核对完就可以删 |

存下来的，在来源清单里写明从哪来、留多久。每种资料再写一张卡：它是什么、覆盖什么、缺什么、怎么看原文。「缺什么」最有用，以后搜不到时先看它。

### <a id="zh-rules"></a>写给 AI 的规则

规则越写越长，AI 就会漏掉其中几条。所以分成两层：每次都要守的，写在一页里；只和某件事有关的，写进那件事的说明，做到时才读。分的时候只问一句：做一件完全不相干的事时，也要守它吗？

| 规则 | 放在哪 |
|---|---|
| 不删我写的笔记 | 每次都读的那一页 |
| 访谈对象只写编号，不写真名 | 处理访谈的说明 |
| 图表的单位写在标题里 | 画图的说明 |

加一条以前，先看能不能删一条。已经不成立的直接删；能由程序检查的，改成程序。

## <a id="zh-reading"></a>阅读和记笔记

AI 先总结、比较，帮你决定读什么；要紧的部分自己读，想法自己定。

### <a id="zh-summary"></a>总结一份资料

先弄清是为哪个问题读的。总结不超过一屏，写明六件事：讲什么，凭什么，主要说法和页码，对你的问题有什么用，要小心什么，读了哪些、没读哪些。作者自己承认的不足，和 AI 看出来的问题，分开写。

例如，为「不做实验，怎么说明一个因素有影响」这个问题，读一本 1855 年的流行病学著作：

> **讲什么：** 霍乱通过被污水污染的饮用水传播。伦敦南部有两家自来水公司供应同一片街道，两家的用户可以直接比较。
>
> **凭什么：** 1854 年疫情头七周这一带的霍乱死亡，一户一户查出由哪家公司供水。住户说不清的，用水里的含盐量分辨。（第 77 页起）
>
> **主要说法：** 两家的用户在同一条街上混着住，境况和职业没有差别，多数时候住户自己也不知道用的是哪家的水（第 75 页）。七周里每一万户的死亡数，一家是 315，另一家是 37，伦敦其他地方是 59（表 IX，第 86 页）。
>
> **对这个问题有什么用：** 一个清楚的早期自然对照，可以引「两组可比」的论证和表 IX。
>
> **要小心的：** *作者自己说的：* 有些地区后三周的供水来源，是按前四周的比例推算的。（第 83 页）*读的时候看出来的：* 分母是户数，不是人数；两组情况相同，这几页里只是说明，没有列表证明。
>
> **读了哪些：** 第 74 至 86 页，其余没有读。

<sub>资料：John Snow, *On the Mode of Communication of Cholera*, 2nd ed., London: John Churchill, 1855。[查看全文](https://www.gutenberg.org/ebooks/72894)</sub>

总结先在对话里给你看，你要留才存。它帮你决定要不要细读、读哪几页，不能代替读。决定细读的，把全文搬到笔记库，就可以在上面划线、写批注。

### <a id="zh-compare"></a>比较几份资料

按问题排，不逐篇复述：哪里不同，各凭什么，还要看什么才判断得了。

说法不同，先看比的是不是同一样东西，年代、样本、定义都可能不一样。上面这本书里，同样两家公司的差距，第 80 页写十四倍，第 86 页写八到九倍。两个数并不矛盾：前一个是头四周，后一个是七周合计。

也要看根据是不是独立的。两篇论文用同一套数据，只算一个根据。

### <a id="zh-notes"></a>记下自己的想法

有了想法，直接说出来，由 AI 整理成笔记。意思、语气和把握的程度都照你的，它想到的另外告诉你：

- **你说的：** 我觉得这个差别，可能吧，这个差别只是因为第二次调查只问了留下来的人。不确定。得再看看那份报告。
- **记成笔记：** 差别可能只是因为第二次调查只问了留下来的人。不确定。再看那份报告。
- **AI 另外告诉你，不写进笔记：** 两次调查之间走了多少人，有这个数就比较好判断。

一份资料只有一篇笔记。要留下的 AI 总结也放在这一篇里，单独一框，标明日期、题目和读过的页，不和你写的混在一起。

## <a id="zh-citing"></a>检索和引用

### <a id="zh-search"></a>查找

先查自己的笔记和摘录，再查文献管理软件、本机全文、专门的数据库，最后才是网页。够用就停。结论靠哪一条，就把那一条的原文打开读。

**换着词找。** 新旧字形、繁简体、不同拼写、缩写和全称，还有同一件事在不同时期、不同领域的叫法。

**没找到，先查是不是搜索的问题。** 看那一年、那一期在不在收录范围里，再搜一个肯定有的词。都没问题，就记下在哪里、用什么词、结果如何。论文里写「在某处没有搜到」，不写「不存在」。

### <a id="zh-excerpt"></a>摘录

找到以后要用的原文，连同出处、页码和链接一起记，写明版本。例如达尔文给「自然选择」命名的那句话：

> I have called this principle, by which each slight variation, if useful, is preserved, by the term of Natural Selection, in order to mark its relation to man's power of selection.

<sub>出处：Charles Darwin, *On the Origin of Species*, 1st ed., 1859，[第 61 页](https://darwin-online.org.uk/Variorum/1859/1859-61-dns.html)。同一段在第 5 版（1869，第 72 页）后面多了一句，说「Survival of the Fittest」更准确。</sub>

### <a id="zh-cite"></a>核对引用

稿子写好一节，或者投稿以前，把里面的引用列成一张核查表：稿子里的话、原文、原页链接。只查稿子里的，笔记里的不用。引用的东西不同，要求也不同：

| 引用的是什么 | 要求 |
|---|---|
| 法律条文，以及措辞本身就是重点的文字，如问卷题目、正式定义 | 逐字一致，字形和标点也照所用的版本 |
| 加引号的原文 | 逐字一致；要改字形或标点，在凡例里说明 |
| 数字和结果 | 数值、单位、指的是哪一组、哪段时间、哪张表，都和原页一致 |
| 论文和书里的观点 | 用自己的话写，注明作者、年份和页码 |

没加引号、却和原文很像的句子，AI 会指出来，由你决定改写还是改成直接引用。

**引文可以用程序比对。** 它读 Word、Markdown 和纯文本的稿子，和你给的原文逐字比，不改任何文件。下面这份稿子引了三处，原文给的是《大日本帝国憲法》第二十九条和上面达尔文书的第 61 页。每条开头的数字，是它在稿子里的第几行：

```text
    1  只差字形 / spelling only  日本臣民ハ法律ノ範囲内ニ於テ言論著作印行集会及結社ノ自由ヲ有ス  ← meiji_constitution_art29.md
       稿 draft [囲]  原 source [圍]
       稿 draft [内]  原 source [內]
       稿 draft [会]  原 source [會]
    3  对不上 / differs  each slight variation, if useful, is pre…  ← darwin_1859_p61.md p.61
       稿 draft [by the name]  原 source [by the term]
       稿 draft [Selection]  原 source [Selection,]
    4  没找到 / not found  the Survival of the Fittest is more accu…
```

第一处只是用了新字形；第二处把 term 写成了 name，还漏了一个逗号；第三处在第 1 版里没有，是第 5 版才加的话。

程序显示「一致」，只说明和你给的那份文字相同。如果那份文字是扫描识别来的，它本身可能有错字。所以最后还是由你看原页，看过一条，在核查表上勾一条。

## <a id="zh-upkeep"></a>维护

**做完一件事，把结果写回固定的地方，** 下次就不用重做：

| 得到了什么 | 写到哪 |
|---|---|
| 一段原文或一个事实 | 摘录 |
| 查过但没有的 | 论文卡的「查过哪里」 |
| 试过没用的分析 | 论文卡，一行结果 |
| 以后还会用的做法 | 做法 |
| 每次结果都该一样的事 | 写成程序 |

**给文件夹改名或搬家时，** 先搜出所有写着旧名字的地方，列给你看，一次改完，再搜一遍确认没有漏。

**每月查一次：** 重复的文件、断掉的链接、和实际不符的说明、到期可以删的材料。AI 只列清单，怎么处理由你决定。

## <a id="zh-files"></a>技能里的文件

总的做法写在 [SKILL.md](../skills/research-knowledge-base/SKILL.md)。下面的说明，做到那一步才读：

| 步骤 | 说明 | 用到的模板和程序 |
|---|---|---|
| 搭建 | [setup](../skills/research-knowledge-base/references/setup.md) | 首页、资料卡、论文卡、规则、来源清单 |
| 阅读和记笔记 | [notes](../skills/research-knowledge-base/references/notes.md) | 读书笔记 |
| 检索和引用 | [searching-and-citing](../skills/research-knowledge-base/references/searching-and-citing.md) | 摘录、引用核查表，`check_quotes.py` |
| 维护 | [upkeep](../skills/research-knowledge-base/references/upkeep.md) | |

模板都在 [assets](../skills/research-knowledge-base/assets/) 里。技能的内容用英文写，用中文提问即可，建出来的文件也用中文。核对引文的程序需要 Python 3.9 以上，不用另外安装别的。

## 许可和引用

采用 [MIT 许可](../LICENSE)，可以自由使用和修改，但要保留版权声明。

```text
Zhu, Hao (朱浩). Research skills: Research knowledge base, version 0.2.0. MIT License. https://github.com/zhuhao1231/research-skills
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

# 研究ナレッジベース

研究資料を自分のパソコンで保管し、読み、検索し、引用します。論文に書いた引用も数値も、原本のページまでたどれます。

AI エージェント用のスキル（Agent Skill）で、資料を一緒に管理する方法を AI に教えます。分野は問いません。論文、本、法律、文書館の資料、インタビューの記録、フィールドノート、報告書、データセットの説明書など、何でも入れられます。

[使い方](#user-content-ja-usage) · [考え方](#user-content-ja-overall) · [作る](#user-content-ja-setup) · [読む・書き留める](#user-content-ja-reading) · [探す・引用する](#user-content-ja-citing) · [手入れ](#user-content-ja-upkeep) · [スキルの中身](#user-content-ja-files)

## <a id="ja-usage"></a>使い方

まずインストールします。プラグイン、Claude アプリ、手動で入れる方法は[トップページ](../README.md#user-content-ja-install)にあります。

```bash
npx skills add zhuhao1231/research-skills --skill research-knowledge-base
```

次に、資料のフォルダーを AI が読めるようにして、したいことを伝えます。一から作ることも、一つの作業だけ頼むこともできます。

| こんなとき | 伝え方の例 |
|---|---|
| 資料が散らばり、置き場所も残すかどうかも決められない | ……についての論文を書いています。資料はこのフォルダーにあります。ナレッジベースを作りたいので、まず一覧にしてください。まだ動かさないでください。 |
| 読むものが多すぎる | この論文を要約してください。知りたいのは、標本が私のものと比べられるかどうかです。 |
| 論文によって言うことが違う | この三本を並べて比べてください。同じ問いなのに、なぜ結論が違うのですか。 |
| 考えが断片のまま | いま話したことをノートにしてください。意味はそのままで、何も足さないでください。 |
| 読んだ覚えはあるが、どこか分からない | この話をどこかで読みました。原文とページを探してください。 |
| 原稿の引用に自信がない | この原稿の引用を照合し、原本で見るべきものを一覧にしてください。 |
| AI への決まりごとが増えすぎた | AGENTS.md が長くなりすぎました。移せるもの、消せるものを教えてください。 |
| ファイルがまた散らかってきた | 重複したファイルと切れたリンクを調べて、一覧だけ出してください。 |

すでに自分の置き方があれば、それに合わせます。インタビュー、診療記録、未公開のデータには、見せる相手を限る約束があるかもしれません。入れる前に、AI に読ませてよいか確かめてください。

## <a id="ja-overall"></a>考え方

同じ資料を、得意なことが正反対の二者が使います。AI は大量の文章を一字一句探せますが、会話のたびに一から始まり、間違っていても同じように断言します。人は問いを立て、軽重を判断できますが、時間は限られ、忘れもします。そこで置き場所を二つに分けます。**AI が検索するものは資料庫へ、人が読み書きするものはノートへ。**

![左は資料庫で、AI が検索する。全文、入手元の一覧、ツール、作業の手順を置く。右はノートで、人が読み書きする。考え、読書ノート、論文カードと確認表、下書きを置く。カード、抜き書き、精読するものが両者をつなぐ。](../assets/library-ja.svg)

こう分けるのは、次の四つのためです。

1. どの資料も、どこにあるか分かる。
2. どの抜き書きからも、原本のページに戻れる。
3. どれが自分の文で、どれが AI の文か、ひと目で分かる。
4. 数か月後でも、別の AI ツールに替えても、ファイルを見れば続きができる。

中身はどれも普通の Markdown と CSV で、Obsidian でもテキストエディターでも開けます。

以下は使う順に説明します。まず作り、読みながら書き留め、論文を書くときに探して引用し、ふだんから少しずつ手入れをします。どの段階も、終えたその日から役に立つので、一度に作り上げる必要はありません。

## <a id="ja-setup"></a>作る

**いま書いている論文一本から始めます。** 古いファイルの整理からではありません。その論文のカードを作り、問い、使う資料、探した場所、試したこと、次にすることを書きます。次からはそのページを開けば、どこから続ければよいか分かります。

**フォルダーは、入れるものができてから作ります。** 資料が多ければ資料庫とノートに分け、少なければノートだけで足ります。古いファイルはまず一覧にします。何か、重複はないか、どこに置くか、残すか。動かすのは同意を得てからです。

### <a id="ja-keep"></a>どの資料を残すか

順に三つ問います。

| 問い | 「はい」なら |
|---|---|
| ネットで全文を検索できるか | 書誌とリンクだけ残す |
| できないが、何度も使うか | 文字にして長く残す。画像だけのもの、ログインが必要なもの、紙しかないものは、特に残す価値がある |
| 一度データを取るためだけか | 確認が済んだら消してよい |

残すものは、入手元と保存期間を一覧に書きます。さらに資料ごとにカードを作り、何の資料か、何を収めているか、何が欠けているか、原本をどう見るかを書きます。いちばん役に立つのは「何が欠けているか」で、検索で見つからないとき、まずここを見ます。

### <a id="ja-rules"></a>AI への決まり

決まりが長くなると、AI はそのいくつかを守れなくなります。そこで二層に分けます。いつも守るものは一ページにまとめ、ある作業だけに関わるものは、その作業の手順に書き、そのときだけ読ませます。分けるときの問いは一つです。まったく関係のない作業をするときも、守る必要があるか。

| 決まり | 置き場所 |
|---|---|
| 私の書いたノートを消さない | 毎回読む一ページ |
| インタビューの相手は番号で書き、実名を書かない | インタビューを扱う手順 |
| 図の単位は題に入れる | 図を描く手順 |

一つ足す前に、一つ消せないかを考えます。もう当てはまらないものは消し、プログラムで調べられるものはプログラムにします。

## <a id="ja-reading"></a>読む・書き留める

AI が要約と比較をし、何を読むかを決める手伝いをします。大事なところは自分で読み、考えは自分で決めます。

### <a id="ja-summary"></a>一つの資料を要約する

まず、どの問いのために読むのかを確かめます。要約は一画面に収め、六つのことを書きます。何を論じているか、根拠は何か、主な主張とページ、自分の問いにどう使えるか、注意する点、どこを読み、どこを読んでいないか。著者自身が認める限界と、AI が気づいた問題は分けて書きます。

例として、「実験をせずに、ある要因の影響をどう示すか」という問いのために、1855 年の疫学の著作を読んだものです。

> **何を論じているか：** コレラは、下水で汚れた飲み水を通じて広がる。ロンドン南部では二つの水道会社が同じ街路に給水していたので、両社の利用者を直接比べられる。
>
> **根拠：** 1854 年の流行の最初の七週間に、この地域で出たコレラの死者について、どの会社が給水していたかを一軒ずつ調べた。住人に分からないときは、水の塩分で見分けた（77 ページ以降）。
>
> **主な主張：** 両社の利用者は同じ街路に混じって住み、境遇にも職業にも違いがなく、たいていは、自分がどちらの水を使っているか知らなかった（75 ページ）。七週間の一万戸あたりの死者は、一方が 315、他方が 37、ロンドンのほかの地域が 59（表 IX、86 ページ）。
>
> **この問いにどう使えるか：** 自然にできた比較の、分かりやすい初期の例。二つの集団が比べられるという議論と、表 IX を引ける。
>
> **注意する点：** *著者自身が書いていること：* 一部の地域では、後の三週間の給水元を、最初の四週間の割合から計算している（83 ページ）。*読んで気づいたこと：* 分母は人数ではなく戸数。両者の条件が同じだという点は、このページの範囲では述べているだけで、表では示していない。
>
> **どこを読んだか：** 74〜86 ページ。ほかは読んでいない。

<sub>資料：John Snow, *On the Mode of Communication of Cholera*, 2nd ed., London: John Churchill, 1855。[全文を見る](https://www.gutenberg.org/ebooks/72894)</sub>

要約はまず会話の中で見せ、残すと決めたものだけ保存します。じっくり読むかどうか、どのページを読むかを決めるためのもので、読むことの代わりにはなりません。精読すると決めたものは、本文をノートに移し、線を引いたり書き込んだりできるようにします。

### <a id="ja-compare"></a>いくつかの資料を比べる

資料ごとではなく、問いごとに並べます。どこが違い、それぞれ何を根拠にし、何を見れば決められるかを書きます。

言うことが違えば、まず同じものを測っているかを見ます。時期、標本、定義が違うかもしれません。上の本でも、同じ二社の差が、80 ページでは十四倍、86 ページでは八倍から九倍と書かれています。矛盾ではなく、前者は最初の四週間、後者は七週間の合計です。

根拠が独立しているかも見ます。同じデータを使った論文が二本あっても、根拠は一つと数えます。

### <a id="ja-notes"></a>自分の考えを書き留める

考えが浮かんだら、そのまま話せば、AI がノートにまとめます。意味も、口調も、確信の度合いも変えません。AI が気づいたことは、別に伝えます。

- **話したこと：** この差は、たぶん、この差は二回目の調査が残った人にしか聞いていないからだと思う。確かじゃない。あの報告書をもう一度見ないと。
- **ノート：** この差は、二回目の調査が残った人にしか聞いていないためだけかもしれない。確かではない。あの報告書をもう一度見る。
- **ノートには書かず、AI が伝えること：** 二回の調査の間に何人が去ったかが分かれば、判断しやすくなります。

ノートは資料一つに一つです。残したい AI の要約も同じノートに入れますが、枠で分け、日付、問い、読んだページを書き、自分の文と混ざらないようにします。

## <a id="ja-citing"></a>探す・引用する

### <a id="ja-search"></a>探す

自分のノートと抜き書き、文献管理ソフト、パソコンの中の全文、専門のデータベース、最後にウェブ。足りたら止めます。結論の支えになる箇所は、必ず原文を開いて読みます。

**言葉を変えて探す。** 新旧の字体、異なるつづり、略称と正式名。時代や分野が違えば、同じものでも呼び名が変わります。

**見つからないときは、まず検索を疑う。** その年、その号は収められているか。必ずあるはずの語は出てくるか。問題がなければ、どこを、どの語で探し、どうだったかを残します。論文には「この資料の中では見つからない」と書き、「存在しない」とは書きません。

### <a id="ja-excerpt"></a>抜き書き

後で使う原文を見つけたら、出典、ページ、リンクと一緒に残し、版も書きます。たとえば、ダーウィンが「自然選択」と名づけた一文です。

> I have called this principle, by which each slight variation, if useful, is preserved, by the term of Natural Selection, in order to mark its relation to man's power of selection.

<sub>出典：Charles Darwin, *On the Origin of Species*, 1st ed., 1859, [p. 61](https://darwin-online.org.uk/Variorum/1859/1859-61-dns.html)。第 5 版（1869 年、72 ページ）では、同じ箇所の後に「Survival of the Fittest」のほうが正確だという一文が加わっています。</sub>

### <a id="ja-cite"></a>引用を確かめる

一節を書き終えたとき、または投稿する前に、原稿の引用をすべて表に並べます。原稿の文、原文、原本へのリンクです。調べるのは原稿だけで、ノートは要りません。引用するものによって、求めることが違います。

| 引用するもの | 求めること |
|---|---|
| 法律の条文のほか、質問票の設問や正式な定義など、文言そのものが要点になるもの | 一字一句同じにする。字体も句読点も、使った版に合わせる |
| かぎ括弧や引用符に入れた原文 | 一字一句同じにする。字体や句読点を変えるときは、凡例で説明する |
| 数値や結果 | 値と単位のほか、どの集団、どの時期、どの表のものかまで、原本と合わせる |
| 論文や本の主張 | 自分の言葉で書き、著者、年、ページを示す |

引用符がないのに原文とよく似た文があれば、AI が知らせます。書き直すか、直接引用にするかは自分で決めます。

**引用文はプログラムで照合できます。** Word、Markdown、テキストの原稿を読み、渡した原文と一字ずつ比べます。ファイルは変更しません。次の原稿には引用が三つあります。原文として渡したのは、大日本帝国憲法第二十九条と、上のダーウィンのページです。各項目の先頭の数字は、原稿の何行目かを示します。

```text
    1  只差字形 / spelling only  日本臣民ハ法律ノ範囲内ニ於テ言論著作印行集会及結社ノ自由ヲ有ス  ← meiji_constitution_art29.md
       稿 draft [囲]  原 source [圍]
       稿 draft [内]  原 source [內]
       稿 draft [会]  原 source [會]
    3  对不上 / differs  each slight variation, if useful, is pre…  ← darwin_1859_p61.md p.61
       稿 draft [by the name]  原 source [by the term]
       稿 draft [Selection]  原 source [Selection,]
    4  没找到 / not found  the Survival of the Fittest is more accu…
```

一つ目は新字体にしただけ（spelling only）。二つ目は term を name と書き違え、コンマも一つ抜けています（differs）。三つ目は初版にはなく（not found）、第 5 版で加わった言葉です。

プログラムの「一致 / exact」は、渡した文章と同じという意味です。その文章がスキャンから作ったものなら、そこに誤字があるかもしれません。ですから、最後は自分で原本を見て、見たものから表に印を付けます。

## <a id="ja-upkeep"></a>手入れ

**一つ終えたら、結果を決まった場所に書き戻します。** 次に同じことをやり直さずに済みます。

| 得たもの | 書く場所 |
|---|---|
| 原文の一節や事実 | 抜き書き |
| 探したが見つからなかったもの | 論文カードの「探した場所」 |
| 試したが使わなかった分析 | 論文カードに一行 |
| また使うやり方 | 作業の手順 |
| 毎回同じ結果になるべきもの | プログラムにする |

**フォルダーの名前を変えるときや移すときは、** 古い名前が書かれている場所をすべて探して見せ、一度に直し、もう一度探して残りがないか確かめます。

**月に一度、次のものを調べます。** 重複したファイル、切れたリンク、実際と合わない説明、保存期限の過ぎた資料です。AI は一覧にするだけで、どうするかは自分で決めます。

## <a id="ja-files"></a>スキルの中身

全体の方法は [SKILL.md](../skills/research-knowledge-base/SKILL.md) にあります。次の説明は、その段階になったときだけ読みます。

| 段階 | 説明 | 使うひな形とプログラム |
|---|---|---|
| 作る | [setup](../skills/research-knowledge-base/references/setup.md) | ホーム、資料カード、論文カード、決まり、入手元の一覧 |
| 読む・書き留める | [notes](../skills/research-knowledge-base/references/notes.md) | 読書ノート |
| 探す・引用する | [searching-and-citing](../skills/research-knowledge-base/references/searching-and-citing.md) | 抜き書き、引用の確認表、`check_quotes.py` |
| 手入れ | [upkeep](../skills/research-knowledge-base/references/upkeep.md) | |

ひな形は [assets](../skills/research-knowledge-base/assets/) にあります。スキルの本文は英語ですが、日本語で指示でき、作られるファイルも日本語になります。引用を照合するプログラムには Python 3.9 以降が必要で、ほかに入れるものはありません。

## ライセンスと引用

[MIT ライセンス](../LICENSE)です。著作権表示を残せば、自由に利用・改変できます。

```text
Zhu, Hao (朱浩). Research skills: Research knowledge base, version 0.2.0. MIT License. https://github.com/zhuhao1231/research-skills
```

</details>
