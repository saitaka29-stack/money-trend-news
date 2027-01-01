"""ピザのタトゥー：字幕・描き文字・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
_c = [(0, 0, 1, ["お店のロゴの", "[タトゥー]を入れたら"]), (0, 1, 2, ["ピザが[100年無料]"]), (1, 0, 1, ["2018年、"]), (1, 1, 1.5, ["[ロシア]のピザ店が"]), (1, 1.5, 2, ["[本当に]やりました"]), (2, 0, 1, ["1年に[最大100枚]を"]), (2, 1, 2, ["なんと"]), (2, 2, 3, ["[100年分]です"]),
    (3, 0, 1, ["すると、"]), (3, 1, 1.68, ["本当に[タトゥー]を", "入れる人が"]), (3, 1.68, 2, ["[続出!]"]), (4, 0, 1, ["お店は"]), (4, 1, 1.52, ["たった[5日ほど]で"]), (4, 1.52, 2, ["受付を[終了]しました"]),
    (5, 0, 1, ["それでも、"]), (5, 1, 1.49, ["ピザをもらえることに", "なったのは"]), (5, 1.49, 2, ["[381人]"]), (6, 0, 1, ["特典は、"]), (6, 1, 1.5, ["[最大でいくら]かかるかを"]), (6, 1.5, 2, ["[決めてから]", "出しましょう"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "ロゴのタトゥーで", 112, k); text(im, (540, 315), "[ピザ100年無料!?]", 118, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > e["ink"]: shout(im, (740, 560), "ペタッ!!", 180, q(e["ink"]) * (w if t < e["free"] else 1), 8) if t < e["free"] else shout(im, (640, 1330), "100年無料!!", 165, q(e["free"]) * w, 5)
    elif t < c[2]:
        text(im, (540, 150), "[2018年・ロシア]", 104, .8 + .2 * q(c[1]))
        if t > e["real"]: shout(im, (540, 330), "本当にやった!!", 148, q(e["real"]) * w, 5)
        else: bubble(im, (420, 560), "100年無料だよ!", 64, q(c[1] + .6), (370, 860)) if t > c[1] + .6 else None
    elif t < c[3]:
        if t < e["hun"]: text(im, (540, 250), "1年で[最大100枚]", 118, .8 + .2 * q(c[2]))
        elif t < e["yrs"]: text(im, (540, 250), "100枚 × [100年]は…", 108, .8 + .2 * q(e["hun"]))
        else: shout(im, (540, 270), "最大1万枚!!", 205, q(e["yrs"]) * w, 5)
    elif t < c[4]:
        for k, (x, y) in enumerate(((250, 560), (800, 500), (520, 430))):
            a = c[3] + .25 + k * .5
            if a < t < e["alot"]: shout(im, (x, y), "ペタッ!", 130, q(a), (8, -8, 5)[k], "#FF3D7F")
        if t > e["alot"]: shout(im, (540, 270), "続出!!", 300, q(e["alot"]) * w, 6)
    elif t < c[5]:
        if t < e["cls"]: bubble(im, (300, 900), "多すぎる…!", 64, q(c[4] + .3), (480, 1000), True) if t > c[4] + .3 else None
        else: shout(im, (540, 300), "受付終了!!", 205, q(e["cls"]) * w, -5)
    elif t < c[6]:
        if t < e["num"]: text(im, (540, 230), "もらえる人、[何人?]", 104, .8 + .2 * q(c[5]))
        else: shout(im, (540, 280), "381人!!", 290, q(e["num"]) * w, 6)
    elif t < e["brk"]:
        if t < e["dec"]:
            if t > e["maxq"] - .3: text(im, (540, 190), "381人 × 最大1万枚 =", 92, .8 + .2 * q(e["maxq"] - .3)); shout(im, (540, 370), "最大381万枚!?", 158, q(e["maxq"] + .2) * w, 4) if t > e["maxq"] + .2 else None
            text(im, (540, 1838), "※全員が100年間、上限まで受け取った場合の単純計算", 38)
        else: shout(im, (540, 270), "先に計算!!", 205, q(e["dec"]) * w, 5, "#1FBF5B")
    else: title(im, t)

MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 2, None, 3, 1, None, 2, 3], -1)
def s_stamp(t, g=.6): s_thud(t, g); s_pop(t + .01, 240, g * .5); add(sfx, t, noise(.06, .012, 2), g * .5)
def sound():
    c, e = EV["cut"], EV
    s_whoosh(.05, .4, .27); s_stamp(e["ink"] + .05, .9); s_boom(e["ink"] + .05, .6); s_boom(e["free"], .7); s_tada(e["free"] + .05, .16); [s_thud(e["free"] + .45 + k * .1, .16) for k in range(8)]
    s_tada(c[1] + .05, .09); s_pop(c[1] + .6, 440, .28); s_boom(e["real"], .8); s_boing(e["real"] + .15, 300, .15)
    for k in range(16): s_thud(c[2] + .2 + k * (e["yrs"] - c[2] - .5) / 16, .14 + .008 * k); s_pop(c[2] + .2 + k * (e["yrs"] - c[2] - .5) / 16, 240 + 26 * k, .12)
    s_riser(e["yrs"] - .4, .36, .4); s_boom(e["yrs"], .9); s_coin(e["yrs"] + .15, .15)
    for k in range(7): s_stamp(c[3] + .25 + k * .3, .45)
    s_boom(e["alot"], .8); s_tada(e["alot"] + .05, .13)
    for k in range(5): s_tick(e["day"] - .1 + k * .2, .3); s_pop(e["day"] - .1 + k * .2, 500, .14)
    s_boing(c[4] + .3, 420, .2); s_whoosh(e["cls"] - .1, .5, .25); s_boom(e["cls"] + .14, 1.0); s_ng(e["cls"] + .4, .2)
    s_pop(c[5] + .1, 400, .25); s_riser(e["num"] - .6, .55, .4); s_boom(e["num"], .9); s_tada(e["num"] + .05, .18); s_glint(e["num"] + .2, .07)
    s_thud(c[6], .4); [s_tick(e["maxq"] - .3 + k * .07, .25) for k in range(6)]; s_boom(e["maxq"] + .2, .7); s_sad(e["maxq"] + .35, .13); s_ok(e["dec"], .2); s_tada(e["dec"] + .08, .14); s_whoosh(e["brk"] - .02, .6, .34)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["ink"] + .2, 0), (e["yrs"] - .15, e["yrs"], 0), (e["cls"] - .1, e["cls"] + .6, 0), (e["num"] - .25, e["num"], 0), (e["maxq"] - .1, e["dec"], .3)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
