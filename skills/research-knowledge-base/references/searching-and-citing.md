# Searching, recording excerpts, checking quotations

## Contents

- Where to look, in order
- Varying the search terms
- When nothing turns up
- Recording an excerpt
- What each kind of citation requires
- The quotation checker

## Where to look, in order

1. The user's own notes and excerpts, which already carry their sources.
2. Books and articles in the reference manager.
3. Full text on this computer.
4. Specialist databases.
5. The open web.

Stop when there is enough. Before resting a conclusion on a passage, open it and read around it instead of relying on the few words shown in the search results.

## Varying the search terms

- **Spelling and script.** Try historical and modern forms, British and American spelling, abbreviations and full names. For Japanese, try old and new characters, such as 範圍 and 範囲. For Chinese, try traditional and simplified.
- **Names.** One thing may go by several names, in different periods or different fields. Take the term from a document already in hand, then search for that.
- **Recognition errors.** Text made from scans has mistakes in it. If a whole phrase fails, try the words around it, or a shorter piece.

## When nothing turns up

Rule these out before writing "none":

1. Is that year, issue or topic covered at all? Check "What is missing" on the card. If there is no card, open the text and see where it begins, ends and breaks off.
2. Is the search itself working? In the same place and period, look for a word that must be there. If that fails too, the search is at fault.
3. Have other spellings and names been tried?

Then add a row to "Where I have looked" on the paper's card: date, what was wanted, where and with which terms, result. It saves repeating the search, and lets the paper state exactly how far the search went.

Write "no result in this collection, for these terms, in these years", not "it did not exist".

## Recording an excerpt

An excerpt has a one-line description, the passage, its source, the page and a link. See `assets/excerpt.md`. Two examples:

```text
## The Meiji Constitution allowed freedom of publication only within the limits of law

> 日本臣民ハ法律ノ範圍內ニ於テ言論著作印行集會及結社ノ自由ヲ有ス

- Source: Constitution of the Empire of Japan (1889), Article 29
- Link: https://ndl.go.jp/constitution/etc/j02.html

## Darwin names his principle "natural selection"

> I have called this principle, by which each slight variation, if useful, is preserved, by the term of Natural Selection, in order to mark its relation to man's power of selection.

- Source: Charles Darwin, On the Origin of Species, 1st ed. (1859)
- Page: 61
- Link: https://darwin-online.org.uk/Variorum/1859/1859-61-dns.html
```

Name the edition. The same passage in Darwin's fifth edition (1869, p. 72) goes on to say that "Survival of the Fittest" is the more accurate expression, which is not in the first.

- Copy the passage as printed. Do not modernise spelling or add punctuation. Mark omissions with an ellipsis.
- Put interpretation in the description, not in the passage.
- If it comes from someone else's quotation, say so: "quoted in", with author and page.
- An unchecked excerpt is a lead. There is no need to press the user to check them all.

## What each kind of citation requires

| What is being cited | Requirement |
|---|---|
| The text of a law, or any wording that is itself the point, such as a questionnaire item or a formal definition | Identical, including spelling and punctuation, to the edition used |
| A passage in quotation marks | Identical. Any change of spelling or punctuation is explained in a note on conventions |
| A figure or result | Value, unit, and what it refers to (which group, period and table) all match the page |
| An argument from a book or article | Put in the user's own words, with author, year and page at the point where it is used |

An argument may not be copied unless it is put in quotation marks. When checking a draft, compare the sentences without quotation marks against the user's excerpts as well, because the checker below does not. If one closely follows a source, point it out and let the user choose between rewriting it and quoting it. After rewriting, check that the meaning has survived.

**Check only what ends up in the paper.** Enter each item in the citation check (`assets/citation-check.md`): the sentence in the draft, the passage and its source, a link to the page. The person ticks it after opening the original. The AI never ticks it for them.

## The quotation checker

`scripts/check_quotes.py` compares the quotations and block quotes in a manuscript with source texts on this computer. It needs only Python, installs nothing and changes no files.

```bash
python3 scripts/check_quotes.py manuscript.docx folder-of-sources
```

Manuscript and sources may be `.md`, `.txt` or `.docx`. Give it original texts only, not notes or summaries. There are four results:

| Result | Meaning | What to do |
|---|---|---|
| exact | Every character matches | Nothing |
| spelling only | Differs only in old or new character forms, punctuation, width or capitals | Correct it for a law. For other sources, follow the paper's conventions |
| differs | A similar passage exists, but the wording is not the same | Read the differences shown and go back to the page. Differences of form only are listed last |
| not found | The passage is not in the sources given | The source may simply be missing from the folder, so this is not proof of a mistake |

It does not cover:

- Paraphrase without quotation marks, figures, or whether the reference itself is right.
- Very short quotations (under 5 characters in Chinese or Japanese, under 20 letters otherwise), and text in 『』, which is often a title.
- Matching traditional with simplified Chinese.
- Files in other encodings. Save sources as UTF-8. The checker says when it cannot read one.
- Recognition errors in the local text. "Exact" means the same as this copy, so a formal quotation still has to be read against the page.
