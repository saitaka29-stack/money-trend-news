# 漫画の紙面づくり（コマ枠・斜めの場面転換・吹き出し・描き文字・集中線）。direct.py の先頭で exec(open(COMIC).read()) として使う
from PIL import ImageChops
INKC, RED = "#17121C", "#E0162B"
def raw(t): return Image.open(f"{W}/f/{fidx(t):04d}.png").convert("RGB").resize((X, Y), Image.LANCZOS)
_last = [None, None]
def frozen(t):
    if _last[0] != fidx(t): _last[:] = [fidx(t), raw(t)]
    return _last[1]
def shift(n, k): return math.sin(n * 12.9898 + k * 78.233) * 43758.5453 % 1
def rays(im, t, c=(540, 900), r=560, n=70, col=INKC, wd=26, alpha=255):
    """集中線：まわりから中心へ"""
    l = Image.new("L", im.size, 0); d = ImageDraw.Draw(l); q = int(t * 12)
    for i in range(n):
        a = 2 * math.pi * (i + shift(q, i)) / n; w = wd * (.3 + shift(q + 3, i)) / 1300; s = r * (1 + .35 * shift(q + 7, i))
        d.polygon([(c[0] + s * math.cos(a) * .82, c[1] + s * math.sin(a) * 1.25)] + [(c[0] + 1700 * math.cos(a + e), c[1] + 1700 * math.sin(a + e)) for e in (-w, w)], fill=alpha)
    im.paste(Image.new("RGB", im.size, col), (0, 0), l)
def speed(im, t, y0, y1, n=22, col=WH):
    d = ImageDraw.Draw(im); q = int(t * 12)
    for i in range(n):
        y = y0 + (y1 - y0) * shift(q, i); x = shift(q + 5, i) * 1400 - 300; w = 200 + 500 * shift(q + 9, i); h = 2 + 7 * shift(q + 2, i)
        d.polygon([(x, y), (x + w, y - h), (x + w, y + h)], fill=col)
def burst(im, xy, rx, ry, fill, t, n=18, k=1, seed=0):
    if k <= 0: return
    q = int(t * 6) + seed; pts = []
    for i in range(2 * n):
        a = math.pi * i / n; s = k * (1 + .12 * shift(q, i)) if i % 2 == 0 else k * .78; pts.append((xy[0] + rx * s * math.cos(a), xy[1] + ry * s * math.sin(a)))
    d = ImageDraw.Draw(im); d.polygon([(x + 8, y + 12) for x, y in pts], fill=INKC); d.polygon(pts, fill=fill); d.line(pts + pts[:2], fill=INKC, width=9, joint="curve")
def sfx_text(im, xy, s, size, k=1, rot=-8, col=YE):
    """描き文字（ドン！など）"""
    if k <= 0: return
    size = max(10, int(size * k)); f = font(size); w = int(f.getlength(s) + size); h = int(size * 1.8); l = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(l)
    d.text((w / 2 + size * .05, h / 2 + size * .07), s, font=f, fill=INKC, anchor="mm", stroke_width=int(size * .17), stroke_fill=INKC)
    d.text((w / 2, h / 2), s, font=f, fill=WH, anchor="mm", stroke_width=int(size * .12), stroke_fill=WH)
    d.text((w / 2, h / 2), s, font=f, fill=INKC, anchor="mm", stroke_width=int(size * .05), stroke_fill=INKC); d.text((w / 2, h / 2), s, font=f, fill=col, anchor="mm")
    l = l.rotate(rot, Image.BICUBIC, expand=True); im.paste(l, (int(xy[0] - l.width / 2), int(xy[1] - l.height / 2)), l)
def bubble(im, xy, lines, size, k=1, tail=(0, 1), spike=False, t=0):
    if k <= 0: return
    size = max(8, int(size * k)); f = font(size); w = max(f.getlength(l) for l in lines) * .5 + size * 1.0; h = size * (.62 * len(lines) + .75); x, y = xy; d = ImageDraw.Draw(im)
    x = max(w + 40, min(X - w - 40, x))
    if spike: burst(im, (x, y), w * 1.25, h * 1.4, WH, t, 16)
    else:
        tx, ty = tail; q = [(x + tx * w * .3 - 34 * k, y + ty * h * .8), (x + tx * w * .3 + 34 * k, y + ty * h * .8), (x + tx * w * .75, y + ty * (h + 75 * k))]
        d.line([q[0], q[2], q[1]], fill=INKC, width=16, joint="curve"); d.ellipse((x - w, y - h, x + w, y + h), fill=WH, outline=INKC, width=8); d.polygon(q, fill=WH)
    for i, l in enumerate(lines): d.text((x, y + (i - (len(lines) - 1) / 2) * size * 1.2), l, font=f, fill=INKC, anchor="mm")
def caption(im, y, lines, k=1, size=80):
    """ナレーションの四角い枠。[ ]の中は赤"""
    size = int(min(size, size * 930 / max(font(size).getlength(l.replace("[", "").replace("]", "")) for l in lines))); f = font(size); hh = size * 1.28; w = max(f.getlength(l.replace("[", "").replace("]", "")) for l in lines) / 2 + 44; h = hh * len(lines) / 2 + 24; d = ImageDraw.Draw(im); y += (1 - k) * 40
    d.rectangle((540 - w + 12, y - h + 14, 540 + w + 12, y + h + 14), fill=INKC); d.rectangle((540 - w, y - h, 540 + w, y + h), fill=WH, outline=INKC, width=8)
    for i, l in enumerate(lines):
        x = 540 - f.getlength(l.replace("[", "").replace("]", "")) / 2; c = INKC; yy = y + (i - (len(lines) - 1) / 2) * hh
        for p in l.replace("[", "\0[").replace("]", "]\0").split("\0"):
            c = RED if p.startswith("[") else INKC; p = p.strip("[]")
            d.text((x, yy), p, font=f, fill=c, anchor="lm"); x += f.getlength(p)
def split(im, top, y0, k=1, slant=70):
    """上のコマに別の絵を重ねる。y0=境目、k=0〜1で上から降りてくる"""
    off = int((1 - k) * -(y0 + 150)); m = Image.new("L", im.size, 0); p = [(0, 0), (X, 0), (X, y0 - slant + off), (0, y0 + slant + off)]
    ImageDraw.Draw(m).polygon(p, fill=255); a = Image.new("RGB", im.size, WH); a.paste(top, (0, off)); im.paste(a, (0, 0), m); gutter(im, p[2], p[3])
def gutter(im, a, b):
    d = ImageDraw.Draw(im); d.line((a, b), fill=INKC, width=44); d.line((a, b), fill=WH, width=26)
def wipe(im, t, cuts, d=.25):
    """場面の変わり目：前のコマが斜めに押し出される"""
    for i, c in enumerate(cuts):
        c = math.ceil(c * T["fps"] - .5) / T["fps"]
        if c <= t < c + d:
            e = 1 - (1 - (t - c) / d) ** 2; s = -1 if i % 2 else 1; x = -260 + (X + 520) * e
            if s < 0: x = X - x
            p = [(x + 160, 0), (x - 160, Y)]; m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(p + ([(X * 2, Y), (X * 2, 0)] if s > 0 else [(-X, Y), (-X, 0)]), fill=255)
            im.paste(frozen(c - .06), (0, 0), m); gutter(im, *p)
def page(im):
    d = ImageDraw.Draw(im); d.rectangle((0, 0, X - 1, Y - 1), outline=WH, width=20); d.rectangle((20, 20, X - 21, Y - 21), outline=INKC, width=9)
def captions(im, t, caps):
    for i, a, b, y, lines in caps:
        s, e = S[i] + D[i] * a, S[i] + D[i] * b
        if s <= t < e: caption(im, y, lines, min(1, (t - s) / .12))
