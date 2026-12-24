# ポップコーン（映画の予告編風）：字幕・ラベル・音楽・効果音（common/overlay.py から読み込まれる）
C = 1500; GD = "#FFD75A"
CAP = [(0, 0, 1.1, C, ["映画館には、もう一人の", "[主役]がいる。"]),
    (1, 0, .42, C, ["チケットが売れても"]), (1, .42, 1.09, C, ["[全部が映画館のもの]", "にはならない。"]),
    (2, 0, 1.13, 1570, ["およそ[半分]は、", "映画会社へ。"]),
    (3, 0, .5, C, ["残りで、[家賃]も、", "[人件費]も、"]), (3, .5, 1.05, C, ["払わなければ", "ならない。"]),
    (4, 0, .66, C, ["そのとき、", "立ち上がったのが――"]),
    (5, 0, .32, C, ["[原価が安く]、"]), (5, .32, 1.05, C, ["売り上げの多くが、", "[映画館に残る]。"]),
    (6, 0, .23, C, ["[映画]で集めて、"]), (6, .23, .47, C, ["[ポップコーン]で稼ぐ。"])]
MUSIC = ()
def note_(im, s): text(im, (540, 1732), s, 34, stroke=5)
def draw(im, t):
    d = ImageDraw.Draw(im)                                                  # 映画らしい上下の黒帯
    d.rectangle((0, 0, X, 110), fill="#000000"); d.rectangle((0, 1770, X, Y), fill="#000000")
    c = [0] + EV["cut"] + [99]; n = sum(t >= a for a in EV["cut"])
    if t < c[1]:
        k = 1 + .02 * t; text(im, (540, 270), "映画館の", 104, k); text(im, (540, 420), "[本当の主役]", 156, k); note_(im, "※架空の予告編です")
    if EV["rip"] - .02 < t < EV["rip"] + .6: text(im, (540, 270), "[ビリッ!]", 170, pop(t, EV["rip"] - .02, .15), stroke=26)
    if n == 1:
        note_(im, "※割合は目安。作品や契約で変わります")
        if t > EV["rip"] + .85:
            for i, (a, s, b) in enumerate((("cin", "映画館", "#E8741B"), ("stu", "映画会社", "#3C5BB5"))):
                x, y = anchor(a, t); tag(im, (x, y + 40), s, 50, pop(t, EV["rip"] + .85 + i * .12), b)
            text(im, (540, 270), "だいたい[半分こ]", 116, pop(t, EV["rip"] + .85))
    if n == 3 and t > EV["rise"]:
        k = pop(t, EV["rise"], .2); text(im, (540, 1430), "[ポップコーン]", 150, k, stroke=26); text(im, (540, 1580), "堂々登場", 84, pop(t, EV["rise"] + .25))
    if n == 4:
        x, y = anchor("c4", t); tag(im, (x, y + 62), "映画館に残る", 50, pop(t, EV["flow"] + .9), GR); note_(im, "※コインの割合はイメージです")
    if n == 5 and t > EV["show"] - .05 and t < END - .45:
        k = pop(t, EV["show"] - .05, .25); text(im, (540, 270), "全国の売店で", 92, k); text(im, (540, 420), "[好評発売中]", 156, k)
        if t > EV["show"] + .6: tag(im, (540, 1530), "今日の学び：本業の横で稼ぐ", 58, pop(t, EV["show"] + .6), RE)

def saw(f, d): n = int(d * R); t = np.arange(n) / R; return sum(np.sin(2 * np.pi * f * k * t + k) / k for k in range(1, 9))
def boom(b, t, g=.8):
    n = int(1.6 * R); q = 38 + 60 * np.exp(-np.arange(n) / R / .06); add(b, t, np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .4), g); add(b, t, noise(.6, .12, 14), g * .9)
def braam(b, t, f, d=1.7, g=.16):
    n = int(d * R); e = np.minimum(1, np.arange(n) / (.04 * R)) * np.exp(-np.arange(n) / R / (d * .35)); x = sum(saw(f * m * dt, d) for m in (1, 1.5, 2) for dt in (.996, 1.004)); add(b, t, np.convolve(x, np.ones(9) / 9, "same") * e, g)
def pad(b, t, d, notes, g=.035):
    n = int(d * R); e = np.minimum(1, np.arange(n) / (.25 * R)) * np.minimum(1, np.arange(n)[::-1] / (.25 * R))
    for m in notes: add(b, t, sum(saw(440 * 2 ** ((m - 69) / 12) * dt, d) for dt in (.997, 1.003)) * e, g)
def music():
    b = np.zeros(N); c = EV["cut"]; rise = EV["rise"]
    for t, f in ((0, 36.7), (c[0], 36.7), (EV["rip"], 34.6), (c[1], 32.7)): boom(b, t); braam(b, t, f * 2)
    pad(b, 0, c[0], (50, 57, 62)); pad(b, c[0], c[1] - c[0], (46, 53, 58)); pad(b, c[1], c[2] - c[1], (48, 55, 58))
    t, st = c[0], .5                                                        # だんだん速くなる刻み
    while t < c[2] - .1: add(b, t, tone(73.4, .3, .06, ((1, 1), (2, .5), (3, .4))), .3); add(b, t, noise(.06, .012), .05); st = .5 - .3 * (t - c[0]) / (c[2] - c[0]); t += st
    # 登場の直前は音を引いて、ドンと入る
    n = int((rise - c[2]) * R); add(b, c[2], np.convolve(rng.standard_normal(n), np.ones(5) / 5, "same") * (np.arange(n) / n) ** 3, .35)
    boom(b, rise, 1); braam(b, rise, 73.4, 2.2, .14); L = [(50, 57, 62, 66), (55, 59, 62, 67), (57, 61, 64, 69), (50, 57, 62, 66)]; seg = (END - .5 - rise) / 8
    for i in range(8):
        k = L[i % 4]; a = rise + i * seg; pad(b, a, seg + .2, k, .03)
        for j in range(4): add(b, a + j * seg / 4, tone(440 * 2 ** ((k[(0, 2, 3, 2)[j]] + 12 - 69) / 12), .5, .14, ((1, 1), (2, .5), (3, .3))), .12); add(b, a + j * seg / 4, noise(.07, .014), .05)
        if i % 2 == 0: boom(b, a, .55)
    # 声と重なるところは音楽をさらに下げる（音楽だけの間は大きいまま）
    g = np.ones(N)
    for a, l in zip(S, D): g[int(a * R):int((a + l) * R)] = .5
    return b * np.convolve(g, np.ones(int(.12 * R)) / int(.12 * R), "same")
def sound():
    s_thud(.02, .5); r = EV["rip"]; add(sfx, r - .03, noise(.4, .14, 2), .9); s_whoosh(r + .3, .5, .6); s_tick(r + 1.0, .3); s_tick(r + 1.3, .5)
    for a in EV["cut"]: s_whoosh(a - .2, .35, .35)
    for h in EV["hit"]: s_thud(h, 1.0); add(sfx, h, tone(210, .5, .12, BELL), .25)
    for k in range(5): s_pop(EV["cut"][2] + .2 + k * .28, 380 + k * 70, .3)
    for k in range(22): s_pop(EV["rise"] + .04 + .06 * k * (1 + .04 * k), 300 + (k * 137) % 400, .3 * .95 ** k)
    s_tada(EV["rise"] + .1, .12)
    for k in range(16): s_ok(EV["flow"] + k * .165 + .5, .1) if k not in (2, 8) else s_pop(EV["flow"] + k * .165 + .5, 240, .25)
    s_tada(EV["show"], .16)
    for k in range(16): s_pop(EV["show"] + .05 + k * .09, 320 + (k * 151) % 380, .16)
    n = int(1.6 * R); add(sfx, EV["show"] + .2, rng.standard_normal(n) * (rng.random(n) > .985) * np.sin(np.pi * np.arange(n) / n) * 3, .22)   # 拍手
