"""足りないキャラクターのポーズを、Gemini の画像生成で作る。

  python tools/gen_cat_pose.py            # まだ無いポーズを全部作る
  python tools/gen_cat_pose.py cheer      # 指定したポーズだけ作る

見本として assets/mascot/original_sheet.webp を渡し、同じ絵柄で描かせる。
できた画像は assets/mascot/cat_<ポーズ名>.png に保存（白い背景は動画にするとき自動で透明になる）。

※ Gemini APIの無料枠では画像生成は使えない（1日0回）。Google AI Studio で
  支払い設定をしたキー（GEMINI_API_KEY）が必要。使えないときは、
  assets/mascot/README.md の文章を Gemini アプリに貼って作ってください。
"""
from __future__ import annotations

import base64
import os
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).parent.parent
MASCOT = ROOT / "assets/mascot"
MODEL = os.getenv("IMAGE_MODEL", "gemini-3.1-flash-image")

STYLE = (
    "Reference image: an original mascot character sheet (a calico kitten: white body with orange patches and an "
    "orange striped tail, orange stripes on the forehead, big dark brown eyes with white highlights, pink cheeks with "
    "small lines, small pink nose, open smiling mouth, blue neckerchief tied on one side, thick dark brown outline, "
    "flat cute Japanese sticker style). Draw the SAME character in exactly the same art style, proportions, colors and "
    "line thickness, as a single full-body character, centered, with generous margin, on a plain pure white background "
    "(#FFFFFF), no shadow, no text, no logos, no frame."
)
POSES = {
    "surprised": "surprised: eyes wide open, mouth open in an O shape, both paws raised beside its cheeks, "
                 "small yellow exclamation spark lines around its head",
    "think": "thinking: one paw on its chin, head slightly tilted, looking up with a curious face, "
             "a small question mark floating near its head",
    "cheer": "very happy and excited: both arms raised in a cheer, eyes sparkling, holding a small white sign "
             "with a green upward trending line chart arrow",
    "thumbsup": "cheerful wink: winking with one eye closed, giving a thumbs-up gesture toward the viewer, "
                "small yellow spark lines",
    "phone": "showing a smartphone to the viewer: holding a smartphone with both paws, the screen faces the viewer "
             "and shows a plain green chat screen with white speech bubbles (no logos, no text), smiling",
}


def generate(name: str) -> bool:
    ref = base64.b64encode((MASCOT / "original_sheet.webp").read_bytes()).decode()
    body = {
        "contents": [{"parts": [{"inlineData": {"mimeType": "image/webp", "data": ref}},
                                {"text": f"{STYLE}\nPose: {POSES[name]}"}]}],
        "generationConfig": {"responseModalities": ["IMAGE"]},
    }
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    for attempt in range(3):
        r = requests.post(url, json=body, headers={"x-goog-api-key": os.getenv("GEMINI_API_KEY", "none")}, timeout=300)
        if r.status_code == 429 and "FreeTier" in r.text:
            print("Gemini APIの無料枠では画像生成が使えません。assets/mascot/README.md の方法で作ってください。")
            return False
        if r.ok:
            parts = r.json()["candidates"][0]["content"]["parts"]
            data = next((p["inlineData"]["data"] for p in parts if "inlineData" in p), None)
            if data:
                (MASCOT / f"cat_{name}.png").write_bytes(base64.b64decode(data))
                print(f"作成しました: assets/mascot/cat_{name}.png")
                return True
        print(f"{name}: 失敗（{r.status_code}）。少し待って再試行します")
        time.sleep(20)
    return False


def main() -> int:
    names = sys.argv[1:] or [n for n in POSES if not (MASCOT / f"cat_{n}.png").exists()]
    if not names:
        print("足りないポーズはありません。")
        return 0
    for n in names:
        if n not in POSES:
            print(f"知らないポーズです: {n}（{', '.join(POSES)}）")
            continue
        if not generate(n):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
