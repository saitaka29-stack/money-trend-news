"""チューリップの球根：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[玉ねぎ]だと思って", "食べたら、"]), (0, 1, 2, ["[超高級品]でした"]), (1, 0, 1, ["正体は、"]), (1, 1, 2, ["[チューリップの球根]"]), (2, 0, 1, ["[作り話]とも言われますが、"]), (2, 1, 2, ["[値段]は本当に", "すごかった"]), (3, 0, 1, ["[約400年前]のオランダで、"]), (3, 1, 2, ["職人の[年収10年分]を"]), (3, 2, 3, ["[超えた球根]も", "あったんです"]),
    (4, 0, 1, ["みんな、"]), (4, 1, 2, ["[もっと高く売れる]と"]), (4, 2, 3, ["思って[買った]"]), (5, 0, 2, ["でも[次に買う人]が消え、"]), (5, 2, 3, ["値段は"]), (5, 3, 4, ["一気に[急落]"]), (6, 0, 1, ["[値段を支える]のは、"]), (6, 1, 2, ["[次に買う人]だ"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "その玉ねぎ、", 138, k); text(im, (540, 335), "[超高級品!?]", 160, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if t >= e["loop"] or t < e["lux"]:
            title(im, t)
            if t < c[1] and t > e["bite"]: shout(im, (700, 600), "ガブッ!!", 150, q(e["bite"]) * w, 8)
        else: shout(im, (540, 230), "それ高いやつ!!", 148, q(e["lux"]) * w, 5)
        note(im, "※有名な言い伝え。実話ではないと見られています")
    elif t < c[2]:
        if t < e["bloom"]: tag(im, (540, 215), "玉ねぎじゃない…?", 92, q(c[1] + .05), "#3E7BD6")
        else: shout(im, (540, 225), "チューリップ!!", 146, q(e["bloom"]) * w, 5, "#E8508A")
    elif t < c[3]:
        if t < e["real"] - .1: tag(im, (540, 205), "食べた話は…", 92, q(c[2] + .05), "#5B4A8A"); shout(im, (540, 480), "作り話?", 170, q(c[2] + .45) * w, -8)
        else: shout(im, (540, 190), "値段は本当!!", 158, q(e["real"]) * w, 5, "#FF9A00")
    elif t < c[4]:
        if t < e["ten"] - .3: tag(im, (540, 205), "約400年前 オランダ", 88, q(c[3] + .05), "#26356B")
        elif t < e["over"]: n = max(1, min(10, int((t - e["ten"] + .35) / .11) + 1)); shout(im, (540, 220), f"年収{n}年分!", 158, q(e["ten"] - .3), 4, "#FF9A00")
        else: shout(im, (540, 220), "球根の勝ち!!", 160, q(e["over"]) * w, 5)
        p = at("b", t); tag(im, (p[0], p[1] - 90), "球根1個", 54, q(c[3] + .3), "#A9652B")
        if t > e["ten"]: p = at("s", t); tag(im, (p[0], p[1] - 80), "給料10年分", 54, q(e["ten"]), "#1FBF5B")
        note(im, "※一番高い時期の、一部の球根の話です")
    elif t < c[5]:
        k = [e["high"], e["high"] + .5, e["buy"] + .1]; n = (t > k[1]) + (t > k[2])
        if t < e["high"]: tag(im, (540, 205), "もうかるらしい!", 92, q(c[4] + .05), "#3E7BD6")
        else: shout(im, (540, 205), ("もっと上がる!!", "まだ上がる!!", "買ったー!!")[n], 148, q(k[n]) * w, 5, "#FF9A00" if n < 2 else "#FF3B3B")
        p = at("b", t); tag(im, (p[0], p[1] - 60), ("値段 1倍", "値段 3倍", "値段 10倍!")[n], 64, q(k[n] if n else c[4] + .1), "#E0483C"); note(im, "※倍率はイメージです")
    elif t < e["fall"] - .1:
        if t < e["gone"]: p = at("p", t); bubble(im, (540, 420), "次、買う人~?", 74, q(c[5] + .1), (p[0], p[1] - 20))
        else: shout(im, (540, 240), "誰もいない…", 158, q(e["gone"]) * w, -4, "#C9B8FF", "#2B1F52")
    elif t < c[6]:
        if t < e["floor"]: shout(im, (540, 200), "うわああー!!", 158, q(e["fall"] - .05) * w, -6)
        else: shout(im, (540, 210), "大暴落!!", 210, q(e["floor"]) * w, 6)
    else:
        if t < e["next"]: tag(im, (540, 205), "値段を支えるのは…", 90, q(c[6] + .05), "#8338EC")
        else: shout(im, (540, 205), "次に買う人!!", 162, q(e["next"]) * w, 5)
# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 2, 1, 3, None, 2, 1, None], 0)
def tk(a, b, d=.25): [s_tick(a + k * d, .28) for k in range(int((b - a) / d))]
def sound():
    c, e = EV["cut"], EV; s_pop(.02, 420, .2); add(sfx, e["bite"], noise(.25, .05, 2), 1.0); s_thud(e["bite"], .7); s_boing(e["bite"] + .1, 520, .2); tk(e["bite"] + .4, e["lux"] - .2); s_boom(e["lux"], 1.0); s_ng(e["lux"] + .15, .2); s_boing(e["lux"] + .3, 420, .2)
    s_whoosh(c[1], .4, .3); s_riser(e["bloom"] - .5, .45, .25); s_boom(e["bloom"], .7); s_tada(e["bloom"], .15); s_glint(e["bloom"] + .1, .12)
    s_whoosh(c[2], .4, .3); s_thud(c[2] + .45, .7); s_boom(e["real"], .8); [s_pop(e["real"] + k * .11, 300 + 70 * k, .24) for k in range(8)]; s_tada(e["real"] + .95, .12)
    s_whoosh(c[3], .4, .3); [(s_coin(e["ten"] - .33 + k * .11, .12), s_thud(e["ten"] - .33 + k * .11, .2)) for k in range(10)]; s_boom(e["over"], .9); s_boing(e["over"] + .1, 240, .3)
    s_pop(c[4] + .05, 420); [(s_whoosh(x - .2, .4, .25), s_coin(x, .2), s_boing(x, 360 + 90 * i, .22)) for i, x in enumerate((e["high"], e["high"] + .5, e["buy"] + .1))]; s_tada(e["buy"] + .15, .12)
    s_pop(c[5] + .1, 480); [s_pop(e["gone"] + k * .05, 620 - 50 * k, .22) for k in range(8)]; s_sad(e["gone"] + .2, .2); s_whoosh(e["fall"] - .1, .6, .3)
    n = int((e["floor"] - e["fall"]) * R); add(sfx, e["fall"], np.sin(2 * np.pi * np.cumsum(np.geomspace(1300, 160, n)) / R) * np.minimum(1, (n - np.arange(n)) / 900), .22); s_boom(e["floor"], 1.2); s_thud(e["floor"] + .02, .8); add(sfx, e["floor"], noise(.6, .15, 4), .5)
    tk(c[6] + .1, e["next"] - .3); s_riser(e["next"] - .5, .45, .25); s_boom(e["next"], .9); s_tada(e["next"] + .1, .15); [s_coin(e["next"] + .3 + k * .1, .08) for k in range(7)]; s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (0, e["bite"] + .3, .1), (e["lux"] - .2, e["lux"] + .3, 0), (e["bloom"] - .2, e["bloom"], 0), (e["over"] - .1, e["over"] + .05, 0), (e["gone"] - .05, e["floor"] + .5, 0), (e["next"] - .5, e["next"], 0))
