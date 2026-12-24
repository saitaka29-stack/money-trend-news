# うなぎの松竹梅：昔ばなし絵巻風。筆文字の字幕、絵巻の開閉、琴のような曲（common/overlay.py から読み込まれる）
C = 1500; FONT[0] = "brush.ttf"      # Yuji Boku（Google Fonts）
INK, SHU, PAPER = "#2A1710", "#C4231C", "#FBEFD0"
CAP = [(0, .42, .68, C, ["[竹]のうな重は"]), (0, .68, 1.06, C, ["ちっとも売れませんでした"]),
    (1, 0, 1.08, C, ["となりに", "もっと安い[梅]がいたから"]),
    (2, 0, .3, C, ["困った店主は"]), (2, .3, 1.08, C, ["うーんと高い", "[松]を作りました"]),
    (3, 0, .38, C, ["するとどうでしょう"]), (3, .38, 1.06, C, ["お客さんが[竹]を", "選びはじめたのです"]),
    (4, 0, .28, C, ["[松]は高すぎる"]), (4, .28, .6, C, ["[梅]はちょっとさみしい"]), (4, .6, 1.06, C, ["だから、[真ん中]"]),
    (5, 0, .38, C, ["人は、[両はし]を", "避けやすい"]), (5, .38, 1.08, C, ["これを「[極端の回避性]」", "といいます"]),
    (6, 0, .66, 1690, ["松の本当の仕事は", "[竹を売ること]"])]
def caption(im, t, s, e, y, lines):
    """和紙の短冊に筆文字"""
    n = 88; w = max(font(n).getlength(l.replace("[", "").replace("]", "")) for l in lines); n = int(min(n, n * 880 / w)); f = font(n); w = max(f.getlength(l.replace("[", "").replace("]", "")) for l in lines) / 2 + 60; h = len(lines) * 62 + 34
    w = min(530, w); k = .9 + .1 * pop(t, s, .15); d = ImageDraw.Draw(im); w *= k
    d.rectangle((540 - w + 8, y - h + 10, 540 + w + 8, y + h + 10), fill="#7A4A2A"); d.rectangle((540 - w, y - h, 540 + w, y + h), fill=PAPER)
    for q in (-1, 1): d.rectangle((540 + q * (w - 13) - 4, y - h, 540 + q * (w - 13) + 4, y + h), fill="#D9A21B")
    for j, l in enumerate(lines): ink(im, (540, y + (j - (len(lines) - 1) / 2) * 116), l, int(n * k))
def ink(im, xy, l, n, a=INK, b=SHU):
    f = font(n); d = ImageDraw.Draw(im); x = xy[0] - f.getlength(l.replace("[", "").replace("]", "")) / 2; c = a
    for ch in l:
        if ch in "[]": c = b if ch == "[" else a; continue
        d.text((x, xy[1]), ch, font=f, fill=c, anchor="lm", stroke_width=2, stroke_fill=c); x += f.getlength(ch)

def note(im, s):
    FONT[0] = "MPLUSRounded1c-Black.ttf"; text(im, (540, 95), s, 40, stroke=5); FONT[0] = "brush.ttf"
def draw(im, t):
    if t < EV["close"] + .3 or t > EV["end"] + .38:
        k = 1 + .025 * math.sin(t * 6) if t < 3 else pop(t, EV["end"] + .38)
        if t < 3: text(im, (540, 150), "なぜ、みんな", 130, k); text(im, (540, 330), "[竹]を選ぶ？", 190, k)
        else: text(im, (540, 170), "めでたし", 170, k); text(im, (540, 370), "[めでたし]", 170, k)
    if 2.0 < t < S[0] + D[0] + .2: note(im, "※お話は創作です")
    a, b = S[4], D[4]; tg = lambda n, s, u, e, bg: u <= t < e and tag(im, (anchor(n, t)[0], anchor(n, t)[1] - 60), s, 58, pop(t, u), bg)
    tg("matsu", "高い!", a + .25, a + b * .35, "#B07A10"); tg("ume", "さみしい…", a + b * .33, a + b * .6, "#D1467A"); tg("take", "ちょうどいい", a + b * .72, S[5] - .1, "#2F8F4E")
    if S[5] + .5 < t < S[6] - .1:
        for n in ("matsu", "ume"): tag(im, (anchor(n, t)[0], anchor(n, t)[1] - 40), "避ける", 50, pop(t, S[5] + .5), "#5A4A66")
        tag(im, (anchor("take", t)[0], anchor("take", t)[1] - 60), "選ぶ", 62, pop(t, S[5] + .9), "#D93A2B")
        note(im, "※Simonson & Tversky（1992年）の研究より")
    if S[6] + D[6] * .3 < t < EV["end"]:
        x, y = anchor("matsu", t); text(im, (min(x, 900), y - 60), "[パチッ]", 90, pop(t, S[6] + D[6] * .3))

_pat = None
def brocade():
    """絵巻の裏地：紺に金の雲と青海波"""
    global _pat
    if _pat is None:
        _pat = Image.new("RGB", (X, Y), "#1F2B57"); d = ImageDraw.Draw(_pat)
        for j in range(24):
            for i in range(-1, 13):
                x, y = i * 96 + (j % 2) * 48, j * 88
                for q in (44, 30, 16): d.arc((x - q, y - q, x + q, y + q), 180, 360, fill="#C99A2E", width=4)
    return _pat
def over(im, t):
    """巻物が両側から閉じて、また開く"""
    k = ease_(t, EV["close"], .4) * (1 - ease_(t, EV["open"], .75))
    if k <= 0: return
    g = int(560 * (1 - k)); p = brocade(); d = ImageDraw.Draw(im)
    if 540 - g > 0: im.paste(p.crop((0, 0, 540 - g, Y)), (0, 0)); im.paste(p.crop((540 + g, 0, X, Y)), (540 + g, 0))
    for q in (-1, 1):
        x = 540 + q * (g + 34)
        for i in range(-34, 35):
            c = 1 - (abs(i + 10) / 46) ** 2; d.line((x + i, 0, x + i, Y), fill=(int(70 + 130 * c), int(28 + 60 * c), int(18 + 34 * c)))
        for y in (0, Y - 70): d.rectangle((x - 40, y, x + 40, y + 70), fill="#D9A21B")
    if k > .97: d.rectangle((400, 560, 680, 1360), fill=PAPER, outline="#D9A21B", width=8); [d.text((540, 690 + i * 180), c, font=font(150), fill=INK, anchor="mm") for i, c in enumerate("昔ばなし")]
def ease_(t, a, d): x = max(0, min(1, (t - a) / d)); return x * x * (3 - 2 * x)

def koto(m, d=1.6):
    f = 440 * 2 ** ((m - 69) / 12); n = int(d * R); t = np.arange(n) / R
    return sum(np.sin(2 * np.pi * f * k * t * (1 + .00025 * k * k) + .3) * np.exp(-t * (2.2 + 1.5 * k)) / k ** .8 for k in range(1, 8)) * np.minimum(1, np.arange(n) / 30) * .5
def bgm():
    b = np.zeros(N); e = END / 64           # 都節音階（レ ミ♭ ソ ラ シ♭）
    P = [[74, None, 70, 69, 67, None, 69, None], [70, None, 69, 67, 63, None, 62, None], [62, 63, 67, None, 69, 70, 69, None], [74, 75, 74, 70, 69, None, 67, None],
         [79, None, 75, 74, 70, None, 74, None], [70, 69, 67, None, 63, None, 62, None], [67, None, 69, 70, 74, None, 70, 69], [67, 63, 62, None, 62, None, 62, None]]
    for i in range(64):
        m = P[i // 8][i % 8]
        if m: add(b, i * e, koto(m), .3, True)
        if i % 4 == 0: add(b, i * e, koto((50, 50, 55, 57)[i // 4 % 4], 2.2), .26, True)
        if i % 8 == 4: add(b, i * e, tone(900, .12, .03, ((1, 1), (2.7, .4))), .09, True)      # 拍子木
        if i % 16 == 0: add(b, i * e, tone(70, .7, .2, ((1, 1), (1.6, .3))), .4, True)            # 太鼓
    return b
def clap(t, g=.4): add(sfx, t, tone(1150, .2, .035, ((1, 1), (2.76, .5), (4.1, .3))), g)
def sound():
    clap(.1); clap(EV["close"]); s_whoosh(EV["close"], .5, .4); s_thud(EV["close"] + .35, .35); s_whoosh(EV["open"], .5, .8); clap(EV["open"])
    for k in range(5): s_pop(2.9 + k * .28, 380 + 30 * k, .14)
    s_whoosh(EV["land"] - .6, .6, .6); s_thud(EV["land"], .9); s_tada(EV["land"] + .1, .16)
    for k in range(6): s_tick(EV["land"] + .3 + k * .06, .12)
    for k, p in enumerate(EV["picks"]): s_whoosh(p, .2, .3); s_pop(p + .7, 420 + 50 * k, .28)
    s_ng(S[4] + .25, .16); s_pop(S[4] + D[4] * .33, 330, .25); s_ok(S[4] + D[4] * .72, .2)
    s_pop(S[5] + .5, 300, .3); s_ok(S[5] + .9); s_ok(EV["wink"], .22)
    for k in (0, .42): clap(EV["end"] + .38 + k, .45)
