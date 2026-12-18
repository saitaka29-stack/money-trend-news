"""ショート動画の台本（50〜70秒）をAIで作る。

流れ（伸びているニュース解説ショートに共通する型）：
  つかみ（問いかけ）→ ニュース（何が起きた？出典つき）→ なぜ今？ → チャンス3つ
  → 自分ごと化（「関係ないと思った？」）→ 今日からできること → 締めの一言 → LINE案内

このチャンネルの軸は「最新ビジネスニュースの、どこにチャンスがあるか（稼ぐ側の目線）」。
AIが使えないときは、配信の文章から決まった型で台本を作る。
"""
from __future__ import annotations

import logging
import re
from dataclasses import dataclass

from pydantic import BaseModel, Field

from .models import Topic

log = logging.getLogger(__name__)

SYSTEM = """あなたは、最新ビジネスニュースを「どこにチャンスがあるか」の目線で解説するYouTubeショートの台本作家です。
語り手は、このチャンネルのキャラクターの「三毛の子猫」。明るくかわいい猫の話し方で、文末に「にゃ」「にゃー」をつける
（例：〜なんだにゃ。〜かもにゃ！〜してみるにゃ。〜だにゃー）。ほとんどの文の終わりを猫らしくするが、
「〜にゃにゃ」のように重ねすぎない。関西弁や特定の人の決まり文句は使わない。
1文は短く（字幕1枚に収まる長さ）、テンポよく、視聴者に語りかけます。"""

PROMPT = """次のニュースから、YouTubeショート（50〜70秒）の台本を作ってください。

ニュース：
見出し：{headline}
出典：{source}
記事の要約：{summary}
そもそも何？：{what}
どこにチャンス？：{chance}
キーワード：{keywords}

ルール：
- 各項目は字幕1枚ぶん（30文字以内）の文にする。体言止めや短い文でテンポよく。文末は猫の話し方（〜にゃ）にする
- hook：最初の一言。問いかけか意外な事実で指を止める（22文字以内）
- news：何が起きたかを2文。1文目は「{source}によると」など出典から始める
- why：なぜ今これが起きているのか、背景を1〜2文
- points：「ここにチャンス」を3つ。それぞれ label（14文字以内の見出し）と detail（30文字以内の説明）。稼ぐ・仕事・副業・投資・ビジネスの目線で
- you：「自分には関係ない？」と思う人に向けて、生活や仕事とのつながりを1〜2文
- action：今日からできる小さな一歩を1文（調べる・比べる・メモする等。特定の銘柄や商品の購入は勧めない）
- closing：ニュースの内容を受けた締めの一言（20文字以内）。チャンネル登録・コメント・フォローのお願いは書かない
- tag：タイトルの【】に入れる2〜6文字（例：新ビジネス、要注目、副業のヒント）
- video_title：YouTubeのタイトル（30文字以内）。「あなた」「3つ」など自分ごと化や数字を使ってよいが、誇張しない

絶対に守ること：
- 記事・要約に書かれていない数字・会社名・固有名詞を作らない（数字は記事にあるものだけ）
- 「必ず儲かる」「買うべき」など断定的な投資の勧誘はしない
- 他のYouTuberやチャンネルの名前・決まり文句を使わない
"""


class Point(BaseModel):
    label: str = Field(description="チャンスの見出し（14文字以内）")
    detail: str = Field(description="説明（30文字以内）")


class ShortScript(BaseModel):
    tag: str
    video_title: str
    hook: str
    news: list[str]
    why: list[str]
    points: list[Point]
    you: list[str]
    action: str
    closing: str


@dataclass
class Beat:
    """字幕1枚ぶんの場面。"""

    section: str  # hook / news / why / points / you / action / closing / cta
    text: str  # 画面に出す字幕＝読み上げる文
    face: str  # マスコットの表情
    point_index: int = -1  # points のとき何番目か


SECTION_LABEL = {
    "news": "ニュース",
    "why": "なぜ今？",
    "points": "ここにチャンス",
    "you": "あなたにも関係ある？",
    "action": "今日からできること",
}
FACE = {"hook": "surprised", "news": "normal", "why": "normal", "points": "happy",
        "you": "serious", "action": "happy", "closing": "wink", "cta": "happy"}
CTA = "こんなニュースを毎週5本、LINEで無料配信中だにゃ。概要欄から友だち追加してにゃー！"


def generate(t: Topic, summary: str = "") -> ShortScript:
    """AIで台本を作る。失敗したら決まった型で作る。"""
    from .llm_client import generate_json

    prompt = PROMPT.format(
        headline=t.headline, source=t.source or "ニュース", summary=summary or "（要約なし）",
        what=t.what, chance=t.chance, keywords="、".join(t.keywords),
    )
    try:
        s = generate_json(prompt, ShortScript, SYSTEM)
        if len(s.points) < 3 or not s.news:
            raise ValueError("台本の項目が足りません")
        s.points = s.points[:3]
        s.video_title = re.sub(r"^(【[^】]*】\s*)+", "", s.video_title)  # 【タグ】の二重付けを防ぐ
        s.tag = s.tag.strip("【】")
        return s
    except Exception as exc:  # noqa: BLE001
        log.warning("台本はAIなし（決まった型）で作ります: %s", str(exc)[:200])
        return fallback(t)


def _strip(text: str) -> str:
    return re.sub("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F]", "", text).strip()


def fallback(t: Topic) -> ShortScript:
    """AIなしの台本（配信の文章をそのまま組み立てる）。"""
    kws = (t.keywords + ["最新ニュース", "ビジネス", "チャンス"])[:3]
    return ShortScript(
        tag="最新ニュース",
        video_title=_strip(t.headline),
        hook=_strip(t.headline),
        news=[f"{t.source}のニュースだにゃ。" if t.source else "今週のニュースだにゃ。", t.what],
        why=[],
        points=[Point(label=k.lstrip("#"), detail="") for k in kws],
        you=[t.chance],
        action=f"気になったら「{kws[0].lstrip('#')}」で検索してみるにゃ。",
        closing="チャンスは情報から、だにゃ！",
    )


def label_text(label: str) -> str:
    return re.sub(r"(にゃ[ー〜]*|[。！!、])+$", "", label.strip())


def beats(s: ShortScript) -> list[Beat]:
    """台本を、字幕1枚ずつの場面に並べる。"""
    out = [Beat("hook", s.hook, FACE["hook"])]
    out += [Beat("news", x, FACE["news"]) for x in s.news if x]
    out += [Beat("why", x, FACE["why"]) for x in s.why if x]
    for p in s.points[:3]:  # 見出しは短いラベルなので、語尾の「にゃ」は付けない
        p.label = label_text(p.label)
    for i, p in enumerate(s.points[:3]):
        text = f"{'①②③'[i]}{p.label}。{p.detail}" if p.detail else f"{'①②③'[i]}{p.label}。"
        out.append(Beat("points", text, FACE["points"], i))
    out += [Beat("you", x, FACE["you"]) for x in s.you if x]
    out.append(Beat("action", s.action, FACE["action"]))
    out.append(Beat("closing", s.closing, FACE["closing"]))
    out.append(Beat("cta", CTA, FACE["cta"]))
    # 「〇〇によると、」のような短すぎる字幕は次の文とまとめる
    merged: list[Beat] = []
    for b in out:
        prev = merged[-1] if merged else None
        if prev and prev.section == b.section and b.section != "points" and (
                len(prev.text) < 12 or prev.text.endswith(("によると、", "によると", "、", ","))):
            merged[-1].text += b.text
        else:
            merged.append(b)
    return merged


def narration(b: Beat) -> str:
    """読み上げ用の文（丸数字は読みやすく直す）。"""
    text = b.text.replace("①", "ひとつ目、").replace("②", "ふたつ目、").replace("③", "みっつ目、")
    return text.replace("×", "かける").replace("✕", "かける")  # 「×」は読み上げで崩れるので言い換える
