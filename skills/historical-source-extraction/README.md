# Historical source extraction

Turns printed historical sources, especially those of modern Japan and China, into tables in which every value can be traced to its page. It is for statistical tables, directories and lists, notices and reports, and records of relations between people, firms or places.

Ask for the data you need, for example:

- "Turn these yearbook scans into one table, with the page for each figure."
- "The rows of this table do not add up to the printed total. Find out which cell is wrong."
- 「この名鑑をデータベースにしたい」
- 「把这批公告整理成事件表」

The work goes from project design and an inventory of the volumes through cutting, reading, assembly, cross-checks and linking to a finished table with a data note. Any step can be used on its own. A clean modern page does not need this skill.

## What runs and what is sent

The instructions need no installation. The Python scripts run only when they are needed, and their packages are listed at the top of each. Two of them use the network:

- `ndl_harvest.py` downloads public text from the National Diet Library's Next Digital Library.
- `paddle_vl.py` sends page images to Baidu's PaddleOCR service and needs your own account. The other ways of reading do not use it, and the skill asks before sending images anywhere.

A page with pictures and worked examples, in English, Chinese and Japanese: https://github.com/zhuhao1231/research-skills/blob/main/docs/historical-source-extraction.md

MIT License. Hao Zhu (朱浩)
