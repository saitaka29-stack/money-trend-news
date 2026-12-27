"""漫画の2D部分：コマ割り、集中線、網点、描き文字、ナレーション枠、吹き出し。"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
X, Y = 1080, 1920
INK, WH = (21, 18, 15), (255, 255, 255); YEL = tuple(bytes.fromhex(os.environ.get("ACCENT", "FFC91F")))
W = None; _f = {}; _bg = {}
def font(n, name="DelaGothicOne-Regular"): return _f.setdefault((n, name), ImageFont.truetype(f"{W}/{name}.ttf", n))
RD = "MPLUSRounded1c-Black"; RG = "ReggaeOne-Regular"

def bg(kind, w, h, ph, c=(.5, .5), col=WH):
    """背景。ph=0〜2で線が少し揺れる"""
    key = (kind, w, h, ph, c, col)
    if key in _bg: return _bg[key]
    s = 2; im = Image.new("RGB", (w * s, h * s), col); d = ImageDraw.Draw(im); g = np.random.default_rng(7 + ph)
    cx, cy, R = c[0] * w * s, c[1] * h * s, math.hypot(w, h) * s
    if kind in ("focus", "burst"):
        if kind == "burst":
            for i in range(0, 32, 2):
                a, b = (i * math.pi / 16 + ph * .02, (i + 1) * math.pi / 16 + ph * .02)
                d.polygon([(cx, cy), (cx + R * math.cos(a), cy + R * math.sin(a)), (cx + R * math.cos(b), cy + R * math.sin(b))], fill=YEL if col == WH else WH)
        for a in np.arange(0, 2 * math.pi, .042) + g.uniform(-.018, .018, 150):
            r0 = R * g.uniform(.27, .43); q = g.uniform(.002, .011)
            d.polygon([(cx + r0 * math.cos(a), cy + r0 * math.sin(a)), (cx + R * math.cos(a - q), cy + R * math.sin(a - q)), (cx + R * math.cos(a + q), cy + R * math.sin(a + q))], fill=INK)
    elif kind == "speed":
        for y in g.uniform(0, h * s, 60):
            q = g.uniform(1, 7); x = g.uniform(-.2, .7) * w * s; l = g.uniform(.3, .9) * w * s; d.polygon([(x, y), (x + l, y - q), (x + l, y + q)], fill=INK)
    elif kind == "tone":
        p = 22 * s
        for j, y in enumerate(range(0, h * s + p, p // 2)):
            r = p * .36 * (1 - y / (h * s) * 1.15)
            if r > 1:
                for x in range((j % 2) * p // 2, w * s + p, p): d.ellipse((x - r, y - r, x + r, y + r), fill=INK if col == YEL else (120, 118, 116))
    _bg[key] = im.resize((w, h), Image.LANCZOS); return _bg[key]

def rect(a, b, c, d_, sl=0, sr=0):
    """コマの形。左上x,上y,右下x,下y。sl/sr=上辺・下辺の傾き"""
    return [(a, b), (c, b + sl), (c, d_ + sr), (a, d_)]
def bbox(poly): xs, ys = zip(*poly); return (int(min(xs)), int(min(ys)), int(math.ceil(max(xs))), int(math.ceil(max(ys))))
def panel(page, poly, img, off=(0, 0), border=11):
    """多角形のコマに絵をはめ、太枠をつける。off=すべり込みのずれ"""
    s = 2; x0, y0, x1, y1 = bbox(poly); w, h = x1 - x0, y1 - y0
    P = [((x - x0) * s, (y - y0) * s) for x, y in poly]
    m = Image.new("L", (w * s, h * s), 0); ImageDraw.Draw(m).polygon(P, fill=255)
    o = Image.new("RGBA", (w * s, h * s)); ImageDraw.Draw(o).line(P + P[:2], fill=INK + (255,), width=border * 2 * s, joint="curve")
    m2 = m.resize((w, h), Image.LANCZOS); im = img.convert("RGB"); o = o.resize((w, h), Image.LANCZOS); im.paste(o, (0, 0), o)
    page.paste(im, (x0 + int(off[0]), y0 + int(off[1])), m2)

def letter(im, xy, s, size, ang=0, fill=YEL, k=1, name=None, edge=.1, skew=0):
    """描き文字：黒ふち＋白ふち＋影"""
    size = int(size * k)
    if size < 12: return
    f = font(size, name or "DelaGothicOne-Regular"); a, b = max(2, int(size * edge)), max(3, int(size * edge * 1.7))
    w = int(f.getlength(s)) + 4 * b; h = int(size * 1.5) + 4 * b; o = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(o); c = (w / 2, h / 2)
    d.text((c[0] + b * .5, c[1] + b * .6), s, font=f, fill=INK, anchor="mm", stroke_width=b, stroke_fill=INK)
    d.text(c, s, font=f, fill=WH, anchor="mm", stroke_width=b, stroke_fill=WH)
    d.text(c, s, font=f, fill=fill, anchor="mm", stroke_width=a, stroke_fill=INK); d.text(c, s, font=f, fill=fill, anchor="mm")
    if skew: o = o.transform((w, h), Image.AFFINE, (1, skew, -skew * h / 2, 0, 1, 0), Image.BICUBIC)
    o = o.rotate(ang, Image.BICUBIC, expand=True); im.paste(o, (int(xy[0] - o.width / 2), int(xy[1] - o.height / 2)), o)

def caption(im, y, lines, size=70, note=None):
    """ナレーション枠：白い四角に黒文字。[ ]の中は黄色のマーカー"""
    f = font(size, RD); d = ImageDraw.Draw(im); lh = int(size * 1.36)
    w = max(f.getlength(l.replace("[", "").replace("]", "")) for l in lines) / 2 + 44; h = lh * len(lines) / 2 + 20
    d.rectangle((540 - w + 12, y - h + 12, 540 + w + 12, y + h + 12), fill=INK); d.rectangle((540 - w, y - h, 540 + w, y + h), fill=WH, outline=INK, width=8)
    for j, l in enumerate(lines):
        yy = y + (j - (len(lines) - 1) / 2) * lh; x = 540 - f.getlength(l.replace("[", "").replace("]", "")) / 2; on = False; cur = ""
        for ch in l + "]":
            if ch in "[]":
                if cur:
                    q = f.getlength(cur)
                    if on: d.rectangle((x - 5, yy - size * .1, x + q + 5, yy + size * .56), fill=YEL)
                    d.text((x, yy), cur, font=f, fill=INK, anchor="lm"); x += q
                cur = ""; on = ch == "["
            else: cur += ch
    if note:
        g = font(30, RD); q = g.getlength(note) / 2 + 18; yy = y + h + 44; d.rectangle((540 - q, yy - 24, 540 + q, yy + 24), fill=WH, outline=INK, width=3); d.text((540, yy), note, font=g, fill=INK, anchor="mm")

def balloon(im, xy, s, size, k=1, tail=(0, 1), jag=False):
    """吹き出し。jag=叫びのギザギザ"""
    size = int(size * k)
    if size < 10: return
    f = font(size, RD); L = s.split("\n"); w = max(f.getlength(l) for l in L) / 2 + size * .95; h = size * (.62 * len(L) + .75); x, y = xy; d = ImageDraw.Draw(im)
    if jag: w *= 1.15; h *= 1.25
    n = 44 if jag else 90; P = [(x + w * math.cos(a) * r, y + h * math.sin(a) * r) for i in range(n) for a in [2 * math.pi * i / n] for r in [(1.12 if i % 2 else .9) if jag else 1]]
    q = [(x + tail[0] * w * .5 - size * .4, y + tail[1] * h * .75), (x + tail[0] * w * 1.0, y + tail[1] * (h + size * .95)), (x + tail[0] * w * .5 + size * .4, y + tail[1] * h * .75)]
    d.line(P + P[:2], fill=INK, width=18, joint="curve"); d.line(q, fill=INK, width=18, joint="curve"); d.polygon(P, fill=WH); d.polygon(q, fill=WH)
    for j, l in enumerate(L): d.text((x, y + (j - (len(L) - 1) / 2) * size * 1.22), l, font=f, fill=INK, anchor="mm")
