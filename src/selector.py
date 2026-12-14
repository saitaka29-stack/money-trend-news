"""F2: AIによる「お金・トレンド目線」の厳選。"""
from __future__ import annotations

import logging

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
次の3つの基準でそれぞれ採点し、合計点（0〜100）が高い順に {min_n}〜{max_n} 本を選んでください。

基準:
1. 投資・副業・新規ビジネスのヒントになるか（40点）
2. 「これから流行りそう」「世の中が変わりそう」という新規性があるか（35点）
3. 一般の人が読んでも「へぇ、知らなかった・得した」と思えるか（25点）

ルール:
- 同じテーマ・同じ出来事の記事は1本だけにする（重複テーマを除く）
- できるだけ3ジャンル（新ビジネス / お金・投資 / 実業・スキマ商機）が混ざるようにする
- 単なる人事・訃報・事件事故・スポーツ・芸能、広告色だけの記事は選ばない
- reason は選んだ理由を日本語30文字程度で

候補:
{items}
"""


def select(
    articles: list[Article], min_n: int = 3, max_n: int = 5, max_candidates: int = 60, max_chars: int = 9000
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
        line = f"[{len(kept)}] ({CATEGORY_JA[a.category]}/{a.source}) {a.title[:80]} — {a.summary[:70]}"
        if total + len(line) > max_chars:
            break
        a.id = len(kept)
        kept.append(a)
        lines.append(line)
        total += len(line) + 1
    pool = kept
    items = "\n".join(lines)
    result = generate_json(PROMPT.format(min_n=min_n, max_n=max_n, items=items), Selection, SYSTEM)

    by_id = {a.id: a for a in pool}
    picks = sorted(result.picks, key=lambda p: p.score, reverse=True)
    chosen: list[Article] = []
    for p in picks:
        if p.article_id in by_id and by_id[p.article_id] not in chosen:
            log.info("選定 %3d点 [%s] %s（%s）", p.score, by_id[p.article_id].source, by_id[p.article_id].title, p.reason)
            chosen.append(by_id[p.article_id])
        if len(chosen) >= max_n:
            break
    return chosen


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
