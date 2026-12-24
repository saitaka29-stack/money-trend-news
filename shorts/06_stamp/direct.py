# スタンプカード：RPG風。会話ウィンドウ、ステータス、ピコピコ音（common/overlay.py から読み込まれる）
C = 1500; DOT = "dot.ttf"             # DotGothic16（Google Fonts）
CAP = [(0, .02, .47, C, ["ゆうしゃは", "[スタンプカード]を てにいれた！"]), (0, .47, 1.08, C, ["なぜか もう [2個] 押してある…"]),
    (1, 0, .23, C, ["てんいんの [ミス]？"]), (1, .23, 1.08, C, ["いいえ これは", "[お店の魔法]です"]),
    (2, 0, .43, C, ["[0から8個] ためる勇者と"]), (2, .43, 1.08, C, ["2個もらって", "[10個をめざす] 勇者"]),
    (3, 0, 1.12, C, ["のこりは どちらも", "[同じ 8個]！"]),
    (4, 0, .32, C, ["ところが 実験では"]), (4, .32, 1.06, C, ["[2個もらったほう]が", "ゴールする人が 多かった！"]),
    (5, 0, .68, C, ["人は [もう始まっている]と", "思うと"]), (5, .68, 1.08, C, ["[続けたくなる]"]),
    (6, 0, .5, C, ["お客さんには ゼロではなく"]), (6, .5, .85, C, ["[2歩目]から", "始めてもらう"])]
def caption(im, t, s, e, y, lines):
    """1文字ずつ出る会話ウィンドウ"""
    d = ImageDraw.Draw(im); x0, x1, y0, y1 = 50, 1030, 1465, 1735
    d.rectangle((x0, y0, x1, y1), fill="#101B45"); d.rectangle((x0 + 10, y0 + 10, x1 - 10, y1 - 10), outline=WH, width=8); d.rectangle((x0 + 24, y0 + 24, x1 - 24, y1 - 24), outline="#4A66C9", width=4)
    n = int((t - s) * 34) + 1; f = font(64, DOT); k = 0
    for j, l in enumerate(lines):
        x, c = x0 + 56, WH; yy = (y0 + y1) / 2 + (j - (len(lines) - 1) / 2) * 98
        for ch in l:
            if ch in "[]": c = YE if ch == "[" else WH; continue
            k += 1
            if k > n: break
            d.text((x, yy), ch, font=f, fill=c, anchor="lm", stroke_width=2, stroke_fill=c); x += f.getlength(ch) * (1 if ch != " " else .7)
    if k <= n and (t * 3) % 1 < .6: d.polygon([(x1 - 86, y1 - 62), (x1 - 46, y1 - 62), (x1 - 66, y1 - 38)], fill=WH)
def dot(im, xy, l, n, k=1, col=WH):
    FONT[0] = DOT; text(im, xy, l, n, k, col); FONT[0] = "MPLUSRounded1c-Black.ttf"
def bar(im, x, y, name, v, m, col):
    """ステータス窓"""
    d = ImageDraw.Draw(im); w, h = 470, 170; d.rectangle((x, y, x + w, y + h), fill="#101B45", outline=WH, width=7)
    d.text((x + 28, y + 48), name, font=font(44, DOT), fill=WH, anchor="lm", stroke_width=1, stroke_fill=WH); d.text((x + w - 28, y + 48), f"{v}/{m}", font=font(52, DOT), fill=YE, anchor="rm", stroke_width=2, stroke_fill=YE)
    q = (w - 56) / m
    for i in range(m): d.rectangle((x + 28 + i * q, y + 95, x + 22 + (i + 1) * q, y + 138), fill=col if i < v else "#3A4674")
def steps(t):
    h, g = EV["run"], EV["goal"]
    if t > EV["gift"] + .5: return 2, 10
    if t > S[5] + .1: a = 0; b = 2 + min(8, int(8.6 * max(0, min(1, (t - S[5] - .2) / (S[6] - S[5] - .4))) + .3))
    else: a = int(3 * max(0, min(1, (t - h) / 1.6)) + .1); b = 2 + min(8, int(8.6 * max(0, min(1, (t - h) / (g - h))) + .3))
    return a, (10 if t > S[6] - .1 else b)
def draw(im, t):
    if t < S[1] - .25:
        k = 1 + .02 * math.sin(t * 7); dot(im, (540, 170), "なぜ もう", 130, k); dot(im, (540, 330), "[2個]押してある？", 124, k)
    for i, p in enumerate(EV["p"]):
        if p <= t < p + .45: x, y = anchor(f"s{i}", t); text(im, (x + 60, y + 190), "[ドン!]", 100, pop(t, p, .12))
    if S[1] < t < EV["magic"]: dot(im, (540, 230), "ミス？", 190, pop(t, S[1]))
    if EV["magic"] < t < EV["cw"]: dot(im, (540, 230), "[お店の魔法]", 160, pop(t, EV["magic"]))
    if EV["cw"] + .1 < t < EV["lv"] and not EV["count"] < t < S[4] - .1:
        a, b = steps(t); bar(im, 50, 60, "0から", a, 8 if t < EV["gift"] + .5 else 10, "#F0433A"); bar(im, 560, 60, "2個もらう", b, 10, "#3F8BFF")
    if EV["count"] < t < S[4] - .1: dot(im, (540, 170), "のこり [8マス]", 150, pop(t, EV["count"] + .1))
    if EV["goal"] < t < S[5] - .1: dot(im, (540, 340), "[ゴール！]", 170, pop(t, EV["goal"]))
    if S[4] < t < EV["goal"]: text(im, (540, 270), "※アメリカの洗車場での実験（2006年の論文）", 38, stroke=5)
    if EV["gift"] < t < EV["lv"]: dot(im, (540, 330), "[+2]", 190, pop(t, EV["gift"]))
    if t > EV["lv"]:
        k = pop(t, EV["lv"], .2) * (1 + .03 * math.sin(t * 16)); dot(im, (540, 1300), "[レベル]", 230, k); dot(im, (540, 1540), "[アップ！]", 230, k)

def over(im, t):
    """場面の切り替え：ゲームのような黒いブラインド"""
    for c in (EV["cw"], S[5] + .1):
        k = 1 - abs(t - c) / .22
        if k > 0:
            d = ImageDraw.Draw(im); h = 160
            for i in range(12): d.rectangle((0, i * h + h / 2 - h * min(1, k * 1.25) / 2, X, i * h + h / 2 + h * min(1, k * 1.25) / 2), fill="#0A1030")

def sq(m, d, duty=.5, dec=.18):
    f = 440 * 2 ** ((m - 69) / 12); n = int(d * R); t = np.arange(n) / R; x = np.where((f * t) % 1 < duty, 1., -1.); x = np.convolve(x, np.ones(5) / 5, "same")
    return x * np.exp(-t / dec) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 50)
def bgm():
    b = np.zeros(N); e = END / 128
    mel = [72, 76, 79, 84, 83, 79, 76, 79, 77, 81, 84, 81, 79, None, 76, None, 74, 77, 81, 86, 84, 81, 77, 81, 79, 83, 86, 83, 84, None, 79, None]
    root = [48, 48, 53, 48, 50, 53, 55, 48]
    for i in range(128):
        m = mel[i % 32]
        if m: add(b, i * e, sq(m + (12 if 64 <= i < 96 else 0), e * .95, .25), .085, True)
        r_ = root[i // 4 % 8]; add(b, i * e, sq(r_ + (12 if i % 2 else 0), e * .9, .5, .12), .1, True)
        if m: add(b, i * e, sq(r_ + 12 + (0, 3 if r_ == 50 else 4, 7, 3 if r_ == 50 else 4)[i % 4], e * .8, .125, .1), .05, True)
        add(b, i * e, noise(.05, .012), .05 if i % 4 == 2 else .02, True)
    return b
def seq(t, ms, d=.07, g=.16, duty=.25): [add(sfx, t + i * d, sq(m, d * (1.4 if i < len(ms) - 1 else 5), duty, .15), g) for i, m in enumerate(ms)]
def sound():
    for p in EV["p"]: s_thud(p, .9); seq(p + .03, [76, 83], .05, .14)
    s_whoosh(1.4, .3, .5); s_ng(S[1] + .1, .2); seq(EV["magic"], [72, 76, 79, 84, 88, 91, 96], .06, .16); s_whoosh(EV["cw"] - .2, .5, .5)
    for i, a, b, y, l in CAP:                                            # 文字送りの音
        t0 = S[i] + D[i] * a; [add(sfx, t0 + k * .06, sq(88, .025, .5, .02), .035) for k in range(int(len("".join(l)) / 2.1))]
    for i in range(8): seq(EV["count"] + .15 + i * .12, [72 + i * 2], .06, .15)
    h, g = EV["run"], EV["goal"]
    for i in range(8): seq(h + (i + 1) * (g - h) / 8.6, [74 + i, 79 + i], .045, .11)
    seq(EV["sit"], [60, 57, 53], .1, .13, .5); seq(g, [79, 79, 79, 84, 88, 91], .08, .17)
    for i in range(8): seq(S[5] + .2 + (i + 1) * (S[6] - S[5] - .4) / 8.6, [74 + i], .045, .08)
    seq(EV["gift"], [76, 83, 88], .06, .18); seq(EV["lv"], [72, 76, 79, 84, 79, 84, 88, 91], .075, .24); s_thud(EV["lv"], .6)
