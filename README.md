<details name="lang" open>
<summary>English</summary>

<p align="center" id="en">
  <a href="#user-content-en"><img src="assets/lang-en-on.svg" width="104" height="34" alt="English (this page)"></a>
  <a href="#user-content-zh"><img src="assets/lang-zh-off.svg" width="104" height="34" alt="中文"></a>
  <a href="#user-content-ja"><img src="assets/lang-ja-off.svg" width="104" height="34" alt="日本語"></a>
</p>

# Research skills

Two agent skills for research. Install both or only one:

- **[Historical source extraction](docs/historical-source-extraction.md#user-content-en):** turns printed sources on modern Japan and China into data you can use directly.
- **[Research knowledge base](docs/research-knowledge-base.md#user-content-en):** keeps, reads, searches and cites research material in any field.

They work in Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and other tools that support agent skills. See [how to install them](#user-content-en-install) below.

## <a id="en-where"></a>Where they fit in a research project

![Five stages of a research project. Finding material: research knowledge base. Extracting data: historical source extraction. Reading and notes: research knowledge base. Writing and citing: research knowledge base. Keeping it in order: research knowledge base.](assets/research-en.svg)

When sources have to become data, use historical source extraction. For the other stages, use the research knowledge base. Extracted data get a card there, which says where they come from, what they cover and what is missing, so that they are ready when you write.

## <a id="en-which"></a>Find it by task

| Task | Go to |
|---|---|
| Make data from yearbooks or directories, without knowing where to begin | Source extraction: [Design](docs/historical-source-extraction.md#user-content-en-design) |
| Find out what a set of volumes holds and what is missing | Source extraction: [Inventory](docs/historical-source-extraction.md#user-content-en-inventory) |
| Cut statistical tables or vertical directories into cells | Source extraction: [Cutting](docs/historical-source-extraction.md#user-content-en-cutting) |
| Fix what OCR missed or misread | Source extraction: [Reading](docs/historical-source-extraction.md#user-content-en-reading) |
| List events from notices and reports | Source extraction: [Notices and reports](docs/historical-source-extraction.md#user-content-en-events) |
| Find out where an existing dataset is wrong | Source extraction: [Checking existing data](docs/historical-source-extraction.md#user-content-en-audit) |
| Follow the same firm over years and sources | Source extraction: [Linking](docs/historical-source-extraction.md#user-content-en-linking) |
| Give scattered material a place | Knowledge base: [Setting up](docs/research-knowledge-base.md#user-content-en-setup) |
| Know whether a paper deserves close reading | Knowledge base: [Summarising one source](docs/research-knowledge-base.md#user-content-en-summary) |
| See why several papers disagree | Knowledge base: [Comparing several sources](docs/research-knowledge-base.md#user-content-en-compare) |
| Say what you think and have it written down | Knowledge base: [Writing down your own ideas](docs/research-knowledge-base.md#user-content-en-notes) |
| Find a sentence you once read | Knowledge base: [Searching](docs/research-knowledge-base.md#user-content-en-search) |
| Check quotations and figures before submitting | Knowledge base: [Checking citations](docs/research-knowledge-base.md#user-content-en-cite) |

## <a id="en-install"></a>Installing

### The simplest way

Run this line, then choose the skills and the tools. It needs Node.js.

```bash
npx skills add zhuhao1231/research-skills
```

For one skill only, give its name:

```bash
npx skills add zhuhao1231/research-skills --skill historical-source-extraction
npx skills add zhuhao1231/research-skills --skill research-knowledge-base
```

### Codex

Use the line above, or install them as plugins. For one skill only, leave out the other line:

```bash
codex plugin marketplace add zhuhao1231/research-skills
codex plugin add historical-source-extraction@research-skills
codex plugin add research-knowledge-base@research-skills
```

Or ask inside Codex:

```text
$skill-installer install https://github.com/zhuhao1231/research-skills/tree/main/skills/research-knowledge-base
```

Then just say what you need. To call a skill by name, type `$` and choose it. If it does not appear, restart Codex.

### Claude Code

Use the line above, or install them as plugins. For one skill only, leave out the other line:

```bash
claude plugin marketplace add zhuhao1231/research-skills
claude plugin install historical-source-extraction@research-skills
claude plugin install research-knowledge-base@research-skills
```

Then just say what you need. To call a skill by name, type `/` and choose it.

### Claude app and claude.ai

Download [historical-source-extraction.zip](download/historical-source-extraction.zip) or [research-knowledge-base.zip](download/research-knowledge-base.zip). Turn on code execution in the settings, open **Plugins**, choose **Add**, then **Upload plugin**. If the sidebar shows **Customize** instead, go to **Skills**, click **+**, and upload it there.

### By hand

Copy the whole folder you need from [skills](skills/) to one of these places:

| Tool | For all projects | For one project |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

The skills are written in English, and you can use them in any language.

## Licence and citation

[MIT](LICENSE). You may use and change it if you keep the copyright notice.

```text
Zhu, Hao (朱浩). Research skills, version 0.2.0. MIT License. https://github.com/zhuhao1231/research-skills
```

</details>

<details name="lang">
<summary>中文</summary>

<p align="center" id="zh">
  <a href="#user-content-en"><img src="assets/lang-en-off.svg" width="104" height="34" alt="English"></a>
  <a href="#user-content-zh"><img src="assets/lang-zh-on.svg" width="104" height="34" alt="中文（当前页面）"></a>
  <a href="#user-content-ja"><img src="assets/lang-ja-off.svg" width="104" height="34" alt="日本語"></a>
</p>

# 研究技能

做研究时用的两个 AI 技能，可以一起装，也可以只装一个：

- **[史料提取](docs/historical-source-extraction.md#user-content-zh)：** 把近代中日的印刷史料整理成可以直接用的数据。
- **[研究知识库](docs/research-knowledge-base.md#user-content-zh)：** 存放、阅读、检索和引用研究资料，任何领域都适用。

Claude Code、Codex、Cursor、Gemini CLI、GitHub Copilot 等支持技能（Agent Skills）的工具都能用，[安装办法](#user-content-zh-install)在后面。

## <a id="zh-where"></a>用在研究的哪一步

![做一项研究的五步。找资料：研究知识库。提取数据：史料提取。读和记：研究知识库。写作和引用：研究知识库。保存和维护：研究知识库。](assets/research-zh.svg)

史料需要变成数据时，用史料提取；其余各步用研究知识库。提取好的数据，在知识库里留一张卡，写明它从哪来、覆盖什么、缺什么，写论文时就能接着用。

## <a id="zh-which"></a>按要做的事查找

| 想做的事 | 看这里 |
|---|---|
| 用一套年鉴或名录做数据，不知道从哪开始 | 史料提取：[设计](docs/historical-source-extraction.md#user-content-zh-design) |
| 弄清一套书里有什么、缺什么 | 史料提取：[清点](docs/historical-source-extraction.md#user-content-zh-inventory) |
| 把统计表或竖排名录切成一格一格 | 史料提取：[切割](docs/historical-source-extraction.md#user-content-zh-cutting) |
| 补 OCR 漏掉的、读错的 | 史料提取：[识读](docs/historical-source-extraction.md#user-content-zh-reading) |
| 从公告、报告里整理出一件件事 | 史料提取：[公告和报告](docs/historical-source-extraction.md#user-content-zh-events) |
| 查一份已有的数据错在哪里 | 史料提取：[检查已有的数据](docs/historical-source-extraction.md#user-content-zh-audit) |
| 把不同年份、不同史料里的同一家连起来 | 史料提取：[连接](docs/historical-source-extraction.md#user-content-zh-linking) |
| 给散乱的资料定一个放法 | 研究知识库：[搭建](docs/research-knowledge-base.md#user-content-zh-setup) |
| 知道一篇论文值不值得细读 | 研究知识库：[总结一份资料](docs/research-knowledge-base.md#user-content-zh-summary) |
| 弄清几篇论文为什么说法不同 | 研究知识库：[比较几份资料](docs/research-knowledge-base.md#user-content-zh-compare) |
| 把想到的说出来，记成笔记 | 研究知识库：[记下自己的想法](docs/research-knowledge-base.md#user-content-zh-notes) |
| 找出在哪里读到过的一句话 | 研究知识库：[查找](docs/research-knowledge-base.md#user-content-zh-search) |
| 投稿前核对引文和数字 | 研究知识库：[核对引用](docs/research-knowledge-base.md#user-content-zh-cite) |

## <a id="zh-install"></a>安装

### 最简单的办法

运行下面这行，按提示选择要装的技能和工具。需要 Node.js。

```bash
npx skills add zhuhao1231/research-skills
```

只装一个时，写明名字：

```bash
npx skills add zhuhao1231/research-skills --skill historical-source-extraction
npx skills add zhuhao1231/research-skills --skill research-knowledge-base
```

### Codex

可以用上面的办法，也可以作为插件安装。只要一个时，省掉另一行：

```bash
codex plugin marketplace add zhuhao1231/research-skills
codex plugin add historical-source-extraction@research-skills
codex plugin add research-knowledge-base@research-skills
```

或者在 Codex 里直接说：

```text
$skill-installer 安装 https://github.com/zhuhao1231/research-skills/tree/main/skills/research-knowledge-base
```

装好以后，说明要做什么就行。想指定用哪个，输入 `$` 再选。没有出现时，重新启动 Codex。

### Claude Code

可以用上面的办法，也可以作为插件安装。只要一个时，省掉另一行：

```bash
claude plugin marketplace add zhuhao1231/research-skills
claude plugin install historical-source-extraction@research-skills
claude plugin install research-knowledge-base@research-skills
```

装好以后，说明要做什么就行。想指定用哪个，输入 `/` 再选。

### Claude 应用和 claude.ai

下载 [historical-source-extraction.zip](download/historical-source-extraction.zip) 或 [research-knowledge-base.zip](download/research-knowledge-base.zip)。先在设置里打开代码执行，再进入 **Plugins**，点 **Add**，选 **Upload plugin**。如果侧栏显示的是 **Customize**，就进入 **Skills**，点 **+** 上传。

### 手动安装

把 [skills](skills/) 里要用的那个文件夹整个复制到下面的位置：

| 工具 | 所有项目都能用 | 只在一个项目里用 |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

技能的内容用英文写，用中文提问即可。

## 许可和引用

采用 [MIT 许可](LICENSE)，可以自由使用和修改，但要保留版权声明。

```text
Zhu, Hao (朱浩). Research skills, version 0.2.0. MIT License. https://github.com/zhuhao1231/research-skills
```

</details>

<details name="lang">
<summary>日本語</summary>

<p align="center" id="ja">
  <a href="#user-content-en"><img src="assets/lang-en-off.svg" width="104" height="34" alt="English"></a>
  <a href="#user-content-zh"><img src="assets/lang-zh-off.svg" width="104" height="34" alt="中文"></a>
  <a href="#user-content-ja"><img src="assets/lang-ja-on.svg" width="104" height="34" alt="日本語（表示中）"></a>
</p>

# 研究スキル

研究に使う、AI エージェント用のスキルが二つあります。両方でも、片方だけでも入れられます。

- **[史料データ抽出](docs/historical-source-extraction.md#user-content-ja)：** 近代日本と中国の印刷史料を、そのまま使えるデータにします。
- **[研究ナレッジベース](docs/research-knowledge-base.md#user-content-ja)：** 研究資料を保管し、読み、検索し、引用します。分野は問いません。

Claude Code、Codex、Cursor、Gemini CLI、GitHub Copilot など、スキル（Agent Skills）に対応するツールで動きます。[入れ方](#user-content-ja-install)は後ろにあります。

## <a id="ja-where"></a>研究のどの段階で使うか

![研究の五つの段階。資料を探す：研究ナレッジベース。データにする：史料データ抽出。読んで記す：研究ナレッジベース。書いて引用する：研究ナレッジベース。保管と手入れ：研究ナレッジベース。](assets/research-ja.svg)

史料をデータにするときは、史料データ抽出を使います。ほかの段階では、研究ナレッジベースを使います。できたデータは、出どころ、範囲、欠けているものを書いたカードをナレッジベースに一枚作っておくと、論文を書くときにそのまま使えます。

## <a id="ja-which"></a>したいことから探す

| したいこと | 見るところ |
|---|---|
| 年鑑や名簿からデータを作りたいが、始め方が分からない | 史料データ抽出：[設計](docs/historical-source-extraction.md#user-content-ja-design) |
| 何冊もの本に何があり、何が欠けているかを知る | 史料データ抽出：[一覧作り](docs/historical-source-extraction.md#user-content-ja-inventory) |
| 統計表や縦書きの名簿をセルに切り分ける | 史料データ抽出：[切り分け](docs/historical-source-extraction.md#user-content-ja-cutting) |
| OCR が落とした所、読み違えた所を直す | 史料データ抽出：[読み取り](docs/historical-source-extraction.md#user-content-ja-reading) |
| 告示や報告から出来事を一件ずつ取り出す | 史料データ抽出：[告示と報告](docs/historical-source-extraction.md#user-content-ja-events) |
| すでにあるデータのどこが誤っているかを調べる | 史料データ抽出：[すでにあるデータを調べる](docs/historical-source-extraction.md#user-content-ja-audit) |
| 年や史料をまたいで同じ会社をつなぐ | 史料データ抽出：[接続](docs/historical-source-extraction.md#user-content-ja-linking) |
| 散らばった資料の置き方を決める | 研究ナレッジベース：[作る](docs/research-knowledge-base.md#user-content-ja-setup) |
| 論文をじっくり読むべきか知る | 研究ナレッジベース：[一つの資料を要約する](docs/research-knowledge-base.md#user-content-ja-summary) |
| 論文によって言うことが違う理由を知る | 研究ナレッジベース：[いくつかの資料を比べる](docs/research-knowledge-base.md#user-content-ja-compare) |
| 思いついたことを話して、ノートに残す | 研究ナレッジベース：[自分の考えを書き留める](docs/research-knowledge-base.md#user-content-ja-notes) |
| どこかで読んだ一文を探す | 研究ナレッジベース：[探す](docs/research-knowledge-base.md#user-content-ja-search) |
| 投稿前に引用と数値を確かめる | 研究ナレッジベース：[引用を確かめる](docs/research-knowledge-base.md#user-content-ja-cite) |

## <a id="ja-install"></a>インストール

### いちばん簡単な方法

次の1行を実行し、入れるスキルとツールを選びます。Node.js が必要です。

```bash
npx skills add zhuhao1231/research-skills
```

一つだけ入れるときは、名前を書きます。

```bash
npx skills add zhuhao1231/research-skills --skill historical-source-extraction
npx skills add zhuhao1231/research-skills --skill research-knowledge-base
```

### Codex

上の方法のほか、プラグインとしても入れられます。一つだけなら、もう一方の行は省いてください。

```bash
codex plugin marketplace add zhuhao1231/research-skills
codex plugin add historical-source-extraction@research-skills
codex plugin add research-knowledge-base@research-skills
```

Codex の中で、次のように頼むこともできます。

```text
$skill-installer https://github.com/zhuhao1231/research-skills/tree/main/skills/research-knowledge-base をインストール
```

あとは、したいことを伝えるだけです。名前で呼び出すときは `$` を入力して選びます。出てこないときは Codex を再起動してください。

### Claude Code

上の方法のほか、プラグインとしても入れられます。一つだけなら、もう一方の行は省いてください。

```bash
claude plugin marketplace add zhuhao1231/research-skills
claude plugin install historical-source-extraction@research-skills
claude plugin install research-knowledge-base@research-skills
```

あとは、したいことを伝えるだけです。名前で呼び出すときは `/` を入力して選びます。

### Claude アプリと claude.ai

[historical-source-extraction.zip](download/historical-source-extraction.zip) か [research-knowledge-base.zip](download/research-knowledge-base.zip) をダウンロードします。設定でコード実行を有効にし、**Plugins** を開いて **Add**、**Upload plugin** の順に選びます。サイドバーに **Customize** と表示される場合は、**Skills** の **+** からアップロードします。

### 手動

[skills](skills/) から使うフォルダーを選び、次の場所にコピーします。

| ツール | すべてのプロジェクトで使う | 一つのプロジェクトで使う |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |

スキルの本文は英語ですが、日本語で指示できます。

## ライセンスと引用

[MIT ライセンス](LICENSE)です。著作権表示を残せば、自由に利用・改変できます。

```text
Zhu, Hao (朱浩). Research skills, version 0.2.0. MIT License. https://github.com/zhuhao1231/research-skills
```

</details>
