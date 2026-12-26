# 5円玉：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1640
CAP = [(0, 0, .4, C, ["5円玉の[穴]"]), (0, .4, 1.08, C, ["むかしは", "[あいていなかった！]"]),
    (1, 0, .62, C, ["[そっくり]な1円玉が", "あって"]), (1, .62, 1.08, C, ["みんな[大混乱]"]),
    (2, 0, .48, C, ["そこで、まんなかに"]), (2, .48, 1.1, C, ["[ポンッ]と穴をあけた"]),
    (3, 0, .62, C, ["[見ても]、[さわっても]"]), (3, .62, 1.12, C, ["[すぐ分かる！]"]),
    (4, 0, .5, C, ["使う[材料]もへって"]), (4, .5, 1.1, C, ["[ニセモノ]も作りにくい"]),
    (5, 0, .4, C, ["たった[一つの穴]で"]), (5, .4, 1.08, C, ["いいことが[三つ]も！"]),
    (6, 0, .47, C, ["違いは、[ひと目]で", "伝わるほど強い"]), (6, .5, 1.14, C, ["だから今日も", "5円玉には[穴があります！]"])]
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 2, 1, 3, None, 2, 3, None], 3)
def draw(im, t):
    if t < EV["old"]:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 200), "5円玉の穴", 140, k); text(im, (540, 370), "[昔はなかった!?]", 126, k)
    if EV["old"] + .25 < t < EV["pre"]: text(im, (540, 180), "[どっちが5円!?]", 126, pop(t, EV["old"] + .25))
    if EV["pun"] < t < EV["see"]: text(im, (540, 230), "[ポンッ！]", 190, pop(t, EV["pun"]))
    a = S[3] + .05
    if a < t < EV["mat"]: tag(im, (anchor("c1", t)[0], 640), "穴なし", 56, pop(t, a), "#6B7280"); tag(im, (anchor("c5", t)[0], 640), "穴あり", 56, pop(t, a + .12), RE)
    if EV["hit"] < t < EV["mat"]: text(im, (540, 270), "[こっちだ！]", 150, pop(t, EV["hit"]))
    a = EV["mat"] + .3
    if a < t < EV["nis"] - .1: text(im, (540, 230), "材料 [約5%カット]", 112, pop(t, a)); text(im, (540, 335), "※穴の大きさからの試算", 46, pop(t, a))
    if EV["nis"] + .2 < t < EV["bye"]: tag(im, (770, 640), "ニセモノ", 60, pop(t, EV["nis"] + .2), "#6E4FA0")
    if EV["bye"] < t < EV["thr"]: text(im, (540, 260), "[バレた〜！]", 150, pop(t, EV["bye"]))
    if t < EV["crowd"]:
        for k, (a, s, c) in enumerate(zip(EV["t3"], ("① 見分けやすい", "② 材料せつやく", "③ ニセモノ防止"), (RE, "#2F80ED", GR))):
            if t > a: tag(im, (540, 230 + k * 140), s, 72, pop(t, a), c)
    if EV["crowd"] + .45 < t < EV["home"]: text(im, (540, 270), "[ひと目で分かる！]", 120, pop(t, EV["crowd"] + .45))
    if t > EV["home"] + .3: text(im, (540, 270), "[穴が、強み！]", 140, pop(t, EV["home"] + .3) * (1 + .02 * math.sin(t * 9)))
def ting(t, f=2100, g=.16): add(sfx, t, tone(f, .5, .13, BELL), g)
def sound():
    ting(.05); s_whoosh(EV["fill"] - .15, .5, .45); s_pop(EV["fill"] + .28, 300, .4); ting(EV["fill"] + .3, 1700)
    s_whoosh(EV["old"] - .1, .4, .4); t = EV["old"] + .35; k = 0
    while t < EV["pre"] - .2: ting(t + .3, (1900, 2200, 2050)[k % 3], .09); s_whoosh(t, .2, .3); t += .36; k += 1
    s_ng(S[1] + D[1] * .68, .35)
    t = EV["pre"] + .2
    while t < EV["pun"] - .1: s_tick(t, .3); add(sfx, t, tone(110, .1, .04, ((1, 1), (2, .5))), .3); t += .16
    s_thud(EV["pun"], .8); s_pop(EV["pun"], 380, .55); ting(EV["pun"] + .05, 2300, .2); s_tada(EV["pun"] + .1)
    s_pop(S[3] + .05, 420, .25); s_pop(S[3] + .17, 560, .25)
    for k in range(5): s_tick(EV["tch"] + .2 + k * .13, .2)
    s_ok(EV["hit"], .25); s_tada(EV["hit"] + .1, .1)
    for k in range(20): ting(EV["mat"] + .75 + k * .055, 1800 + 90 * (k % 5), .05)
    s_whoosh(EV["nis"] - .1, .5, .5); s_ng(EV["bye"], .4); s_whoosh(EV["bye"] + .05, .6, .5)
    for k, a in enumerate(EV["t3"]): s_pop(a, 460 + 110 * k, .35); ting(a, 1700 + 250 * k, .1)
    s_tada(EV["t3"][2] + .05); s_whoosh(EV["crowd"] - .1, .4, .4); ting(EV["crowd"] + .5, 2400, .2); s_ok(EV["crowd"] + .5)
    s_whoosh(EV["home"], .6, .7); s_tada(EV["home"] + .35, .14)
