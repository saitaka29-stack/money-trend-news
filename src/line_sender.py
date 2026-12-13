"""F4: LINE Messaging API で送信（push / broadcast）。"""
from __future__ import annotations

import logging
import os
import uuid

import requests

log = logging.getLogger(__name__)
BASE = "https://api.line.me/v2/bot/message"


def to_messages(texts: list[str]) -> list[dict]:
    return [{"type": "text", "text": t} for t in texts]


def send(messages: list[dict], mode: str = "push") -> None:
    token = os.environ["LINE_CHANNEL_ACCESS_TOKEN"]
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "X-Line-Retry-Key": str(uuid.uuid4()),  # 再送時の二重配信防止
    }
    if mode == "push":
        url, body = f"{BASE}/push", {"to": os.environ["LINE_USER_ID"], "messages": messages}
    elif mode == "broadcast":
        url, body = f"{BASE}/broadcast", {"messages": messages}
    else:
        raise ValueError(f"不明な配信モード: {mode}（push か broadcast）")
    r = requests.post(url, headers=headers, json=body, timeout=30)
    if r.status_code >= 400:
        raise RuntimeError(f"LINE送信に失敗 {r.status_code}: {r.text}")
    log.info("LINE送信完了（%s, %d通）", mode, len(messages))
