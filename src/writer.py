"""F3: 「読みたくなる」超噛み砕きフォーマットの生成。"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

from pydantic import BaseModel, Field

from .llm_client import generate_json
from .models import Article, Digest, Topic

JST = timezone(timedelta(hours=9))

SYSTEM = """あなたは、ビジネスやお金のニュースを「中学生でもわかる言葉」に翻訳するLINEマガジンの書き手です。
新聞のような堅い文体は禁止。友だちに話すような、カジュアルで短い文章で書きます。
スマホで全体を1分以内に読める分量にします。"""

PROMPT = """次の記事それぞれについて、LINEで読む「週刊お金・トレンド新聞」のトピックを書いてください。
記事と同じ順番・同じ本数で出力すること。

各トピックの書き方:
- headline: 思わず読みたくなるキャッチーな見出し（25文字以内、記事の内容から外れた誇張はしない）
- what: ① そもそも何？ 専門用語を使わずに1〜2文（60文字以内）
- chance: ② どこにチャンス/お金がある？ 投資・副業・ビジネス・流行の目線で1〜2文（70文字以内）
- keywords: ③ 注目キーワード/次に見るポイント。関連する企業・市場・行動のヒントを2〜3個（各15文字以内）

注意:
- 記事に書かれていない数字や固有名詞を作らない
- 要約がない記事はタイトルから分かる範囲で書き、「要約がない」「確認できない」など記事の外側の話は書かない
- 特定の銘柄の売買を勧める断定表現（「買うべき」「必ず儲かる」等）は使わない
- 「〜である」「〜とされる」などの硬い表現は使わない

あわせて intro に、今週のラインナップをひとことで紹介する導入文（40文字以内、絵文字1つまで）を書いてください。

記事:
{items}
"""


class _Written(BaseModel):
    intro: str = Field(description="今週の導入文")
    topics: list[Topic]


def write(articles: list[Article]) -> Digest:
    items = "\n\n".join(
        f"[{i + 1}] {a.title}\n出典: {a.source}\n要約: {a.summary or '（要約なし）'}"
        for i, a in enumerate(articles)
    )
    result = generate_json(PROMPT.format(items=items), _Written, SYSTEM)
    topics: list[Topic] = []
    # URL・出典・ジャンルはAIに任せず元記事の値を使う（取り違え防止）
    for a, t in zip(articles, result.topics):
        topics.append(t.model_copy(update={"url": a.url, "source": a.source, "category": a.category}))
    return Digest(
        issue_date=datetime.now(JST).strftime("%Y/%m/%d"),
        intro=result.intro,
        topics=topics,
    )
