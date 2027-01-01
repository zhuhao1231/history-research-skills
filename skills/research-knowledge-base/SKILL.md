---
name: research-knowledge-base
description: Helps a researcher in any field build and use a knowledge base on their own computer. Covers setting up folders and deciding what to save, summarising papers and books, comparing several readings, turning the person's own words into notes, searching with provenance, checking quotations and figures in a manuscript, and regular upkeep, including rules files that have grown too long. Use when the user says their material is a mess, wants a knowledge base or source library, asks for a summary or reading notes, cannot find something they once read, or needs citations checked. Also for requests such as 搭知识库, 整理资料, 总结这篇论文, 记笔记, 把这几篇放在一起比, 这句话出自哪里, 核对引文, 规则文件太长, 研究資料の整理, 論文の要約, 読書ノート, 先行研究の比較, 引用の確認. Not needed for a one-off question that uses no saved material.
license: MIT (see LICENSE.txt)
compatibility: Needs an AI tool that can read and write files. The quotation checker needs Python 3.9 or later and nothing else.
metadata:
  author: "Hao Zhu (朱浩)"
  version: "0.2.0"
---

# A knowledge base for research

The same material has two kinds of user with opposite strengths. An AI can comb through vast amounts of text word by word, but it starts every conversation from nothing and sounds just as confident when it is wrong. A person can ask questions and weigh evidence, but has limited time and forgets. So keep two folders:

| | Source library | Notebook |
|---|---|---|
| Who it is for | AI, to search | People, to read and write in |
| What goes in | Full texts, a list of where they came from, tools, working methods | Ideas, excerpts, reading notes, cards, drafts |
| How it is used | Searched, rarely opened | Opened in Obsidian or any Markdown editor |

"Source" means whatever the research rests on: papers, books, laws, archives, interview transcripts, field notes, reports, the documentation of a dataset.

The two folders meet in three places:

- **Cards.** One page describing each source in the library, read by both the person and the AI.
- **Excerpts.** Passages the AI found, handed over with their provenance.
- **Texts to read closely.** When the person picks one, its text moves to the notebook and leaves the library.

## Look at what the user has first

- If they already have a system, keep it and fill the gap they asked about. Do not move files just to match this layout.
- If the collection is small enough for the AI to search directly, a notebook alone will do.
- If they asked one question, answer it. Do not rebuild everything along the way. When a result belongs on a page that does not exist yet, ask before creating one.

## Four parts

Each works without the others. Read a file when its task comes up.

| Part | When | Read |
|---|---|---|
| Set up | Create or tidy folders, decide whether to save a text, write a rules file | [references/setup.md](references/setup.md) |
| Summarise and take notes | Summarise a paper or book, compare several, turn what the user said into a note | [references/notes.md](references/notes.md) |
| Search and cite | Find something, record an excerpt, cite, check quotations and figures | [references/searching-and-citing.md](references/searching-and-citing.md) |
| Keep up | Rename or move things, run a periodic check, trim rules | [references/upkeep.md](references/upkeep.md) |

Blank templates are in `assets/`. Copy one when it is needed, and name the copy in the user's language. Write to the user in their own language too.

## Always

1. **Keep one copy.** Link to it from anywhere else. With two copies, one gets corrected and the other is forgotten.
2. **Keep authorship visible.** What the AI found or wrote is marked as such and never mixed into the person's own ideas. Do not delete the person's notes or marks, or alter what they argue.
3. **No excerpt without a source.** If the page is uncertain, write "page not verified". Never supply a number by guesswork.
4. **Not found does not mean not there.** Rule out a faulty search before drawing a conclusion.
5. **List before you touch files.** Moves, deletions and renames wait for the user's agreement, and deleted files go to the bin first.
6. **Judgement stays with the person.** An AI may search, compare, summarise and draft. The question, the selection and the conclusion are the user's.
