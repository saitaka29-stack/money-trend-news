"""オリジナルのマスコット「ヨマナイくん」（折りたたんだ新聞のキャラクター）。

プログラムで描くので画像ファイルは不要。表情は5種類：
normal（ふつう）/ happy（にっこり）/ surprised（びっくり）/ serious（まじめ）/ wink（ウインク）
"""
from __future__ import annotations

from PIL import Image, ImageDraw

INK = (30, 40, 60)
PAPER = (250, 250, 245)
PAPER_SHADE = (225, 228, 235)
CHEEK = (255, 150, 160)
ACCENT = (255, 200, 0)
EXPRESSIONS = ("normal", "happy", "surprised", "serious", "wink")


def draw(expression: str = "normal", size: int = 300) -> Image.Image:
    """マスコットを透明背景で描いて返す（正方形 size×size）。"""
    s = 4  # 大きく描いて縮小し、線をなめらかにする
    S = size * s
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    u = S / 100  # 1単位 = 幅の1%

    def box(x0, y0, x1, y1):
        return [x0 * u, y0 * u, x1 * u, y1 * u]

    lw = int(2.2 * u)
    # 手（体の後ろ）
    if expression in ("happy", "wink"):
        d.line([(16 * u, 58 * u), (5 * u, 40 * u)], fill=INK, width=lw)  # バンザイ
        d.line([(84 * u, 58 * u), (95 * u, 40 * u)], fill=INK, width=lw)
    elif expression == "serious":
        d.line([(84 * u, 60 * u), (97 * u, 50 * u)], fill=INK, width=lw)  # 指さし
        d.ellipse(box(94, 46, 100, 52), fill=INK)
        d.line([(16 * u, 62 * u), (6 * u, 74 * u)], fill=INK, width=lw)
    else:
        d.line([(16 * u, 62 * u), (5 * u, 74 * u)], fill=INK, width=lw)
        d.line([(84 * u, 62 * u), (95 * u, 74 * u)], fill=INK, width=lw)
    # 足
    d.line([(38 * u, 88 * u), (36 * u, 97 * u)], fill=INK, width=lw)
    d.line([(62 * u, 88 * u), (64 * u, 97 * u)], fill=INK, width=lw)
    # 体（新聞紙）
    d.rounded_rectangle(box(16, 22, 84, 89), radius=6 * u, fill=PAPER, outline=INK, width=lw)
    d.rounded_rectangle(box(50, 22, 84, 89), radius=6 * u, fill=PAPER_SHADE, corners=(False, True, True, False))
    d.line([(50 * u, 23 * u), (50 * u, 88 * u)], fill=INK, width=int(1.2 * u))  # 折り目
    d.rounded_rectangle(box(16, 22, 84, 89), radius=6 * u, outline=INK, width=lw)
    # 記事の線（下のほう）
    for y in (76, 81):
        d.line([(23 * u, y * u), (44 * u, y * u)], fill=(170, 175, 190), width=int(1.6 * u))
        d.line([(56 * u, y * u), (77 * u, y * u)], fill=(170, 175, 190), width=int(1.6 * u))
    # 頭の上の「上向き矢印」アンテナ（トレンド）
    d.line([(50 * u, 22 * u), (50 * u, 9 * u)], fill=INK, width=lw)
    d.polygon([(50 * u, 2 * u), (43 * u, 11 * u), (57 * u, 11 * u)], fill=ACCENT, outline=INK)
    # 目
    ey = 45
    if expression == "happy":
        for cx in (36, 64):
            d.arc(box(cx - 6, ey - 4, cx + 6, ey + 6), 200, 340, fill=INK, width=lw)
    elif expression == "wink":
        d.ellipse(box(31, ey - 5, 41, ey + 6), fill=INK)
        d.ellipse(box(33.5, ey - 3, 36.5, ey), fill=PAPER)
        d.arc(box(58, ey - 4, 70, ey + 6), 200, 340, fill=INK, width=lw)
    elif expression == "surprised":
        for cx in (36, 64):
            d.ellipse(box(cx - 6, ey - 7, cx + 6, ey + 7), fill=PAPER, outline=INK, width=lw)
            d.ellipse(box(cx - 2.5, ey - 2.5, cx + 2.5, ey + 2.5), fill=INK)
    else:
        for cx in (36, 64):
            d.ellipse(box(cx - 5, ey - 6, cx + 5, ey + 6), fill=INK)
            d.ellipse(box(cx - 2.5, ey - 4, cx + 0.5, ey - 1), fill=PAPER)
        if expression == "serious":  # 眉
            d.line([(29 * u, 35 * u), (41 * u, 38 * u)], fill=INK, width=lw)
            d.line([(71 * u, 35 * u), (59 * u, 38 * u)], fill=INK, width=lw)
    # ほっぺ
    if expression != "serious":
        d.ellipse(box(23, 53, 31, 58), fill=CHEEK)
        d.ellipse(box(69, 53, 77, 58), fill=CHEEK)
    # 口
    my = 60
    if expression in ("happy", "wink"):
        d.chord(box(42, my - 6, 58, my + 6), 0, 180, fill=(220, 70, 90), outline=INK, width=int(1.6 * u))
    elif expression == "surprised":
        d.ellipse(box(46, my - 3, 54, my + 6), fill=(220, 70, 90), outline=INK, width=int(1.6 * u))
    elif expression == "serious":
        d.line([(44 * u, (my + 1) * u), (56 * u, (my + 1) * u)], fill=INK, width=lw)
    else:
        d.arc(box(43, my - 5, 57, my + 4), 20, 160, fill=INK, width=lw)
    return img.resize((size, size), Image.LANCZOS)
