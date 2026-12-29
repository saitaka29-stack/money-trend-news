"""漫画の飾り（集中線・描き文字・コマ枠・吹き出し）と効果音。direct.py の先頭で exec して使う。CUTS（場面の切りかわり）は direct.py で決める"""
EN = open(f"{W}/lang.txt").read().strip() == "en"
L = lambda ja, en: en if EN else ja
# ---------- 漫画の飾り ----------
_ln = {}
def focus(im, t, cx=540, cy=960, r=620, a=235, col=(20, 16, 28)):
    """集中線（3種類を順番に出して、ふるえて見せる）"""
    k = (int(t * 12) % 3, cx, cy, r)
    if k not in _ln:
        q = np.random.default_rng(k[0] + 5); m = Image.new("L", (X // 2, Y // 2), 0); d = ImageDraw.Draw(m)
        for i in range(120):
            u = (i + q.uniform(-.4, .4)) * 2 * math.pi / 120; w = q.uniform(.004, .017); s = r * q.uniform(.92, 1.35)
            f = lambda g, z: ((cx + math.cos(g) * z) / 2, (cy + math.sin(g) * z * 1.45) / 2)
            d.polygon([f(u, s), f(u - w, 2300), f(u + w, 2300)], fill=255)
        _ln[k] = m.resize((X, Y), Image.LANCZOS)
    im.paste(col, (0, 0), _ln[k].point(lambda v: v * a // 255))
_sf = {}
def sfx_art(im, xy, s, size, k, rot=0, col=RE, sub=None):
    """描き文字：黒ふち＋白ふち＋色。海外版は日本語の絵のまま、下に小さく英語"""
    if k <= .02: return
    key = (s, size, rot, col, sub)
    if key not in _sf:
        f = font(size); st = max(6, size // 11); adv = [f.getlength(c) * .92 for c in s]; w = int(sum(adv) + st * 6 + size * .3); h = int(size * 1.7 + (size * .5 if sub else 0))
        g = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        for stk, c in ((st * 2, DK), (st, WH), (0, col)):
            x = st * 3
            for i, ch in enumerate(s): d.text((x, size * .85 + (-1) ** i * size * .05), ch, font=f, fill=c, anchor="lm", stroke_width=stk, stroke_fill=c); x += adv[i]
        if sub: d.text((w / 2, size * 1.72), sub, font=font(int(size * .36) + 8), fill=WH, anchor="mm", stroke_width=9, stroke_fill=DK)
        _sf[key] = g.rotate(rot, Image.BICUBIC, expand=True)
    g = _sf[key]; g = g.resize((max(1, int(g.width * k)), max(1, int(g.height * k))), Image.LANCZOS)
    im.paste(g, (int(xy[0] - g.width / 2), int(xy[1] - g.height / 2)), g)
def slam(t, a, d=.16): x = (t - a) / d; return 0 if x < 0 else 1 + 1.3 * (1 - min(1, x)) ** 2      # 大きく出てドンと決まる
def art(im, t, a, b, xy, ja, en, size, rot=0, col=RE):
    if a <= t < b: j = 5 * math.sin(t * 60) * math.exp(-(t - a) * 4); sfx_art(im, (xy[0] + j, xy[1] - j), ja, size, slam(t, a), rot, col, en if EN else None)
def star(im, xy, r, k, col=YE, n=14):
    if k <= 0: return
    p = [(xy[0] + math.cos(i * math.pi / n) * r * k * (1 if i % 2 else .74), xy[1] + math.sin(i * math.pi / n) * r * k * (.62 if i % 2 else .46)) for i in range(2 * n)]
    d = ImageDraw.Draw(im); d.polygon(p, fill=col); d.line(p + p[:2], fill=DK, width=9, joint="curve")
_in = {}
def border(im, t):
    """漫画のコマ枠。場面が変わる瞬間は、ななめの白い帯が走る"""
    d = ImageDraw.Draw(im)
    for c in CUTS:
        x = (t - c) / .16
        if -.35 <= x < 1:
            u = -500 + (x + .35) / 1.35 * 2100; q = [(u, 0), (u + 230, 0), (u - 60, Y), (u - 290, Y)]
            d.polygon(q, fill=WH); d.line(q + q[:1], fill=DK, width=14)
    d.rectangle((0, 0, X - 1, Y - 1), outline=WH, width=16); d.rectangle((16, 16, X - 17, Y - 17), outline=DK, width=8)

def shake(im, t, a, amp=26):
    if a <= t < a + .35:
        e = amp * math.exp(-(t - a) * 11); dx, dy = int(e * math.sin(t * 90)), int(e * math.cos(t * 77)); c = im.copy(); im.paste(c, (dx, dy))

def bubble(im, xy, lines, size, k, tail=(0, 1), col=WH):
    """トゲトゲの吹き出し。tail=しっぽの向き"""
    if k <= .05: return
    f = font(max(8, int(size * k))); w = max(f.getlength(l) for l in lines) / 2 + size * .95 * k; h = (len(lines) * size * .62 + size * .75) * k; n = 18; p = []
    for i in range(2 * n):
        g = i * math.pi / n; e = 1.2 if i % 2 else 1.0; p.append((xy[0] + math.cos(g) * w * e * 1.12, xy[1] + math.sin(g) * h * e * 1.12))
    d = ImageDraw.Draw(im); q = [(xy[0] - 45 * k, xy[1] + h * .8 * tail[1]), (xy[0] + tail[0] * 150 * k, xy[1] + tail[1] * (h + 150 * k)), (xy[0] + 45 * k, xy[1] + h * .8 * tail[1])]
    d.polygon(p, fill=DK); d.line(p + p[:2], fill=DK, width=20, joint="curve"); d.polygon(q, fill=DK); d.line(q, fill=DK, width=20, joint="curve"); d.polygon(q, fill=col); d.polygon(p, fill=col)
    for i, l in enumerate(lines): d.text((xy[0], xy[1] + (i - (len(lines) - 1) / 2) * size * 1.15 * k), l, font=f, fill=DK, anchor="mm")

# ---------- 効果音 ----------
def s_boom(t, g=1.):
    n = int(.7 * R); q = np.geomspace(150, 38, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .2) + .8 * noise(.7, .05, 5) + .35 * noise(.7, .02), g)
def s_rise(t, d=.5, g=.3): n = int(d * R); u = np.arange(n) / n; add(sfx, t, (np.convolve(rng.standard_normal(n), np.ones(6) / 6, "same") + .35 * np.sin(2 * np.pi * np.cumsum(260 + 700 * u ** 2) / R)) * u ** 2.2, g)
def s_jet(t, d, g=.9):
    n = int(d * R); u = np.arange(n) / n; x = np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same") * 4 + .16 * np.sin(2 * np.pi * np.cumsum(300 + 900 * u) / R); add(sfx, t, x * np.sin(np.pi * u ** .7) ** 1.5, g * .4)
def s_chime(t, g=.22): add(sfx, t, tone(1175, 1., .3, ((1, 1), (2, .25))), g); add(sfx, t + .22, tone(932, 1.2, .4, ((1, 1), (2, .25))), g)     # 機内の「ポーン」
def s_poof(t): add(sfx, t, noise(.3, .07, 10) * 2, .5); n = int(.22 * R); add(sfx, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(900, 240, n)) / R) * env(n, .09), .22)
def s_coin(t, g=.13): add(sfx, t, tone(1976, .08, .05, ((1, 1), (3, .3))), g); add(sfx, t + .06, tone(2637, .5, .12, ((1, 1), (3, .25))), g)
def s_sad(t): [add(sfx, t + k * .13, tone(f, .3, .12, ((1, 1), (2, .5), (3, .3))), .2) for k, f in enumerate((392, 370, 349, 330))]
