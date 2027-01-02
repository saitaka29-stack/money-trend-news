"""香水：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[香水]は、", "なぜ[高い]のか?"]), (0, 2, 4, ["[中身が高い]から、", "とは限りません"]), (1, 0, 1, ["[1万円]の香水なら、"]), (1, 1, 3, ["中身の液体は、[およそ", "200円]とも言われています"]), (2, 0, 2, ["では、", "[残りの9800円]は、"]), (2, 2, 3, ["[どこへ]行くのか?"]),
    (3, 0, 1, ["きれいな[びんと箱]、"]), (3, 1, 2.9, ["[広告]、"]), (3, 2.9, 4, ["そして、[作る会社]の", "経費と利益"]), (4, 0, 2, ["大きいのは、", "[お店の分]"]), (4, 2, 4, ["経費と利益で、", "[約4000円]です"]), (5, 0, 2, ["香りは、[画面]では", "[伝わらない]"]), (5, 2, 4, ["だから、[見せ方と売り場]に", "お金をかけます"]),
    (6, 0, 1, ["[香水の値段]は、"]), (6, 1, 2, ["香りを[「欲しい」]に", "変えるための値段です"])], [])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "香水は", 150, k); text(im, (540, 326), "[なぜ高い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22); ex = "※海外の試算（2012年・100ドルの香水）を1万円に置きかえた例"
    if t < c[1] or t >= e["loop"]:
        if e["no"] < t < c[1]: shout(im, (540, 230), "中身じゃない!?", 138, q(e["no"]) * w, 4)
        else: title(im, t)
    elif t < c[2]:
        if t > e["low"]: shout(im, (540, 215), "中身 約200円!?", 128, q(e["low"]) * w, 4)
        else: tag(im, (540, 215), "中身の液体は…?", 94, q(c[1] + .05), "#D8447F")
        text(im, (540, 1838), ex, 34)
    elif t < c[3]:
        if t < e["where"]: shout(im, (540, 215), "残り9,800円", 145, q(c[2] + .1) * w, -4, "#FF7A00")
        else: shout(im, (540, 215), "消えた!?", 190, q(e["where"]) * w, 5)
    elif t < c[4]:
        tag(im, (540, 190), "お金の行き先", 96, q(c[3] + .05), "#7A4FE0")
        tag(im, (265, 385), "びんと箱", 56, q(c[3] + .2), "#D8447F"); tag(im, (815, 385), "広告", 56, q(e["ad"]), "#2F7FD8"); tag(im, (540, 1470), "作る会社の経費と利益", 54, q(e["co"]), "#D9861F")
    elif t < c[5]:
        if t < e["yen"]: tag(im, (540, 200), "大きいのは…", 92, q(c[4] + .05), "#D8324A")
        else: shout(im, (540, 215), "約4,000円!!", 172, q(e["yen"]) * w, 4)
        text(im, (540, 1838), ex, 34)
    elif t < c[6]:
        if t < e["cant"]: bubble(im, (350, 250), "くんくん…", 74, q(c[5] + .1), at("p", t))
        elif t < e["show"]: shout(im, (540, 215), "におわない!!", 160, q(e["cant"]) * w, 4, "#5B6BD8")
        elif t > e["show"] + .2: shout(im, (540, 1030), "いい香り〜♪", 120, q(e["show"] + .2) * w, 4, "#FF3D7F")
    elif t < e["want"]: tag(im, (540, 215), "値段の正体は…", 100, q(c[6] + .05), "#D8447F")
    else: shout(im, (540, 215), "欲しい〜!!", 190, q(e["want"]) * w, 5, "#FF3D7F")
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)], [0, 2, None, 3, 1, None, 2, 3], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_glint(.15, .1); s_pop(e["in"], 500, .3); s_ng(e["no"], .34); s_boom(e["no"], .6)
    s_pop(c[1] + .05, 380); s_boing(_t(1, 1) + S[1], 420, .25); s_boom(e["low"], .9); s_coin(e["low"] + .1); s_coin(e["low"] + .28)
    s_thud(c[2] + .1, .5); s_whoosh(e["go"], .7, .6); [s_coin(e["go"] + .07 * k, .08) for k in range(7)]; s_sad(e["where"] + .05, .2)
    [s_pop(a, 380 + 60 * k, .32) for k, a in enumerate((c[3] + .05, c[3] + .5, e["ad"] - .05))]; s_thud(e["co"], .55); [s_coin(c[3] + .5 + .42 * k, .07) for k in range(7)]
    s_pop(c[4] + .05, 360); [s_coin(e["shop"] + .1 + .07 * k, .09) for k in range(12)]; s_riser(e["yen"] - .4, .38, .3); s_boom(e["yen"], 1.0); s_coin(e["yen"] + .15, .25); s_tada(e["yen"] + .2, .1)
    [s_whoosh(c[5] + .1 + .22 * k, .16, .18) for k in range(2)]; s_sad(e["cant"], .24); s_whoosh(e["show"] - .1, .5, .3); s_glint(e["show"] + .15, .12); s_tada(e["show"] + .3, .1)
    s_pop(c[6] + .05, 420); s_riser(e["want"] - .35, .33, .3); s_boom(e["want"] - .12, .45); s_tada(e["want"] + .9, .14); [s_pop(e["want"] + 1.0 + .12 * k, 500 + 50 * k, .18) for k in range(7)]; s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["no"] - .2, e["no"] + .1, 0), (e["low"] - .25, e["low"], 0), (e["where"] - .1, e["where"] + .7, .1), (e["yen"] - .3, e["yen"], 0), (e["cant"] - .1, e["cant"] + .6, .15), (e["want"] - .25, e["want"], 0))
