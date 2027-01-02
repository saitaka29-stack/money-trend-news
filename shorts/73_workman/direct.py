"""ワークマン：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[ワークマン]は、"]), (0, 1, 2, ["[なぜ安い]のか?"]), (1, 0, 1, ["実は、"]), (1, 1, 2, ["[売れ残っても]、"]), (1, 2, 3, ["ほとんど", "[値下げしません]"]), (2, 0, 1, ["普通の服は、"]), (2, 1, 2, ["[流行]が終わると"]), (2, 2, 3, ["[値下げ]されます"]),
    (3, 0, 1, ["だから、お店は"]), (3, 1, 2, ["[その損]も考えて"]), (3, 2, 3, ["[値段]を決めます"]), (4, 0, 1, ["でも[作業着]は、"]), (4, 1, 2, ["流行に", "[左右されにくい]"]), (5, 0, 1, ["残っても、"]), (5, 1, 2, ["[来年]また"]), (5, 2, 3, ["[同じ値段]で", "売れるんです"]),
    (6, 0, 1, ["[値下げしない]から、"]), (6, 1, 2, ["最初から", "[安くできる]"]), (6, 2, 4, ["これがワークマンの", "[強さ]です"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "ワークマンは", 130, k); text(im, (540, 316), "[なぜ安い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["no"] < t < c[1]: p = at("w", t); bubble(im, (p[0] + 120, 520), "貼るなー!!", 92, q(e["no"]) * w, (p[0] + 30, 690), True)
    elif t < c[2]:
        if t < e["left"]: tag(im, (540, 215), "実は…", 110, q(c[1] + .05), "#3A86FF")
        elif t < e["hit"]: tag(im, (540, 215), "売れ残っても…", 92, q(e["left"]), "#4B5488")
        else: shout(im, (540, 230), "カキーン!!", 154, q(e["hit"]) * w, 6, "#FF7A00"); shout(im, (540, 470), "値下げしない!", 125, q(e["hit"] + .2), -3)
        note(im, "※値段は例です。一部、値下げする商品もあります")
    elif t < c[3]:
        if t < e["over"] + .35: tag(im, (540, 215), "普通の服は…", 96, q(c[2] + .05), "#FF5A8A")
        elif t < e["cutp"]: shout(im, (540, 225), "流行おわり", 165, q(e["over"] + .35) * w, -4, "#C9D4FF", "#2B3266")
        else: shout(im, (540, 225), "どんどん値下げ!", 118, q(e["cutp"]) * w, 5)
        note(im, "※値段は例です")
    elif t < c[4]:
        if t < e["loss"]: tag(im, (540, 215), "お店の値段の決め方", 84, q(c[3] + .05), "#8338EC")
        elif t < e["up"]: shout(im, (540, 225), "損も入れておく", 133, q(e["loss"]) * w, -4, "#E0483C")
        else: shout(im, (540, 225), "値段が上がる!", 133, q(e["up"]) * w, 5)
        note(im, "※イメージです")
    elif t < c[5]:
        if t < e["wind"] - .1: tag(im, (540, 215), "でも、作業着は…", 92, q(c[4] + .05), "#2F5FC4")
        else: shout(im, (540, 225), "ビクともしない!", 118, q(e["wind"]) * w, 4, "#2F5FC4")
    elif t < c[6]:
        if t < e["next"]: shout(im, (800, 760), "Zzz…", 120, q(c[5] + .1) * w, 10, "#FFFFFF", "#4B5488"); tag(im, (540, 215), "残っても…", 100, q(c[5] + .05), "#7C5A3A")
        elif t < e["sell"]: shout(im, (540, 225), "来年も同じ値段!", 118, q(e["next"] + .1) * w, 4, "#FF7A00")
        else: shout(im, (540, 225), "また売れる!!", 133, q(e["sell"]) * w, 5)
    elif t < e["win"]:
        if t < e["kick"]: tag(im, (540, 215), "値下げしないから…", 88, q(c[6] + .05), "#2F5FC4")
        elif t < e["low"]: shout(im, (540, 225), "損はいらない!", 133, q(e["kick"]) * w, -5, "#FF7A00")
        else: shout(im, (540, 225), "最初から安い!!", 118, q(e["low"]) * w, 4)
        note(im, "※イメージです。安さの理由はほかにもあります")
    else: shout(im, (540, 225), "値下げしない強さ!", 105, q(e["win"]) * w, 4)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (65, 69, 72, 76), (55, 59, 62, 65)], [0, 2, None, 1, 3, None, 2, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_pop(.1, 420); s_whoosh(.3, .3, .6); s_boom(e["no"], 1.0); s_boing(e["no"] + .05, 420, .28)
    s_whoosh(c[1] - .05, .4, .3); s_pop(c[1] + .05, 380); [s_pop(e["left"] - .1 + .1 * k, 300 + 60 * k, .3) for k in range(2)]; s_whoosh(e["hit"] - .32, .5, .32); s_thud(e["hit"], .9); s_glint(e["hit"] + .02, .2); s_whoosh(e["hit"] + .1, .35, .4)
    s_ok(c[2] + .05); s_sad(e["over"] + .35, .2); s_ng(e["cutp"], .28); s_thud(e["cutp"], .5); s_ng(e["cutp"] + .38, .28); s_thud(e["cutp"] + .38, .5)
    s_whoosh(c[3] - .05, .4, .3); [s_pop(c[3] + .1 + .1 * k, 360 + 80 * k, .3) for k in range(3)]; s_whoosh(e["loss"] - .25, .4, .3); s_thud(e["loss"], .9); s_riser(e["up"] - .25, .45, .25); s_boom(e["up"], .7)
    s_thud(c[4], .6); s_ok(c[4] + .1); s_jet(e["wind"] - .1, 1.5, .55); [s_boing(e["wind"] + .2 + .25 * k, 520 + 60 * k, .12) for k in range(3)]; s_glint(e["wind"] + .5, .12)
    s_pop(c[5] + .05, 260); s_whoosh(e["next"] - .1, .4, .3); s_ok(e["next"] + .15, .2); s_pop(e["next"] + .55, 520); s_boom(e["sell"], .6); [s_coin(e["sell"] + .18 * k, .17) for k in range(4)]; s_tada(e["sell"], .12)
    s_whoosh(c[6] - .05, .4, .3); s_pop(c[6] + .05, 400); s_boom(e["kick"], 1.0); s_whoosh(e["kick"] + .02, .5, .5); s_thud(e["kick"] + .32, .6); s_ok(e["low"], .2); s_coin(e["low"] + .1); s_boom(e["win"], .7); s_tada(e["win"] + .05, .16); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["no"] - .12, e["no"] + .12, 0), (e["hit"] - .3, e["hit"] + .05, 0), (e["over"] + .35, EV["cut"][3], .35), (EV["cut"][5], e["next"], .3), (e["kick"] - .2, e["kick"] + .05, 0), (e["win"] - .15, e["win"], 0))
