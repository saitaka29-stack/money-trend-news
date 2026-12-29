"""茶色のチョコ：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())     # 吹き出し・描き文字・音の部品
if JA: _c = [(0, 0, 1, ["[茶色のチョコ]だけ、"]), (0, 1, 2, ["[全部抜いて]ください"]), (1, 0, 1, ["1980年代、"]), (1, 1, 1.5, ["人気バンドの[契約書]に"]), (1, 1.5, 2, ["[本当にあった]一文です"]),
    (2, 0, 1, ["ただの[わがまま]に", "見えますよね"]), (3, 0, 1, ["でもボーカルは、"]), (3, 1, 2, ["[安全のため]だったと", "語っています"]), (4, 0, 1, ["楽屋に[茶色]があれば"]), (4, 1, 2, ["契約書を", "[読んでいない証拠]"]),
    (5, 0, 1.45, ["だから、重い[機材]や", "[舞台]を"]), (5, 1.45, 2, ["[全部点検]し直した", "そうです"]), (6, 0, 1, ["[小さな確認]が、"]), (6, 1, 2, ["[大きな事故]を", "防ぎます。"])]
else: _c = [(0, 0, .47, ["[No brown candies]"]), (0, .47, 1, ["Take out", "[every single one]"]), (1, 0, .33, ["In the [1980s],"]), (1, .33, 1, ["that line was [really] in", "a rock band's [contract]"]),
    (2, 0, 1, ["Sounds like", "a [diva move], right?"]), (3, 0, .45, ["But the singer said"]), (3, .45, 1, ["it was about [safety]"]), (4, 0, .51, ["If he saw", "[a brown one] backstage,"]), (4, .51, 1, ["[nobody had read]", "the contract"]),
    (5, 0, .5, ["So they would [recheck]"]), (5, .5, 1, ["the whole", "[giant stage]"]), (6, 0, .45, ["[One tiny check]"]), (6, .45, 1, ["can stop", "[one huge mistake.]"])]
CAP = [(i, _t(i, a) / D[i] if JA else a, _t(i, b) / D[i] if JA else b, C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 175), "[茶色]のチョコだけ", 110, k); text(im, (540, 335), "[禁止!?]", 175, k)
    else: text(im, (540, 175), "NO [BROWN]", 150, k); text(im, (540, 335), "[CANDY] ALLOWED?!", 104, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if t > e["b0"]: shout(im, (540, 1390), L("お前だけ!!", "YOU'RE OUT!!"), L(170, 165), q(e["b0"]) * w, -5); bubble(im, (850, 830), L("なんで!?", "WHY ME?!"), L(80, 74), q(e["b0"] + .35), (at("hr", t)[0] + 90, at("hr", t)[1] + 110), True)
        title(im, t)
    elif t < c[2]:
        tag(im, (540, 110), L("1980年代 アメリカ", "USA, 1980s"), 70, q(c[1] + .05), "#3A6FD8")
        if t < e["b1"]: shout(im, (540, 300), L("ギュイーン!!", "WHEEEE!!"), L(150, 180), q(c[1] + .15) * w, 6)
        elif t > e["b1"] + .7: shout(im, (850, 1500), L("本当です", "TRUE STORY"), L(100, 105), q(e["b1"] + .7), -8, "#FFE03A")
    elif t < c[3]:
        shout(im, (540, 230), L("わがまま!?", "WHAT A DIVA!!"), L(180, 165), q(c[2] + .05) * w, 5)
        if t > c[2] + .5: bubble(im, (800, 470), L("めんどくさっ!", "Seriously?!"), 66, q(c[2] + .5), (at("st", t)[0] + 60, at("st", t)[1]))
    elif t < c[4]:
        if t < e["b3"]: bubble(im, (540, 300), L("実は理由がある", "There's a reason."), L(84, 84), q(c[3] + .1), at("sg", t))
        else: shout(im, (540, 230), L("安全のため!!", "FOR SAFETY!!"), L(165, 185), q(e["b3"]) * w, 5, "#1FBF5B")
    elif t < c[5]:
        if e["find"] < t: shout(im, (540, 200), L("茶色、発見!!", "BROWN SPOTTED!!"), L(145, 145), q(e["find"]) * w, 5)
        if t > e["find"] + .3 and t < e["b4"]: bubble(im, (820, 430), L("見つかった!", "Uh-oh!"), 62, q(e["find"] + .3), at("hr", t))
        if t > e["b4"] + .15: shout(im, (540, 1400), L("読んでない!!", "NOBODY READ IT!!"), L(150, 140), q(e["b4"] + .15) * w, -4, "#FFE03A")
    elif t < c[6]:
        text(im, (540, 185), L("[総点検]スタート!", "[FULL CHECK!]"), L(118, 140), q(c[5] + .1))
        for i, k in enumerate(e["chk"]):
            if t > k: p = at(f"c{i}", t); tag(im, (p[0], p[1] + 10), "OK", 48, q(k), "#1FBF5B")
        if t > e["chk"][4] + .1: bubble(im, (L(790, 800), 1230), L("ヨシ!", "Clear!"), 74, q(e["chk"][4] + .1), (at("hr", t)[0] + 60, at("hr", t)[1] + 40))
    elif t < e["brk"]:
        if t < e["b6"] - .1: tag(im, (at("hr", t)[0], at("hr", t)[1] - 40), L("小さな確認", "TINY CHECK"), 66, q(c[6] + .1), "#7A4422")
        elif t > e["hit"]: shout(im, (540, 250), L("ストップ!!", "STOP!!"), L(200, 260), q(e["hit"]) * w, 6)
        if t > e["hit"] + .4: tag(im, (at("big", t)[0] - 20, 470), L("セーフ!", "SAFE!"), 72, q(e["hit"] + .4), "#1FBF5B")
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (55, 59, 62, 67), (53, 57, 60, 65), (55, 59, 62, 67)], [0, 0, 2, None, 3, 2, None, 1], 0)
def s_guitar(t, d=1.2, g=.16):
    n = int(d * R); q = np.arange(n) / R; f = 220 * 2 ** (np.interp(q, [0, .25, .5, d], [0, 7, 12, 14]) / 12) * (1 + .012 * np.sin(2 * np.pi * 6 * q)); p = 2 * np.pi * np.cumsum(f) / R
    add(sfx, t, np.tanh(4 * (np.sin(p) + .5 * np.sin(1.5 * p))) * np.minimum(1, (n - np.arange(n)) / (R * .3)) * np.minimum(1, np.arange(n) / 400), g)
def s_alarm(t, n=3, g=.13): [add(sfx, t + k * .26, tone(f, .15, .2, ((1, 1), (3, .35))), g) for k, f in ((k + j / 2, (880, 660)[j]) for k in range(n) for j in (0, 1))]
def s_domino(t, f=600, g=.35): add(sfx, t, tone(f, .14, .03, ((1, 1), (2.4, .5))) + .5 * noise(.14, .012, 2), g)
def sound():
    c, e = EV["cut"], EV
    s_pop(.02, 420, .3); s_boom(e["grab"], .7); s_boing(e["grab"] + .1, 330, .28); s_whoosh(e["grab"], .4, .4); s_ng(e["b0"], .32); s_boom(e["b0"], .55); s_sad(e["b0"] + .35, .12)
    s_whoosh(c[1] - .08, .4, .3); s_guitar(c[1] + .1, max(.6, e["b1"] - c[1] - .1)); s_thud(e["b1"], .4); s_whoosh(e["b1"], .3, .3); s_glint(e["b1"] + .3, .12); s_thud(e["b1"] + .7, .6)
    s_whoosh(c[2] - .05, .4, .25); s_ng(c[2] + .05, .22); [s_domino(c[2] + .1 + i * .14, 420 + 30 * i, .22) for i in range(9)]; s_pop(c[2] + .5, 380, .3)
    s_whoosh(c[3] - .05, .4, .3); s_pop(c[3] + .1, 340, .25); s_riser(e["b3"] - .32, .3, .3); s_thud(e["b3"], .9); s_tada(e["b3"] + .08, .18); s_domino(e["b3"] + .15, 500, .4)
    s_pop(e["find"] - .1, 620, .35); s_boom(e["find"], .7); s_alarm(e["find"] + .05); s_thud(e["b4"], .6); s_sad(e["b4"] + .15, .2)
    s_whoosh(c[5] - .05, .5, .3); [s_domino(c[5] + .15 + i * .2, 900 if i % 2 else 700, .14) for i in range(int((e["chk"][4] - c[5]) / .2))]; [s_ok(k, .15) for k in e["chk"]]; s_tada(e["chk"][4] + .1, .14)
    s_pop(c[6] + .1, 560, .3); [s_domino(e["b6"] + .1 + i * .1, 640 - 90 * i, .45) for i in range(4)]; s_boom(e["hit"], .9); s_boing(e["hit"] + .05, 260, .2); s_tada(e["hit"] + .35, .18); s_glint(e["hit"] + .5, .07); s_whoosh(e["brk"] - .05, .4, .3)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["grab"] + .1, 0), (c[1], e["b1"], .35), (e["b3"] - .3, e["b3"], 0), (c[4], e["find"], .1), (e["b4"], c[5], .3), (c[6], e["hit"], .1)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
