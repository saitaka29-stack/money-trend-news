# 笑い声の箱：字幕・ラベル・音。笑い声は音声AIに笑わせた素材（実在の人の録音ではない）
exec(open(HERE + "/sounds.py").read())
C = 1590; B = EV["bt"]; HM = EV["home"]; JK = S[2] + D[2] * .28
CAP = [(0, .62, 1.06, C, ["実は、[この箱]から", "出ていました"]),
    (1, 0, .78, C, ["作ったのは、アメリカの", "[音響技師]"]), (1, .78, 1.04, C, ["[ダグラスさん]"]),
    (2, 0, .68, C, ["思ったところで", "[笑ってくれない]"]), (2, .70, 1.07, C, ["それが[悩み]でした"]),
    (3, 0, .51, C, ["そこで、[録音した笑い声]を"]), (3, .51, 1.06, C, ["[鍵盤]で鳴らせる", "箱を作った"]),
    (4, 0, .41, C, ["箱には[南京錠]"]), (4, .41, 1.07, C, ["中の仕組みを知るのは", "[家族だけ]"]),
    (5, 0, .59, C, ["おかげで、", "笑い声の仕事を"]), (5, .59, 1.07, C, ["ほぼ[独り占め]"]),
    (6, 0, .47, C, ["[まねできない技]は", "強い商売になる"]), (6, .48, 1.08, C, ["最後に笑ったのは", "[箱の持ち主]でした"])]
MUSIC = ()
def draw(im, t):
    if t < S[1] - .1:
        k = 1 + .05 * abs(math.sin(t * 9)) * (t < 1.3); text(im, (540, 85), "テレビの笑い声", 92, k); text(im, (540, 205), "[犯人は、箱!?]", 122, k)
    if S[1] + D[1] * .78 < t < S[2] - .2: x, y = anchor("dg", t); tag(im, (x, y - 70), "ダグラスさん", 50, pop(t, S[1] + D[1] * .78), "#2F7BF6")
    if JK + .25 < t < S[3] - .2: text(im, (540, 420), "シーン…", 170, pop(t, JK + .25, .4)); text(im, (540, 90), "※イメージです", 34, stroke=5)
    for a, h, _ in EV["press"]:
        if a <= t < a + B * .9: text(im, (200 + h * 170, 330 + 60 * (h % 2)), "[ハ!]" if h % 2 else "ハ!", 110, pop(t, a, .12))
    if EV["drop"] + .33 < t < EV["peek"]: text(im, (540, 250), "[ガチャッ]", 160, pop(t, EV["drop"] + .33, .15))
    if EV["peek"] < t < S[5] - .1: text(im, (540, 250), "中身は[ヒミツ]", 130, pop(t, EV["peek"]))
    if S[5] + D[5] * .60 < t < S[6] - .1: text(im, (540, 200), "[ほぼ独占!]", 160, pop(t, S[5] + D[5] * .60))
    if S[6] + .25 < t < EV["top"] - .1: text(im, (540, 200), "[まねできない!]", 130, pop(t, S[6] + .25))
    if EV["top"] <= t < HM + .4: text(im, (540, 200), "[ワハハハ!]", 170, pop(t, EV["top"]))
def sound():
    HA = [q for nm in ("man", "deep", "girl") for q in syll(load(nm))]; print("ハの数", len(HA))
    s_aud(0, 1.35, .17, 12); s_lol(0, "man", .42, 1., 1.35)                                     # 箱がどっと笑う
    s_aud(S[1] - .75, .55, .12, 8); s_lol(EV["top"], "deep", .42, 1.05, 1.25); [s_coin(EV["top"] + .35 + q * .17, .07) for q in range(6)]
    a = EV["laughs"][3][0]; s_aud(a, END - a, .2, 12); s_lol(a, "man2", .5, 1., END - a)
    s_whoosh(S[1] - .1, .4); s_pop(S[1] + D[1] * .78, 520, .35); s_whoosh(S[2] - .3, .5); s_lol(S[2] + .05, "man2", .2, 1.08, .7)
    for q in range(3):                                          # スベったあとの虫の声
        for z in range(5): add(sfx, JK + .5 + q * .75 + z * .045, tone(4300, .04, .014), .12)
    s_whoosh(S[3] - .3, .4)
    for a, h, j in EV["press"]:                                 # 鍵盤1つで「ハ」が1つ。高さは鍵盤の位置で変わる
        q = HA[(h * 3 + j) % len(HA)]; r = .82 + .075 * j; add(sfx, a, speed(q, r), .5); add(sfx, a + B / 2, speed(q, r * .94), .3); add(sfx, a, pluck(196 * 2 ** (j * 2 / 12) * 2), .2)
    t = EV["drop"]; s_whoosh(t - .05, .4, .4); s_thud(t + .33, .8)
    for q in (0, .09): add(sfx, t + .34 + q, tone(1850 - 500 * q, .25, .035, BELL), .3); add(sfx, t + .34 + q, noise(.06, .01), .3)
    s_pop(EV["peek"] + .2, 600, .3); s_pop(EV["peek"] + .45, 720, .3); s_whoosh(S[5] - .2, .5, .7)
    for i in range(1, 7): s_pop(EV["tv0"] + i * .28, 360 + 60 * i, .3); s_lol(EV["tv0"] + i * .28 + .05, ("girl", "man2", "deep")[i % 3], .12, .9 + .07 * i, .8)
    s_tada(S[5] + D[5] * .60, .1); s_whoosh(HM + .4, .4, .6)
def music():
    b_ = np.zeros(N); ch = [(48, 52, 55, 57), (45, 48, 52, 55), (50, 53, 57, 60), (43, 47, 50, 53)]; f = lambda m: 440 * 2 ** ((m - 69) / 12)
    for q in range(64):                                         # はねるリズムの昔のテレビ風
        T = q * B; c = ch[(q // 4) % 4]; add(b_, T, bassn(f(c[q % 4] - 12), .3), .34); add(b_, T, noise(.05, .012), .05)
        if q % 2: add(b_, T, noise(.14, .035, 2), .16); add(b_, T + B * .66, noise(.05, .012), .05)
        else: add(b_, T, kick(), .5)
        for o, d in ((0, 0), (1, .66)) if q % 4 != 3 else ((1, .0), (2, .33), (3, .66)): add(b_, T + d * B, tone(f(c[(q + o) % 4] + 24), .4, .1, MAR), .2)
    b_ *= .85; mute(b_, 0, .9, .1); mute(b_, JK, S[3] - .2); mute(b_, EV["drop"] - .05, EV["drop"] + .75); return b_
