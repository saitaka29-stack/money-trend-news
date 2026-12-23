"""AIが使えないときの予備：キーワードで記事を選び、決まった型で文章を作る（キー・費用ゼロ）。"""
from __future__ import annotations

import re
from datetime import datetime

from .models import Article, Digest
from .writer import JST, from_article

# (キーワード, 点数, 「どこにチャンス？」のヒント)
RULES: list[tuple[str, int, str]] = [
    ("補助金", 30, "使える補助金がないか、自治体や国の募集ページをチェックしてみよう。"),
    ("助成", 25, "条件に当てはまれば費用の一部が戻るかも。募集期間を確認しよう。"),
    ("規制緩和", 30, "ルールが変わる所には新しい商売が生まれやすいよ。"),
    ("新制度", 25, "制度の始まりは早い者勝ち。対象や開始時期を押さえておこう。"),
    ("空き家", 25, "眠っている不動産の活用は、副業や地域ビジネスの種になりそう。"),
    ("インバウンド", 25, "訪日客向けのサービスや体験づくりにお金が動きそう。"),
    ("訪日", 20, "訪日客向けのサービスや体験づくりにお金が動きそう。"),
    ("資金調達", 25, "お金が集まる分野は、これから伸びる市場のサインかも。"),
    ("スタートアップ", 20, "新しい会社が攻めている分野は、次の流行の候補だよ。"),
    ("新サービス", 15, "使う側としても、似た商売を考える側としてもヒントになりそう。"),
    ("提供開始", 10, "新しく始まったサービスは、まず試して流行りそうか見てみよう。"),
    ("NISA", 25, "非課税で投資できる制度。自分の積立設定を見直すきっかけに。"),
    ("金利", 25, "金利が動くと預金・ローン・株の損得が変わるよ。"),
    ("利上げ", 25, "預金の利息とローンの返済額に影響。家計を見直すタイミングかも。"),
    ("株価", 15, "相場の流れを知っておくと、投資のタイミングを考えやすいよ。"),
    ("円安", 20, "輸入品の値上がりと、海外向けビジネスの追い風に注目。"),
    ("円高", 20, "輸入品が安くなる一方、輸出企業には逆風になりやすいよ。"),
    ("物価", 15, "値上げの流れを知ると、節約や商品の値付けのヒントになるよ。"),
    ("値上げ", 15, "値上げの流れを知ると、節約や商品の値付けのヒントになるよ。"),
    ("投資", 15, "お金の流れの変化は、自分の資産運用を考えるヒントになるよ。"),
    ("副業", 25, "本業以外の収入源づくりのヒントになりそう。"),
    ("AI", 15, "AIで仕事のやり方が変わる所に、新しい商売のチャンスがあるよ。"),
    ("生成AI", 15, "AIで仕事のやり方が変わる所に、新しい商売のチャンスがあるよ。"),
    ("人手不足", 20, "人手不足を助ける道具やサービスは、これからも需要が伸びそう。"),
    ("市場", 10, "市場が動く所にはお金も動く。関連企業の動きを見てみよう。"),
    ("トレンド", 10, "流行の芽を早めに知っておくと、商品選びや投資に役立つよ。"),
    ("不動産", 15, "不動産の動きは、住まい選びや投資の判断材料になるよ。"),
    ("地方", 10, "地方ならではの商機は、競争が少なく狙い目かも。"),
]
# 配信に向かない記事は減点
NEGATIVE = [
    "訃報", "逮捕", "事故", "人事", "就任", "社長交代", "プロ野球", "サッカー", "芸能", "おくやみ", "セール", "キャンペーン", "プレゼント",
    "選挙", "介入", "偽情報", "詐欺", "事件", "容疑", "裁判", "戦争", "攻撃", "ヤクザ", "暴力", "被害", "死亡", "不正アクセス", "炎上",
]

DEFAULT_HINT = {
    "new_business": "新しい商品やサービスは、これから流行るかどうかの目安になるよ。",
    "money": "お金の流れの変化は、家計や資産運用を見直すヒントになるよ。",
    "opportunity": "制度や地域の変化には、小さな商売のチャンスが隠れていることが多いよ。",
}


def _score(a: Article) -> tuple[int, list[str], str]:
    text = f"{a.title} {a.summary}"
    score, hits, hint = 0, [], ""
    for kw, pt, h in RULES:
        if kw.lower() in text.lower():
            score += pt
            hits.append(kw)
            hint = hint or h
    score -= 40 * sum(1 for ng in NEGATIVE if ng in text)
    return score, hits, hint or DEFAULT_HINT[a.category]


def _similar(a: Article, b: Article) -> bool:
    """タイトルの2文字のかたまりが多く重なれば同じ話題とみなす。"""
    def grams(s: str) -> set[str]:
        s = re.sub(r"\W", "", s)
        return {s[i : i + 2] for i in range(len(s) - 1)}

    ga, gb = grams(a.title), grams(b.title)
    return bool(ga and gb) and len(ga & gb) / min(len(ga), len(gb)) > 0.5


def select(articles: list[Article], max_n: int = 5) -> list[Article]:
    """点数順に、種類がかぶらない・AIは1本まで・ビジネス系を最低1本、で選ぶ。"""
    from .diversity import guess_theme, pick_diverse

    ranked: list[Article] = []
    for a in sorted(articles, key=lambda a: _score(a)[0], reverse=True):
        if _score(a)[0] > 0 and not any(_similar(a, c) for c in ranked):
            ranked.append(a)
    chosen = pick_diverse([(a, guess_theme(a)) for a in ranked], max_n)
    for a, t in chosen:
        a.theme = t
    return [a for a, _ in chosen]


def _shorten(s: str, n: int) -> str:
    s = re.sub(r"\s+", " ", s).strip()
    if len(s) <= n:
        return s
    cut = s[:n]
    m = max(cut.rfind("。"), cut.rfind("、"), cut.rfind(" "))
    return (cut[: m + 1] if m > n // 2 else cut).rstrip("、 ") + "…"


# AIが使えないときの「行動」（テーマごとの定番：仕事で・お金で・自分で）
ACTIONS = {
    "新ビジネス・起業": ("このサービスが解決している困りごとが、自分の職場にもないか探してみる",
                    "どの分野に新しいお金が集まっているかをメモしておく",
                    "気になったサービスの無料版を1つ触ってみる"),
    "副業・稼ぎ方": ("自分の得意なことを1つ書き出し、誰の困りごとを解決できるか考える",
                "小さく始めて、売れるか反応を見てから広げる",
                "今週、副業のアイデアを1つメモする"),
    "投資・資産運用": ("取引先や自社の業績にどう響くか、一言で説明できるようにしておく",
                  "1つのニュースで売り買いせず「10年後も続く流れか」で考える",
                  "自分の口座で、何にいくら入っているか確認する"),
    "家計・制度・税金": ("お客さんや社員にどう影響するか考え、先に案内できると喜ばれる",
                    "得する側に回れる制度（控除・補助金など）がないか調べる",
                    "自分が対象になるか、役所や公式サイトで確認する"),
    "テクノロジー・AI": ("自分の仕事で一番面倒な作業を1つ選び、任せられないか試す",
                    "その技術を「使う側」の会社がどこかに注目する",
                    "無料で使えるツールを1つ触ってみる"),
    "不動産・地域・観光": ("人やお金が集まり始めた場所に、自分の商売を持ち込めないか考える",
                      "地域や観光の流れが続くか、数字のニュースを追いかける",
                      "近くの空き家や新しいお店の動きを1つ観察する"),
    "消費・流行": ("なぜ今それが選ばれているのかを一言にまとめ、自分の商品に生かす",
                "流行が一時的か続くか、半年後にもう一度確かめる",
                "流行っているものを1つ実際に試してみる"),
    "経済・企業動向": ("この動きで次に忙しくなる会社・業界はどこか、1つ挙げてみる",
                  "得する業界と損する業界を両方書き出してみる",
                  "身近なお店や会社で、同じ変化が起きていないか見てみる"),
}


def write(articles: list[Article]) -> Digest:
    topics = []
    for a in articles:
        _, hits, _hint = _score(a)
        title = re.sub(r"【[^】]*】", "", a.title).strip()
        first = re.split(r"(?<=。)", a.summary or "")[0] if a.summary else ""
        topics.append(
            from_article(
                a,
                headline=_shorten(title, 30),
                hook=_shorten(title, 25),
                what=_shorten(first or title, 80),
                keywords=(hits[:3] or [a.source]),
                **dict(zip(("act_work", "act_money", "act_self"), ACTIONS.get(a.theme, ACTIONS["経済・企業動向"]))),
            )
        )
    return Digest(
        issue_date=datetime.now(JST).strftime("%Y/%m/%d"),
        intro="今週の気になるお金とトレンドをお届け📌",
        topics=topics,
    )
