"""漫画ショートの文字と音の部品。各 direct.py の先頭で exec する（overlay.py の道具を使う）"""
JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
P = json.load(open(f"{W}/phrases.json")); SFXF = f"{W}/../{'Reggae' if JA else 'Bangers'}.ttf"; C = 1650; BLK = "#1A1420"
def _t(i, q):
    j = int(q); p = P[i]
    return p[-1][1] + .12 if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j)
# ---------- 漫画の部品 ----------
_g = {}
def sf(n): return _g.setdefault(n, ImageFont.truetype(SFXF, n))
_tag, _text = tag, text
def text(im, xy, line, size, k=1, *a, **b):
    if k > .15: _text(im, xy, line, size, k, *a, **b)
def tag(im, xy, s, size, k, *a):
    if k > .15: _tag(im, xy, s, size, k, *a)
def shout(im, xy, s, size, k=1, rot=0, col="#FF3B3B", edge="#FFFFFF"):
    """描き文字：白フチ＋黒フチ、斜め"""
    if k <= .02: return
    f = sf(max(8, int(size * k))); st = max(2, int(size * k * .07)); w = int(f.getlength(s)) + st * 8 + 20; h = int(size * k * 1.5) + st * 8
    l = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(l); c = (w // 2, h // 2)
    d.text((c[0] + st, c[1] + st * 1.5), s, font=f, fill=BLK, stroke_width=st * 2, stroke_fill=BLK, anchor="mm"); d.text(c, s, font=f, fill=BLK, stroke_width=st * 2, stroke_fill=BLK, anchor="mm")
    d.text(c, s, font=f, fill=col, stroke_width=st, stroke_fill=edge, anchor="mm"); l = l.rotate(rot, Image.BICUBIC, True)
    x = max(8 - st, min(X - l.width + st - 8, int(xy[0] - l.width / 2))) if l.width < X else (X - l.width) // 2; im.paste(l, (x, int(xy[1] - l.height / 2)), l)
def bubble(im, xy, s, size, k=1, tail=None, spiky=False):
    """吹き出し"""
    if k <= .05: return
    size = max(8, int(size * k)); f = font(size); a = f.getlength(s) / 2 + size * .8; b = size * 1.0; x, y = xy; x = max(a * 1.2 + 6, min(X - a * 1.2 - 6, x)); d = ImageDraw.Draw(im); pts = []
    n = 44 if spiky else 72
    for i in range(n): q = 2 * math.pi * i / n; r = (1.2 if i % 2 else .98) if spiky else 1.05; pts.append((x + math.cos(q) * a * r, y + math.sin(q) * b * r * (1.1 if spiky else 1.05)))
    if tail:
        q = math.atan2(tail[1] - y, tail[0] - x); nx, ny = -math.sin(q), math.cos(q); t3 = [(x + nx * size * .4, y + ny * size * .4), (x - nx * size * .4, y - ny * size * .4), tail]
        d.polygon(t3, fill=WH, outline=BLK, width=7)
    d.polygon(pts, fill=WH, outline=BLK, width=7)
    if tail: d.polygon([t3[0], t3[1], (x + (tail[0] - x) * .7, y + (tail[1] - y) * .7)], fill=WH)
    d.text((x, y), s, font=f, fill=BLK, anchor="mm")
def at(n, t): return ANC[fidx(t)].get(n)
L = (lambda a, b: a) if JA else (lambda a, b: b)
def ease_(t, a, d): x = max(0, min(1, (t - a) / d)); return x * x * (3 - 2 * x)

# ---------- 音 ----------
def s_boom(t, g=.9):
    n = int(.7 * R); f = np.geomspace(170, 42, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(f) / R) * env(n, .2) + .7 * noise(.7, .05, 4), g)
def s_boing(t, f=260, g=.3):
    n = int(.4 * R); q = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(2 * np.pi * 13 * q) * np.exp(-q * 6))) / R) * env(n, .13), g)
def s_jet(t, d, g=.55):
    n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same") * 2.4; add(sfx, t, z * np.sin(np.pi * np.arange(n) / n) ** .8 + .10 * np.sin(2 * np.pi * np.cumsum(np.geomspace(300, 1300, n)) / R) * np.sin(np.pi * np.arange(n) / n), g)
def s_ring(t, d, g=.10):
    n = int(d * R); q = np.arange(n) / R; add(sfx, t, (np.sin(2 * np.pi * 1900 * q) + .6 * np.sin(2 * np.pi * 2530 * q)) * (np.sin(2 * np.pi * 21 * q) > 0) * np.minimum(1, (n - np.arange(n)) / 2000), g)
def s_sad(t, g=.22): [add(sfx, t + k * .24, tone(f, .5, .16, ((1, 1), (2, .5), (3, .35))), g) for k, f in enumerate((392, 370, 349))]
def s_glint(t, g=.13): [add(sfx, t + k * .035, tone(f, .8, .22, BELL), g) for k, f in enumerate((1568, 2093, 2637, 3136, 4186))]
def s_coin(t, g=.2): add(sfx, t, tone(1976, .1, .06), g); add(sfx, t + .07, tone(2637, .5, .16, ((1, 1), (2, .3))), g)
def s_riser(t, d, g=.3): n = int(d * R); q = np.arange(n) / n; add(sfx, t, (np.sin(2 * np.pi * np.cumsum(np.geomspace(200, 1100, n)) / R) * .5 + .5 * rng.standard_normal(n) * .4) * q ** 2, g)

# ---------- まとめの部品 ----------
def caps(ja, en): return [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in (ja if JA else en)]
def gates(tt, *r):
    """BGMを下げる場所 (開始, 終了, 音量)"""
    g = np.ones_like(tt)
    for a, b, v in r: g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
def note(im, s): text(im, (540, 1838), s, 40)
def stamp(im, xy, s, size, k=1, rot=-12, col="#E0102E"):
    """判子：赤い二重枠。k が大きいほど手前（1に近づいて押される）"""
    if k <= .02: return
    f = font(max(8, int(size * k))); w = int(f.getlength(s) + size * k * .7); h = int(size * k * 1.55); l = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(l); e = max(4, int(size * k * .09))
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), h * .2, fill=WH, outline=BLK, width=e // 2 + 3); d.rounded_rectangle((28, 28, 12 + w, 12 + h), h * .17, fill=WH, outline=col, width=e); d.text((20 + w / 2, 20 + h / 2), s, font=f, fill=col, anchor="mm")
    l = l.rotate(-rot, Image.BICUBIC, True); im.paste(l, (int(xy[0] - l.width / 2), int(xy[1] - l.height / 2)), l)
def slam(t, a, d=.13):
    """判子を押す大きさ：2.4 → 1"""
    return 0 if t < a else 1 + 1.4 * max(0, 1 - (t - a) / d) ** 2
