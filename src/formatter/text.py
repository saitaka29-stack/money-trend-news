"""LINEのテキストメッセージ版（MVP）。"""
from __future__ import annotations

from ..models import Digest

LINE_TEXT_LIMIT = 5000  # LINEテキストメッセージ1通の上限
NUMBERS = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣"]
CATEGORY_ICON = {"new_business": "🚀", "money": "💴", "opportunity": "🏘️"}
SEP = "━━━━━━━━━━"


def render_topic(i: int, t) -> str:
    kw = " / ".join(f"#{k.lstrip('#')}" for k in t.keywords)
    return "\n".join(
        [
            f"{NUMBERS[i]} {CATEGORY_ICON.get(t.category, '📰')} {t.headline}",
            "",
            f"🤔 そもそも何？\n{t.what}",
            "",
            f"💰 どこにチャンス？\n{t.chance}",
            "",
            f"👀 注目ポイント\n{kw}",
            "",
            f"🔗 {t.source}\n{t.url}",
        ]
    )


def render(d: Digest) -> list[str]:
    """LINEで送るテキストのリストを返す（1通5000字・1回5通まで）。"""
    header = f"📰 読まなくていい週刊\n「お金・トレンド」新聞\n{d.issue_date}号\n\n{d.intro}\n{SEP}"
    footer = f"{SEP}\n⏱ 今週はここまで！また来週👋\n※投資判断はご自身でお願いします"
    body = f"\n{SEP}\n".join(render_topic(i, t) for i, t in enumerate(d.topics))
    full = f"{header}\n{body}\n{footer}"
    if len(full) <= LINE_TEXT_LIMIT:
        return [full]
    # 長すぎる場合はトピックごとに分割
    msgs = [header] + [render_topic(i, t) for i, t in enumerate(d.topics)]
    msgs[-1] += f"\n{footer}"
    return [m[:LINE_TEXT_LIMIT] for m in msgs][:5]
