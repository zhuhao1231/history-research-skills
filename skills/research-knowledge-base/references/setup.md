# Setting up and arranging files

## Contents

- Where to start
- Folders
- Whether to save a text
- Scanned books
- Cards and the home page
- Two layers of rules

## Where to start

Start from the paper the user is writing now, not from the backlog. Each step is useful by itself, so there is no need to finish them all at once:

1. Write one card for the paper: its question, the sources and data it uses, how far it has got, where the draft is.
2. From the next excerpt on, record the passage, its source and a link together.
3. Put what is read and written in the notebook, and full text that is only searched in the library.
4. The second time the same thing has to be explained to an AI, write it down as a one-page method.

For old files, make a list first: what each one is, whether it is a duplicate, where it should go, whether to keep it. Move them after the user agrees. Open each file while listing, and flag any that will not open, are empty, or are old AI summaries with no sources. Such a summary is not a source, and whether to delete it is the user's choice.

## Folders

Create a folder when there is something to put in it.

```text
notebook/
  home.md        the first page opened each day
  ideas/         written by the person
  excerpts/      found by AI, with passage and source
  reading/       one note per source read; a folder for a book read chapter by chapter
  cards/         one page per source or dataset
  papers/        one page per paper, with its citation check
  drafts/        outlines and drafts
  texts/         full text, when the collection is too small for a library

library/
  texts/         a folder per source
  sources.csv    where it came from, when, how long to keep it
  tools/         programs
  methods/       how a kind of task is done, and what has gone wrong before
```

- PDFs of books and articles belong in a reference manager such as Zotero. Both folders only link to them.
- Data tables and analysis code stay in their own project folders, with one card in the notebook.
- Once a draft has become a Word file, edit only the Word file and drop the earlier draft.

## Whether to save a text

Ask in this order and stop at the first answer:

1. **Is the full text searchable online?** If so, save only the reference and link. Keep a copy only to count words or to search decades in one pass. Passages that will be quoted word for word may also be kept while the paper is being written, so that they can be checked.
2. **If not, will it be used repeatedly?** Then turn it into text and keep it. Material that exists only as page images, behind a login or on paper is the most worth saving.
3. **Is it only for extracting data?** It can go once the data has been checked.

Page images that can be downloaded again need only their address. Add a line to the source list for everything kept, saying how long to keep it.

Full text still under copyright stays on the user's own computer, out of any folder that will be published. Interviews, patient records and unpublished data may come with promises about who can see them. Ask the user whether an AI may read them before they go in the library.

## Scanned books

- Run text recognition on a book when it is about to be read, not on the whole shelf.
- Keep the original page numbers in the text as `[p. 12]` at the start of each page, so that a copied passage carries its page with it.
- Recognised text contains errors. Use it to find and read, and quote from the page itself.

## Cards and the home page

A card holds what rarely changes: what the source is, what it covers, what is missing, how to see the original, where it is stored. "What is missing" earns its place most often, because it is the first thing to check when a search comes back empty. See `assets/card-source.md` and `assets/card-paper.md`.

The home page holds only what is needed daily: papers in progress and their next step, books being read, recently edited notes, a way into all the cards. See `assets/home.md`. Do not list hundreds of unchecked excerpts there. That list will never be finished, and people stop looking at it.

## Two layers of rules

AI tools read their rules file in every conversation, and the longer it is, the more easily a rule gets missed. So write two layers:

- **Global.** What applies whatever the task. Aim for one page.
- **By task.** Everything else, one file per kind of task, read only when that task comes up.

One question decides the layer: would this rule still apply while doing something entirely unrelated? If yes, it is global. If no, it goes in a task file, and the global page gets one table row saying which task reads which file.

Phrase the task column the way the user would actually ask, so that the AI recognises it. State each rule in one place only.

See `assets/rules.md`. Codex reads `AGENTS.md` and Claude Code reads `CLAUDE.md`. To serve both, write the rules in `AGENTS.md` and put the single line `@AGENTS.md` in `CLAUDE.md`.
