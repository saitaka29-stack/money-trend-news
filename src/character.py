"""ショート動画に出すキャラクター（三毛の子猫）。

画像は assets/mascot/cat_<ポーズ名>.png に置く。足りないポーズは、近いポーズで代わりに出す。
新しいポーズの画像を置けば、次に動画を作るときから自動で使われる。

  ポーズ名      使う場面                 画像が無いときの代わり
  surprised     つかみ（最初の問いかけ）   point
  search        ニュース・今日からできること
  think         なぜ今？                  search
  cheer         ここにチャンス3つ          point
  trouble       あなたにも関係ある？
  thumbsup      締めの一言                point
  phone         LINEの案内                point
  house         住まい・不動産の話題のときの「チャンス」

白い背景の画像（GeminiやChatGPTのアプリで作った画像など）は、背景を自動で透明にする。
猫の画像が1枚も無いときは、プログラムで描くキャラクター（mascot.py）を使う。
"""
from __future__ import annotations

from collections import deque
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image

from . import mascot

ASSET_DIR = Path(__file__).parent.parent / "assets/mascot"

FALLBACK = {
    "surprised": ["surprised", "point"],
    "search": ["search", "point"],
    "think": ["think", "search", "point"],
    "cheer": ["cheer", "point"],
    "trouble": ["trouble", "search"],
    "thumbsup": ["thumbsup", "point"],
    "phone": ["phone", "point"],
    "house": ["house", "cheer", "point"],
    "point": ["point"],
}
# 前のキャラクター（mascot.py）の表情名 → 猫のポーズ
LEGACY_FACE = {"surprised": "surprised", "normal": "search", "happy": "cheer", "serious": "trouble", "wink": "thumbsup"}
HOUSE_WORDS = ("家", "住", "不動産", "賃貸", "マンション", "物件")


def remove_white_background(img: Image.Image, tolerance: int = 18) -> Image.Image:
    """画像の外側から続く白っぽい部分だけを透明にする（キャラの中の白は輪郭線で守られるので残る）。"""
    img = img.convert("RGBA")
    a = np.array(img)
    if (a[:, :, 3] < 250).mean() > 0.05:  # もともと透明な背景ならそのまま
        return img
    h, w = a.shape[:2]
    white = (a[:, :, :3].astype(int) >= 255 - tolerance).all(axis=2)
    seen = np.zeros((h, w), bool)
    q = deque((y, x) for y in (0, h - 1) for x in range(w)) + deque((y, x) for x in (0, w - 1) for y in range(h))
    while q:
        y, x = q.popleft()
        if seen[y, x] or not white[y, x]:
            continue
        seen[y, x] = True
        if y > 0:
            q.append((y - 1, x))
        if y < h - 1:
            q.append((y + 1, x))
        if x > 0:
            q.append((y, x - 1))
        if x < w - 1:
            q.append((y, x + 1))
    a[seen, 3] = 0
    out = Image.fromarray(a)
    return out.crop(out.getbbox())


@lru_cache(maxsize=None)
def _load(name: str, folder: Path) -> Image.Image | None:
    path = folder / f"cat_{name}.png"
    if not path.exists():
        return None
    img = remove_white_background(Image.open(path))
    return img.crop(img.getbbox())


def available(folder: Path = ASSET_DIR) -> list[str]:
    return sorted(p.stem[4:] for p in folder.glob("cat_*.png"))


def pose_for(section: str, face: str, topic_text: str = "") -> str:
    """場面に合うポーズ名を決める。"""
    if section in ("point", "points", "merit") and any(w in topic_text for w in HOUSE_WORDS):
        return "house"
    return {
        "hook": "surprised", "news": "search", "why": "think", "point": "cheer", "points": "cheer",
        "merit": "cheer", "caution": "trouble", "future": "think", "question": "think", "answer": "point",
        "summary": "thumbsup", "opinion": "point", "lesson": "think", "you": "trouble", "action": "search", "ask": "phone",
        "closing": "thumbsup", "cta": "phone",
    }.get(section, LEGACY_FACE.get(face, "point"))


def draw(pose: str, height: int, folder: Path = ASSET_DIR, face: str = "normal") -> Image.Image:
    """ポーズの画像を高さ height にして返す（透明背景）。無ければ近いポーズ、それも無ければ前のキャラ。"""
    for name in FALLBACK.get(pose, [pose, "point"]):
        img = _load(name, folder)
        if img is not None:
            scale = height / img.height
            return img.resize((max(1, int(img.width * scale)), height), Image.LANCZOS)
    return mascot.draw(face, height)
