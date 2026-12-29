"""45度回しただけ：描き文字・吹き出し・字幕・音"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["この[新商品]"]), (0, 1, 2, ["[45度回した]だけです"]), (1, 0, 1, ["[カナダ]に"]), (1, 1, 2, ["昔からある[四角い]", "シリアルがありました"]), (2, 0, 1, ["でも[地味]で"]), (2, 1, 2, ["話題に[ならない]"]),
    (3, 0, 2, ["すると[広告会社の若者]が"]), (3, 2, 3, ["1粒を回して", "[冗談]を言います"]), (3, 3, 4, ["「ほら、[ダイヤ型]」"]), (4, 0, 1, ["会社は[本当に]"]), (4, 1, 2, ["[新しいダイヤ型]として", "宣伝しました"]),
    (5, 0, 1, ["[中身は同じ]なのに"]), (5, 1, 2, ["最初の[1か月]で"]), (5, 2, 3, ["売上が[18%増えた]と", "言われています"]), (6, 0, 1, ["同じ[中身]でも"]), (6, 1, 2, ["[見せ方]で"]), (6, 2, 3, ["[注目は作れる]"])]
else: _c = [(0, 0, .42, ["This [new product]"]), (0, .42, 1, ["was just rotated", "[45 degrees]"]), (1, 0, 1, ["[Canada] had", "a [square cereal]"]), (1, 1, 2, ["for [decades]"]), (2, 0, 1, ["But it was [plain]"]), (2, 1, 2, ["and [nobody] talked", "about it"]),
    (3, 0, 1, ["Then a young", "[ad intern]"]), (3, 1, 3, ["[turned one piece]", "and joked"]), (3, 3, 4, ["\"Look, it's", "[a diamond!]\""]), (4, 0, .45, ["The company [really]", "advertised it"]), (4, .45, 1, ["as the [new]", "[diamond shape]"]),
    (5, 0, .5, ["[Same cereal] inside"]), (5, .5, 1, ["but sales reportedly"]), (5, 1, 2, ["rose [18%] in", "the first month"]), (6, 0, 1, ["[Same] product"]), (6, 1, 2, ["[New] angle"]), (6, 2, 3, ["That's how you", "[get attention]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 170), "この[新商品]、", 116, k); text(im, (540, 320), "[45°]回しただけ!?", 118, k)
    else: text(im, (540, 170), "THEY JUST", 116, k); text(im, (540, 320), "[TURNED IT 45°?!]", 116, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > e["spin"] + .1 and t < e["ts"]: shout(im, (860, 560), L("クルッ!", "SPIN!"), L(120, 140), q(e["spin"] + .1), -10, "#3A86FF")
        if t > e["spin"] + .35: shout(im, (800, 1400), L("新発売!!", "NEW!!"), L(140, 190), q(e["spin"] + .35) * w, 8)
        if t > e["ts"]: m = at("me", t); bubble(im, (300, 540), L("いや、同じだろ!", "It's the same!"), 62, q(e["ts"]), m, True)
    elif t < c[2]:
        tag(im, (250, 140), L("カナダ", "CANADA"), 76, q(c[1] + .05), "#E63946")
        if t > c[1] + .8: bubble(im, (330, 520), L("昔からいます", "Been here forever"), 58, q(c[1] + .8), at("pc", t))
    elif t < c[3]:
        shout(im, (540, 270), L("シーン…", "SILENCE..."), L(210, 190), q(c[2] + .1), 0, "#6B7890")
        if t > c[2] + .6: p = at("p", t); bubble(im, (540, 525), L("だれも見てない…", "Anyone...?"), 56, q(c[2] + .6), p)
    elif t < c[4]:
        if t < e["b3"]: tag(im, (300, 130), L("会議中", "MEETING"), 64, q(c[3] + .05), "#3A6FD8"); bubble(im, (350, 440), L("回してみたら?", "What if we turn it?"), 58, q(c[3] + 1.0), at("y", t)) if t > c[3] + 1.0 else None
        else: shout(im, (540, 960), L("ダイヤ型!!", "DIAMOND!!"), L(185, 200), q(e["b3"] + .05) * w, 5, "#FF3D7F")
    elif t < c[5]:
        o, n = at("o", t), at("n", t); text(im, (540, 160), L("[本当に]広告しちゃった", "THEY [REALLY] DID IT"), L(94, 96), q(c[4] + .05)) if t < e["h4"] else shout(im, (540, 210), L("新登場!!", "BRAND NEW!!"), L(200, 170), q(e["h4"]) * w, 5)
        tag(im, (o[0], o[1] + 10), L("古い四角", "OLD SQUARE"), 46, q(c[4] + .15), "#6B7890"); tag(im, (n[0], n[1] + 10), L("新ダイヤ型", "NEW DIAMOND"), 46, q(c[4] + .25), "#FF7A00")
    elif t < c[6]:
        if t < e["r18"]: text(im, (540, 190), L("[中身は同じ]なのに…", "[SAME] INSIDE, BUT..."), L(110, 100), q(c[5] + .05)); m = at("mid", t); shout(im, m, "=", 130, q(c[5] + .45), 0, "#FFB400")
        else: shout(im, (540, 270), "+18%", L(262, 330), q(e["r18"]) * w, 7)
        tag(im, at("a", t), L("四角", "SQUARE"), 54, q(c[5] + .1), "#6B7890"); tag(im, at("b", t), L("ダイヤ型", "DIAMOND"), 54, q(c[5] + .2), "#FF3B3B")
        text(im, (540, 1838), L("※発売後1か月。資料によって数字に違いがあります", "*First month. Figures vary by source"), 38)
    elif t < e["brk"]:
        if t < e["h6"]: text(im, (540, 230), L("同じ[中身]でも…", "SAME [PRODUCT]..."), 120, q(c[6] + .05))
        else: shout(im, (540, 270), L("見せ方!!", "NEW ANGLE!!"), L(250, 200), q(e["h6"]) * w, 6)
    else: title(im, t)

MUSIC = ([(62, 66, 69, 74), (59, 62, 66, 71), (55, 59, 62, 67), (57, 61, 64, 69)], [0, 3, None, 2, 0, 3, 2, None], 0)
def s_click(t, g=.4): add(sfx, t, noise(.05, .008) + .6 * tone(1500, .08, .02), g); add(sfx, t + .03, tone(2200, .1, .03), g * .5)
def s_crunch(t, g=.25): [add(sfx, t + k * .035, noise(.05, .012, 2), g) for k in range(4)]
def sound():
    c, e = EV["cut"], EV
    s_crunch(0, .3); s_whoosh(e["spin"], .5, .32); s_click(e["spin"] + .3); s_boom(e["spin"] + .32, .8); s_tada(e["spin"] + .38, .15); s_boing(e["ts"], 260, .28)
    s_whoosh(c[1] - .05, .4, .3); s_thud(c[1] + .02, .35); s_crunch(c[1] + .5); s_pop(c[1] + .8, 420, .3)
    s_sad(c[2] + .15, .22); s_pop(c[2] + .6, 300, .2)
    s_whoosh(c[3] - .05, .4, .3); s_pop(c[3] + 1.0, 460, .3); s_whoosh(e["b3"] - .1, .5, .3); s_click(e["b3"] + .15); s_boom(e["b3"] + .18, .75); s_glint(e["b3"] + .25, .1)
    s_whoosh(c[4] - .05, .4, .3); s_click(c[4] + .4); s_boom(e["h4"], .6); s_tada(e["h4"] + .06, .16)
    s_whoosh(c[5] - .05, .4, .3); s_ok(c[5] + .45); s_riser(e["r18"] - .4, .38, .35); s_boom(e["r18"], .9); [s_coin(e["r18"] + .12 + k * .17, .13) for k in range(6)]
    s_whoosh(c[6] - .05, .35, .3); s_whoosh(e["h6"] - .05, .45, .3); s_click(e["h6"] + .22); s_boom(e["h6"] + .24, .8); s_tada(e["h6"] + .3, .17); s_whoosh(e["brk"], .4, .32); s_click(e["brk"] + .3, .3)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["spin"] + .5, 0), (c[2], c[3], .12), (e["b3"] - .2, e["b3"] + .15, 0), (e["r18"] - .3, e["r18"], 0), (e["h6"] - .25, e["h6"] + .2, 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
