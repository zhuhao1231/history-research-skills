#!/usr/bin/env python3
"""Compare the quotations in a manuscript with the source texts on this computer.
把稿子里加引号的话和引用段，跟本机的原文比一遍。

    python3 check_quotes.py MANUSCRIPT SOURCE [SOURCE ...]

MANUSCRIPT is one .md, .txt or .docx file; each SOURCE is such a file or a folder of them.
Needs Python 3.9 or later and nothing else. It reads files and changes none.

What counts as a quotation: text in 「」, “” or straight "", and Markdown block quotes (lines starting with >).
『』 is skipped because it often holds a book title, and very short quotations are skipped and counted.
An ellipsis or 〔中略〕 splits a quotation into parts, which must occur in that order in one source.
The exit code is 1 when something differs or was not found, and 0 otherwise.
"""
import argparse
import re
import sys
import unicodedata
import zipfile
from difflib import SequenceMatcher
from pathlib import Path
from xml.etree import ElementTree

SAME, VARIANT, DIFFERENT, MISSING = ('一致 / exact', '只差字形 / spelling only', '对不上 / differs', '没找到 / not found')
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
TYPES = {'.md', '.txt', '.docx'}
CUT = re.compile(r'(?:…|\.{3,}|・{3,}|[（(〔［\[](?:中|前|後|后|以下)?(?:略|省略)[）)〕］\]])+')
PAGE = re.compile(r'[［\[]\s*(?:pp?\.?\s*(\d+)|(\d+)\s*[頁页])\s*[］\]]', re.I)
CJK = re.compile(r'[\u3040-\u30ff\u3400-\u9fff\uf900-\ufaff]')
MIN_CJK, MIN_LATIN = 5, 20      # shorter ones are mostly single terms, not quotations

# Old form followed by new form (kyūjitai, common variants). Simplified Chinese is not covered.
_PAIRS = (
    '乘乗 亂乱 亞亜 佛仏 來来 假仮 傳伝 僞偽 僱雇 價価 儉倹 兒児 內内 兩両 册冊 冲沖 剩剰 劍剣 劑剤 勞労 勳勲 勵励 勸勧 區区 '
    '卷巻 卻却 卽即 參参 單単 嚴厳 囑嘱 圈圏 國国 圍囲 圓円 圖図 團団 堯尭 增増 墮堕 壓圧 壘塁 壞壊 壤壌 壯壮 壹壱 壽寿 奧奥 '
    '姊姉 姙妊 孃嬢 學学 寢寝 實実 寫写 寬寛 寶宝 將将 專専 對対 屆届 屬属 峽峡 嶽岳 巖巌 巢巣 帶帯 廢廃 廣広 廳庁 彈弾 彌弥 '
    '彥彦 徑径 從従 徵徴 德徳 恆恒 惠恵 惡悪 愼慎 慘惨 應応 懷懐 戀恋 戰戦 戲戯 戶戸 戾戻 拂払 拔抜 拜拝 挾挟 插挿 揭掲 搖揺 '
    '搜捜 擇択 擊撃 擔担 據拠 擧挙 擴拡 攜携 攝摂 收収 效効 敍叙 敕勅 數数 斷断 旣既 晉晋 晝昼 曆暦 曉暁 曾曽 會会 條条 棧桟 '
    '榮栄 槪概 樂楽 樓楼 樞枢 樣様 橫横 檢検 櫻桜 權権 歐欧 歡歓 步歩 歲歳 歷歴 歸帰 殘残 殼殻 毆殴 每毎 氣気 涉渉 淚涙 淨浄 '
    '淸清 淺浅 渴渇 溪渓 溫温 滯滞 滿満 潛潜 澁渋 澤沢 濕湿 濟済 濱濵 瀧滝 瀨瀬 灣湾 燈灯 燒焼 營営 爐炉 爭争 爲為 犧犠 狀状 '
    '狹狭 獨独 獵猟 獸獣 獻献 甁瓶 畫画 當当 疊畳 癡痴 發発 盜盗 盡尽 眞真 硏研 碎砕 礙碍 祕秘 祿禄 禪禅 禮礼 稅税 稱称 稻稲 '
    '穗穂 穩穏 穰穣 竊窃 竝並 粹粋 絲糸 經経 綠緑 緣縁 縣県 縱縦 總総 繩縄 繪絵 繫繋 繼継 續続 纖繊 缺欠 羣群 联聯 聰聡 聲声 '
    '聽聴 肅粛 脫脱 腦脳 膽胆 臟臓 臺台 與与 舊旧 舍舎 舖舗 艷艶 莊庄 莖茎 萬万 薰薫 藏蔵 藝芸 藥薬 處処 虛虚 號号 螢蛍 蟲虫 '
    '蠶蚕 蠻蛮 衞衛 裝装 襃褒 覺覚 覽覧 觀観 觸触 謠謡 證証 譯訳 譽誉 讀読 變変 讓譲 豐豊 豫予 貳弐 賣売 賤賎 質貭 賴頼 贊賛 '
    '踐践 蹟跡 輕軽 轉転 辨弁 辭辞 遙遥 遞逓 遲遅 邊辺 郞郎 鄕郷 醉酔 醫医 釀醸 釋釈 銳鋭 錄録 錢銭 鎭鎮 鐵鉄 鑄鋳 鑛鉱 閒間 '
    '關関 陷陥 隨随 險険 隱隠 隸隷 雙双 雜雑 霸覇 靈霊 靑青 靜静 顏顔 顯顕 飮飲 餘余 餠餅 騷騒 驅駆 驗験 驛駅 髓髄 體体 髮髪 '
    '鬭闘 鷄鶏 鹼鹸 鹽塩 麥麦 麴麹 麵麺 黃黄 黑黒 默黙 點点 黨党 齊斉 齋斎 齒歯 齡齢 龍竜 龜亀'
)
FOLD = {p[0]: p[1] for p in ''.join(_PAIRS).split()}


def docx_text(path):
    out = []
    with zipfile.ZipFile(path) as z:
        for name in ('word/document.xml', 'word/footnotes.xml', 'word/endnotes.xml'):
            if name not in z.namelist():
                continue
            for p in ElementTree.fromstring(z.read(name)).iter('{%s}p' % W):
                out.append(''.join(t.text or '' for t in p.iter('{%s}t' % W)))
    return '\n'.join(out)



def read(path):
    if path.suffix.lower() == '.docx':
        return docx_text(path)
    raw = path.read_bytes()
    return raw.decode('utf-16' if raw[:2] in (b'\xff\xfe', b'\xfe\xff') else 'utf-8-sig')


def quotations(text):
    """[(line number, quotation)], block quotes first taken out so that marks inside them are not read twice."""
    found, rest, block, start = [], [], [], 0
    for n, line in enumerate(text.split('\n') + [''], 1):
        m = re.match(r'\s*>\s?(.*)', line)
        if m:
            start = start or n
            if not re.match(r'\s*(?:[-*+—–]|出处|出處|出典|Source)', m[1]):      # a source line under the quotation
                block.append(m[1])
        elif block or start:
            found.append((start, '\n'.join(block)))
            block, start = [], 0
        rest.append('' if m else line)
    body = '\n'.join(rest)
    depth, at = 0, 0
    for i, ch in enumerate(body):
        if ch == '「':
            at = i + 1 if depth == 0 else at
            depth += 1
        elif ch == '」' and depth:
            depth -= 1
            if depth == 0:
                found.append((body.count('\n', 0, at) + 1, body[at:i]))
    for m in re.finditer(r'“([^”]+)”|"([^"\n]+)"', body):
        found.append((body.count('\n', 0, m.start()) + 1, m[1] or m[2]))
    return sorted(found)


def key(text, loose):
    """Text without spaces and page marks, plus where each character came from. Loose also folds form and drops punctuation."""
    text = PAGE.sub(lambda m: ' ' * len(m[0]), text)
    chars, where = [], []
    for i, ch in enumerate(text):
        for c in (unicodedata.normalize('NFKC', ch).casefold() if loose else ch):
            c = FOLD.get(c, c) if loose else c
            if c.isspace() or loose and unicodedata.category(c)[0] in 'PSCZ':
                continue
            chars.append(c)
            where.append(i)
    return ''.join(chars), where


class Source:
    def __init__(self, path):
        self.path, self.text = path, read(path)
        self.strict, self.strict_at = key(self.text, False)
        self.loose, self.loose_at = key(self.text, True)

    def place(self, i):
        """File name and the last page mark before position i of the text."""
        page = None
        for page in PAGE.finditer(self.text, 0, i + 1):
            pass
        return self.path.name + (f' p.{page[1] or page[2]}' if page else '')


def in_order(parts, whole):
    """Position of the first part when all parts occur in order, else -1."""
    first, at = -1, 0
    for p in parts:
        hit = whole.find(p, at)
        if hit < 0:
            return -1
        first, at = (hit if first < 0 else first), hit + len(p)
    return first


def tokens(text):
    """[(folded, as printed)]: characters for Chinese and Japanese, words for other scripts."""
    if CJK.search(text):
        k, where = key(text, True)
        return [(c, text[i]) for c, i in zip(k, where)]
    return [(key(w, True)[0], w) for w in text.split() if key(w, True)[0]]


def nearest(part, sources):
    """(share of the part found, source, start, end) for the passage most like the part."""
    cjk = bool(CJK.search(part))
    size, least = (3, 2) if cjk else (10, 5)
    best = (0, None, 0, 0)
    for s in sources:
        votes = {}
        for i in range(max(1, len(part) - size + 1)):
            at, seen = s.loose.find(part[i:i + size]), 0
            while at >= 0 and seen < 200:
                votes[(at - i) // 8] = votes.get((at - i) // 8, 0) + 1
                at, seen = s.loose.find(part[i:i + size], at + 1), seen + 1
        for v in sorted(votes, key=votes.get, reverse=True)[:3]:
            start = max(0, v * 8 - 8)
            end = min(len(s.loose), start + len(part) + 24)
            blocks = SequenceMatcher(None, part, s.loose[start:end], autojunk=False).get_matching_blocks()
            share = sum(b.size for b in blocks if b.size >= least) / len(part)
            if share > best[0]:
                best = (share, s, start, end)
    return best


def show(mine, theirs):
    return f'稿 draft [{mine}]  原 source [{theirs}]'


def differences(quoted, printed):
    mine, theirs = tokens(quoted), tokens(printed)
    gap = '' if CJK.search(quoted) else ' '
    ops = SequenceMatcher(None, [t[0] for t in mine], [t[0] for t in theirs], autojunk=False).get_opcodes()
    same = [k for k, op in enumerate(ops) if op[0] == 'equal']
    if not same:
        return []
    out, forms = [], []
    for k, (tag, a, b, c, d) in enumerate(ops):
        inside = same[0] < k < same[-1]
        if tag == 'equal':
            forms += [show(x, y) for (_, x), (_, y) in zip(mine[a:b], theirs[c:d]) if x != y]
        if tag == 'equal' or tag == 'insert' and not inside:
            continue
        if not inside:          # past the ends, show only as much of the source as was quoted
            c, d = (max(c, d - (b - a)), d) if k < same[0] else (c, min(d, c + b - a))
        lead = max(0, a - (4 if not gap else 2))
        before = gap.join(t[1] for t in mine[lead:a])
        old, new = gap.join(t[1] for t in mine[a:b]), gap.join(t[1] for t in theirs[c:d])
        out.append(show((before + gap + old).strip(), (before + gap + new).strip()))
    return out + list(dict.fromkeys(forms))         # wrong wording first, then differences of form only


def check(quote, sources):
    """(result, where in the sources, differences)"""
    parts = [p for p in CUT.split(quote) if key(p, True)[0]]
    for s in sources:
        hit = in_order([key(p, False)[0] for p in parts], s.strict)
        if hit >= 0:
            return SAME, s.place(s.strict_at[hit]), []
    loose = [key(p, True)[0] for p in parts]
    for s in sources:
        hit = in_order(loose, s.loose)
        if hit >= 0:
            return VARIANT, s.place(s.loose_at[hit]), forms(parts, s)
    notes, where = [], ''
    for printed, p in zip(parts, loose):
        if any(p in s.loose for s in sources):
            continue
        share, s, start, end = nearest(p, sources)
        if share < 0.6:
            return MISSING, '', []
        where = where or s.place(s.loose_at[min(start + 8, end - 1)])
        notes += differences(printed, s.text[s.loose_at[start]:s.loose_at[end - 1] + 1])
    return DIFFERENT, where, notes or ['各段都在，但不在同一份原文里，或先后不同 / parts found, but not in this order in one source']


def forms(parts, s):
    """The characters whose form differs, for a quotation that agrees otherwise."""
    out, at = [], 0
    for p in parts:
        k, where = key(p, True)
        hit = s.loose.find(k, at)
        at = hit + len(k)
        for i in range(len(k)):
            a, b = p[where[i]], s.text[s.loose_at[hit + i]]
            if a != b and show(a, b) not in out:
                out.append(show(a, b))
    return out or ['标点或空格不同 / punctuation or spacing']


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('manuscript', type=Path)
    ap.add_argument('source', type=Path, nargs='+')
    a = ap.parse_args()
    for p in [a.manuscript, *a.source]:
        if not p.exists():
            sys.exit(f'找不到 / no such file: {p}')
    if a.manuscript.suffix.lower() not in TYPES:
        sys.exit('稿子要是 .md、.txt 或 .docx / the manuscript must be .md, .txt or .docx')
    files = [f for p in a.source for f in (sorted(p.rglob('*')) if p.is_dir() else [p])]
    sources = []
    for f in files:
        if f.is_file() and f.suffix.lower() in TYPES and not f.name.startswith(('~$', '.')) and f.resolve() != a.manuscript.resolve():
            try:
                sources.append(Source(f))
            except (UnicodeDecodeError, zipfile.BadZipFile, ElementTree.ParseError):
                print(f'读不了，跳过 / cannot read, skipped: {f}')
        elif f in a.source:
            print(f'不能比这种文件，跳过 / not a .md, .txt or .docx, skipped: {f}')
    if not sources:
        sys.exit('没有可以比对的原文 / no source text to compare with')

    count, short = dict.fromkeys((SAME, VARIANT, DIFFERENT, MISSING), 0), 0
    for line, quote in quotations(read(a.manuscript)):
        k = key(quote, True)[0]
        if len(k) < (MIN_CJK if CJK.search(k) else MIN_LATIN):
            short += 1
            continue
        result, where, notes = check(quote, sources)
        count[result] += 1
        head = re.sub(r'\s+', ' ', quote).strip()
        print(f'{line:>5}  {result}  {head[:40]}{"…" if len(head) > 40 else ""}' + (f'  ← {where}' if where else ''))
        for n in notes[:12]:
            print(f'       {n}')
        if len(notes) > 12:
            print(f'       另有 {len(notes) - 12} 处 / {len(notes) - 12} more')
    print('\n' + '，'.join(f'{k} {v}' for k, v in count.items()) + f'；太短没有比 / too short, skipped {short}；原文 / sources {len(sources)}')
    return 1 if count[DIFFERENT] or count[MISSING] else 0


if __name__ == '__main__':
    sys.exit(main())
