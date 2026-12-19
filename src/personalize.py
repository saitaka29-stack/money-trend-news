"""読む人の興味（アンケート結果）に合わせて、候補の中から5本を選ぶ。"""
from __future__ import annotations

from .diversity import BUSINESS_THEMES
from .models import Digest, Topic


def pick_for(pool: list[Topic], interests: list[str] | tuple[str, ...] = (), n: int = 5) -> list[Topic]:
    """興味のある種類を先頭に。AIは1本まで・ビジネス系を最低1本・残りは点数順。"""
    chosen: list[Topic] = []

    def ok(t: Topic) -> bool:
        return t not in chosen and not (t.ai and any(c.ai for c in chosen))

    for t in pool:  # 1) 興味のある種類
        if len(chosen) < n and t.theme in interests and ok(t):
            chosen.append(t)
    if not any(c.theme in BUSINESS_THEMES for c in chosen):  # 2) ビジネス系を1本
        for t in pool:
            if len(chosen) < n and t.theme in BUSINESS_THEMES and ok(t):
                chosen.append(t)
                break
    for t in pool:  # 3) 残りは点数順
        if len(chosen) < n and ok(t):
            chosen.append(t)
    # 興味のある記事を先頭に、それ以外は元の点数順
    interest_first = [t for t in chosen if t.theme in interests]
    others = sorted([t for t in chosen if t.theme not in interests], key=pool.index)
    return interest_first + others


def digest_for(pool_digest: Digest, interests: list[str] | tuple[str, ...] = (), n: int = 5) -> Digest:
    topics = pick_for(pool_digest.topics, interests, n)
    intro = pool_digest.intro
    if interests:
        intro = f"あなたの興味（{'・'.join(i.split('・')[0] for i in interests)}）を優先して選びました📌"
    return pool_digest.model_copy(update={"topics": topics, "intro": intro})
