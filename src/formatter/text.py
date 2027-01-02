"""LINEのテキストメッセージ版（MVP）。"""
from __future__ import annotations

import os

from ..models import Digest

LINE_TEXT_LIMIT = 5000  # LINEテキストメッセージ1通の上限
NUMBERS = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣"]
CATEGORY_ICON = {"new_business": "🚀", "money": "💴", "opportunity": "🏘️"}
SEP = "━━━━━━━━━━"


def name() -> str:
    """配信の名前（GitHub の Variables の NEWSLETTER_NAME で変えられる）"""
    return os.getenv("NEWSLETTER_NAME") or "今週のビジネスニュース"


def actions(t) -> str:
    """行動の3行（仕事で・お金で・自分で）。空の行は出さない。"""
    rows = [("仕事で", t.act_work), ("お金で", t.act_money), ("自分で", t.act_self)]
    return "\n".join(f"・{label}：{v}" for label, v in rows if v)


def render_topic(i: int, t) -> str:
    kw = " / ".join(f"#{k.lstrip('#')}" for k in t.keywords)
    return "\n".join(
        [
            f"{NUMBERS[i]} {CATEGORY_ICON.get(t.category, '📰')} {t.headline}",
            "",
            f"🤔 そもそも何？\n{t.what}",
            "",
            *([f"🧠 思考（なぜ今？誰が得する？）\n{t.insight}", ""] if t.insight else []),
            *([f"🎯 行動（ビジネス視点）\n{actions(t)}", ""] if actions(t) else []),
            f"👀 注目キーワード\n{kw}",
            "",
            f"🔗 {t.source}\n{t.url}",
        ]
    )


def teaser(d: Digest) -> str:
    """LINEの通知（開く前）に出る1行目。1本目の「思わず開きたくなる一言」を使う。"""
    if not d.topics:
        return f"📰 {name()}が届きました"
    first = d.topics[0].hook or d.topics[0].headline
    rest = len(d.topics) - 1
    return f"🔥{first}" + (f"｜ほか{rest}本" if rest > 0 else "")


def render(d: Digest) -> list[str]:
    """LINEで送るテキストのリストを返す（1通5000字・1回5通まで）。
    1行目は通知に表示されるので、新聞名ではなく「続きが気になる一言」にする。"""
    header = f"{teaser(d)}\n\n📰 {name()}｜{d.issue_date}号\n{d.intro}\n{SEP}"
    footer = f"{SEP}\n⏱ 今週はここまで！また来週👋\n※投資判断はご自身でお願いします"
    body = f"\n{SEP}\n".join(render_topic(i, t) for i, t in enumerate(d.topics))
    full = f"{header}\n{body}\n{footer}"
    if len(full) <= LINE_TEXT_LIMIT:
        return [full]
    # 長すぎる場合はトピックごとに分割
    msgs = [header] + [render_topic(i, t) for i, t in enumerate(d.topics)]
    msgs[-1] += f"\n{footer}"
    return [m[:LINE_TEXT_LIMIT] for m in msgs][:5]
