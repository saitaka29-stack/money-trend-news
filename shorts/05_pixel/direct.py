"""1ドルの点：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["画面の[小さな点]"]), (0, 1, 2, ["これを"]), (0, 2, 3, ["[1個1ドル]で", "売った学生がいます"]), (1, 0, 1, ["2005年"]), (1, 1, 2, ["イギリスの[若者]は"]), (1, 2, 3, ["[大学に通うお金]が", "必要でした"]),
    (2, 0, 1, ["そこで"]), (2, 1, 2, ["[100万個の点]でできた"]), (2, 2, 3, ["[1枚のページ]を", "作ります"]), (3, 0, 1, ["点を買った[会社]は"]), (3, 1, 2, ["そこに[小さな広告]を", "出せました"]),
    (4, 0, 1, ["面白いと[話題]になり"]), (4, 1, 2, ["[広告]が次々に", "集まります"]), (5, 0, 1, ["5か月ほどで[完売]"]), (5, 1, 2, ["売上は"]), (5, 2, 3, ["[100万ドル]を", "超えました"]),
    (6, 0, 1, ["[大きな売り物]は"]), (6, 1, 2, ["[小さく分ける]と"]), (6, 2, 3, ["[買いやすくなる]"])]
else: _c = [(0, 0, .45, ["One student sold"]), (0, .45, 1, ["[tiny dots]", "on a screen"]), (0, 1, 2, ["for [one dollar each]"]), (1, 0, 1, ["It was [2005]"]), (1, 1, 2, ["and he needed", "[money for college]"]), (2, 0, 1, ["So he built", "a [single web page]"]), (2, 1, 2, ["made of", "[one million dots]"]),
    (3, 0, 1, ["[Companies]", "bought the dots"]), (3, 1, 2, ["and put their", "[tiny ads] there"]), (4, 0, 1, ["The idea", "[went viral]"]), (4, 1, 2, ["and the [ads]", "kept piling up"]), (5, 0, 1, ["In about [5 months]"]), (5, 1, 2, ["it [sold out]"]), (5, 2, 3, ["for over", "[1 million dollars]"]),
    (6, 0, 1, ["Got something [big]", "to sell?"]), (6, 1, 2, ["Break it into", "[small pieces]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), L("この[小さな点]が", "THIS TINY [DOT]"), L(104, 104), k); text(im, (540, 310), L("[1個1ドル!?]", "[SOLD FOR $1?!]"), L(142, 118), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if .2 < t < EV["in0"] + .1: shout(im, (850, 760), L("ドンッ!", "BAM!"), 130, q(.2) * w, 12)
        if t > EV["d0"]:
            x, y = at("d", t); tag(im, (x, y - 15), L("1ドル", "$1"), 80, q(EV["d0"]), "#FF4D4D")
            shout(im, (790, 760), L("チャリン!", "CHA-CHING!"), L(105, 100), q(EV["d0"] + .1) * w, 9, "#FFE03A", "#FFFFFF")
    elif t < c[2]:
        if t < EV["b1"]: shout(im, (540, 230), L("2005年", "2005"), L(200, 250), q(c[1] + .1), 6, "#FFE03A", "#FFFFFF")
        elif at("s", t):
            shout(im, (540, 190), L("学費が足りない!", "COLLEGE = $$$"), L(125, 140), q(EV["b1"] + .1) * w, 4)
            if t > EV["b1"] + .4: bubble(im, (300, 985), L("お金がない…", "I'm broke..."), 54, q(EV["b1"] + .4), (215, 1090))
            tag(im, (at("u", t)[0] + 60, 960), L("学費", "TUITION"), 60, q(EV["b1"] + .25), "#FF4D4D")
    elif t < c[3]:
        if t < EV["n2"]: bubble(im, (400, 480), L("ひらめいた!", "I've got it!"), 76, q(c[2] + .1), (350, 940), True)
        else: shout(im, (540, 210), L("点が100万個!!", "1,000,000 DOTS!!"), L(148, 132), q(EV["n2"]) * w, 5); tag(im, (540, 420), "1,000 × 1,000", 72, q(EV["n2"] + .35), "#3A6FD8")
    elif t < c[4]:
        if t < EV["b3"]: text(im, (540, 220), L("会社が[点を買う]", "COMPANIES [BUY DOTS]"), L(110, 82), q(c[3] + .1))
        else:
            shout(im, (540, 220), L("広告が出せる!", "PUT YOUR AD HERE!"), L(150, 118), q(EV["b3"] + .1) * w, 5)
            for i in range(3):
                a = EV["b3"] + .15 + i * .3
                if a < t < a + .5: shout(im, (at(f"s{i}", t)[0], at(f"s{i}", t)[1] - 30), L("ドン!", "POP!"), 92, q(a), 8, "#FFE03A", "#FFFFFF")
        text(im, (540, 1838), L("※実際は100個（100ドル）から販売", "*Sold in blocks of 100 dots ($100)"), 40)
    elif t < EV["b4"]:
        shout(im, (540, 200), L("ザワザワ…", "WHAT IS THIS?!"), L(160, 135), q(c[4] + .05) * w, 5, "#8338EC")
        bubble(im, (290, 960), L("なにこれ!", "So weird!"), 56, q(c[4] + .2), (330, 1080)); bubble(im, (780, 960), L("面白い!", "Genius!"), 56, q(c[4] + .45), (740, 1080))
    elif t < c[5]: shout(im, (540, 230), L("ポポポポンッ!!", "POP POP POP!!"), L(140, 150), q(EV["b4"] + .05) * w, 5)
    elif t < EV["b5"]:
        shout(im, (540, 215), L("完売!!", "SOLD OUT!!"), L(290, 200), 1 + .8 * (1 - ease_(t, c[5] + L(.45, D[5] * .3), .15)), 7) if t > c[5] + L(.45, D[5] * .3) else text(im, (540, 230), L("約[5か月]で…", "[5 MONTHS] LATER..."), L(130, 92), q(c[5] + .05))
    elif t < c[6]:
        n = int(1037100 * max(0, min(1, (t - EV["b5"]) / max(.3, EV["n5"] + .35 - EV["b5"])))); dn = t > EV["n5"] + .35
        text(im, (540, 190), L("売上", "TOTAL SALES"), 90); shout(im, (540, 350), f"{n:,}" + L("ドル", "") if JA else f"${n:,}", L(126, 190), 1 + .1 * (1 - q(EV["n5"] + .35)) if dn else 1, 4)
    elif t < EV["drop"]:
        if at("b", t): tag(im, (at("b", t)[0], at("b", t)[1] - 60 if t < EV["b6"] else at("b", t)[1] - 50), L("100万ドル", "$1,000,000"), 72, q(c[6] + .15), "#FF4D4D")
        if t < EV["b6"]: shout(im, (540, 330), L("高すぎる…", "TOO BIG..."), 150, q(c[6] + .3), 4, "#C9D4FF", "#2B3266")
        elif t > EV["b6"] + .15:
            if t < EV["g6"]: shout(im, (540, 1040), L("パカッ! 1個1ドル", "SPLIT! $1 EACH"), L(105, 125), q(EV["b6"] + .15) * w, 4)
            else: shout(im, (540, 955), L("これなら買える!", "I'LL TAKE ONE!"), L(108, 115), q(EV["g6"]) * w, 4, "#1FBF5B")
    else: title(im, t)
MUSIC = ([(62, 65, 69, 74), (60, 64, 67, 72), (58, 62, 65, 70), (60, 64, 67, 72)], [0, 1, 2, None, 3, 2, None, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(.05, .45); s_boing(.3, 330, .3); s_whoosh(e["in0"] - .1, .4, .3); [s_coin(e["d0"] + k * .09, .16) for k in range(4)]
    s_whoosh(c[1] - .1, .5, .3); [s_tick(c[1] + .3 + k * .13, .3) for k in range(int((e["b1"] - c[1] - .4) / .13))]; s_thud(e["b1"], .6); s_sad(e["b1"] + .3)
    s_whoosh(c[2] - .1, .5, .3); s_glint(c[2] + .12); [s_pop(e["w2"] + k * .05, 300 + 24 * k, .17) for k in range(20)]; s_boom(e["n2"], .7); s_ok(e["n2"] + .35)
    s_whoosh(c[3] - .1, .5, .3); [s_coin(c[3] + .2 + k * .18, .16) for k in range(3)]
    for k in range(3): s_thud(e["b3"] + .15 + k * .3, .6); s_boing(e["b3"] + .18 + k * .3, 260 + 60 * k, .2)
    s_whoosh(c[4] - .1, .5, .3); [s_pop(c[4] + .1 + k * .11, 500 + 180 * (k * 7 % 5), .13) for k in range(int((e["b4"] - c[4]) / .11))]
    n = int((c[5] - e["b4"]) / .05); [s_pop(e["b4"] + k * .05, 330 + 600 * k / n, .17) for k in range(n)]; z = c[5] + L(.45, D[5] * .3); s_boom(z + .12, 1.0); s_tada(z + .15, .18)
    [s_coin(e["b5"] + k * .11, .1) for k in range(int((c[6] - e["b5"]) / .11))]; s_boom(e["n5"] + .35, .8); s_glint(e["n5"] + .4)
    s_thud(c[6] + .1, .6); s_ng(c[6] + .3, .25); s_boom(e["b6"], .6); [s_pop(e["b6"] + .05 + k * .06, 420 + 90 * k, .26) for k in range(5)]; s_tada(e["g6"], .16); s_whoosh(e["drop"] - .1, .5, .4)
def gate(tt):
    e = EV; g = np.ones_like(tt); z = e["cut"][5] + L(.45, D[5] * .3)
    for a, b, v in ((0, S[0] + .6, 0), (e["b1"] - .05, e["cut"][2], .25), (z - .35, z + .1, 0), (e["cut"][6], e["b6"], .2)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
