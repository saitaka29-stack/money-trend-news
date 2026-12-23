"""LINE Flex Message（スワイプできるカード）版。将来の拡張用。
render() は LINE Messaging API の messages 配列に入れる dict のリストを返す。"""
from __future__ import annotations

from ..models import Digest, Topic
from .text import actions, teaser


def _bubble(t: Topic) -> dict:
    def text(s: str, **kw) -> dict:
        return {"type": "text", "text": s, "wrap": True, "size": "sm", **kw}

    return {
        "type": "bubble",
        "header": {"type": "box", "layout": "vertical", "contents": [text(t.headline, weight="bold", size="md")]},
        "body": {
            "type": "box",
            "layout": "vertical",
            "spacing": "md",
            "contents": [
                text("🤔 そもそも何？", weight="bold"), text(t.what),
                *([text("🧠 読み解き（なぜ今？誰が得する？）", weight="bold"), text(t.insight)] if t.insight else []),
                *([text("🎯 行動（ビジネス視点）", weight="bold"), text(actions(t))] if actions(t) else []),
                text("👀 " + " / ".join(f"#{k}" for k in t.keywords), color="#888888"),
            ],
        },
        "footer": {
            "type": "box",
            "layout": "vertical",
            "contents": [{"type": "button", "style": "link", "action": {"type": "uri", "label": "元記事を見る", "uri": t.url}}],
        },
    }


def render(d: Digest) -> list[dict]:
    return [
        {
            "type": "flex",
            "altText": teaser(d),  # 通知に出る文
            "contents": {"type": "carousel", "contents": [_bubble(t) for t in d.topics]},
        }
    ]
