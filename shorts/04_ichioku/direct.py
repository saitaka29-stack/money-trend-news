# もし全員に1億円：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1560
CAP = [(0, .79, 1.07, C, ["どうなる？"]),
    (1, 0, .72, 1650, ["必要なお金は", "[国の予算の約100年分]"]), (1, .72, 1.07, 1650, ["町は、大喜び！"]),
    (2, 0, .52, C, ["みんなが", "買いに走っても"]), (2, .52, 1.08, C, ["[おにぎりの数]は", "増えていません"]),
    (3, 0, .59, C, ["すると値段は", "[2倍・5倍・10倍]"]), (3, .59, 1.07, 1660, ["お金の価値が", "[どんどん縮む]"]),
    (4, 0, .6, C, ["実際に海外では", "お金を増やしすぎて"]), (4, .6, 1.06, C, ["[100兆ドル札]まで", "生まれました"]),
    (5, .27, .8, C, ["お金が増えても", "[物が増えなければ]"]), (5, .8, 1.07, C, ["[値段が上がる]"]),
    (6, 0, .63, C, ["豊かさを決めるのは", "お金の量じゃない"]), (6, .63, 1.14, C, ["[買える物の量]なんです"])]
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, 1, 3, 2, 1, 3, 2], 2, True)
MUTE = [(EV["price"][0] - .42, EV["price"][0], 0), (EV["price"][2] + .1, EV["shrink"], .25), (S[5] - .3, S[5] - .02, 0)]
def draw(im, t):
    if t < S[1] - .1:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 250), "もし全員に", 110, k); text(im, (540, 420), "[1億円]配ったら!?", 128, k)
    a, b = EV["tower"]
    if a < t < S[2] - .3:
        x, y = anchor("one", t); tag(im, (x, y - 70), "1年分", 44, pop(t, a + .1), "#E09F00")
        if t > b: x, y = anchor("tower", t); tag(im, (x - 330, 420), "約100年分!!", 72, pop(t, b), RE)
        text(im, (540, 130), "1億円×全員＝[約1京2千兆円]", 62, stroke=9); text(im, (540, 1815), "※国の予算＝2026年度の一般会計（約122兆円）", 32, stroke=5)
    if S[2] + D[2] * .45 < t < S[3] - .1: x, y = anchor("oni", t); tag(im, (x, y - 10), "ずっと3個だけ", 56, pop(t, S[2] + D[2] * .45), "#3A86FF")
    p = EV["price"]
    for i, s in enumerate(("2倍", "5倍", "10倍!!")):
        e = p[i + 1] if i < 2 else S[4] - .2
        if p[i] <= t < e: text(im, (540, 270), f"[{s}]", 170 + 20 * i, pop(t, p[i], .16))
    if S[3] < t < S[4] - .17: text(im, (540, 1815), "※倍率はわかりやすくしたたとえです", 34, stroke=5)
    if S[4] < t < S[5] - .2:
        text(im, (540, 300), "[0が14個!?]", 140, pop(t, EV["digits"][-1], .16)) if t > EV["digits"][-1] else text(im, (540, 300), "本当にあった話", 100, pop(t, S[4]))
        text(im, (540, 1815), "※ジンバブエ（2009年）　お札の絵はイメージです", 34, stroke=5)
    if S[5] < t < S[6] - .2:
        text(im, (540, 260), "これが[インフレ]", 128, pop(t, S[5], .2)); x, y = anchor("pile", t)
        if t > EV["bundles"][3]: tag(im, (x, 500), "お金が増える", 50, pop(t, EV["bundles"][3]), GR)
        if t > S[5] + D[5] * .8: tag(im, (anchor("tag", t)[0], 500), "値段が上がる", 50, pop(t, S[5] + D[5] * .8), RE)
def sound():
    s_crowd(0, 1.6, .16); s_paper(0, .5, .3)
    for k in range(26):
        t = grid(k * .26 + .1); s_paper(t, .16 + .1 * (k % 3 == 0), .12)
    for k in range(5): s_chirp(grid(.5 + k * .5), 600 + 90 * (k * 2 % 5), .09)
    a, b = EV["tower"]
    for k in range(20): s_pop(a + (b - a) * k / 20, 260 * 2 ** (k / 14), .2)
    s_tada(b); s_crowd(b, 1.2, .13); s_whoosh(S[1] - .2, .4, .8); s_whoosh(S[2] - .3, .5, .7)
    for k in range(8): s_tick(S[2] + k * .11, .16)
    for k in range(3): s_chirp(S[2] + 1.0 + k * .2, 640 + k * 110, .13)
    p = EV["price"]; s_pull(p[0], .4, .5)
    for i, q in enumerate(p):
        for k in range(3 + i * 2): s_beep(q + k * .055, 988 * 2 ** ((k + i * 4) / 12), .16)
        s_thud(q, .5 + .12 * i)
    s_boing(EV["shrink"]); s_down(EV["shrink"] + .25, D[3] * .3, 1200, 200, .17); s_sad(EV["shrink"] + D[3] * .38, 560, .15)
    s_whoosh(S[4] - .17, .5, .5); s_thud(S[4], .5)
    for i, q in enumerate(EV["digits"]): s_beep(q, 523 * 2 ** (i / 12), .11 + .004 * i, .1)
    s_tada(EV["digits"][-1] + .1); s_pull(S[5], .3, .4); s_thud(S[5], .7)
    for i, q in enumerate(EV["bundles"]): s_paper(q + .22, .4, .12); s_thud(q + .28, .28); s_pop(q + .3, 300 + 55 * i, .16)
    s_up(S[5] + D[5] * .74, .5, 400, 1500, .1)
    for i, q in enumerate(EV["extra"]): s_pop(q, 392 * 2 ** ((0, 2, 4, 7, 9, 12, 14, 16, 19)[i] / 12), .28)
    s_crowd(S[6] + .5, 1.4, .1); s_whoosh(EV["out"], .4, .9)
    for k in range(5): s_paper(EV["out"] + .3 + k * .2, .1 + .05 * k, .14)
    s_crowd(END - .75, .75, .1)
