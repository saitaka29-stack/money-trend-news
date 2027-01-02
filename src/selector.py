"""F2: AIによる「お金・トレンド目線」の厳選。"""
from __future__ import annotations

import logging

from .diversity import BUSINESS_THEMES, THEMES, guess_theme, pick_diverse
from .llm_client import generate_json
from .models import Article, Selection

log = logging.getLogger(__name__)

CATEGORY_JA = {
    "new_business": "新ビジネス・サービス",
    "money": "お金・投資・経済",
    "opportunity": "実業・スキマ商機",
}

SYSTEM = """あなたは「新聞を読まない忙しい社会人」向けの週刊マネー・トレンド編集者です。
候補記事の中から、読者が「へぇ、知らなかった・得した」と思える記事を厳選します。"""

PROMPT = """以下は今週集めたニュース候補です（タイトルと要約のみ）。
次の3つの基準でそれぞれ採点し、合計点（0〜100）が高い順に {n_candidates} 本の候補を選んでください。
（最終的にこの中から、種類がかぶらない最大 {max_n} 本をプログラムで選び、読む人の興味に合わせて3本ずつ届けます。なるべく8種類すべてから候補を出すこと）

基準:
1. 投資・副業・新規ビジネスのヒントになるか（40点）
2. 「これから流行りそう」「世の中が変わりそう」という新規性があるか（35点）
3. 一般の人が読んでも「へぇ、知らなかった・得した」と思えるか（25点）
※ 社名・数字・始まる時期など、具体的な中身がはっきりしている記事を優先する。中身がぼんやりした宣伝だけのプレスリリースは点数を低くする

ルール:
- 同じテーマ・同じ出来事の記事は1本だけにする（重複テーマを除く）
- 各記事に theme（種類）を1つ付ける：{themes}
- いろいろな種類が混ざるように選ぶ（同じ種類ばかりにしない）
- 「新ビジネス・起業」「副業・稼ぎ方」の記事を少なくとも2本は候補に入れる（起業・新サービス・資金調達・稼ぎ方の話）
- AI（人工知能）関連の記事は候補に最大2本まで。「AIを導入」「AIで効率化」だけの記事は選ばず、実際の数字・価格・導入例がある記事だけにする
- 単なる人事・訃報・事件事故・スポーツ・芸能、広告色だけの記事は選ばない
- reason は選んだ理由を日本語30文字程度で

候補:
{items}
"""


def select(
    articles: list[Article], min_n: int = 3, max_n: int = 5, max_candidates: int = 60, max_chars: int = 10500
) -> list[Article]:
    """max_chars：AIに渡す候補一覧の文字数上限（無料AIは1回16,000文字までのため余裕をもたせる）。"""
    if not articles:
        return []
    # 先にキーワードの点数で有望な順に並べ、ジャンルごとに均等に間引く
    from .rule_based import _score

    ranked = sorted(articles, key=lambda a: _score(a)[0], reverse=True)
    pool = _balanced(ranked, max_candidates)
    lines: list[str] = []
    total = 0
    kept: list[Article] = []
    for a in pool:
        line = f"[{len(kept)}] ({CATEGORY_JA[a.category]}/{a.source}) {a.title[:80]} — {a.summary[:140]}"
        if total + len(line) > max_chars:
            break
        a.id = len(kept)
        kept.append(a)
        lines.append(line)
        total += len(line) + 1
    pool = kept
    items = "\n".join(lines)
    prompt = PROMPT.format(n_candidates=max_n + 4, max_n=max_n, themes=" / ".join(THEMES), items=items)
    result = generate_json(prompt, Selection, SYSTEM)

    by_id = {a.id: a for a in pool}
    picks = [p for p in sorted(result.picks, key=lambda p: p.score, reverse=True) if p.article_id in by_id]
    ranked = [(by_id[p.article_id], p.theme) for p in picks]
    reasons = {p.article_id: p for p in picks}

    # ビジネス系が1本もなければ、キーワードで見つけたビジネス記事を候補の後ろに足す
    if not any(t in BUSINESS_THEMES for _, t in ranked):
        extra = [(a, guess_theme(a)) for a in pool if a not in [r for r, _ in ranked]]
        ranked += [x for x in extra if x[1] in BUSINESS_THEMES][:2]
    chosen = pick_diverse(ranked, max_n)
    for a, t in chosen:
        p = reasons.get(a.id)
        log.info("選定 [%s] %s点 [%s] %s（%s）", t, p.score if p else "-", a.source, a.title, p.reason if p else "キーワードで補充")
    for a, t in chosen:
        a.theme = t
    return [a for a, _ in chosen]


def _balanced(articles: list[Article], limit: int) -> list[Article]:
    buckets: dict[str, list[Article]] = {}
    for a in articles:
        buckets.setdefault(a.category, []).append(a)
    out: list[Article] = []
    while len(out) < limit and any(buckets.values()):
        for b in buckets.values():
            if b and len(out) < limit:
                out.append(b.pop(0))
    return out
