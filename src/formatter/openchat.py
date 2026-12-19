"""LINEオープンチャットに貼る用の文章（運営者が自分のLINEで受け取り、コピーして貼る）。

オープンチャットには自動で投稿する公式の方法がないため、
「記事づくり〜文章の用意」までを自動にし、最後の「貼る」だけを人がやる。
自分1人への送信なので、LINEの無料枠は週1通（月4〜5通）しか使わない。
"""
from __future__ import annotations

from ..models import Digest
from . import text

GUIDE = "📋 オープンチャット用の今週号です\n次の吹き出しを長押し →「コピー」→ オープンチャットに貼り付けてね"
MAX_BUBBLES = 5  # LINE 1回の送信で送れる吹き出しの数


def render(d: Digest, invite_url: str = "") -> list[str]:
    """貼る用の文章のリスト（吹き出し1つ＝1回の貼り付け）。"""
    parts = text.render(d)
    if invite_url:
        parts[-1] = f"{parts[-1]}\n\n📣 友だちにも教えてね👇\n{invite_url}"
    return parts


def kit(d: Digest, invite_url: str = "") -> list[str]:
    """自分に送る吹き出し：先頭に貼り方の案内、続けて貼る用の文章。"""
    parts = render(d, invite_url)
    guide = GUIDE if len(parts) == 1 else f"{GUIDE}（{len(parts)}回に分けて、上から順に貼ってね）"
    if len(parts) + 1 <= MAX_BUBBLES:
        return [guide] + parts
    # 吹き出しが足りないときは案内を省く（貼る文章の方を優先）
    return parts[:MAX_BUBBLES]
