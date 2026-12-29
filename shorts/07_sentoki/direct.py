"""戦闘機：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())     # 吹き出し・描き文字・音の部品
if JA: _c = [(0, 0, 1, ["[ジュースのポイント]で"]), (0, 1, 2, ["[戦闘機]が", "もらえる？"]), (1, 0, 1, ["1996年、"]), (1, 1, 1.5, ["[アメリカのCM]に"]), (1, 1.5, 2, ["そんな場面が", "流れました"]),
    (2, 0, 1, ["必要なのは、"]), (2, 1, 2, ["[700万ポイント]"]), (2, 2, 3, ["普通なら諦めます"]), (3, 0, 2, ["でも、ある学生は", "[気づきました]"]), (3, 2, 4, ["ポイントは[10セント]で", "買えたのです"]),
    (4, 0, 2, ["彼は[約70万ドル]の", "小切手を送り"]), (4, 2, 3, ["断られて", "[裁判]になりました"]), (5, 0, 2, ["判決は、", "CMは[冗談]で"]), (5, 2, 3, ["[本気の約束ではない]"]), (5, 3, 4, ["学生の[負け]でした"]),
    (6, 0, 1, ["冗談のつもりでも、"]), (6, 1, 2, ["広告は[誤解されない]", "言葉で作りましょう。"])]
else: _c = [(0, 0, .5, ["Could [soda points]"]), (0, .5, 1, ["get you", "a [fighter jet?]"]), (1, 0, .5, ["In 1996, [a TV ad]"]), (1, .5, 1, ["in America showed", "exactly that"]),
    (2, 0, .28, ["The price?"]), (2, .28, .62, ["[7 million points]"]), (2, .62, 1, ["Most people", "would [give up]"]), (3, 0, .5, ["But one student", "[noticed something]"]), (3, .5, 1, ["You could buy points", "for [10 cents] each"]),
    (4, 0, .58, ["He sent a check for", "[about $700,000]"]), (4, .58, 1, ["They said no, and", "it [went to court]"]), (5, 0, .45, ["The judge said", "the ad was [a joke]"]), (5, .45, .76, ["[not a real offer]"]), (5, .76, 1, ["The student [lost]"]),
    (6, 0, .42, ["So even when", "you're [joking],"]), (6, .42, 1, ["make your ads", "[impossible to misread.]"])]
CAP = [(i, _t(i, a) / D[i] if JA else a, _t(i, b) / D[i] if JA else b, C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 175), "ジュースの景品が", 112, k); text(im, (540, 335), "[戦闘機!?]", 175, k)
    else: text(im, (540, 175), "BUY SODA, GET A", 108, k); text(im, (540, 325), "[FIGHTER JET?!]", 128, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if e["land"] < t < e["b0"]: shout(im, (290, 620), L("ドーン!!", "BOOM!!"), L(170, 210), q(e["land"]) * w, 10)
        elif t > e["b0"] + .15: bubble(im, (330, 640), L("ほしい!!", "I WANT IT!!"), L(92, 80), q(e["b0"] + .15), at("st", t), True)
        title(im, t)
    elif t < c[2]:
        tag(im, (540, 130), L("1996年 アメリカのCM", "TV AD, USA, 1996"), 72, q(c[1] + .05), "#3A6FD8")
        if t > e["b1"] - .5: shout(im, (540, 330), L("戦闘機で登校!?", "JET TO SCHOOL?!"), L(130, 145), q(e["b1"] - .5) * w, 5)
    elif t < c[3]:
        n = min(1, max(0, (t - c[2]) / (e["b2"] - c[2] + .25))); v = f"{int(7e6 * n ** 3):,}" if n < 1 else "7,000,000"
        text(im, (540, 190), L("[必要ポイント]", "[POINTS NEEDED]"), L(92, 96)); shout(im, (540, 370), v, 172, 1 if n < 1 else w, 0 if n < 1 else 4)
        if t > e["n2"]: bubble(im, (800, 760), L("無理だ…", "No way..."), 78, q(e["n2"]), (at("st", t)[0] + 90, at("st", t)[1] + 40))
    elif t < c[4]:
        if t < e["idea"]: text(im, (at("st", t)[0], at("st", t)[1] - 130), "[？]" if JA else "[?]", 170, q(c[3]))
        elif t < e["b3"]: shout(im, (230, 230), L("ハッ!!", "AHA!!"), 180, q(e["idea"]) * w, 10)
        if t > e["b3"] + .15 and at("pt", t):
            k = q(e["b3"] + .15); text(im, (540, (at("pt", t)[1] - 215)), "=", 150, k); tag(im, (at("pt", t)[0], at("pt", t)[1] + 25), L("1ポイント", "1 POINT"), 58, k, "#3A6FD8"); tag(im, (at("dm", t)[0], at("dm", t)[1] + 25), L("10セント", "10 CENTS"), 58, k, "#C4722A")
    elif t < c[5]:
        if t < e["b4"]: shout(im, (540, 270), L("買えばいい!!", "I'LL JUST BUY!!"), L(155, 155), q(e["fly"]) * w, 5); tag(im, (540, 440), L("700万 × 10セント", "7,000,000 x 10 CENTS"), 62, q(e["fly"] + .35), "#1FBF5B") if t > e["fly"] + .35 else None
        else: bubble(im, (540, 300), L("だめです!!", "NO WAY!!"), L(130, 140), q(e["b4"]) * w, (at("co", t)[0] - 10, at("co", t)[1]), True)
        if t > e["b4"] + .8: tag(im, (300, 560), L("→ 裁判へ", "SEE YOU IN COURT"), L(78, 56), q(e["b4"] + .8), "#FF3B3B")
    elif t < c[6]:
        if t > e["gav"]:
            shout(im, (540, 230), L("CMは冗談!!", "JUST A JOKE!!"), L(165, 180), q(e["gav"]) * w, 5)
            for g in (e["gav"], e["gav2"]):
                if g < t < g + .45: shout(im, (850, (at("gv", t)[1] + 90)), L("カンッ!", "BANG!"), 130, q(g), -10, "#FFE03A")
        if t > e["lose"] + .3: bubble(im, (680, 1090), L("さよなら…", "Bye, jet..."), 66, q(e["lose"] + .3), at("st", t))
    elif t < e["brk"]:
        if t < e["b6"]: shout(im, (540, 270), L("このままだと誤解…", "TOO EASY TO MISREAD"), L(110, 128), q(c[6] + .1), 0, "#FFFFFF", "#4B5488")
        elif t > e["b6"] + .2: shout(im, (540, 250), L("これなら安心!!", "NOW IT'S CLEAR!!"), L(145, 155), q(e["b6"] + .2) * w, 4, "#1FBF5B")
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, 1, 2, None, 3, None, 2, 1], 0)
def s_gavel(t, g=.8): add(sfx, t, tone(310, .3, .05, ((1, 1), (2.3, .6), (4.4, .3))) + .8 * noise(.3, .015, 2), g); add(sfx, t + .13, tone(290, .2, .04, ((1, 1), (2.3, .5))), g * .4)
def s_can(t, g=.2): add(sfx, t, tone(1250, .14, .03, ((1, 1), (1.6, .7), (2.9, .5))), g)
def sound():
    c, e = EV["cut"], EV
    s_jet(0, e["land"] + .25, .8); s_boom(e["land"], 1.0); s_can(e["land"] + .15, .2); s_boing(e["land"] + .2, 420, .2); s_pop(e["b0"] + .15, 520, .35); s_tada(e["b0"] + .2, .12)
    s_whoosh(c[1] - .08, .4, .3); s_ok(c[1] + .05, .1); s_jet(c[1] + .1, 1.6, .4); s_boing(e["b1"] - .5, 380, .22); s_tada(e["b1"] + .3, .1)
    s_whoosh(c[2] - .05, .4, .3); [s_can(c[2] + .3 + i * .045, .1 + .003 * i) for i in range(int((e["b2"] - c[2]) / .045) + 4)]; s_riser(c[2] + .1, e["b2"] - c[2], .3); s_boom(e["b2"] + .12, .9); s_sad(e["n2"], .22)
    s_whoosh(c[3] - .05, .4, .3); s_pop(c[3] + .05, 330, .25); s_glint(e["idea"], .16); s_boom(e["idea"], .4); s_whoosh(e["b3"], .4, .3); s_coin(e["b3"] + .15, .24); s_coin(e["b3"] + .4, .16)
    s_whoosh(e["fly"] - .1, .4, .3); s_tada(e["fly"], .16); s_coin(e["fly"] + .35, .2); s_whoosh(e["b4"] - .5, .6, .5); s_boom(e["b4"], .8); s_ng(e["b4"] + .05, .3); s_thud(e["b4"] + .8, .5)
    s_whoosh(c[5] - .05, .4, .25); s_gavel(e["gav"]); s_boom(e["gav"], .5); s_gavel(e["gav2"], .7); s_sad(e["lose"] + .1, .24); s_jet(e["lose"], 1.0, .3)
    s_pop(c[6] + .1, 300, .3); s_whoosh(e["b6"] - .1, .4, .4); s_thud(e["b6"] + .2, .9); s_tada(e["b6"] + .3, .16); s_glint(e["b6"] + .5, .07); s_jet(e["brk"] - .15, .5, .5)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["land"] + .2, 0), (e["n2"], e["idea"], .25), (c[5], e["gav"] + .3, 0), (e["lose"] - .1, c[6], .2), (c[6], e["b6"] + .2, .2)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
