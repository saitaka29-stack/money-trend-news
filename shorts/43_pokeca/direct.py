"""ポケカはなぜ高い：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[ポケカ]は"]), (0, 1, 2, ["[なぜ高い]の", "でしょうか?"]), (1, 0, 2, ["実は", "[同じカード]でも"]), (1, 2, 3, ["値段が[約4倍]"]), (1, 3, 4, ["違うことがあります"]), (2, 0, 1, ["分かれ目は"]), (2, 1, 2, ["[鑑定の点数]です"]), (3, 0, 1, ["専門の会社が"]), (3, 1, 3, ["[角]、[傷]"]), (3, 3, 4, ["[印刷のズレ]まで", "調べて"]), (3, 4, 5, ["[10点満点]で", "点をつけます"]),
    (4, 0, 1, ["9点と10点は"]), (4, 1, 3, ["見た目では", "[ほとんど分かりません]"]), (5, 0, 1, ["それでも"]), (5, 1, 2, ["プロが認めた", "[最高の1枚]に"]), (5, 2, 3, ["[欲しい人]が", "集まります"]), (6, 0, 2, ["人は", "物だけでなく"]), (6, 2, 3, ["[安心]にも"]), (6, 3, 4, ["[お金を払う]のです。"])],
   [(0, 0, 1, ["Why are Pokémon cards", "[so expensive?]"]), (1, 0, .5, ["Two copies of", "the [same card]"]), (1, .5, 1, ["can sell for", "[4x the price]"]), (2, 0, 1, ["The difference?"]), (2, 1, 2, ["[A grade.]"]), (3, 0, 2, ["Experts check", "the [corners]"]), (3, 2, 3, ["the [scratches]"]), (3, 3, 3.45, ["even the [printing]"]), (3, 3.45, 4, ["and score it", "[out of 10]"]),
    (4, 0, 1, ["A 9 and a 10", "look [almost the same]"]), (5, 0, .45, ["But everyone wants"]), (5, .45, 1, ["the one experts", "called [perfect]"]), (6, 0, .5, ["People don't just", "pay for [things]"]), (6, .5, 1, ["They pay for", "[trust.]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 125), L("ポケカ", "POKÉMON CARDS"), L(170, 112), k); text(im, (540, 290), L("[なぜ高い?]", "[WHY SO EXPENSIVE?]"), L(170, 98), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22); eg = L("※値段は一例。カードはイラストです", "*Example prices. Card art is fictional")
    if t < c[1] or t >= EV["drop"]:
        d = t >= EV["drop"]; title(im, t); a, b = at("a", t), at("b", t); tag(im, (a[0], a[1] + 25), L("1万円", "$100"), 92, 1 if d else q(EV["p1"]), "#3A6FD8")
        if d or t > EV["p2"]: tag(im, (b[0], b[1] + 25), L("4万円!?", "$400?!"), L(92, 92), (1 if d else q(EV["p2"])) * w, "#E0263C")
        note(im, eg)
    elif t < c[2]:
        a, b = at("a", t), at("b", t)
        if t < EV["x4"]: tag(im, (540, 170), L("同じカードなのに…", "SAME CARD..."), L(100, 110), q(c[1] + .1), "#1A1420", YE)
        else: shout(im, (400, 230), L("約4倍!!", "4x!!"), L(210, 270), q(EV["x4"] + .1) * w, 6)
        note(im, L("※PSAの10点と9点の比較での目安。カードで差があります", "*Typical PSA 10 vs PSA 9 gap. It varies by card"))
    elif t < c[3]:
        if t < EV["kan"]: j = at("j", t); bubble(im, (400, 420), L("ふむふむ…", "Hmm..."), 90, q(c[2] + .1), (j[0], j[1]))
        else: shout(im, (540, 300), L("鑑定!!", "GRADED!!"), L(250, 210), q(EV["kan"]) * w, 5, "#FFE03A", "#2B1F4F")
    elif t < c[4]:
        if t < EV["sco"] - .1:
            tag(im, (540, 150), L("きびしいチェック!", "STRICT CHECK!"), 100, q(c[3] + .05), "#1A1420", YE)
            for i, (e, s) in enumerate(zip(("k1", "k2", "k3"), L(("角 OK", "傷 OK", "ズレ OK"), ("CORNERS", "SURFACE", "PRINT")))): tag(im, ((200, 540, 880)[i], 340), s, L(74, 56), q(EV[e] + .1), "#1FBF5B")
        else: shout(im, (540, 240), L("10点満点!!", "PERFECT 10!!"), L(190, 180), q(EV["sco"]) * w, 5)
    elif t < c[5]:
        k = at("k", t); tag(im, (540, 170), L("ちがい、分かる?", "SPOT THE DIFFERENCE?"), L(110, 76), q(c[4] + .05), "#1A1420", YE)
        if t > EV["look"]: shout(im, (540, 420), L("分からん!!", "NO IDEA!!"), L(180, 190), q(EV["look"]) * w, -5, "#FF7A00")
        else: shout(im, (540, 420), "??", 170, q(c[4] + .3) * w, 8, "#3A86FF")
    elif t < c[6]:
        n = at("n", t)
        if t > EV["pro"] and t < EV["fns"]: shout(im, (540, 180), L("最高の1枚!!", "THE BEST ONE!!"), L(170, 160), q(EV["pro"]) * w, 4)
        if t > EV["fns"]: shout(im, (540, 180), L("ほしい〜!!", "I WANT IT!!"), L(190, 190), q(EV["fns"]) * w, 5); bubble(im, (900, n[1] - 90), L("あと1点…", "So close..."), L(58, 56), q(EV["fns"] + .3), (n[0], n[1] + 20))
    else:
        if t < EV["saf"]: b = at("b", t); bubble(im, (400, 360), L("これ、本物?", "Is it legit?"), 90, q(c[6] + .1), (b[0], b[1] - 20))
        else: shout(im, (540, 210), L("安心を買う!!", "TRUST = VALUE!!"), L(170, 150), q(EV["saf"]) * w, 5, "#1FBF5B")
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (67, 71, 74, 79)], [0, 2, 1, 3, None, 2, 3, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(.02, L(.6, .2)); s_pop(e["p1"], 480, .35); s_boom(e["p2"], L(.9, .3)); s_coin(e["p2"] + .05, L(.3, .12)); s_boing(e["p2"] + .25, 280, L(.25, .08))
    s_whoosh(c[1] - .05, .3, .3); [s_pop(c[1] + .25 + .35 * k, 500 + 60 * k, .2) for k in (0, 1)]; s_boom(e["x4"], .9); [(s_thud(e["x4"] + .09 * k, .5), s_coin(e["x4"] + .09 * k, .2)) for k in range(4)]
    s_whoosh(c[2] - .05, .3, .3); s_boom(e["kan"], 1); s_glint(e["kan"] + .1, .12); s_whoosh(c[3], .3, .3); [s_ok(e[k] + .1, .2) for k in ("k1", "k2", "k3")]; s_riser(e["k3"] + .25, max(.3, e["sco"] - e["k3"] - .3), .3); s_boom(e["sco"], 1); s_tada(e["sco"] + .08, .16)
    n = int((e["look"] - c[4] - .1) / .3); [s_tick(c[4] + .15 + .3 * k, .4) for k in range(n)]; s_ng(e["look"], .35); s_boing(e["look"] + .1, 240, .3); s_whoosh(c[5] - .05, .3, .3); s_glint(e["pro"], .16); s_thud(e["pro"], .5); [s_thud(e["fns"] + .13 * k, .4) for k in range(5)]; s_tada(e["fns"] + .1, .1)
    s_whoosh(c[6] - .05, .3, .3); s_pop(c[6] + .15, 380, .3); s_boom(e["saf"], .9); s_tada(e["saf"] + .05, .16); [s_coin(e["saf"] + .7 + .17 * k, .12) for k in range(5)]; s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .2, 0), (e["p2"] - .12, e["p2"], 0), (e["x4"] - .15, e["x4"], 0), (e["kan"] - .15, e["kan"], 0), (e["sco"] - .15, e["sco"], 0), (e["look"], e["look"] + .5, .1), (e["saf"] - .2, e["saf"], 0))
