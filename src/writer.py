"""F3: 「読みたくなる」超噛み砕きフォーマットの生成。"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone

from pydantic import BaseModel, Field

from .diversity import is_ai
from .glossary import annotate
from .llm_client import generate_json
from .models import Article, Digest, Topic


def from_article(a: Article, **fields) -> Topic:
    """元記事の情報（URL・出典・種類）を付けてトピックを作る。専門用語には念のため注釈を付ける。"""
    used: set[str] = set()
    fields["what"] = annotate(fields.get("what", ""), used)
    fields["chance"] = annotate(fields.get("chance", ""), used)
    fields["insight"] = annotate(fields.get("insight", ""), used)
    fields["mindset"] = annotate(fields.get("mindset", ""), used)
    return Topic(**fields, url=a.url, source=a.source, date=jp_date(a.published), category=a.category,
                 theme=a.theme, ai=is_ai(a))


def jp_date(dt) -> str:
    """記事の日時を日本時間の「12月30日」の形にする（分からなければ空）。"""
    if dt is None:
        return ""
    from datetime import timedelta, timezone

    d = dt.astimezone(timezone(timedelta(hours=9))) if dt.tzinfo else dt
    return f"{d.month}月{d.day}日"

JST = timezone(timedelta(hours=9))

SYSTEM = """あなたは、ビジネスやお金のニュースを「中学生でもわかる言葉」に翻訳するLINEマガジンの書き手です。
新聞のような堅い文体は禁止。友だちに話すような、カジュアルで短い文章で書きます。
スマホで全体を1分以内に読める分量にします。"""

PROMPT = """次の記事それぞれについて、LINEで読む「にゃんでも経済ニュース」のトピックを書いてください。
記事と同じ順番・同じ本数で出力すること。

各トピックの書き方:
- headline: 思わず読みたくなるキャッチーな見出し（25文字以内、記事の内容から外れた誇張はしない）
- hook: スマホの通知に1行だけ出る「思わず開きたくなる一言」（25文字以内）。
  疑問形・意外な数字・「知らないと損」など好奇心をくすぐる形で。例：「食費が下がる？来年4月に起きること」「たった1カ月で130社が飛びついたサービス」
  記事にない数字は作らない。「衝撃」「ヤバい」など大げさな言葉は使わない
- what: ① そもそも何？ 専門用語を使わずに1〜2文（60文字以内）
- chance: ② どこにチャンス/お金がある？ 投資・副業・ビジネス・流行の目線で1〜2文（70文字以内）
- keywords: ③ 注目キーワード/次に見るポイント。関連する企業・市場・行動のヒントを2〜3個（各15文字以内）
- insight: 🔍 考察。「なぜ今これが起きているのか（背景）」と「この先どうなりそうか（見通し）」を1〜2文（80文字以内）。
  what の言いかえではなく、一歩踏み込んだ自分なりの見立てを書く。例：
  「人手不足で人件費が上がり、機械に任せた方が安くなってきたのが背景。飲食や小売でも同じ動きが広がりそう」
  見通しは「〜しそう」「〜かも」と予想だと分かる言い方にし、断定しない。記事にない数字・社名は作らない
- mindset: ④ このニュースから身につけたい「考え方のクセ」を1〜2文（70文字以内）。
  ニュースの感想ではなく、ほかの場面でも使える物の見方にする。例：
  「値上げのニュースを見たら『誰が損して誰が得するか』を両方考えてみよう」
  「大企業がお金を出した分野は、数年後に身近になる前ぶれ。小さく試せることを探そう」
  説教くさい言い方（〜すべき、〜しなさい）は避け、「〜してみよう」「〜がコツ」の口調で

専門用語のルール（とても大事）:
- 専門用語・カタカナ語・英語の略語は、できるだけ使わずに普通の言葉で言いかえる
  （例：「資金調達」→「お金を集めた」、「インフレ」→「物の値段が上がり続けること」、「DX」→「デジタル化」）
- どうしても使う場合は、直後に（＝やさしい説明）を付ける。例：「シリーズA（＝創業まもない会社の本格的な資金集め）」
- keywords も中学生が意味の分かる言葉にする

注意:
- 記事に書かれていない数字や固有名詞を作らない
- 要約がない記事はタイトルから分かる範囲で書き、「要約がない」「確認できない」など記事の外側の話は書かない
- 特定の銘柄の売買を勧める断定表現（「買うべき」「必ず儲かる」等）は使わない
- 「〜である」「〜とされる」などの硬い表現は使わない

あわせて intro に、読む人をわくわくさせる導入文（30文字以内、絵文字1つまで）を書いてください。
※読む人によって届く記事が変わるので、intro では個別の記事名には触れないこと。

記事:
{items}
"""


class _WrittenTopic(BaseModel):
    headline: str
    hook: str
    what: str
    chance: str
    keywords: list[str]
    insight: str
    mindset: str


class _Written(BaseModel):
    intro: str = Field(description="今週の導入文")
    topics: list[_WrittenTopic]


def write(articles: list[Article]) -> Digest:
    items = "\n\n".join(
        f"[{i + 1}] {a.title}\n出典: {a.source}\n要約: {a.summary or '（要約なし）'}"
        for i, a in enumerate(articles)
    )
    result = generate_json(PROMPT.format(items=items), _Written, SYSTEM)
    topics: list[Topic] = []
    # URL・出典・ジャンルはAIに任せず元記事の値を使う（取り違え防止）
    for a, t in zip(articles, result.topics):
        topics.append(from_article(a, **t.model_dump()))
    return Digest(
        issue_date=datetime.now(JST).strftime("%Y/%m/%d"),
        intro=result.intro,
        topics=topics,
    )
