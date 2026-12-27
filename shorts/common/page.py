"""漫画のページ合成。direct.py から使う（05・06が見本）"""
import math, os
from PIL import Image, ImageChops, ImageDraw
import manga2d as mg
from manga2d import INK, WH, RG, RD, balloon, caption, letter
def make_base(W, T, pn, shakes):
    mg.W = W
    def base(t, still=False):
        f = min(int(t * T["fps"] + 1e-6), T["frames"] - 1); ps = pn.panels(f / T["fps"]); new = [p["t0"] for p in ps if 0 <= t - p["t0"] < .2]
        # すべり込む間は、下に前のページを残す（白い画面を見せない）
        page = base(math.ceil(max(new) * T["fps"]) / T["fps"] - .5 / T["fps"], True) if new and max(new) > .2 and t < pn.LOOP and not still else Image.new("RGB", (1080, 1920), WH)
        for p in ps:
            x0, y0, x1, y1 = mg.bbox(p["poly"]); w, h = x1 - x0, y1 - y0
            im = mg.bg(p["bg"], w, h, f // 2 % 3, p["c"], mg.YEL if p["col"] == "Y" else WH).copy()
            if p["cam"] and not (still and not os.path.exists(f"{W}/f/{f:04d}_{p['id']}.png")):     # 下見では前のページが無いことがある
                fg = Image.open(f"{W}/f/{f:04d}_{p['id']}.png")
                if fg.size != (w, h): fg = fg.resize((w, h), Image.LANCZOS)
                im.paste(fg, (0, 0), fg)
            k = max(0, 1 - (t - p["t0"]) / .2) ** 2 if t < pn.LOOP and not still else 0
            mg.panel(page, p["poly"], im, (p["frm"][0] * k, p["frm"][1] * k))
        for s, a in shakes:     # ドン！の揺れ
            if 0 <= t - s < .25: k = a * (1 - (t - s) / .25); page = ImageChops.offset(page, int(k * math.cos(t * 90)), int(k * math.sin(t * 70)))
        return page
    return base
def tagm(im, xy, s, size, k=1, fill=WH):
    size = int(size * k)
    if size < 10: return
    f = mg.font(size, RD); w = f.getlength(s) / 2 + size * .4; h = size * .75; d = ImageDraw.Draw(im); x, y = xy
    d.rectangle((x - w + 7, y - h + 7, x + w + 7, y + h + 7), fill=INK); d.rectangle((x - w, y - h, x + w, y + h), fill=fill, outline=INK, width=6); d.text((x, y), s, font=f, fill=INK, anchor="mm")
def captions(im, t, pn, lines):
    """(文番号, 始まり0〜1, 終わり, 高さ, 行, 注) 。終わりが1より大きければ次の文まで出す"""
    for i, a, b, y, l, n in lines:
        s = pn.at(i, a) if a else pn.S[i] - .1; e = pn.at(i, b)
        if b > 1: e = pn.S[i + 1] - .13 if i < 6 else pn.LOOP
        if s <= t < e: caption(im, y, l, 74, n)
