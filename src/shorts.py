"""YouTubeショート動画（縦型・1本30〜45秒）を、配信内容（Digest）から自動で作る。

1トピック = 1本の動画。画面は4枚の紙芝居で、それぞれにAIの読み上げ音声がつく。

  ① つかみ   … 見出しを大きく
  ② そもそも何？
  ③ どこにチャンス？
  ④ まとめ   … キーワード＋「毎週LINEで無料配信中」の案内

読み上げは Gemini の音声合成を使う（GEMINI_API_KEY）。使えないときは音声なしで作るので、
あとから CapCut / VREW などで自分の声やBGMを足せばよい。
"""
from __future__ import annotations

import base64
import hashlib
import json
import logging
import os
import re
import shutil
import subprocess
import tempfile
import time
import wave
from functools import lru_cache
from dataclasses import dataclass
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont

from . import bgm, character
from .short_script import LIST_SECTIONS, SECTION_LABEL, Beat, ShortScript, beats, cta_for, narration
from .short_script import formats_by_recency
from .short_script import generate as generate_script
from .models import Digest, Topic

log = logging.getLogger(__name__)

W, H = 1080, 1920
CHARACTER_HEIGHT = 380  # キャラクターの高さ（ショートの下の文字に隠れない位置に置く）
CHARACTER_BOTTOM = 1600
BGM_DIR = Path(__file__).parent.parent / "assets/bgm"  # ここに置いた曲をBGMに使う（無ければ自動で作る）
FPS = 30
# ショートの画面下（タイトル・ボタン）と右側（いいね等）に隠れない範囲に文字を置く
MARGIN_X = 90
TEXT_RIGHT = W - 150
FONT_CANDIDATES = [
    "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf",
    "/usr/share/fonts/truetype/fonts-japanese-gothic.ttf",
    "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc",
    "C:/Windows/Fonts/meiryob.ttc",
]

BG_TOP = (14, 24, 48)
BG_BOTTOM = (28, 52, 96)
WHITE = (255, 255, 255)
YELLOW = (255, 214, 0)
GREEN = (0, 200, 120)
SKY = (80, 170, 255)
GRAY = (190, 200, 215)
LINE_GREEN = (6, 199, 85)

CATEGORY_LABEL = {"new_business": "新ビジネス", "money": "お金", "opportunity": "チャンス"}

TTS_MODEL = "gemini-2.5-flash-preview-tts"
TTS_VOICE = "Leda"  # 若々しい声（キャラクターの子猫に合わせる）
TTS_STYLE = ("あなたは三毛の子猫のキャラクターです。かわいく高めの明るい声で、元気にテンポよく、"
             "視聴者に話しかけるように読み上げてください。語尾の「にゃ」「にゃー」は甘えるようにかわいく。"
             "段落の間は0.7秒ほど間をあけてください：\n")
# 400エラーになったときに使う、単純な指示（「読み上げて」だけを伝える）
TTS_STYLE_SIMPLE = "次の文章を、かわいく明るい子猫のキャラクターの声で、そのまま読み上げてください：\n"
# 声の高さ（1.0＝そのまま。大きいほど高い声）。読み上げ音声を作り直さずに、あとから何度でも変えられる
VOICE_PITCH = 1.12

# 行頭に来てはいけない文字（禁則）
NO_LINE_START = set("、。，．！？!?）」』】ーぁぃぅぇぉっゃゅょァィゥェォッャュョ…・：:")

EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200D\u20E3]+", flags=re.UNICODE
)


def clean(text: str) -> str:
    """絵文字と余分な空白を取る（フォントに絵文字が無いため）。"""
    return re.sub(r"\s+", " ", EMOJI_RE.sub("", text)).strip()


# ---------------------------------------------------------------- 文字の折り返し
def wrap(text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    """日本語を1文字ずつ詰めて折り返す。句読点などは行頭に来ないよう前の行に入れる。"""
    lines: list[str] = []
    cur = ""
    for ch in text:
        if font.getlength(cur + ch) <= max_width or not cur or ch in NO_LINE_START:
            cur += ch
        else:
            lines.append(cur)
            cur = ch
    if cur:
        lines.append(cur)
    return lines


def _font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise FileNotFoundError("日本語フォントが見つかりません（IPAゴシックを入れてください：apt install fonts-ipafont-gothic）")


def _fit(text: str, max_width: int, max_lines: int, sizes: list[int]) -> tuple[ImageFont.FreeTypeFont, list[str]]:
    """指定行数に収まる一番大きい文字サイズを選ぶ。"""
    for size in sizes:
        font = _font(size)
        lines = wrap(text, font, max_width)
        if len(lines) <= max_lines:
            return font, lines
    font = _font(sizes[-1])
    return font, wrap(text, font, max_width)[:max_lines]


# ---------------------------------------------------------------- 画面（紙芝居）
def _canvas() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), BG_TOP)
    d = ImageDraw.Draw(img)
    for y in range(H):  # 縦のグラデーション
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * t) for a, b in zip(BG_TOP, BG_BOTTOM)))
    return img, d


def _header(d: ImageDraw.ImageDraw, issue_date: str, step: int, total: int) -> None:
    f = _font(40)
    d.text((MARGIN_X, 150), "読まなくていい週刊", font=f, fill=GRAY)
    d.text((MARGIN_X, 200), "お金・トレンド新聞", font=_font(56), fill=WHITE, stroke_width=1, stroke_fill=WHITE)
    d.text((MARGIN_X, 275), f"{issue_date}号", font=f, fill=GRAY)
    # 進み具合（4つの点）
    for i in range(total):
        x = W - 150 - (total - 1 - i) * 44
        color = YELLOW if i <= step else (70, 90, 130)
        d.ellipse([x, 200, x + 26, 226], fill=color)


def _pill(d: ImageDraw.ImageDraw, x: int, y: int, text: str, bg, fg=(10, 20, 40), size: int = 54) -> int:
    f = _font(size)
    w = int(f.getlength(text))
    d.rounded_rectangle([x, y, x + w + 60, y + size + 40], radius=(size + 40) // 2, fill=bg)
    d.text((x + 30, y + 18), text, font=f, fill=fg, stroke_width=1, stroke_fill=fg)
    return y + size + 40


def _lines(d: ImageDraw.ImageDraw, x: int, y: int, lines: list[str], font, fill, gap: float = 1.45,
           highlight=None) -> int:
    step = int(font.size * gap)
    for line in lines:
        if highlight:  # 蛍光ペン風の下線
            w = int(font.getlength(line))
            d.rectangle([x - 6, y + int(font.size * 0.62), x + w + 6, y + int(font.size * 1.08)], fill=highlight)
        d.text((x, y), line, font=font, fill=fill, stroke_width=2, stroke_fill=fill)
        y += step
    return y


NUM_RE = re.compile(r"[0-9０-９][0-9０-９.,，．]*\s*(?:[%％倍万億兆円人社件年月日時間歳本台]+)?")
RED = (230, 60, 80)
DIM = (120, 140, 175)


def _rich_line(d: ImageDraw.ImageDraw, x: int, y: int, line: str, font, fill, accent=YELLOW, stroke=(10, 18, 36)) -> None:
    """1行を描く。数字（金額・％など）だけ色を変えて目立たせる。"""
    pos = 0
    for m in NUM_RE.finditer(line):
        if m.start() > pos:
            seg = line[pos:m.start()]
            d.text((x, y), seg, font=font, fill=fill, stroke_width=6, stroke_fill=stroke)
            x += int(font.getlength(seg))
        seg = m.group()
        d.text((x, y), seg, font=font, fill=accent, stroke_width=6, stroke_fill=stroke)
        x += int(font.getlength(seg))
        pos = m.end()
    if pos < len(line):
        d.text((x, y), line[pos:], font=font, fill=fill, stroke_width=6, stroke_fill=stroke)


@dataclass
class Theme:
    """動画ごとに変える見た目（背景色・柄・タイトル帯の色・強調色）。"""

    name: str
    top: tuple
    bottom: tuple
    band: tuple  # タイトル帯
    band_text: tuple
    tag: tuple  # 【タグ】の色
    accent: tuple  # 数字の強調・進み具合
    pattern: str  # 背景の柄


THEMES = [
    Theme("navy", (14, 24, 48), (28, 52, 96), (255, 214, 0), (15, 20, 35), (220, 40, 60), (255, 214, 0), "dots"),
    Theme("forest", (10, 40, 34), (20, 80, 64), (255, 255, 255), (15, 40, 30), (0, 150, 90), (140, 255, 190), "stripes"),
    Theme("wine", (48, 14, 30), (92, 30, 56), (255, 190, 210), (60, 10, 30), (200, 20, 80), (255, 210, 120), "circles"),
    Theme("ink", (22, 22, 28), (48, 48, 60), (0, 200, 255), (10, 20, 30), (255, 255, 255), (0, 220, 255), "grid"),
    Theme("sunset", (60, 24, 10), (120, 52, 20), (255, 236, 200), (70, 30, 10), (230, 80, 20), (255, 220, 90), "waves"),
    Theme("violet", (30, 16, 60), (66, 36, 120), (190, 240, 120), (30, 40, 10), (90, 30, 160), (200, 255, 130), "plain"),
]


def theme_by_name(name: str) -> Theme:
    return next((th for th in THEMES if th.name == name), THEMES[0])


def _mark_color(th: "Theme") -> tuple:
    """つかみの文字の下に引くマーカーの色。白っぽい色だと白い文字が読めないので、濃い色にする。"""
    r, g, b = th.tag[:3]
    if 0.299 * r + 0.587 * g + 0.114 * b > 170:
        return tuple(int(c * 0.45) for c in th.accent[:3])
    return th.tag


def themes_by_recency(recent: list[str]) -> list[str]:
    """使っていない順に見た目を並べる（recent は新しい順）。"""
    order = [th.name for th in THEMES]
    return sorted(order, key=lambda n: (1, -recent.index(n)) if n in recent else (0, order.index(n)))


def _themed_canvas(th: Theme) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), th.top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(th.top, th.bottom)))
    faint = tuple(min(255, c + 14) for c in th.bottom)
    if th.pattern == "dots":
        for y in range(40, H, 70):
            for x in range(40 + (35 if (y // 70) % 2 else 0), W, 70):
                d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=faint)
    elif th.pattern == "stripes":
        for x in range(-H, W, 90):
            d.line([(x, H), (x + H, 0)], fill=faint, width=18)
    elif th.pattern == "circles":
        for cx, cy, r in ((980, 560, 260), (80, 1500, 320), (900, 1750, 180)):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=faint, width=14)
    elif th.pattern == "grid":
        for x in range(0, W, 90):
            d.line([(x, 0), (x, H)], fill=faint, width=2)
        for y in range(0, H, 90):
            d.line([(0, y), (W, y)], fill=faint, width=2)
    elif th.pattern == "waves":
        import math
        for base in range(500, H, 160):
            pts = [(x, base + 26 * math.sin(x / 90)) for x in range(0, W + 20, 20)]
            d.line(pts, fill=faint, width=8)
    return img, d


def _title_band(d: ImageDraw.ImageDraw, script: ShortScript, issue_date: str, th: Theme) -> None:
    """画面上部に固定するタイトル帯。"""
    d.text((MARGIN_X, 120), f"読まなくていい週刊 お金・トレンド新聞  {issue_date}号", font=_font(34), fill=GRAY)
    d.rounded_rectangle([MARGIN_X - 30, 180, W - MARGIN_X + 30, 420], radius=28, fill=th.band)
    tag = f"【{clean(script.tag)}】"
    d.text((MARGIN_X, 205), tag, font=_font(52), fill=th.tag, stroke_width=1, stroke_fill=th.tag)
    font, lines = _fit(clean(script.video_title), W - 2 * MARGIN_X - 30, 2, [64, 58, 52, 46])
    y = 275 if len(lines) == 1 else 268
    for line in lines:
        d.text((MARGIN_X, y), line, font=font, fill=th.band_text, stroke_width=1, stroke_fill=th.band_text)
        y += int(font.size * 1.25)


SECTION_COLOR = {
    "news": SKY, "why": SKY, "point": GREEN, "merit": GREEN, "caution": (255, 140, 60), "future": (170, 130, 255),
    "summary": YELLOW, "opinion": (255, 170, 200), "lesson": (120, 220, 255), "you": (255, 140, 60), "action": GREEN, "ask": (255, 214, 0),
}


def _body_text(d, text: str, y: int, width: int, accent, sizes=(92, 84, 76, 68, 60), max_lines: int = 4) -> int:
    font, lines = _fit(clean(text), width, max_lines, list(sizes))
    for line in lines:
        _rich_line(d, MARGIN_X, y, line, font, WHITE, accent=accent)
        y += int(font.size * 1.42)
    return y


def render_beat(b: Beat, script: ShortScript, t: Topic, issue_date: str, index: int, total: int,
                theme: Theme | None = None) -> Image.Image:
    """字幕1枚ぶんの画面を作る。"""
    th = theme or theme_by_name(getattr(script, "theme", "") or "navy")
    img, d = _themed_canvas(th)
    _title_band(d, script, issue_date, th)
    # 進み具合のバー
    d.rounded_rectangle([MARGIN_X - 30, 445, W - MARGIN_X + 30, 457], radius=6, fill=(255, 255, 255, 60))
    d.rounded_rectangle([MARGIN_X - 30, 445, MARGIN_X - 30 + int((W - 2 * MARGIN_X + 60) * (index + 1) / total), 457],
                        radius=6, fill=th.accent)
    width = TEXT_RIGHT - MARGIN_X
    y = 530
    label = SECTION_LABEL.get(b.section)
    color = SECTION_COLOR.get(b.section, YELLOW)
    if b.section == "cta":
        y = 560
        d.rounded_rectangle([MARGIN_X - 20, y, W - MARGIN_X + 20, y + 500], radius=36, fill=LINE_GREEN)
        d.text((MARGIN_X + 25, y + 45), "LINEで無料配信中", font=_font(70), fill=WHITE, stroke_width=2, stroke_fill=WHITE)
        font, lines = _fit(clean(b.text), W - 2 * MARGIN_X - 40, 4, [50, 46, 42])
        yy = y + 150
        for line in lines:
            d.text((MARGIN_X + 25, yy), line, font=font, fill=(235, 255, 240))
            yy += int(font.size * 1.4)
        d.text((MARGIN_X + 25, y + 420), "▼ 概要欄から友だち追加", font=_font(48), fill=YELLOW, stroke_width=1, stroke_fill=YELLOW)
        d.text((MARGIN_X, y + 550), "※投資判断はご自身でお願いします", font=_font(38), fill=GRAY)
    elif b.section in LIST_SECTIONS:
        n = len(b.group)
        y = _pill(d, MARGIN_X, y, f"{label} {b.index + 1}/{n}", color, size=50) + 30
        for i, lab in enumerate(b.group):  # 項目を並べ、今の項目を目立たせる
            active = i == b.index
            f = _font(60 if active else 46)
            c = WHITE if active else (GRAY if i < b.index else DIM)
            if active:
                dark = tuple(int(v * 0.55) for v in color)
                d.rounded_rectangle([MARGIN_X - 20, y - 12, W - MARGIN_X + 20, y + 84], radius=20, fill=dark)
            d.text((MARGIN_X, y), f"{'①②③④⑤'[i] if i < 5 else ''} {clean(lab)}", font=f, fill=c, stroke_width=1, stroke_fill=c)
            y += 100 if active else 72
        if b.detail and clean(b.detail) != clean(b.group[b.index]):
            _body_text(d, b.detail, y + 40, width, th.accent, sizes=(62, 56, 50), max_lines=3)
    elif b.section in ("question", "answer"):
        badge = "Q" if b.section == "question" else "A"
        bc = SKY if badge == "Q" else (255, 120, 150)
        d.ellipse([MARGIN_X, y, MARGIN_X + 130, y + 130], fill=bc)
        d.text((MARGIN_X + 36, y + 14), badge, font=_font(96), fill=WHITE, stroke_width=3, stroke_fill=WHITE)
        _body_text(d, b.text, y + 180, width, th.accent, max_lines=4)
    elif b.section in ("opinion", "summary", "ask", "lesson"):
        y = _pill(d, MARGIN_X, y, label, color, size=50) + 40
        # 吹き出し（ネコの考察・結論・問いかけは、カードで目立たせる）
        font, lines = _fit(clean(b.text), width - 40, 4, [80, 72, 66, 60])
        h = int(len(lines) * font.size * 1.42) + 70
        d.rounded_rectangle([MARGIN_X - 20, y, W - MARGIN_X + 20, y + h], radius=34, fill=(255, 255, 255),
                            outline=color, width=8)
        if b.section == "opinion":  # 吹き出しのしっぽ（キャラクターの方へ）
            d.polygon([(MARGIN_X + 60, y + h - 4), (MARGIN_X + 150, y + h - 4), (MARGIN_X + 70, y + h + 70)],
                      fill=(255, 255, 255), outline=color)
        yy = y + 35
        for line in lines:
            _rich_line(d, MARGIN_X + 10, yy, line, font, (25, 30, 45), accent=(220, 60, 60), stroke=(255, 255, 255))
            yy += int(font.size * 1.42)
        if b.section == "ask":
            d.text((MARGIN_X, y + h + 30), "▼ コメント欄で教えてにゃ", font=_font(48), fill=YELLOW, stroke_width=1, stroke_fill=YELLOW)
    elif b.section == "hook":
        font, lines = _fit(clean(b.text), width, 4, [116, 104, 92, 80])
        y = 640
        for line in lines:
            w = int(font.getlength(line))
            d.rectangle([MARGIN_X - 8, y + int(font.size * 0.6), MARGIN_X + w + 8, y + int(font.size * 1.1)], fill=_mark_color(th))
            _rich_line(d, MARGIN_X, y, line, font, WHITE, accent=th.accent)
            y += int(font.size * 1.4)
    else:
        if label:
            y = _pill(d, MARGIN_X, y, label, color, size=50) + 50
        else:
            y = 680
        _body_text(d, b.text, y, width, th.accent)
    # キャラクター（場面ごとにポーズが変わる）と出典
    topic_text = " ".join([t.headline, t.what, t.chance, *t.keywords])
    m = character.draw(character.pose_for(b.section, b.face, topic_text), CHARACTER_HEIGHT, face=b.face)
    img.paste(m, (MARGIN_X - 40, CHARACTER_BOTTOM - m.height), m)
    if t.source:
        d.text((MARGIN_X - 40 + m.width + 20, CHARACTER_BOTTOM - 60), f"出典：{clean(t.source)}", font=_font(34), fill=GRAY)
    if b.section == "closing":  # 最後の場面に注意書き（LINE案内の画面をなくしたので、ここに出す）
        d.text((MARGIN_X - 40 + m.width + 20, CHARACTER_BOTTOM - 110), "※投資判断はご自身でお願いします",
               font=_font(34), fill=GRAY)
    return img


# 動画の最後に「LINEで無料配信中」の画面を入れるか。既定はなし（LINEの案内は概要欄だけ）
SHOW_LINE_END = os.getenv("SHOW_LINE_END", "").lower() in ("1", "true", "yes")


# サムネイル画像を別に保存するか。ショートは動画の中から選べるので、既定は保存しない（容量節約）
SAVE_THUMB = os.getenv("SAVE_THUMB", "").lower() in ("1", "true", "yes")


class QuotaExhausted(RuntimeError):
    """今日の無料枠を使い切った（明日まで待つ必要がある）。"""


def tts(text: str, out: Path, retries: int = 7) -> bool:
    """Geminiで読み上げ音声（wav）を作る。作れなければ False。

    読み上げモデルは、指示文によっては「文章で返事しようとして」400エラーになることがある。
    そのときは、より単純な「読み上げてください」の指示に切り替えて、2回までだけやり直す（無料枠を無駄にしない）。
    """
    key = os.getenv("GEMINI_API_KEY", "")
    voice = os.getenv("TTS_VOICE", TTS_VOICE)
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{TTS_MODEL}:generateContent"
    style = TTS_STYLE
    bad_requests = 0
    for attempt in range(retries):
        body = {
            "contents": [{"parts": [{"text": style + text}]}],
            "generationConfig": {
                "responseModalities": ["AUDIO"],
                "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}},
            },
        }
        try:
            r = requests.post(url, json=body, headers={"x-goog-api-key": key or "none"}, timeout=180)
            if r.status_code == 429 and "PerDay" in r.text:
                raise QuotaExhausted("音声合成の今日の無料枠（1日10回）を使い切りました。明日もう一度実行してください")
            if r.status_code == 429 or r.status_code >= 500:
                wait = min(60, 20 * (attempt + 1))  # 無料枠は1分あたりの回数にも上限がある
                log.info("音声合成が混んでいます（%s）。%d秒待って再試行", r.status_code, wait)
                time.sleep(wait)
                continue
            if r.status_code == 400:
                bad_requests += 1
                log.warning("音声合成が断られました（400）: %s", r.text[:300].replace("\n", " "))
                if bad_requests > 2:
                    return False
                style = TTS_STYLE_SIMPLE
                time.sleep(5)
                continue
            r.raise_for_status()
            data = r.json()["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
            pcm = base64.b64decode(data)
            with wave.open(str(out), "wb") as w:
                w.setnchannels(1)
                w.setsampwidth(2)
                w.setframerate(24000)
                w.writeframes(pcm)
            return True
        except QuotaExhausted:
            raise
        except Exception as exc:  # noqa: BLE001
            log.warning("音声合成に失敗: %s", str(exc)[:200])
            if attempt + 1 < retries:
                time.sleep(5)
    return False


def _duration(wav: Path) -> float:
    with wave.open(str(wav)) as w:
        return w.getnframes() / w.getframerate()


@lru_cache(maxsize=1)
def _has_rubberband() -> bool:
    r = subprocess.run(["ffmpeg", "-hide_banner", "-filters"], capture_output=True, text=True)
    return " rubberband " in r.stdout


def _sample_rate(wav: Path) -> int:
    with wave.open(str(wav)) as w:
        return w.getframerate()


def _silences(wav: Path) -> list[tuple[float, float]]:
    """音声の中の「間（無音）」の位置を返す。"""
    r = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(wav), "-af", "silencedetect=n=-40dB:d=0.15", "-f", "null", "-"],
        capture_output=True, text=True, check=True,
    )
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends))


def split_points(texts: list[str], total: float, silences: list[tuple[float, float]]) -> list[float]:
    """まとめて読んだ音声を、場面ごとに切る位置（秒）を決める。

    音声の中の「間」から場面の数-1個を選ぶ。選び方は、どの場面も話す速さ（文字数÷秒）が
    そろうように全体でいちばん自然な組み合わせ（動的計画法）。文の途中の短い間は選ばれにくい。
    間が足りないときは、文字数から割り出した位置も候補に入れる。
    """
    import math

    k = len(texts) - 1
    if k <= 0:
        return []
    counts = [max(1, len(t)) for t in texts]
    per_char = total / sum(counts)
    # 候補：(位置, 間の長さ)。文字数から割り出した位置も「間0秒」の候補として足す
    cands = [((a + b) / 2, b - a) for a, b in silences if 0.3 < (a + b) / 2 < total - 0.3]
    acc = 0
    for n in counts[:-1]:
        acc += n
        cands.append((acc * per_char, 0.0))
    cands.sort()
    pos = [0.0] + [c[0] for c in cands] + [total]
    gap = [0.0] + [c[1] for c in cands] + [0.0]
    m = len(pos)

    def seg_cost(i: int, j: int, n: int) -> float:
        dur = pos[j] - pos[i]
        if dur <= 0.2:
            return math.inf
        return math.log(dur / (counts[n] * per_char)) ** 2

    def bonus(j: int) -> float:  # 長い間ほど場面の区切りらしい。間のない候補は少し損
        return -0.8 * min(gap[j], 1.0) if gap[j] > 0 else 0.25

    inf = math.inf
    # best[n][j]：n番目の場面までを、候補 j で区切ったときの最小コスト
    best = [[inf] * m for _ in range(k + 1)]
    back = [[-1] * m for _ in range(k + 1)]
    best[0][0] = 0.0
    for n in range(k):
        for i in range(m):
            if best[n][i] == inf:
                continue
            for j in range(i + 1, m - 1):
                c = best[n][i] + seg_cost(i, j, n) + bonus(j)
                if c < best[n + 1][j]:
                    best[n + 1][j], back[n + 1][j] = c, i
    end, end_cost = -1, inf
    for j in range(m - 1):
        if best[k][j] < inf:
            c = best[k][j] + seg_cost(j, m - 1, k)
            if c < end_cost:
                end, end_cost = j, c
    if end < 0:  # 念のため：文字数どおりに切る
        return [c[0] for c in cands if c[1] == 0.0][:k]
    cuts, j = [], end
    for n in range(k, 0, -1):
        cuts.append(pos[j])
        j = back[n][j]
    return sorted(cuts)


def voice_for_topic(texts: list[str], tmp: Path, cache_dir: Path) -> list[Path] | None:
    """全場面ぶんの読み上げを「1回の音声合成」で作り、場面ごとのwavに切り分ける。

    無料枠は1日10回なので、1本の動画で1回しか使わない。作った音声は保存して、作り直しでは使い回す。
    """
    joined = "\n\n".join(texts)
    key = hashlib.sha1(f"{TTS_MODEL}|{os.getenv('TTS_VOICE', TTS_VOICE)}|{TTS_STYLE}|{joined}".encode()).hexdigest()[:16]
    cache_dir.mkdir(parents=True, exist_ok=True)
    full = cache_dir / f"{key}.wav"
    if not full.exists():
        tmp_full = tmp / "full.wav"
        try:
            if not tts(joined, tmp_full):
                return None
        except QuotaExhausted as exc:
            log.warning("%s", exc)
            return None
        shutil.move(tmp_full, full)
    else:
        log.info("保存済みの読み上げ音声を使います")
    total = _duration(full)
    bounds = [0.0, *split_points(texts, total, _silences(full)), total]
    wavs = []
    pitch = float(os.getenv("VOICE_PITCH", VOICE_PITCH))
    rate = _sample_rate(full)
    # 声を高くする（速さは変えない）。rubberband なら声の質感を保ったまま高くでき、こもりや機械っぽさが出にくい
    if abs(pitch - 1) <= 0.001:
        shift = ""
    elif _has_rubberband():
        shift = f",rubberband=pitch={pitch}:pitchq=quality:formant=preserved:transients=smooth"
    else:
        shift = f",asetrate={rate * pitch:.0f},aresample={rate},atempo={1 / pitch:.5f}"
    for i in range(len(texts)):
        part = tmp / f"s{i}.wav"
        trim = f"atrim={bounds[i]:.3f}:{bounds[i + 1]:.3f},asetpts=PTS-STARTPTS," \
               "silenceremove=start_periods=1:start_threshold=-45dB,areverse," \
               "silenceremove=start_periods=1:start_threshold=-45dB,areverse" + shift
        _ffmpeg("-i", str(full), "-af", trim, str(part))
        wavs.append(part)
    return wavs


# ---------------------------------------------------------------- 動画にする
@dataclass
class Short:
    video: Path
    description: Path
    title: str


def _ffmpeg(*args: str) -> None:
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *args], check=True)


def make_topic_video(t: Topic, script: ShortScript, issue_date: str, out_path: Path, voice: bool = True,
                     bgm_index: int | None = None, bgm_dir: Path = BGM_DIR, thumb_path: Path | None = None) -> Path:
    """1トピック分の縦型動画（mp4）を作る。字幕は1文ずつ切り替わる。bgm_index を渡すとBGMも入れる。"""
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg が見つかりません（https://ffmpeg.org/ から入れてください）")
    bs = beats(script, script.cta if SHOW_LINE_END else None)
    th = theme_by_name(script.theme)
    slides = [render_beat(b, script, t, issue_date, i, len(bs), th) for i, b in enumerate(bs)]
    texts = [narration(b) for b in bs]
    with tempfile.TemporaryDirectory() as tmp_s:
        tmp = Path(tmp_s)
        # 読み上げは1本につき1回だけ作って場面ごとに切る。作れなければ全体を音声なしにする
        wavs = voice_for_topic(texts, tmp, out_path.parent / ".voice") if voice else None
        if voice and wavs is None:
            if out_path.exists():  # 声入りで作った動画を、音声なしで上書きしてしまわないように
                log.warning("読み上げ音声を作れなかったので、今ある動画をそのまま残します: %s", out_path.name)
                return out_path
            log.warning("読み上げ音声を作れなかったので、音声なしで作ります（あとで声を足してください）")
        voice = wavs is not None
        wavs = wavs or [tmp / f"s{i}.wav" for i in range(len(texts))]
        parts = []
        for i, (img, text, wav) in enumerate(zip(slides, texts, wavs)):
            png = tmp / f"s{i}.png"
            img.save(png)
            has_voice = voice
            if has_voice:
                dur = _duration(wav) + 0.2  # 間をあけすぎず、テンポよく
            else:  # 音声なし：字幕を読める時間だけ表示（1秒あたり約6文字）
                dur = max(2.0, len(text) / 6)
            # 黒へのフェードは入れない（最初のコマが黒いと、サムネイルが真っ黒になるため）。場面はパッと切り替える
            part = tmp / f"p{i}.mp4"
            audio_in = ["-i", str(wav)] if has_voice else ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono"]
            _ffmpeg(
                "-loop", "1", "-framerate", str(FPS), "-i", str(png), *audio_in,
                "-t", f"{dur:.2f}", "-vf", "format=yuv420p", "-af", "apad,aresample=48000",
                "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-shortest", str(part),
            )
            parts.append(part)
        if thumb_path is not None:  # 最初の画面（つかみ）をサムネイル画像としても保存
            slides[0].save(thumb_path)
        listfile = tmp / "list.txt"
        listfile.write_text("".join(f"file '{p}'\n" for p in parts), encoding="utf-8")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        if bgm_index is None:
            _ffmpeg("-f", "concat", "-safe", "0", "-i", str(listfile), "-c", "copy", "-movflags", "+faststart", str(out_path))
        else:
            plain = tmp / "plain.mp4"
            _ffmpeg("-f", "concat", "-safe", "0", "-i", str(listfile), "-c", "copy", str(plain))
            add_bgm(plain, out_path, bgm_index, bgm_dir, tmp, voiced=voice)
    return out_path


def _probe_duration(path: Path) -> float:
    r = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def add_bgm(video: Path, out_path: Path, index: int, bgm_dir: Path, tmp: Path, voiced: bool = True) -> Path:
    """動画にBGMを重ねる。声がしている間はBGMを自動で小さくする（ダッキング）。

    既定の音量では、話している間のBGMは声より約22dB小さい（ナレーション動画の目安 20〜25dB）。
    """
    dur = _probe_duration(video)
    track = bgm.pick(index, dur, bgm_dir, tmp)
    vol = float(os.getenv("BGM_VOLUME", "0.18" if voiced else "0.30"))
    fade_out = max(0.0, dur - 1.5)
    graph = (
        f"[1:a]aresample=48000,equalizer=f=2500:t=q:w=1.2:g=-6,volume={vol},afade=t=in:d=0.8,afade=t=out:st={fade_out:.2f}:d=1.5[m];"
        "[0:a]asplit=2[v][key];"
        "[m][key]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=600[duck];"
        "[v][duck]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"
    )
    _ffmpeg(
        "-i", str(video), "-stream_loop", "-1", "-i", str(track),
        "-filter_complex", graph, "-map", "0:v", "-map", "[a]",
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ac", "2", "-t", f"{dur:.3f}",
        "-movflags", "+faststart", str(out_path),
    )
    return out_path


AI_NOTE = "※ナレーションはAI音声（キャラクターボイス）、キャラクターはイラストです。"

# 投稿リストの先頭に1回だけ書く、毎回同じ設定と確認事項
POSTING_GUIDE = """【毎回同じ設定】
・視聴者：「いいえ、子ども向けではありません」
・改変されたコンテンツ（AI生成）：「いいえ」でOK（イラストの猫と、人と間違えない猫の声のため。迷ったら「はい」でも不利になりません）
・1日1本ずつ公開する

【投稿前に10秒だけ確認】
・「ネコの考察」が自分の考えと違えば、説明欄の考察を自分の言葉に直す
・数字や会社名が気になったら、説明欄の出典リンクで確かめる"""

# 互換のため残す（以前の概要欄ファイルの末尾に付けていたもの）
POSTING_CHECKLIST = POSTING_GUIDE


def description(t: Topic, script: ShortScript, line_url: str = "") -> tuple[str, str]:
    """YouTubeショートに貼るタイトルと説明欄（最低限）。動画の中身（考察・問いかけ）は入れる。"""
    title = f"【{clean(script.tag)}】{clean(script.video_title)} #Shorts"
    tags = " ".join(f"#{clean(k).lstrip('#').replace(' ', '')}" for k in t.keywords[:3])
    hook, news = script.texts("hook"), script.texts("news")
    opinion, ask = script.texts("opinion"), script.texts("ask")
    lines = [clean(hook[0]) if hook else clean(script.video_title)]
    if news:
        lines.append(clean(news[0]))
    lines += ["", "🐱 ネコの考察：" + "".join(clean(x) for x in opinion)]
    lesson = script.texts("lesson")
    if lesson:
        lines.append("💡 ここから学べること：" + "".join(clean(x) for x in lesson))
    if ask:
        lines.append("💬 " + " ".join(clean(x) for x in ask))
    if line_url:  # URLが無いときは書かない（貼り忘れの「ここにURL」が残らないように）
        lines += ["", "📰 最新ビジネスニュースを毎週月曜、LINEで無料配信中", f"▼ 友だち追加 {line_url}"]
    lines += [""]
    if t.source:
        lines.append(f"出典：{t.source} {t.url}".strip())
    lines += ["※ニュースの要約に、チャンネル独自の解説・考察を加えています。" + AI_NOTE[1:].replace("※", ""),
              "※投資判断はご自身でお願いします", "", f"{tags} #ビジネスニュース #Shorts"]
    return title, "\n".join(lines)


def posting_list(entries: list[tuple[str, str, str]]) -> str:
    """投稿に必要なものだけを1つのテキストにまとめる。entries は (動画ファイル名, タイトル, 説明欄)。"""
    out = [POSTING_GUIDE, ""]
    for k, (name, title, body) in enumerate(entries, 1):
        out += [f"━━━━ {k}本目：{name} ━━━━", "▼タイトル", title, "", "▼説明欄", body, ""]
    return "\n".join(out)


HISTORY_FILE = Path(__file__).parent.parent / "data/shorts_history.json"


def load_history(path: Path = HISTORY_FILE) -> list[dict]:
    """これまでに作った台本の記録（新しい順）。構成・見た目・言い回しのかぶりを避けるのに使う。"""
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return []


def save_history(history: list[dict], path: Path = HISTORY_FILE) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(history[:80], ensure_ascii=False, indent=2), encoding="utf-8")


def load_script(t: Topic, path: Path, summary: str = "", history: list[dict] | None = None) -> ShortScript:
    """台本を読み込む。無ければAIで作って保存する（作り直しで台本と声が変わらないように）。

    新しく作るときは、直近の動画と違う構成・見た目・言い回しになるように選ぶ。
    """
    if path.exists():
        return ShortScript.model_validate_json(path.read_text(encoding="utf-8"))
    history = history if history is not None else []
    recent = history[:6]
    fmt = formats_by_recency([h.get("format", "") for h in recent])[0]
    avoid = [h.get(k, "") for h in history[:10] for k in ("hook", "closing") if h.get(k)]
    script = generate_script(t, summary, fmt=fmt, avoid=avoid)
    script.theme = themes_by_recency([h.get("theme", "") for h in recent])[0]
    script.cta = cta_for(script, [h.get("cta", "") for h in recent])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(script.model_dump_json(indent=2), encoding="utf-8")
    hook, closing = script.texts("hook"), script.texts("closing")
    history.insert(0, {"date": time.strftime("%Y-%m-%d"), "title": script.video_title, "format": script.format,
                       "theme": script.theme, "cta": script.cta,
                       "hook": hook[0] if hook else "", "closing": closing[0] if closing else ""})
    return script


def make_shorts(digest: Digest, out_dir: Path, voice: bool = True, only: list[int] | None = None,
                music: bool = True, bgm_dir: Path = BGM_DIR, summaries: dict[str, str] | None = None,
                script_only: bool = False, history_path: Path = HISTORY_FILE) -> list[Short]:
    """全トピックぶんのショート動画と、投稿リスト（タイトル・説明欄）を作る。

    summaries: 記事URL → RSSの要約（main.py が output/sources.json に保存）。台本の材料にする。
    script_only: 台本だけ作って止める（考察を自分の言葉に直してから動画にするため）。
    """
    stamp = re.sub(r"\D", "", digest.issue_date) or "digest"
    line_url = os.getenv("LINE_FRIEND_URL", "")
    history = load_history(history_path)
    listing = out_dir / f"{stamp}_投稿リスト.txt"
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    for i, t in enumerate(digest.topics, start=1):
        if only and i not in only:
            continue
        video = out_dir / f"{stamp}_{i}.mp4"
        log.info("動画 %d/%d を作成中：%s", i, len(digest.topics), clean(t.headline))
        script = load_script(t, out_dir / f"{stamp}_{i}_台本.json", (summaries or {}).get(t.url, ""), history)
        save_history(history, history_path)
        title, _ = description(t, script, line_url)
        if script_only:
            results.append(Short(out_dir / f"{stamp}_{i}_台本.json", listing, title))
            continue
        make_topic_video(t, script, digest.issue_date, video, voice=voice,
                         bgm_index=(i - 1) if music else None, bgm_dir=bgm_dir,
                         thumb_path=out_dir / f"{stamp}_{i}_サムネ.png" if SAVE_THUMB else None)
        results.append(Short(video, listing, title))
    # 投稿に必要なもの（タイトル・説明欄）を1つのファイルにまとめる。今ある動画すべてぶん
    entries = []
    for i, t in enumerate(digest.topics, start=1):
        sp = out_dir / f"{stamp}_{i}_台本.json"
        if sp.exists() and ((out_dir / f"{stamp}_{i}.mp4").exists() or script_only):
            title, body = description(t, ShortScript.model_validate_json(sp.read_text(encoding="utf-8")), line_url)
            entries.append((f"{stamp}_{i}.mp4", title, body))
    listing.write_text(posting_list(entries), encoding="utf-8")
    return results
