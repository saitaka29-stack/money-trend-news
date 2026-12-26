# 大鳥居：明朝体の縦書き字幕・琴の音楽・波の音（common/overlay.py から読み込まれる）
from PIL import ImageFilter
CAP = []
_mf = {}
def mfont(n): return _mf.setdefault(n, ImageFont.truetype(f"{W}/ShipporiMincho-ExtraBold.ttf", n))
VERT = {"、": (.55, -.55), "。": (.55, -.55)}
GOLD = (255, 214, 120)
# (文, 始まり, 終わり(文の長さに対する割合), 右端の列のx, 上のy, 文字の大きさ, [縦の列…])  []の中は金色
L = [(0, 0, .5, 930, 150, 100, ["海に立つ", "この大鳥居"]), (0, .53, 1.07, 930, 150, 128, ["地面に", "[刺さっていない]"]),
    (1, 0, .47, 270, 150, 100, ["広島", "厳島神社の大鳥居"]), (1, .5, 1.07, 300, 150, 128, ["[置いてある]", "だけ"]),
    (2, 0, .47, 930, 90, 100, ["重さ", "[約六十トン]"]), (2, .5, 1.06, 930, 110, 100, ["[自分の重み]で", "立っている"]),
    (3, 0, .5, 930, 130, 100, ["さらに", "上の横木の中には"]), (3, .52, 1.07, 930, 130, 118, ["[重しの石]が", "ぎっしり"]),
    (4, 0, .5, 230, 1000, 96, ["海の底には", "[松の杭]"]), (4, .52, 1.07, 230, 1000, 96, ["地盤を", "[固めている]"]),
    (5, 0, .45, 600, 1190, 84, ["見えない", "ところに"]), (5, .47, 1.07, 600, 1190, 84, ["[工夫]が", "つまっている"]),
    (6, 0, .45, 642, 1180, 76, ["強さは", "[見えない土台]", "で決まる"]), (6, .5, 1.17, 930, 100, 100, ["だから今日も", "鳥居は[海に]", "[立っている]"])]
def vtext(im, x, y, size, cols, k):
    """縦書き。k=0〜1で上から順に浮かび上がる"""
    f = mfont(size); lay = Image.new("RGBA", (X, Y), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); n = 0; tot = sum(len(c.replace("[", "").replace("]", "")) for c in cols)
    for j, c in enumerate(cols):
        gold = False; i = 0
        for ch in c:
            if ch in "[]": gold = ch == "["; continue
            q = max(0, min(1, k * (tot + 4) - n) / 1.); q = min(1, q); n += 1
            dx, dy = VERT.get(ch, (0, 0))
            if ch in "っゃゅょッャュョ": dx, dy = .1, -.08
            px, py = x - j * size * 1.34 + dx * size, y + (i + .5) * size * 1.04 + dy * size + (1 - q) * 14
            if ch == "ー": 
                g = Image.new("RGBA", (size, size), (0, 0, 0, 0)); ImageDraw.Draw(g).text((size / 2, size / 2), ch, font=f, fill=(255, 255, 255, int(255 * q)), anchor="mm"); g = g.rotate(-90).transpose(Image.FLIP_LEFT_RIGHT); lay.alpha_composite(g, (int(px - size / 2), int(py - size / 2)))
            else: d.text((px, py), ch, font=f, fill=((*GOLD, int(255 * q)) if gold else (255, 255, 255, int(255 * q))), anchor="mm")
            i += 1
    return lay
def put(im, lay, op):
    a = lay.getchannel("A"); bb = a.getbbox()
    if not bb: return
    bb = (max(0, bb[0] - 50), max(0, bb[1] - 50), min(X, bb[2] + 50), min(Y, bb[3] + 50)); a = a.crop(bb).point(lambda v: int(v * op)); rgb = lay.crop(bb).convert("RGB")
    sh = a.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(5)).point(lambda v: min(225, int(v * 1.25))); wide = a.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .75))
    for m in (wide, sh): im.paste((14, 12, 22), bb[:2] + bb[2:], m)
    im.paste(rgb, bb, a)
yy, xx = np.mgrid[0:Y, 0:X]; VG = Image.fromarray((np.clip(((xx / X - .5) ** 2 * 1.1 + (yy / Y - .5) ** 2 * 1.5) * 1.0 - .2, 0, 1) * 190).astype(np.uint8))
def draw(im, t):
    im.paste((10, 8, 20), (0, 0), VG)
    for i, a, b, x, y, z, cols in L:
        s, e = S[i] + D[i] * a - .05, S[i] + D[i] * b
        if s <= t < e:
            k = 1 if i == 0 and a == 0 else cl_((t - s) / .55); put(im, vtext(im, x, y, z, cols, k), min(1, (e - t) / .15))
    if S[2] <= t < S[2] + D[2] or S[4] <= t < S[4] + D[4]:
        s = "※重さは石を含むおよその値" if t < S[3] else "※杭の長さや本数はイメージです"
        ImageDraw.Draw(im).text((540, 1590), s, font=mfont(38), fill=WH, anchor="mm", stroke_width=4, stroke_fill="#1A1420")
def cl_(x): return max(0., min(1., x))

# ---------- 音 ----------
def lowpass(x, k): return np.convolve(x, np.ones(k) / k, "same")
def koto(f, d=2.4):
    """弦をはじく音（カープラス・ストロング法）"""
    n = int(d * R); p = int(R / f); buf = lowpass(rng.uniform(-1, 1, p), 5); out = np.zeros(n)
    for i in range(0, n, p):
        m = min(p, n - i); out[i:i + m] = buf[:m]; buf = .996 * (.5 * buf + .5 * np.roll(buf, 1))
    return out / (np.abs(out).max() + 1e-9) * np.minimum(1, (n - np.arange(n)) / (.3 * R))
def music(notes, beats, root):
    b_ = np.zeros(N); e = END / beats
    for k, m, g in notes: add(b_, k * e, koto(440 * 2 ** ((m + root - 69) / 12)), g, True)
    t = np.arange(N) / R; pad = np.zeros(N)
    for j, ch in enumerate(((0, 7, 12), (-4, 3, 8), (-7, 0, 5), (-5, 2, 7)) * 2):
        w = np.clip(1.15 - np.abs(((t / END * 8 - j - .5 + 4) % 8) - 4) * 1.5, 0, 1) ** 1.5
        for m in ch: f = round(440 * 2 ** ((m + root - 81) / 12) * END) / END; pad += w * (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t))
    sea = lowpass(rng.standard_normal(N), 14); sea *= (.55 + .45 * np.sin(2 * np.pi * 7 * t / END - 1)) ** 1.5
    un = np.interp(t, (EV["dive"] + .9, EV["dive"] + 1.3, S[2] - .15, S[2]), (0, 1, 1, 0)); deep = lowpass(rng.standard_normal(N), 160)   # 水中ではこもった音
    return b_ * .5 + pad * .05 + sea * .42 * (1 - un) + deep * 1.6 * un
_p = (0, 3, 5, 7, 10, 12, 15); _s = ((0, 3), (2, 5), (3, 4), (4, 3), (6, 2), (8, 1), (10, 3), (11, 4), (12, 5), (14, 6), (16, 5), (18, 4), (19, 3), (20, 2), (22, 3), (24, 1), (26, 2), (27, 3), (28, 4), (30, 3))
MUSIC = ([(k + o, _p[p], .5) for o in (0, 32) for k, p in _s] + [(k, m, .6) for k, m in zip(range(0, 64, 8), (-12, -16, -19, -17) * 2)], 64, 62)
def s_boom(t, g=1.): add(sfx, t, tone(48, 1.6, .4, ((1, 1), (1.5, .35), (2.1, .2))) + .4 * noise(1.6, .07, 20), g)
def s_drop(t, g=.6):
    n = int(1.1 * R); x = lowpass(rng.standard_normal(n), 10); add(sfx, t, x * np.exp(-np.arange(n) / R / .28) * np.minimum(1, np.arange(n) / 900) * 2, g)
def s_bub(t):
    for k in range(9): s_pop(t + k * .09 + float(rng.uniform(0, .05)), float(rng.uniform(260, 620)), .1)
def sound():
    s_drop(EV["dive"] + .95, .8); s_bub(EV["dive"] + 1.15); s_boom(S[0] + D[0] * .53, .7)
    s_whoosh(EV["lift"], .35, .8); s_boom(EV["land"], 1.2); s_drop(S[2] - .15, .8); s_boom(S[2] + .15, .9)
    s_whoosh(EV["open"], .5, 1.2)
    for k in range(9): s_thud(EV["open"] + .25 + k * .1, .1)
    for k in range(12): s_thud(EV["piles"] + .25 + k * .13, .42)
    s_whoosh(S[5] - .1, .4, 1.2); add(sfx, S[5] + .5, tone(1175, 1.6, .5, BELL), .12); s_drop(EV["home"] + .3, .7); s_boom(S[6] + D[6] * .5, .7)
