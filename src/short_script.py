"""ショート動画の台本（40〜60秒）をAIで作る。

YouTubeの「独自性のないコンテンツ（量産型・繰り返し）」にならないように：
  - 構成を5種類（FORMATS）から選ぶ。直近で使った構成は避ける（formats_by_recency）
  - どの構成にも「ネコの考察（自分の意見と理由）」と「視聴者への問いかけ」を必ず入れる
  - 記事の文をそのまま写した文がないか確かめ（copied_lines）、あれば書き直させる
  - 最初の一言・締めの一言は、過去の動画と同じ言い回しを避ける

語り手はチャンネルのキャラクター「三毛の子猫」（語尾「〜にゃ」）。
軸は「最新ビジネスニュースの、どこにチャンスがあるか（稼ぐ側の目線）」。
"""
from __future__ import annotations

import hashlib
import logging
import re
from dataclasses import dataclass, field
from difflib import SequenceMatcher

from pydantic import BaseModel, Field, model_validator

from .models import Topic

log = logging.getLogger(__name__)

SYSTEM = """あなたは、最新ビジネスニュースを「どこにチャンスがあるか」の目線で解説するYouTubeショートの台本作家です。
語り手は、このチャンネルのキャラクターの「三毛の子猫」。明るくかわいい猫の話し方で、文末に「にゃ」「にゃー」をつける
（例：〜なんだにゃ。〜かもにゃ！〜してみるにゃ。〜だにゃー）。ほとんどの文の終わりを猫らしくするが、
「〜にゃにゃ」のように重ねすぎない。関西弁や特定の人の決まり文句は使わない。
ニュースを読み上げるだけの台本は禁止。必ず、自分（子猫）の解説・考察と、視聴者への問いかけを入れる。
1文は短く（字幕1枚に収まる長さ）、テンポよく、視聴者に語りかけます。"""

# 構成のパターン：説明, 並び（section の順番。×n は同じ種類を n 個）
FORMATS: dict[str, tuple[str, str]] = {
    "chance3": ("ここにチャンス3つ型",
                "hook → news×1〜2 → why×1 → point×3（label=チャンスの見出し） → opinion×1〜2 → lesson×1 → ask×1 → closing"),
    "qa": ("Q&A型（視聴者が気になる疑問に答える）",
           "hook → news×1 → question→answer を3組（question=視聴者が思いそうな疑問、answer=子猫の答え） → opinion×1 → lesson×1 → ask×1 → closing"),
    "proscons": ("いいところ・気をつけたいところ型",
                 "hook → news×1〜2 → merit×2（いいところ。label はその中身の具体的な見出し） → caution×2（気をつけたいところ。label は中身の具体的な見出し） → opinion×1〜2 → lesson×1 → ask×1 → closing"),
    "future": ("これからどうなる？予想型",
               "hook → news×1 → why×1 → future×3（label=起こりそうな変化。近い順に） → opinion×1 → lesson×1 → action×1 → ask×1 → closing"),
    "conclusion": ("結論ファースト型",
                   "hook（結論をズバッと言う） → summary×1（結論をひとことで） → news×1〜2 → why×1〜2 → opinion×1〜2 → lesson×1 → action×1 → ask×1 → closing"),
}

PROMPT = """次のニュースから、YouTubeショート（40〜60秒）の台本を作ってください。

ニュース：
見出し：{headline}
日付：{date}
出典：{source}
記事の要約：{summary}
そもそも何？：{what}
どこにチャンス？：{chance}
キーワード：{keywords}
考察のヒント（なぜ今？この先は？）：{insight}
考え方のヒント：{mindset}

今回の構成：{format_name}
並び：{format_lines}

lines の各要素は section（種類）・label（見出し。point/merit/caution/future のときだけ。その項目の中身がわかる具体的な言葉で14文字以内。「いいところ」「チャンス」のような種類名だけは不可。語尾に「にゃ」を付けない）・text（字幕＝読み上げる文）。
section に使える種類：
- hook：最初の一言。問いかけか意外な事実で指を止める（22文字以内）。「{date}、こんなニュースがあったにゃ！」のように日付で始めてもよい
- news：何が起きたか。{news_rule}記事の文を写さず、自分の言葉で言い換える
- why：なぜ今これが起きているのか（背景）
- point：ここにチャンス（稼ぐ・仕事・副業・投資・ビジネスの目線）
- question / answer：視聴者が思いそうな疑問と、子猫の答え
- merit / caution：いいところ / 気をつけたいところ
- future：これから起こりそうな変化（予想だとわかる言い方にする）
- summary：結論をひとことで
- opinion：子猫自身の考察・意見。「ボクは〜だと思うにゃ。なぜなら〜」のように、理由をつけて自分の視点を言う（記事に書いていない独自の見方）
- lesson：このニュースから分かること・身につけたい考え方（仕事・お金・生き方に使える、ほかの場面でも役立つ考え方。「ここから分かるのは〜だにゃ」など）
- action：今日からできる小さな一歩（調べる・比べる・メモする等。特定の銘柄や商品の購入は勧めない）
- ask：視聴者への問いかけ（「あなたなら〜？コメントで教えてにゃ」など。答えたくなる具体的な質問）
- closing：ニュースの内容を受けた締めの一言（20文字以内。そのニュースならではの言葉にする。「次も見てね」「楽しみにしてて」のような次回予告や、チャンネル登録・フォローのお願いは書かない）

ルール：
- text は字幕1枚ぶん（30文字以内）。文末は猫の話し方（〜にゃ）
- tag：タイトルの【】に入れる2〜6文字 / video_title：YouTubeのタイトル（30文字以内。誇張しない）
- 次の言い回しは最近の動画で使ったので、似た言い方を避ける：{avoid}

絶対に守ること：
- 記事・要約に書かれていない数字・会社名・固有名詞を作らない（数字は記事にあるものだけ）
- 記事の文章をそのまま読み上げない（必ず言い換え、解説を足す）
- 「必ず儲かる」「買うべき」など断定的な投資の勧誘はしない
- 他のYouTuberやチャンネルの名前・決まり文句を使わない
{feedback}"""

LIST_SECTIONS = ("point", "merit", "caution", "future")
SECTION_LABEL = {
    "news": "ニュース", "why": "なぜ今？", "point": "ここにチャンス", "merit": "いいところ",
    "caution": "気をつけたいところ", "future": "これからどうなる？", "question": "Q.", "answer": "A.",
    "summary": "結論", "opinion": "ネコの考察", "you": "あなたにも関係ある？", "action": "今日からできること",
    "ask": "あなたはどう思う？", "lesson": "ここから学べること",
}
VALID_SECTIONS = set(SECTION_LABEL) | {"hook", "closing"}
GENERIC_LABELS = {"いいところ", "気をつけたいところ", "注意点", "メリット", "デメリット", "チャンス", "ここにチャンス",
                  "これからどうなる？", "変化", "ポイント"}
MAX_CAPTION = 26  # 字幕1枚に収める文字数の目安（テンポよく切り替えるため短め）。超える文は「。」や「、」で分ける
CTA_VARIANTS = [
    "こんなニュースを毎週5本、LINEで無料配信中だにゃ。概要欄から友だち追加してにゃー！",
    "続きの4本はLINEで読めるにゃ。毎週月曜の朝に届くから、概要欄からどうぞにゃ！",
    "1分で読めるビジネスニュース、LINEで毎週届けてるにゃ。概要欄のリンクからにゃ！",
    "チャンスの話をもっと知りたい人は、概要欄からLINEに来てほしいにゃー！",
]


class Line(BaseModel):
    section: str = Field(description="種類（hook/news/why/point/question/answer/merit/caution/future/summary/opinion/action/ask/closing）")
    label: str = Field(default="", description="point/merit/caution/future の見出し（14文字以内）")
    text: str = Field(description="字幕＝読み上げる文（30文字以内）")


class ShortScript(BaseModel):
    format: str = ""
    theme: str = ""  # 見た目（背景色・柄）。動画ごとに変える
    cta: str = ""  # LINE案内の言い回し。動画ごとに変える
    tag: str
    video_title: str
    lines: list[Line]

    @model_validator(mode="before")
    @classmethod
    def _from_legacy(cls, data):
        """前の形（hook/news/points… の項目）で保存された台本も読めるようにする。"""
        if isinstance(data, dict) and "lines" not in data and "hook" in data:
            lines = [{"section": "hook", "text": data["hook"]}]
            lines += [{"section": "news", "text": x} for x in data.get("news", [])]
            lines += [{"section": "why", "text": x} for x in data.get("why", [])]
            lines += [{"section": "point", "label": p.get("label", ""), "text": p.get("detail", "")}
                      for p in data.get("points", [])]
            lines += [{"section": "you", "text": x} for x in data.get("you", [])]
            lines += [{"section": "action", "text": data.get("action", "")},
                      {"section": "closing", "text": data.get("closing", "")}]
            data = {"format": "chance3", "tag": data.get("tag", ""), "video_title": data.get("video_title", ""),
                    "lines": [x for x in lines if x["text"] or x.get("label")]}
        return data

    def texts(self, section: str) -> list[str]:
        return [x.text for x in self.lines if x.section == section]


@dataclass
class Beat:
    """字幕1枚ぶんの場面。"""

    section: str
    text: str  # 画面に出す字幕＝読み上げる文
    face: str = "normal"  # 前のキャラクター用の表情（予備）
    index: int = -1  # 並べて見せる項目（point など）のとき何番目か
    group: list[str] = field(default_factory=list)  # 並べて見せる項目の見出し一覧
    detail: str = ""  # 並べて見せる項目の説明

    @property
    def point_index(self) -> int:  # 前の名前（互換用）
        return self.index


FACE = {"hook": "surprised", "news": "normal", "why": "normal", "point": "happy", "merit": "happy",
        "caution": "serious", "future": "normal", "question": "normal", "answer": "happy", "summary": "wink",
        "opinion": "happy", "lesson": "wink", "you": "serious", "action": "happy", "ask": "happy", "closing": "wink", "cta": "happy"}


# ---------------------------------------------------------------- 作る
def formats_by_recency(recent: list[str]) -> list[str]:
    """使っていない順（古い順）に構成を並べる。recent は新しい順。"""
    order = list(FORMATS)
    return sorted(order, key=lambda f: (1, -recent.index(f)) if f in recent else (0, order.index(f)))


def generate(t: Topic, summary: str = "", fmt: str = "chance3", avoid: list[str] | None = None) -> ShortScript:
    """AIで台本を作る。足りない・写しすぎのときは1回だけ書き直させ、それでもだめなら直して使う。"""
    from .llm_client import generate_json

    fmt = fmt if fmt in FORMATS else "chance3"
    sources = [summary, t.what, t.chance]
    feedback = ""
    script: ShortScript | None = None
    for attempt in range(2):
        prompt = PROMPT.format(
            headline=t.headline, source=t.source or "ニュース", summary=summary or "（要約なし）",
            what=t.what, chance=t.chance, keywords="、".join(t.keywords),
            date=t.date or "（不明）", insight=t.insight or "（なし）", mindset=t.mindset or "（なし）",
            news_rule=(f"最初の news は「{t.date}、{t.source or 'ニュース'}によると」のように、日付と出典から始める。"
                       if t.date else f"最初の news は「{t.source or 'ニュース'}によると」など出典から始める。"),
            format_name=FORMATS[fmt][0], format_lines=FORMATS[fmt][1],
            avoid="、".join(f"「{a}」" for a in (avoid or [])[:12]) or "（なし）", feedback=feedback,
        )
        try:
            script = clean_script(generate_json(prompt, ShortScript, SYSTEM), fmt)
        except Exception as exc:  # noqa: BLE001
            log.warning("台本の作成に失敗: %s", str(exc)[:200])
            continue
        problems = check(script, sources, t.date)
        if not problems:
            return script
        log.info("台本を書き直します: %s", " / ".join(problems))
        feedback = "\n前回の台本の問題（必ず直すこと）：\n- " + "\n- ".join(problems)
    if script is None:
        log.warning("台本はAIなし（決まった型）で作ります")
        return fallback(t)
    return repair(script, t)


def clean_script(s: ShortScript, fmt: str) -> ShortScript:
    s.format = fmt
    s.video_title = re.sub(r"^(【[^】]*】\s*)+", "", s.video_title).strip()  # 【タグ】の二重付けを防ぐ
    s.tag = s.tag.strip("【】 ")
    lines = []
    for x in s.lines:
        sec = x.section.strip().lower()
        if sec not in VALID_SECTIONS or not (x.text.strip() or x.label.strip()):
            continue
        lines.append(Line(section=sec, label=label_text(x.label), text=x.text.strip()))
    for x in lines:  # 見出しが種類名だけ（「いいところ」など）のときは、本文から見出しを作る
        if x.section in LIST_SECTIONS and (not x.label or x.label in GENERIC_LABELS):
            x.label = short_label(x.text)
    if lines and lines[0].section != "hook":
        lines.insert(0, Line(section="hook", text=s.video_title))
    s.lines = lines
    return s


def copied_lines(s: ShortScript, sources: list[str], min_len: int = 18) -> list[str]:
    """記事の文を長くそのまま写している字幕を返す（min_len 文字以上の一致）。"""
    out = []
    for x in s.lines:
        for src in sources:
            if not src or not x.text:
                continue
            m = SequenceMatcher(None, x.text, src, autojunk=False).find_longest_match(0, len(x.text), 0, len(src))
            if m.size >= min_len:
                out.append(x.text)
                break
    return out


def check(s: ShortScript, sources: list[str], date: str = "") -> list[str]:
    """YouTubeの「独自性」の観点で足りないところを返す。"""
    problems = []
    if not s.texts("lesson"):
        problems.append("lesson（このニュースから分かること・考え方）がない")
    news = s.texts("news")
    if date and news and date not in news[0] and not any(date in h for h in s.texts("hook")):
        problems.append(f"いつのニュースか分からない（最初の news を「{date}、〜によると」で始める）")
    if not s.texts("opinion"):
        problems.append("opinion（子猫自身の考察・意見と理由）がない")
    if not s.texts("ask"):
        problems.append("ask（視聴者への問いかけ）がない")
    if not s.texts("news"):
        problems.append("news（何が起きたか）がない")
    copied = copied_lines(s, sources)
    if copied:
        problems.append("記事の文をそのまま写している字幕がある（言い換える）：" + "／".join(copied[:3]))
    total = sum(len(x.text) for x in s.lines)
    if total > 420:
        problems.append(f"長すぎる（全体で{total}文字。360文字以内に）")
    return problems


def repair(s: ShortScript, t: Topic) -> ShortScript:
    """書き直してもだめだったところを、最低限の形で補う。"""
    news = [x for x in s.lines if x.section == "news"]
    if t.date and news and t.date not in news[0].text and not any(t.date in h for h in s.texts("hook")):
        news[0].text = f"{t.date}、" + news[0].text
    if not s.texts("lesson"):
        idx = next((i for i, x in enumerate(s.lines) if x.section in ("action", "ask", "closing")), len(s.lines))
        s.lines.insert(idx, Line(section="lesson", text=_lesson(t)))
    if not s.texts("opinion"):
        idx = next((i for i, x in enumerate(s.lines) if x.section in ("ask", "closing")), len(s.lines))
        s.lines.insert(idx, Line(section="opinion", text="ボクは、ここが一番のチャンスだと思うにゃ。"))
    if not s.texts("ask"):
        idx = next((i for i, x in enumerate(s.lines) if x.section == "closing"), len(s.lines))
        s.lines.insert(idx, Line(section="ask", text="あなたならどう活かすにゃ？コメントで教えてにゃ！"))
    return s


def _lesson(t: Topic) -> str:
    m = _strip(t.mindset)
    return m if m else "ニュースの裏には、いつも「困っている人」がいるにゃ。そこにチャンスがあるにゃ。"


def _strip(text: str) -> str:
    return re.sub("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", "", text).strip()


def fallback(t: Topic) -> ShortScript:
    """AIなしの台本（配信の文章を組み立て、考察と問いかけも入れる）。"""
    kws = [k.lstrip("#") for k in (t.keywords + ["最新ニュース", "ビジネス", "チャンス"])[:3]]
    return ShortScript(
        format="chance3",
        tag="最新ニュース",
        video_title=_strip(t.headline),
        lines=[
            Line(section="hook", text=_strip(t.headline)),
            Line(section="news", text=(f"{t.date}、" if t.date else "") + (
                f"{t.source}のニュースだにゃ。" if t.source else "今週のニュースだにゃ。")),
            Line(section="news", text=t.what),
            *[Line(section="point", label=k, text="") for k in kws],
            Line(section="opinion", text=t.chance),
            Line(section="lesson", text=_lesson(t)),
            Line(section="ask", text=f"あなたは「{kws[0]}」、どう思うにゃ？コメントで教えてにゃ！"),
            Line(section="closing", text="チャンスは情報から、だにゃ！"),
        ],
    )


# ---------------------------------------------------------------- 場面に分ける
def split_long(text: str, limit: int = MAX_CAPTION) -> list[str]:
    """字幕1枚に収まらない長い文を、文の切れ目（。！？）で分ける。"""
    if len(text) <= limit:
        return [text]
    parts = [p for p in re.split(r"(?<=[。！？!?])", text) if p.strip()]
    pieces: list[str] = []
    for p in parts:  # 1文がまだ長すぎるときは「、」でも分ける（「〇〇によると、」だけの短い切れ端は作らない）
        if len(p) > limit:
            sub = [q for q in re.split(r"(?<=、)", p) if q]
            buf = ""
            for q in sub:
                if buf and len(buf) + len(q) > limit and len(buf) >= 10:
                    pieces.append(buf)
                    buf = q
                else:
                    buf += q
            if buf:
                pieces.append(buf)
        else:
            pieces.append(p)
    out: list[str] = []
    for p in pieces:
        if out and len(out[-1]) + len(p) <= limit:
            out[-1] += p
        else:
            out.append(p)
    return out


def short_label(text: str, limit: int = 14) -> str:
    """本文から、一覧に出す短い見出しを作る（途中で単語が切れないよう、助詞の位置で切る）。"""
    head = re.split(r"[、。！？!?]", text.strip())[0]
    head = re.sub(r"^(でも|しかも|さらに|ただ|それに|一方で?|まず|次に|そして)", "", head)
    head = label_text(re.sub(r"(んだ|なんだ|だ|です|ます|かも|よ|ね)+$", "", label_text(head)))
    if len(head) <= limit:
        return head
    cut = max((m.end() for m in re.finditer(r"[はがをにでとのもへ]|なら|けど|から", head[:limit + 1])
               if m.end() >= 5), default=limit)
    return head[:cut].rstrip("はがをにでとのもへ") or head[:limit]


def label_text(label: str) -> str:
    return re.sub(r"(にゃ[ー〜]*|[。！!、])+$", "", (label or "").strip())


def cta_for(s: ShortScript, recent: list[str] | None = None) -> str:
    """LINE案内の言い回しを動画ごとに変える（直近と同じものは避ける）。"""
    recent = recent or []
    start = int(hashlib.sha1(s.video_title.encode()).hexdigest(), 16) % len(CTA_VARIANTS)
    for k in range(len(CTA_VARIANTS)):
        c = CTA_VARIANTS[(start + k) % len(CTA_VARIANTS)]
        if c not in recent[:2]:
            return c
    return CTA_VARIANTS[start]


def beats(s: ShortScript, cta: str | None = None) -> list[Beat]:
    """台本を、字幕1枚ずつの場面に並べる。"""
    out: list[Beat] = []
    lines = s.lines
    i = 0
    marks = "①②③④⑤"
    while i < len(lines):
        x = lines[i]
        if x.section in LIST_SECTIONS:  # 同じ種類が続く項目は、一覧にして順番に目立たせる
            j = i
            while j < len(lines) and lines[j].section == x.section:
                j += 1
            group = [label_text(y.label) or y.text[:12] for y in lines[i:j]]
            for k, y in enumerate(lines[i:j]):
                mark = marks[k] if k < len(marks) else ""
                if y.text and (y.text == group[k] or group[k] in y.text[:len(group[k]) + 4]):
                    text = mark + y.text  # 見出しが本文の言い出しと同じなら、くり返さない
                else:
                    text = f"{mark}{group[k]}。" + y.text if y.text else f"{mark}{group[k]}。"
                out.append(Beat(x.section, text, FACE.get(x.section, "normal"), k, group, y.text))
            i = j
            continue
        for part in split_long(x.text):
            out.append(Beat(x.section, part, FACE.get(x.section, "normal")))
        i += 1
    if cta:  # LINE案内の画面は、文言を渡されたときだけ最後に付ける
        out.append(Beat("cta", cta, FACE["cta"]))
    # 「〇〇によると、」のような短すぎる字幕や、読点で終わる字幕は次の文とまとめる
    merged: list[Beat] = []
    for b in out:
        prev = merged[-1] if merged else None
        if prev and prev.section == b.section and b.section not in LIST_SECTIONS and b.section != "cta" and (
                len(prev.text) < 10 or (prev.text.endswith(("によると、", "によると")) and len(prev.text) < 14)
                or (prev.text.endswith(("、", ",")) and len(prev.text) + len(b.text) <= MAX_CAPTION + 8)):
            prev.text += b.text
        else:
            merged.append(b)
    return merged


def narration(b: Beat) -> str:
    """読み上げ用の文（丸数字や記号は読みやすく直す）。"""
    text = b.text
    for mark, word in zip("①②③④⑤", ("ひとつ目、", "ふたつ目、", "みっつ目、", "よっつ目、", "いつつ目、")):
        text = text.replace(mark, word)
    if b.section == "question":
        text = "質問。" + text
    return text.replace("×", "かける").replace("✕", "かける")  # 「×」は読み上げで崩れるので言い換える
