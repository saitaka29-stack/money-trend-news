# 無料ゲーム（感謝のCM風）：字幕・ラベル・音楽・効果音
C = 1510
CAP = [(0, 0, .32, C, ["[お金を払わない]", "皆さま、"]), (0, .32, .8, C, ["いつも、[ありがとう]", "[ございます]。"]), (0, .8, 1.07, C, ["[無料ゲーム]です。"]),
    (1, 0, .5, C, ["実は、一度でも", "[お金を払う人]は"]), (1, .5, 1.06, C, ["[100人に2人も]", "いません。"]),
    (2, 0, .45, C, ["それでも", "続けられるのは"]), (2, .45, 1.07, C, ["[その少しの人]が、", "支えてくれるから。"]),
    (3, 0, .72, C, ["では、払わない人は、", "[いらない]のか。"]),
    (4, 0, .5, C, ["[対戦相手]も、", "[にぎわい]も、"]), (4, .5, 1.08, C, ["[皆さまがいる]から", "生まれます。"]),
    (5, 0, .3, C, ["[無料]で集めて、"]), (5, .3, .66, C, ["[一部の人]に", "買ってもらう。"]), (5, .66, 1.07, C, ["これが、", "[フリーミアム]。"]),
    (6, 0, 1.12, C, ["無料のあなたも、", "[大切なお客さま]です。"])]
MUSIC = ()
def note_(im, s): text(im, (540, 1690), s, 34, stroke=5)
def draw(im, t):
    n = sum(t >= a for a in EV["cut"])
    if n == 0:
        k = 1 + .025 * math.sin(t * 6); text(im, (540, 230), "[0円]で遊ぶあなたへ", 104, k); text(im, (540, 380), "お礼のCMです", 104, k); note_(im, "※架空のCMです")
    if n == 1:
        text(im, (540, 215), "遊ぶ人 [100人]", 116, pop(t, S[1]))
        if t > EV["lit"]: text(im, (540, 365), "払う人 [2人未満]", 116, pop(t, EV["lit"])); x, y = anchor("king", t); tag(im, (x, y - 50), "課金!", 50, pop(t, EV["lit"] + .15), "#E89B0C")
        note_(im, "※2024年の調査記事より。ゲームによって差があります")
    if n == 2 and t > EV["pay"]: text(im, (540, 230), "[少しの人]で、街が明るい", 82, pop(t, EV["pay"]))
    if n == 3 and t > EV["no"]: text(im, (540, 250), "[とんでもない!]", 142, pop(t, EV["no"], .15), stroke=24)
    if n == 4:
        if t > EV["vs"] + .3: text(im, (540, 230), "[対戦相手]" if t < EV["crowd"] + .1 else "[対戦相手]＋[にぎわい]", 104, pop(t, EV["vs"] + .3))
    if n == 5:
        for k, s, a in (("t0", "無料で遊ぶ人", S[5] + .2), ("t2", "買う人", EV["king"] + .1)):
            if t > a: x, y = anchor(k, t); tag(im, (x, y), s, 48, pop(t, a), "#1A1420")
        a = S[5] + D[5] * .66
        if t > a: text(im, (540, 240), "[フリーミアム]", 146, pop(t, a)); text(im, (540, 370), "フリー（無料）＋プレミアム（特別）", 50, pop(t, a + .1))
    if n == 6 and t > EV["thx"] - .1 and t < END - .35: text(im, (540, 250), "[ありがとう]", 160, pop(t, EV["thx"] - .1))
def music():
    b = np.zeros(N); bar = END / 14; mid = lambda m: 440 * 2 ** ((m - 69) / 12); L = [(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)]
    def sq(f, d, w=.5): n = int(d * R); t = np.arange(n) / R; return sum(np.sin(2 * np.pi * f * k * t) * np.sin(np.pi * k * w) / k for k in range(1, 12)) * env(n, d * .5)     # ファミコン風の音色
    mel = [7, None, 4, 7, 12, None, 7, None, 9, None, 7, 4, 7, None, None, None]
    for i in range(14):
        c = L[i % 4]; a = i * bar
        for j in range(16):
            add(b, a + j * bar / 16, sq(mid(c[(0, 1, 2, 3, 2, 1, 2, 3)[j % 8]] + 12), .14, .25), .055, True)
            if mel[j] is not None: add(b, a + j * bar / 16, sq(mid(c[0] + mel[j] + 12), .24), .07, True)
            if j % 2 == 0: add(b, a + j * bar / 16, noise(.04, .01), .04, True)
        for j in (0, 3, 6, 8, 11, 14): add(b, a + j * bar / 16, sq(mid(c[0] - 24), .22), .2, True)
        for j in (4, 12): add(b, a + j * bar / 16, noise(.1, .025, 2), .13, True)
    g = np.ones(N)
    for a, l in zip(S, D): g[int(a * R):int((a + l) * R)] = .65
    return b * g
def sound():
    for a in EV["cut"]: s_whoosh(a - .2, .3, .4)
    s_whoosh(EV["bow"] - .15, .4, .4); s_ok(S[0] + D[0] * .74, .18)
    for k in range(10): s_pop(EV["cut"][0] + .1 + k * .06, 360 + k * 40, .12)
    s_ng(EV["lit"] - .05, .12); s_tada(EV["lit"] + .1, .16)
    for i in range(18): s_ok(EV["pay"] + i * D[2] * .038 + .5, .06)
    s_thud(EV["no"], .7); s_ng(EV["no"], .15)
    for k in range(8): s_pop(EV["no"] + .2 + k * .06, 420 + k * 50, .15)
    s_thud(EV["vs"] + .42, .5); [s_pop(EV["vs"] + .9 + k * .898, 240, .25) for k in range(3)]
    m = int(2.0 * R); add(sfx, EV["crowd"], np.convolve(rng.standard_normal(m), np.ones(4) / 4, "same") * np.sin(np.pi * np.arange(m) / m), .09)
    for k in range(14): s_pop(S[5] + .15 + k * .06, 340 + k * 30, .12)
    s_tada(EV["king"] + .2, .13); s_tada(S[5] + D[5] * .66, .15); s_whoosh(EV["thx"] - .15, .35, .4); s_tada(EV["thx"], .13)
