# 宝くじ（ニュース速報風）：字幕・ラベル・音楽・効果音
C = 1510
CAP = [(0, 0, .3, C, ["[速報です。]"]), (0, .3, 1.07, C, ["[必ず当たる人]が、", "判明しました。"]),
    (1, 0, .56, C, ["100円のうち、", "[当せん金]に回るのは"]), (1, .56, 1.1, C, ["およそ[47円]。"]),
    (2, 0, .46, C, ["残りの、", "およそ[37円]は"]), (2, .46, 1.03, C, ["地元の[公共事業]", "などへ。"]),
    (3, 0, .68, C, ["つまり、[必ず当たって]", "[いた]のは――"]), (3, .7, 1.12, C, ["[あなたの街]でした。"]),
    (4, 0, .6, C, ["お客さんに[戻る割合]を"]), (4, .6, 1.1, C, ["[還元率]と言います。"]),
    (5, 0, .55, C, ["ちなみに、", "年末ジャンボの1等は"]), (5, .55, 1.1, C, ["[2000万分の1]。"]),
    (6, 0, .62, C, ["見るのは、1等の金額より", "[還元率]。"]), (6, .66, 1.1, C, ["以上、[現場]からでした。"])]
MUSIC = ()
def note_(im, s): text(im, (540, 1690), s, 34, stroke=5)
def draw(im, t):
    c = [0] + EV["cut"] + [99]; n = sum(t >= a for a in EV["cut"]); d = ImageDraw.Draw(im)
    d.rectangle((0, 1388, X, 1632), fill="#14224D"); d.rectangle((0, 1376, X, 1390), fill=RE); d.rectangle((0, 1630, X, 1638), fill=RE)      # ニュースの帯
    if int(t * 2) % 2 == 0: d.ellipse((52, 122, 84, 154), fill=RE)
    d.text((100, 138), "LIVE" if n not in (2,) else "中継", font=font(44), fill=WH, anchor="lm", stroke_width=6, stroke_fill=DK)
    if n == 0:
        k = 1 + .04 * abs(math.sin(t * 6)); d.rectangle((0, 220, X, 400), fill=RE); text(im, (540, 310), "速報　宝くじ", 130, k); text(im, (540, 480), "[必ず当たる人]が判明!?", 90, 1)
        note_(im, "※架空のニュース番組です")
    f = EV["fill"]
    if n in (1, 3):
        for j, (a, s, v, b) in enumerate((("c0", "当せん金", 47, RE), ("c1", "公共事業など", 37, GR), ("c2", "経費など", 16, "#3C4B7A"))):
            t0, l = f[j]; k = (t - t0) / (l + .15)
            if k > .05 and (n == 1 or j == 0): x, y = anchor(a, t); tag(im, (x, y - 105), f"{min(v, int(v * k))}円", 62, 1, b); (n == 1 or t < S[4] + D[4] * .56) and tag(im, (x, y - 200), s, 40, 1, b)
        note_(im, "※全国の売上の内訳（令和5年度）。約の数字です")
    if n == 3: text(im, (540, 222), "[還元率 約47%]", 122, pop(t, S[4] + D[4] * .58))
    if n == 2:
        if t < EV["hit"]: text(im, (540, 300), "当せん者は…?", 110, pop(t, S[3]))
        else: text(im, (540, 300), "[あなたの街!]", 150, pop(t, EV["hit"]))
        note_(im, "※収益金は、発売元の自治体で使われます")
    if n == 4:
        if t > S[5] + D[5] * .5: text(im, (540, 290), "[2000万枚に1枚]", 122, pop(t, S[5] + D[5] * .5))
        note_(im, "※2026年の1等。1枚あたり。画面の枚数はイメージ")
    if n == 5 and S[6] + D[6] * .3 < t < EV["bye"]: text(im, (540, 270), "1等の金額より", 92, pop(t, S[6] + D[6] * .3)); text(im, (540, 420), "[還元率を見る]", 142, pop(t, S[6] + D[6] * .42))
    if n == 5 and EV["bye"] <= t < END - .3: tag(im, (540, 290), "今日の学び：還元率", 76, pop(t, EV["bye"]), RE)
def music():
    b = np.zeros(N); bar = END / 14; mid = lambda m: 440 * 2 ** ((m - 69) / 12); L = [(57, 60, 64), (53, 57, 60), (55, 59, 62), (52, 56, 59)]
    def stab(f, d): n = int(d * R); t = np.arange(n) / R; return sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 7)) * env(n, d * .35)
    for i in range(14):
        c = L[i % 4]; a = i * bar
        for j in range(16):                                            # ニュース番組らしい、せかせかした刻み
            add(b, a + j * bar / 16, stab(mid(c[(0, 2, 1, 2)[j % 4]] + 12), .16), .07 if j % 4 else .11, True); add(b, a + j * bar / 16, noise(.04, .01), .03, True)
        for j in (0, 3, 6, 8, 11, 14): add(b, a + j * bar / 16, tone(mid(c[0] - 24), .3, .12, ((1, 1), (2, .5), (3, .25))), .3, True)
        for j in (4, 12): add(b, a + j * bar / 16, noise(.12, .03, 3), .12, True)
    g = np.ones(N)
    for a, l in zip(S, D): g[int(a * R):int((a + l) * R)] = .62
    return b * g
def sound():
    for k, f in enumerate((880, 1175, 880, 1175)): add(sfx, .02 + k * .13, tone(f, .22, .09, BELL), .2)       # 速報チャイム
    for a in EV["cut"]: s_whoosh(a - .2, .35, .4)
    for (a, l), v in zip(EV["fill"], (47, 37, 16)):
        for i in range(0, v, 2): add(sfx, a + l * i / v + .15, tone(1500 + i * 18, .12, .03, BELL), .05)
        s_ok(a + l + .15, .14)
    h = EV["hit"]
    for k in range(12): add(sfx, h - 1.25 + k * .1, noise(.09, .025, 4), .1 + k * .012)                       # ドラムロール
    s_tada(h, .2); s_thud(h, .4); m = int(1.5 * R); add(sfx, h + .1, rng.standard_normal(m) * (rng.random(m) > .985) * np.sin(np.pi * np.arange(m) / m) * 3, .18)
    s_ok(S[4] + D[4] * .58, .18); s_ng(S[5] + D[5] * .55, .16); s_pop(S[6] + D[6] * .3, 420); s_tada(S[6] + D[6] * .42, .1); s_ok(EV["bye"], .12)
