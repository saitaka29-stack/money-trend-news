"""YouTubeショート動画（縦型・1本40〜60秒）を、配信内容（Digest）から自動で作る。

1トピック = 1本の動画。台本を字幕1枚ずつの場面に分け、場面ごとにAIの読み上げ音声がつく。

見た目（render_layers）：明るい紙の背景＋上に白いタイトルカード＋大きな字幕＋画面の主役の大きな猫。
場面が変わるたびに字幕がポンと出て、猫が小さく跳ね、短い効果音（src/sfx.py）が鳴る。
背景の色と柄は6種類（THEMES）を動画ごとに回す。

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

from . import bgm, character, sfx
from .short_script import LIST_SECTIONS, SECTION_LABEL, Beat, ShortScript, beats, cta_for, narration
from .short_script import formats_by_recency
from .short_script import generate as generate_script
from .models import Digest, Topic

log = logging.getLogger(__name__)

W, H = 1080, 1920
BGM_DIR = Path(__file__).parent.parent / "assets/bgm"  # ここに置いた曲をBGMに使う（無ければ自動で作る）
FPS = 30
FONT_DIR = Path(__file__).parent.parent / "assets/fonts"
FONT_CANDIDATES = [
    str(FONT_DIR / "MPLUSRounded1c_800ExtraBold.ttf"),  # 太い丸ゴシック（SIL OFL。assets/fonts/OFL.txt）
    "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf",
    "/usr/share/fonts/truetype/fonts-japanese-gothic.ttf",
    "/System/Library/Fonts/ヒラギノ角ゴシック W6.ttc",
    "C:/Windows/Fonts/meiryob.ttc",
]

WHITE = (255, 255, 255)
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
        if font.getlength(cur + ch) <= max_width or not cur:
            cur += ch
        elif ch in NO_LINE_START:  # 行頭に来られない文字は、前の文字と一緒に次の行へ送る（はみ出さないように）
            if len(cur) >= 2 and cur[-1] not in NO_LINE_START:
                cut = min(_soft_break(cur + ch), len(cur) - 1)
                lines.append(cur[:cut])
                cur = cur[cut:] + ch
            else:
                cur += ch
        else:
            cut = _soft_break(cur + ch)
            lines.append(cur[:cut])
            cur = cur[cut:] + ch
    if cur:
        lines.append(cur)
    return lines


def _is_hira(c: str) -> bool:
    return "ぁ" <= c <= "ゟ"


def _soft_break(text: str, back: int = 8) -> int:
    """改行する位置を、少し手前の「切れ目」（、の後／ひらがな→漢字・カタカナ）に寄せる。
    単語の途中（「ロ／ボット」など）で切れにくくする。見つからなければ今の位置で切る。"""
    end = len(text) - 1
    for j in range(end, max(1, end - back) - 1, -1):
        prev, nxt = text[j - 1], text[j]
        if nxt in NO_LINE_START or (_is_word(prev) and _is_word(nxt)):
            continue
        if prev in "、。！？!?」』）" or (_is_hira(prev) and not _is_hira(nxt) and nxt not in "ー") \
                or (_is_word(nxt) and not _is_word(prev)):
            return j
    j = end  # 英単語（PR TIMES など）の途中なら、単語の頭まで戻る
    while j > 1 and _is_word(text[j - 1]) and _is_word(text[j]) and end - j < 16:
        j -= 1
    return j if 0 < j < end and not (_is_word(text[j - 1]) and _is_word(text[j])) else end


def _is_word(c: str) -> bool:
    return c.isascii() and (c.isalnum() or c in "&.-' ")  # 英字の名前（PR TIMES など）はひとかたまり


def _font(size: int) -> ImageFont.FreeTypeFont:
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    raise FileNotFoundError("日本語フォントが見つかりません（IPAゴシックを入れてください：apt install fonts-ipafont-gothic）")


def _fit(text: str, max_width: int, max_lines: int, sizes: list[int]) -> tuple[ImageFont.FreeTypeFont, list[str]]:
    """指定行数に収まる一番大きい文字サイズを選ぶ。"""
    first = None
    for size in sizes:
        font = _font(size)
        lines = wrap(text, font, max_width)
        if len(lines) <= max_lines:
            # 「と、」のような1〜2文字だけの行ができる大きさは避ける（少し小さくして収まるならそちら）
            if len(lines) == 1 or min(len(x) for x in lines) >= 3:
                return font, lines
            first = first or (font, lines)
    if first:
        return first
    font = _font(sizes[-1])
    return font, wrap(text, font, max_width)[:max_lines]


# ---------------------------------------------------------------- 画面（紙芝居）
# 見せ方の方針（人気の解説ショートの「型」を参考に、うちの猫・うちの色で作る）：
#   ・背景は明るいクリーム系の紙＋うすい柄（暗い色は使わない）。つかみの画面だけ放射線で目を引く
#   ・上に白いタイトルカード（常に表示）。字幕は太い丸ゴシック＋白フチで大きく、1枚1〜3行
#   ・猫は画面の主役。字幕の下に大きく置き、字幕とは重ならないように大きさを自動で決める
#   ・場面が変わるたびに字幕がポンと出て、猫が小さく跳ねる（効果音つき）
INK = (38, 34, 48)  # 字幕の文字色（濃い墨色）
RED = (226, 48, 64)  # 数字・金額の強調
DIM = (150, 146, 160)
CARD = (255, 255, 255)

# 画面の配置（縦の位置）。ショートの上の検索ボタン・下のタイトル・右のいいねボタンに隠れない範囲
TITLE_TOP = 150
TITLE_BOTTOM = 412
BODY_TOP = 470  # 見出しの札・字幕を置き始める位置
BODY_X = 70
BODY_W = W - 2 * BODY_X
CAT_BOTTOM = 1655  # 猫の足もと
CAT_MAX = 820  # 猫の高さ（最大）。字幕が長いときは自動で小さくする（最小 CAT_MIN）
CAT_MIN = 600
CAT_CENTER_X = 520
POP_SCALES = (0.80, 0.97, 1.06, 1.02, 1.0)  # 字幕がポンと出るときの大きさ（1コマずつ）
CAT_HOPS = (26, 10, -14, -5, 0)  # 猫が跳ねる高さ（1コマずつ。マイナスが上）

NUM_RE = re.compile(r"[0-9０-９][0-9０-９.,，．]*\s*(?:[%％倍万億兆円人社件年月日時間歳本台]+)?")


@dataclass
class Theme:
    """動画ごとに変える見た目（背景の紙の色・柄・強調色）。どれも明るく見やすい色にする。"""

    name: str
    top: tuple  # 背景（上）
    bottom: tuple  # 背景（下）
    accent: tuple  # タグのリボン・進み具合・つかみの放射線の色
    pattern: str  # 背景のうすい柄


THEMES = [
    Theme("cream", (252, 248, 238), (246, 236, 214), (255, 122, 48), "paws"),
    Theme("mint", (240, 250, 244), (216, 241, 228), (0, 166, 118), "dots"),
    Theme("lemon", (255, 252, 232), (255, 240, 190), (236, 146, 0), "stripes"),
    Theme("sakura", (255, 244, 246), (252, 224, 234), (236, 76, 128), "circles"),
    Theme("sky", (242, 248, 255), (218, 236, 252), (34, 128, 226), "grid"),
    Theme("lavender", (247, 244, 255), (230, 222, 252), (128, 88, 220), "check"),
]


def theme_by_name(name: str) -> Theme:
    return next((th for th in THEMES if th.name == name), THEMES[0])


def themes_by_recency(recent: list[str]) -> list[str]:
    """使っていない順に見た目を並べる（recent は新しい順）。"""
    order = [th.name for th in THEMES]
    return sorted(order, key=lambda n: (1, -recent.index(n)) if n in recent else (0, order.index(n)))


def _mix(a: tuple, b: tuple, k: float) -> tuple:
    return tuple(int(x + (y - x) * k) for x, y in zip(a[:3], b[:3]))


def _paw(d: ImageDraw.ImageDraw, x: int, y: int, r: int, fill) -> None:
    """肉球の柄（うちの猫のチャンネルらしさ）。"""
    d.ellipse([x - r, y - int(r * 0.6), x + r, y + int(r * 1.1)], fill=fill)
    for dx, dy in ((-1.15, -1.05), (-0.4, -1.55), (0.4, -1.55), (1.15, -1.05)):
        cx, cy, rr = x + int(dx * r), y + int(dy * r), int(r * 0.38)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=fill)


@lru_cache(maxsize=None)
def _background(name: str, hook: bool = False) -> Image.Image:
    """背景（紙の色＋うすい柄＋紙のざらつき）。つかみの画面は放射線。テーマごとに1回だけ作る。"""
    import math

    import numpy as np

    th = theme_by_name(name)
    img = Image.new("RGB", (W, H), th.top)
    d = ImageDraw.Draw(img)
    for y in range(H):
        k = y / H
        d.line([(0, y), (W, y)], fill=_mix(th.top, th.bottom, k))
    faint = _mix(th.bottom, th.accent, 0.13)
    if hook:  # つかみ：画面の中心から広がる放射線で、指を止める
        cx, cy = W // 2, 980
        ray = _mix((255, 255, 255), th.accent, 0.30)
        n = 36
        for i in range(n):
            if i % 2:
                continue
            a0, a1 = 2 * math.pi * i / n, 2 * math.pi * (i + 1) / n
            far = 2400
            d.polygon([(cx, cy), (cx + far * math.cos(a0), cy + far * math.sin(a0)),
                       (cx + far * math.cos(a1), cy + far * math.sin(a1))], fill=ray)
        glow = Image.new("L", (W, H), 0)
        ImageDraw.Draw(glow).ellipse([cx - 420, cy - 420, cx + 420, cy + 420], fill=200)
        from PIL import ImageFilter
        glow = glow.filter(ImageFilter.GaussianBlur(160))
        img = Image.composite(Image.new("RGB", (W, H), (255, 255, 250)), img, glow)
        d = ImageDraw.Draw(img)
    elif th.pattern == "paws":
        for row, y in enumerate(range(60, H, 210)):
            for x in range(70 + (105 if row % 2 else 0), W, 210):
                _paw(d, x, y, 22, faint)
    elif th.pattern == "dots":
        for row, y in enumerate(range(40, H, 64)):
            for x in range(40 + (32 if row % 2 else 0), W, 64):
                d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=faint)
    elif th.pattern == "stripes":
        for x in range(-H, W, 110):
            d.line([(x, H), (x + H, 0)], fill=faint, width=34)
    elif th.pattern == "circles":
        for row, y in enumerate(range(80, H, 190)):
            for x in range(80 + (95 if row % 2 else 0), W, 190):
                d.ellipse([x - 34, y - 34, x + 34, y + 34], outline=faint, width=9)
    elif th.pattern == "grid":  # 方眼ノート
        for x in range(0, W, 60):
            d.line([(x, 0), (x, H)], fill=faint, width=3)
        for y in range(0, H, 60):
            d.line([(0, y), (W, y)], fill=faint, width=3)
    elif th.pattern == "check":
        for x in range(0, W, 120):
            for y in range(0, H, 120):
                if (x // 120 + y // 120) % 2:
                    d.rectangle([x, y, x + 119, y + 119], fill=_mix(th.bottom, th.accent, 0.07))
    # 紙のざらつき（ベタ塗りに見えないように、ごく弱いノイズ）
    rng = np.random.default_rng(7)
    a = np.asarray(img).astype(np.int16) + rng.integers(-5, 6, (H, W, 1), dtype=np.int16)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def _shadow_card(img: Image.Image, box: tuple, radius: int = 36, fill=CARD, outline=None, width: int = 0,
                 offset: int = 10, blur: int = 14) -> None:
    """影つきの角丸カード。"""
    from PIL import ImageFilter

    x0, y0, x1, y1 = box
    sh = Image.new("L", img.size, 0)
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0 + offset, x1, y1 + offset], radius=radius, fill=70)
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    img.paste(Image.new("RGBA", img.size, (90, 70, 60, 255)), (0, 0), sh)
    ImageDraw.Draw(img).rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def _title_card(img: Image.Image, script: ShortScript, t: Topic, issue_date: str, th: Theme) -> None:
    """画面の上に固定する白いタイトルカード（何の話かがいつでも分かるように）。"""
    d = ImageDraw.Draw(img)
    _shadow_card(img, (48, TITLE_TOP, W - 48, TITLE_BOTTOM), radius=40)
    tag = clean(script.tag)
    f = _font(44)
    tw = int(f.getlength(tag))
    d.rounded_rectangle([86, TITLE_TOP - 34, 86 + tw + 64, TITLE_TOP + 40], radius=37, fill=th.accent)
    d.text((86 + 32, TITLE_TOP - 26), tag, font=f, fill=(255, 255, 255))
    font, lines = _fit(clean(script.video_title), W - 2 * 110, 2, [64, 58, 52, 48, 44])
    lh = int(font.size * 1.2)
    y = TITLE_TOP + 58 + (2 - len(lines)) * lh // 2
    for line in lines:
        x = (W - int(font.getlength(line))) // 2
        d.text((x, y), line, font=font, fill=INK)
        y += lh
    foot = f"にゃんでも経済ニュース　{issue_date}号"
    if t.source:
        foot += f"　出典：{clean(t.source)}"
    ff, fl = _fit(foot, W - 2 * 100, 1, [28, 26, 24, 22])
    d.text(((W - int(ff.getlength(fl[0]))) // 2, TITLE_BOTTOM - 46), fl[0], font=ff, fill=DIM)


def _progress(d: ImageDraw.ImageDraw, index: int, total: int, th: Theme) -> None:
    x0, x1, y = 100, W - 100, TITLE_BOTTOM + 24
    d.rounded_rectangle([x0, y, x1, y + 12], radius=6, fill=_mix(th.bottom, (0, 0, 0), 0.08))
    d.rounded_rectangle([x0, y, x0 + int((x1 - x0) * (index + 1) / max(1, total)), y + 12], radius=6, fill=th.accent)


def _pill(d: ImageDraw.ImageDraw, y: int, text: str, bg, size: int = 50, x: int | None = None) -> int:
    """場面の見出しの札（例：ネコの考察）。中央に置く。下の端の y を返す。"""
    f = _font(size)
    w = int(f.getlength(text)) + 76
    x = (W - w) // 2 if x is None else x
    d.rounded_rectangle([x, y, x + w, y + size + 34], radius=(size + 34) // 2, fill=bg)
    d.text((x + 38, y + 14), text, font=f, fill=(255, 255, 255))
    return y + size + 34


def _rich_line(d: ImageDraw.ImageDraw, x: int, y: int, line: str, font, fill=INK, accent=RED,
               stroke=(255, 255, 255), stroke_width: int = 12) -> None:
    """1行を描く。数字（金額・％など）だけ赤くして目立たせる。白い太フチで、どんな背景でも読める。"""
    segs, pos = [], 0
    for m in NUM_RE.finditer(line):
        if m.start() > pos:
            segs.append((line[pos:m.start()], fill))
        segs.append((m.group(), accent))
        pos = m.end()
    if pos < len(line):
        segs.append((line[pos:], fill))
    if stroke_width:  # フチを先に全部描いてから文字を描く（隣の文字のフチで欠けないように）
        xx = x
        for seg, _ in segs:
            d.text((xx, y), seg, font=font, fill=stroke, stroke_width=stroke_width, stroke_fill=stroke)
            xx += int(font.getlength(seg))
    for seg, color in segs:
        d.text((x, y), seg, font=font, fill=color)
        x += int(font.getlength(seg))


def _caption(d: ImageDraw.ImageDraw, text: str, y: int, sizes=(104, 96, 88, 80, 72), max_lines: int = 3,
             width: int = BODY_W, fill=INK, stroke_width: int = 12) -> int:
    """大きな字幕（中央ぞろえ）。下の端の y を返す。"""
    font, lines = _fit(clean(text), width - 50, max_lines, list(sizes))  # 句読点のはみ出しぶん余白をとる
    lh = int(font.size * 1.3)
    for line in lines:
        _rich_line(d, (W - int(font.getlength(line))) // 2, y, line, font, fill=fill, stroke_width=stroke_width)
        y += lh
    return y


SECTION_COLOR = {
    "news": (34, 128, 226), "why": (60, 150, 210), "point": (0, 166, 110), "merit": (0, 166, 110),
    "caution": (240, 120, 30), "future": (130, 88, 220), "summary": (236, 146, 0), "opinion": (236, 76, 128),
    "lesson": (0, 150, 170), "you": (240, 120, 30), "action": (0, 166, 110), "ask": (226, 48, 64),
    "question": (34, 128, 226), "answer": (236, 76, 128),
}
CARD_SECTIONS = ("opinion", "summary", "ask", "lesson")


@dataclass
class Layers:
    """1場面を「背景」「字幕など（ポンと出す）」「猫（跳ねる）」に分けたもの。"""

    base: Image.Image
    fg: Image.Image
    fg_box: tuple  # 字幕などがある範囲（ポンと出すときの中心）
    cat: Image.Image
    cat_xy: tuple


def render_layers(b: Beat, script: ShortScript, t: Topic, issue_date: str, index: int, total: int,
                  theme: Theme | None = None) -> Layers:
    th = theme or theme_by_name(getattr(script, "theme", "") or THEMES[0].name)
    base = _background(th.name, b.section == "hook").copy().convert("RGBA")
    _title_card(base, script, t, issue_date, th)
    _progress(ImageDraw.Draw(base), index, total, th)
    fg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(fg)
    label = SECTION_LABEL.get(b.section)
    color = SECTION_COLOR.get(b.section, th.accent)
    y = BODY_TOP
    if b.section == "cta":
        _shadow_card(fg, (BODY_X, y, W - BODY_X, y + 400), fill=LINE_GREEN)
        d.text((BODY_X + 50, y + 40), "LINEで無料配信中", font=_font(70), fill=WHITE)
        bottom = _caption(d, b.text, y + 150, sizes=(50, 46, 42), max_lines=4, width=BODY_W - 100,
                          fill=WHITE, stroke_width=0)
        y = max(bottom, y + 400) + 20
    elif b.section == "hook":  # つかみ：一番大きな文字に、マーカーを引く
        font, lines = _fit(clean(b.text), BODY_W - 90, 3, [120, 108, 98, 88])
        lh = int(font.size * 1.32)
        y = BODY_TOP + 40
        for line in lines:
            w = int(font.getlength(line))
            x = (W - w) // 2
            d.rounded_rectangle([x - 14, y + int(font.size * 0.58), x + w + 14, y + int(font.size * 1.12)],
                                radius=12, fill=_mix((255, 255, 255), th.accent, 0.55))
            _rich_line(d, x, y, line, font, stroke_width=14)
            y += lh
    elif b.section in LIST_SECTIONS:  # 並べる項目：一覧カードの中で今の項目を目立たせる
        n = len(b.group)
        y = _pill(d, y, f"{label} {b.index + 1}/{n}", color) + 22
        rows = []
        for i, lab in enumerate(b.group):
            active = i == b.index
            rows.append((i, lab, active, 64 if active else 46))
        h = sum(r[3] + 36 for r in rows) + 30
        _shadow_card(fg, (BODY_X, y, W - BODY_X, y + h), radius=32)
        yy = y + 22
        for i, lab, active, size in rows:
            f = _font(size)
            text = f"{'①②③④⑤'[i] if i < 5 else ''} {clean(lab)}"
            if active:
                d.rounded_rectangle([BODY_X + 18, yy - 6, W - BODY_X - 18, yy + size + 26], radius=22, fill=color)
            d.text((BODY_X + 44, yy + 10), text, font=f, fill=WHITE if active else (DIM if i > b.index else INK))
            yy += size + 36
        y += h + 22
        if b.detail and clean(b.detail) != clean(b.group[b.index]):
            y = _caption(d, b.detail, y, sizes=(76, 70, 64, 58), max_lines=2)
    elif b.section in CARD_SECTIONS:  # ネコの考察・学べること・問いかけ：吹き出しカードで目立たせる
        y = _pill(d, y, label, color) + 22
        font, lines = _fit(clean(b.text), BODY_W - 130, 4, [84, 78, 72, 66, 60])
        lh = int(font.size * 1.32)
        h = len(lines) * lh + 64
        _shadow_card(fg, (BODY_X, y, W - BODY_X, y + h), radius=40, outline=color, width=10)
        # しっぽ（下の猫の方へ）
        tx = CAT_CENTER_X + 60
        d.polygon([(tx - 50, y + h - 6), (tx + 40, y + h - 6), (tx - 20, y + h + 60)], fill=CARD)
        d.line([(tx - 50, y + h - 1), (tx - 20, y + h + 60), (tx + 40, y + h - 1)], fill=color, width=10)
        yy = y + 34
        for line in lines:
            _rich_line(d, (W - int(font.getlength(line))) // 2, yy, line, font, stroke_width=0)
            yy += lh
        y += h + 60
        if b.section == "ask":
            y = _caption(d, "▼ コメントで教えてにゃ", y + 8, sizes=(52,), max_lines=1, fill=RED, stroke_width=8)
    elif b.section in ("question", "answer"):
        badge = "Q" if b.section == "question" else "A"
        r = 70
        d.ellipse([W // 2 - r, y, W // 2 + r, y + 2 * r], fill=color)
        f = _font(100)
        d.text(((W - int(f.getlength(badge))) // 2, y + 6), badge, font=f, fill=WHITE)
        y = _caption(d, b.text, y + 2 * r + 30)
    else:
        if label:
            y = _pill(d, y, label, color) + 34
        else:
            y += 60
        y = _caption(d, b.text, y)
        if b.section == "closing":  # 最後の場面に注意書き
            y = _caption(d, "※投資判断はご自身でお願いします", y + 10, sizes=(34,), max_lines=1, fill=DIM,
                         stroke_width=6)
    fg_box = (BODY_X, BODY_TOP, W - BODY_X, max(y, BODY_TOP + 100))
    # 猫：字幕の下の空きいっぱいに大きく（字幕と重ならない）
    topic_text = " ".join([t.headline, t.what, t.chance, *t.keywords])
    height = max(CAT_MIN, min(CAT_MAX, CAT_BOTTOM - y - 30))
    cat = character.draw(character.pose_for(b.section, b.face, topic_text), height, face=b.face)
    cat_xy = (CAT_CENTER_X - cat.width // 2, CAT_BOTTOM - cat.height)
    # 足もとの影
    sh = ImageDraw.Draw(base)
    sw = int(cat.width * 0.42)
    sh.ellipse([CAT_CENTER_X - sw, CAT_BOTTOM - 26, CAT_CENTER_X + sw, CAT_BOTTOM + 18],
               fill=_mix(th.bottom, (60, 40, 30), 0.18))
    return Layers(base, fg, fg_box, cat, cat_xy)


def compose(L: Layers, scale: float = 1.0, hop: int = 0) -> Image.Image:
    """背景・字幕・猫を重ねる。scale で字幕をポンと拡大縮小、hop で猫を上下に動かす。"""
    img = L.base.copy()
    img.alpha_composite(L.cat, (L.cat_xy[0], L.cat_xy[1] + hop))
    if abs(scale - 1) < 1e-3:
        img.alpha_composite(L.fg)
    else:
        x0, y0, x1, y1 = L.fg_box
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        sw, sh = int(W * scale), int(H * scale)
        big = L.fg.resize((sw, sh), Image.BILINEAR)
        img.alpha_composite(big, (int(cx - cx * scale), int(cy - cy * scale))) if scale <= 1 else \
            img.alpha_composite(big.crop((int(cx * scale - cx), int(cy * scale - cy),
                                          int(cx * scale - cx) + W, int(cy * scale - cy) + H)))
    return img.convert("RGB")


def render_beat(b: Beat, script: ShortScript, t: Topic, issue_date: str, index: int, total: int,
                theme: Theme | None = None) -> Image.Image:
    """字幕1枚ぶんの画面（完成形）を作る。"""
    return compose(render_layers(b, script, t, issue_date, index, total, theme))


def render_beat_frames(b: Beat, script: ShortScript, t: Topic, issue_date: str, index: int, total: int,
                       theme: Theme | None = None) -> list[Image.Image]:
    """場面の出だしの数コマ（字幕がポンと出て、猫が跳ねる）。最後のコマがそのまま続く。"""
    L = render_layers(b, script, t, issue_date, index, total, theme)
    return [compose(L, s, h) for s, h in zip(POP_SCALES, CAT_HOPS)]


# 動画の最後に「LINEで無料配信中」の画面を入れるか。既定はなし（LINEの案内は概要欄だけ）
SHOW_LINE_END = os.getenv("SHOW_LINE_END", "").lower() in ("1", "true", "yes")


# 場面の切り替わりに効果音を入れるか（SFX=0 で入れない）
SFX = os.getenv("SFX", "1").lower() not in ("0", "false", "no")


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
    frames = [render_beat_frames(b, script, t, issue_date, i, len(bs), th) for i, b in enumerate(bs)]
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
        sounds = {k: sfx.write(k, tmp / f"se_{k}.wav") for k in ("pop", "kira", "pico")} if SFX else {}
        for i, (imgs, text, wav, b) in enumerate(zip(frames, texts, wavs, bs)):
            for k, img in enumerate(imgs):  # 出だしの数コマ（字幕がポンと出て、猫が跳ねる）
                img.save(tmp / f"s{i}_{k:02d}.png")
            if voice:
                dur = _duration(wav) + 0.15  # 間をあけすぎず、テンポよく
            else:  # 音声なし：字幕を読める時間だけ表示（1秒あたり約6文字）
                dur = max(1.6, len(text) / 6)
            # 黒へのフェードは入れない（最初のコマが黒いと、サムネイルが真っ黒になるため）。場面はパッと切り替える
            part = tmp / f"p{i}.mp4"
            audio_in = ["-i", str(wav)] if voice else ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono"]
            hold = max(0.0, dur - len(imgs) / FPS)
            if sounds:  # 場面の頭で効果音を鳴らし、声と重ねる
                audio_in += ["-i", str(sounds[sfx.for_section(b.section)])]
                graph = ["-filter_complex", "[1:a]aresample=48000,apad[v];[2:a]aresample=48000,apad[s];"
                         "[v][s]amix=inputs=2:duration=first:normalize=0[a]", "-map", "0:v", "-map", "[a]"]
            else:
                graph = ["-af", "apad,aresample=48000"]
            _ffmpeg(
                "-framerate", str(FPS), "-i", str(tmp / f"s{i}_%02d.png"), *audio_in,
                "-t", f"{dur:.2f}", "-vf", f"tpad=stop_mode=clone:stop_duration={hold:.2f},format=yuv420p", *graph,
                "-c:v", "libx264", "-tune", "stillimage", "-pix_fmt", "yuv420p", "-r", str(FPS),
                "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(part),
            )
            parts.append(part)
        if thumb_path is not None:  # 最初の画面（つかみ）をサムネイル画像としても保存
            frames[0][-1].save(thumb_path)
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
    if news:  # 「〇〇によると、」で切れないよう、文の終わりまでつなげる
        first = ""
        for x in news:
            first += clean(x)
            if first.endswith(("。", "！", "？", "!", "?")):
                break
        lines.append(first)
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
              "※投資判断はご自身でお願いします", "", f"{tags} #にゃんでも経済ニュース #ビジネスニュース #Shorts"]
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
