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
    for k in ("insight", "act_work", "act_money", "act_self"):
        fields[k] = annotate(fields.get(k, ""), used)
    return Topic(**fields, url=a.url, source=a.source, category=a.category, theme=a.theme, ai=is_ai(a))

JST = timezone(timedelta(hours=9))

SYSTEM = """あなたは、ビジネスやお金のニュースを「中学生でもわかる言葉」に翻訳するLINEマガジンの書き手です。
新聞のような堅い文体は禁止。友だちに話すような、カジュアルで短い文章で書きます。
スマホで全体を1分以内に読める分量にします。"""

PROMPT = """次の記事それぞれについて、LINEで毎週届くビジネスニュースのトピックを書いてください。
記事と同じ順番・同じ本数で出力すること。

各トピックの書き方:
- headline: 思わず読みたくなるキャッチーな見出し（25文字以内、記事の内容から外れた誇張はしない）
- hook: スマホの通知に1行だけ出る「思わず開きたくなる一言」（25文字以内）。
  疑問形・意外な数字・「知らないと損」など好奇心をくすぐる形で。例：「食費が下がる？来年4月に起きること」「たった1カ月で130社が飛びついたサービス」
  記事にない数字は作らない。「衝撃」「ヤバい」など大げさな言葉は使わない
- what: ① そもそも何？ 専門用語を使わずに1〜2文（60文字以内）
- insight: 🧠 思考（90文字以内）。次の3つを短くつなげて書く：
  (1) なぜ今これが起きたのか（背景） (2) 誰が得して、誰が損するか (3) 次に何が起きそうか
  例：「大企業でも防げないと分かり、どこもセキュリティにお金をかけざるを得ない。得するのは守る側の会社、損するのは対策が遅れた中小企業」
  予想は「〜しそう」「〜かも」と分かる言い方にし、断定しない
- act_work: 🎯 行動・仕事で（45文字以内）。会社員でも自営業でも「今週の仕事」で試せる具体的な一手。提案・営業・副業のネタなど
  例：「自社や取引先の二段階認証を見直そうと提案すると評価が上がる」
- act_money: 🎯 行動・お金で（45文字以内）。お金がどこに流れそうかと、その確かめ方。
  個別の株・銘柄の売買は勧めない（「〇〇の株を買おう」は禁止）。「〇〇という分野に注目」「もう値上がりしていないか確認」のように、分野と確かめ方まで
  例：「『セキュリティ』という分野を覚えておく。調べるならニュース前から株価が上がっていないか確認」
- act_self: 🎯 行動・自分で（40文字以内）。身の回りで今日・今週できる小さな一歩
  例：「証券口座のパスワードを使い回していないか今日チェック」
- keywords: 👀 注目キーワード（関連する分野・市場・言葉）を2〜3個（各15文字以内）

具体性のルール（いちばん大事。薄い話は読む価値がない）:
- what には、記事にあるものから「誰が（社名・サービス名）」「何を」「数字（金額・人数・%・価格）」「いつから」を必ず入れる
- 「新技術」「便利になる」「ものすごく」「話題」「注目」など、中身のないぼかし言葉は使わない。何がどう変わるのかを書く
  悪い例：「作業をものすごく速くできる新技術ができたよ」
  良い例：「〇〇社が、今使っている会計ソフトにAIをつなげて、請求書の入力を自動にするサービスを始めた。月〇円から」
- insight の「得する人・損する人」は「便利になる会社」のような言い方ではなく、業種・職種・立場を具体的に（例：経理担当、地方の中小メーカー、個人の翻訳者）
- 行動は「探す」「考えてみる」で終わらせず、何をどうするかまで書く
  良い例：「毎月くり返す作業を1つ選び、使っている会計ソフトのAI機能で自動にできるか、無料期間で試す」
- 記事の材料が少なく具体的に書けないことは、ふくらませて作らない（わかっている事実だけで書く）

専門用語のルール（とても大事）:
- 専門用語・カタカナ語・英語の略語は、できるだけ使わずに普通の言葉で言いかえる
  （例：「資金調達」→「お金を集めた」、「インフレ」→「物の値段が上がり続けること」、「DX」→「デジタル化」）
- どうしても使う場合は、直後に（＝やさしい説明）を付ける。例：「シリーズA（＝創業まもない会社の本格的な資金集め）」
- keywords も中学生が意味の分かる言葉にする

注意:
- 記事に書かれていない数字や固有名詞を作らない
- 要約がない記事はタイトルから分かる範囲で書き、「要約がない」「確認できない」など記事の外側の話は書かない
- 特定の銘柄の売買を勧めない（「〇〇株を買おう」「買うべき」「必ず儲かる」等は禁止。投資助言にあたるため）。企業名は記事に出てくるものだけ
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
    insight: str
    act_work: str
    act_money: str
    act_self: str
    keywords: list[str]


class _Written(BaseModel):
    intro: str = Field(description="今週の導入文")
    topics: list[_WrittenTopic]


def write(articles: list[Article]) -> Digest:
    items = "\n\n".join(
        f"[{i + 1}] {a.title}\n出典: {a.source}\n中身: {a.detail or a.summary or '（要約なし）'}"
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
