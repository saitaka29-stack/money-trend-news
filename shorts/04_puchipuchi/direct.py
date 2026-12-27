# プチプチ：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1610; K = EV["cuts"]
CAP = [(0, .44, 1.08, C, ["実はこれ、最初は", "[壁紙]でした"]),
    (1, .28, .63, C, ["アメリカの", "[発明家ふたり]が"]), (1, .63, 1.05, C, ["[デコボコの壁紙]を", "作ろうとします"]),
    (2, 0, .25, C, ["でも、[売れません]"]), (2, .27, .84, C, ["次は[温室の断熱材]", "にしてみますが"]), (2, .84, 1.06, C, ["[これもダメ]"]),
    (3, 0, .4, C, ["そこで見つけたのが"]), (3, .4, 1.06, C, ["[荷物を守る]", "という使い道"]),
    (4, 0, .6, C, ["[コンピューター]を", "運ぶときに使われて"]), (4, .6, 1.08, C, ["[世界に]広がりました"]),
    (5, 0, .6, C, ["変えたのは", "[物ではなく]"]), (5, .6, 1.1, C, ["[使い道だけ]"]),
    (6, 0, .315, C, ["売れない物も", "[使い道を変えれば]"]), (6, .315, .55, C, ["[宝物になる]"]), (6, .55, 1.0, C, ["だから今日も、プチプチは", "[荷物を守っています]"])]
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, None, 1, 3, None, 2, 1], 3)
def draw(im, t):
    if t < EV["pull"] or t > EV["cut9"]:      # 最後と最初の画をそろえてループさせる
        k = 1 + .03 * math.sin((t if t < 5 else t - END) * 6); text(im, (540, 230), "つい押しちゃう", 112, k)
        if t < 5: text(im, (540, 400), "[元は壁紙!?]", 158, k)
        else: text(im, (540, 400), "[プチプチ]", 158, k)
    if t < EV["pull"]:
        for i, p in enumerate(EV["pops"]):
            if p <= t < p + .36: x = 540 + (-250, 300, -260, 280)[i]; text(im, (x, 640 - i % 2 * 40), "プチッ", 96, pop(t, p, .12), YE)
    if K[1] + .1 < t < K[2]: text(im, (540, 250), "[1957年]", 170, pop(t, K[1] + .1))
    if S[2] + .5 < t < K[3]: tag(im, (540, 330), "売れない…", 84, pop(t, S[2] + .5), "#5A6BD8")
    if K[3] + .5 < t < EV["fail"]: tag(im, (540, 330), "温室であったか作戦", 66, pop(t, K[3] + .5), GR)
    if EV["fail"] <= t < K[4]: text(im, (540, 330), "×", 300, pop(t, EV["fail"]), RE)
    if S[3] + .15 < t < EV["wrap"]: tag(im, (430, 330), "割れちゃう…!", 76, pop(t, S[3] + .15), "#5A6BD8")
    if EV["drop"] + .48 < t < K[5]: text(im, (540, 300), "[ぷにっ]", 170, pop(t, EV["drop"] + .48))
    if K[5] + .3 < t < K[6]: tag(im, (540, 330), "そーっと運ぶよ", 70, pop(t, K[5] + .3), "#3A86FF")
    if K[7] <= t < K[8]:
        for k, s, a, c in (("p0", "壁紙", K[7] + .05, "#7A7F99"), ("p1", "断熱材", EV["h1"], "#7A7F99"), ("p2", "荷物を守る", EV["h2"], RE)):
            if t >= a: x, y = anchor(k, t); tag(im, (x, y - 40), s, 50, pop(t, a), c)
    if EV["win"] + .1 < t < EV["cut8"]: text(im, (540, 250), "[宝物!]", 170, pop(t, EV["win"] + .1))
def s_puchi(t, f=1, g=.5):
    """プチッ：短い破裂音と、下がる音"""
    n = int(.07 * R); q = np.geomspace(1500 * f, 260 * f, n); x = np.sin(2 * np.pi * np.cumsum(q) / R) * np.exp(-np.arange(n) / R / .014)
    c = noise(.07, .004) * .9; add(sfx, t, x[:len(c)] + c[:len(x)], g)
def sound():
    for i, p in enumerate(EV["pops"]): s_puchi(p, (1, 1.18, .9, 1.3)[i], .8)
    s_whoosh(EV["pull"], .5, .9)
    for k in range(9): s_pop(EV["pull"] + .8 + k * .13, 380 + k * 45, .13)
    for c in K[1:]: s_whoosh(c - .12, .35, .35)
    t = K[1] + .15; k = 0
    while t < K[2] - .1: s_puchi(t, (1, 1.12, 1.26, 1.5, 1.26)[k % 5], .26); t += .165; k += 1
    s_ng(S[2] + .5)
    for k in range(14): s_puchi(EV["panel"][0] + .1 + k * .085, .9 + k * .05, .28)
    s_thud(EV["fail"], .6); s_ng(EV["fail"] + .1, .25)
    for k in range(6): s_tick(EV["fail"] + .35 + k * .06, .15)
    for k in range(6): s_tick(S[3] + .1 + k * .12, .14)
    s_pop(EV["join"], 420, .35)
    for k in range(6): s_puchi(EV["wrap"] - .05 + k * .07, 1 + k * .08, .35)
    s_whoosh(EV["drop"], .4, .5); s_thud(EV["drop"] + .5, .35); s_puchi(EV["drop"] + .5, .8, .5); s_ok(EV["drop"] + .6)
    for k in range(5): s_pop(K[5] + .2 + k * .3, 300 + 40 * (k % 2), .16)
    for k, u in enumerate(EV["spots"]): s_puchi(u, 1 + k * .09, .5)
    s_pop(EV["h1"], 460, .35); s_ng(EV["h1"] + .1, .1); s_puchi(EV["h2"], 1.2, .5); s_ok(EV["h2"] + .05)
    s_whoosh(EV["win"] - .3, .4, .4); s_tada(EV["win"]); s_tada(EV["win"] + .2, .08)
    for k in range(6): s_puchi(EV["cut8"] + .15 + k * .24, (1, 1.26)[k % 2], .22)
