"""ジュースの箱：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["[箱]を変えただけで"]), (0, 1, 1.52, ["ジュースの売上が"]), (0, 1.52, 2, ["[2割も]減りました"]), (1, 0, 1, ["[2009年]、"]), (1, 1, 1.62, ["アメリカの", "[有名ブランド]の"]), (1, 1.62, 2, ["[実話]です"]),
    (2, 0, 1, ["[中身は同じ]"]), (2, 1, 2, ["箱だけを、", "[おしゃれ]に変えました"]), (3, 0, 1, ["ところが、"]), (3, 1, 2, ["[前の絵]が消えて"]), (3, 2, 3, ["お客さんから", "[苦情が続出]"]),
    (4, 0, 1, ["[2か月足らず]で"]), (4, 1, 2, ["売上はおよそ", "[3300万ドル]も減少"]), (5, 0, 1, ["会社は、"]), (5, 1, 2, ["[元の箱]に戻すと", "決めました"]), (6, 0, 1, ["[見慣れたデザイン]は"]), (6, 1, 2, ["お客さんを呼ぶ", "[目印]なのです。"])]
else: _c = [(0, 0, .45, ["They changed", "[the carton,]"]), (0, .45, 1, ["and juice sales", "dropped [20%]"]), (1, 0, .62, ["It happened to a", "[famous US brand]"]), (1, .62, 1, ["in [2009]"]), (2, 0, .36, ["[Same juice] inside"]), (2, .36, 1, ["Only the carton got", "a [stylish new look]"]),
    (3, 0, .55, ["But the [old picture]", "was gone,"]), (3, .55, 1, ["and [complaints]", "poured in"]), (4, 0, .35, ["In under [two months,]"]), (4, .35, 1, ["sales fell by about", "[$33 million]"]), (5, 0, .5, ["So the company", "decided to"]), (5, .5, 1, ["bring the", "[old carton back]"]), (6, 0, .45, ["A [familiar look]"]), (6, .45, 1, ["is how customers", "[find you]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    text(im, (540, 165), L("おしゃれにしたら", "THEY MADE IT PRETTY."), L(108, 80), k); text(im, (540, 315), L("[売上2割減!?]", "[SALES CRASHED?!]"), L(150, 102), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if EV["tr"] < t < EV["tr"] + 1.0: shout(im, (260, 640), L("ドヤッ!", "TA-DA!"), L(150, 170), q(EV["tr"] + .1) * w, 9, "#FFE03A")
        elif EV["tr"] + 1.05 < t < EV["dn"]: bubble(im, (300, 640), L("え、無視?", "Hey... hello?"), L(62, 56), q(EV["tr"] + 1.05), (470, 800))
        if t > EV["dn"]: shout(im, (300, 660), "-20%", L(230, 260), q(EV["dn"]) * w, 7)
        title(im, t); text(im, (540, 1838), L("※2009年の米国の報道より。約20%減", "*About 20% in units, US press reports, 2009"), 38)
    elif t < c[2]:
        tag(im, (540, 170), L("2009年 アメリカ", "USA, 2009"), 88, q(c[1] + .08), "#3A6FD8")
        if t > c[1] + .6: bubble(im, (260, 470), L("いつもの!", "My usual!"), 60, q(c[1] + .6), None, True)
        if t > c[1] + 1.3: shout(im, (800, 400), L("大人気!", "NO.1 FAVE!"), L(150, 130), q(c[1] + 1.3) * w, -7)
    elif t < c[3]:
        if t < EV["sal"]: shout(im, (540, 260), L("中身は同じ!", "SAME JUICE!"), L(178, 210), q(c[2] + .05) * w, 5, "#FF7A00")
        elif t < EV["chg"]: shout(im, (780, 960), L("チョキチョキ", "SNIP SNIP"), L(100, 130), q(EV["sal"] + .2) * w, -6, "#FFE03A")
        else: shout(im, (780, 960), L("キラーン!", "SO CHIC!"), L(140, 160), q(EV["chg"]) * w, -6, "#FF3D7F")
    elif t < c[4]:
        if t < EV["cmp"]: shout(im, (540, 250), L("どこ!?", "WHERE?!"), 250, q(c[3] + .1) * w, 5); bubble(im, (330, 600), L("いつものは?", "My usual?"), 60, q(c[3] + .4), (at("c1", t)[0] + 10, at("c1", t)[1])) if t > c[3] + .4 else None
        else:
            shout(im, (540, 260), L("苦情 殺到!!", "COMPLAINTS!!"), L(190, 200), q(EV["cmp"] + .1) * w, 5)
            if t > EV["cmp"] + .5: bubble(im, (250, 620), L("元に戻して!", "Bring it back!"), 58, q(EV["cmp"] + .5), None, True)
    elif t < c[5]:
        a, b = at("b0", t), at("b4", t); text(im, (540, 1838), L("※グラフはイメージ。実際の減少は約2割です", "*Chart not to scale. Actual drop: about 20%"), 38)
        if t > EV["fal"]:
            e = ease_(t, EV["fal"], .9); shout(im, (540, 230), L(f"-{int(3300 * e)}万ドル", f"-${int(33 * e)} MILLION"), L(146, 190), q(EV["fal"]) * w, 5)
        else: shout(im, (540, 230), L("2か月足らずで…", "< 2 MONTHS..."), L(125, 170), q(c[4] + .05), 4, "#FFE03A")
    elif t < c[6]:
        b = at("boss", t)
        if t < EV["bk"]: bubble(im, (400, 480), L("元に戻そう!", "Bring it back!"), 72, q(c[5] + .2), (b[0] + 40, b[1] - 10), True) if t > c[5] + .2 else None
        else: shout(im, (540, 260), L("復活!!", "IT'S BACK!!"), L(270, 230), q(EV["bk"]) * w, 6, "#1FBF5B")
    elif t < EV["brk"]:
        if t < EV["fnd"]: bubble(im, (270, 470), L("あった!", "There it is!"), 66, q(c[6] + .3), (at("c1", t)[0], at("c1", t)[1]), True) if t > c[6] + .3 else None
        else: shout(im, (540, 270), L("見た目は目印!", "LOOKS = SIGN!"), L(155, 200), q(EV["fnd"]) * w, 5)
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 71), (62, 65, 69, 72), (64, 67, 71, 74), (55, 59, 62, 65)], [0, 2, None, 3, 1, None, 2, 3], 2)
def s_snip(t, g=.2): add(sfx, t, noise(.06, .012), g); add(sfx, t + .05, noise(.05, .009), g * .8)
def sound():
    c, e = EV["cut"], EV
    s_pop(.05, 500, .25); s_whoosh(e["tr"] - .2, .4, .3); s_boom(e["tr"], .7); s_glint(e["tr"] + .1, .14); s_boing(e["tr"] + 1.05, 220, .2)
    for k in range(6): s_thud(e["tr"] + .5 + k * .22, .12)
    s_riser(e["dn"] - .3, .28, .3); s_boom(e["dn"] + .1, .9); s_sad(e["dn"] + .25, .16)
    s_tada(c[1] + .05, .1)
    for k in range(4): s_coin(c[1] + .6 + k * .38, .13)
    s_pop(c[2] + .05, 420, .3); s_ok(c[2] + .3, .14); s_whoosh(e["sal"] - .05, .4, .3)
    for k in range(int((e["chg"] - e["sal"]) / .16)): s_snip(e["sal"] + .1 + k * .16)
    s_boom(e["chg"], .55); s_glint(e["chg"] + .05, .16)
    s_boing(c[3] + .1, 300, .2); s_boing(c[3] + .4, 240, .16); s_boom(e["cmp"], .7)
    for k in range(12): s_pop(e["cmp"] + .2 + k * .1, 300 + 25 * (k % 4), .15)
    for k in range(5): s_pop(c[4] + .1 + k * .09, 300 + 50 * k, .18)
    d = (S[4] + D[4] - e["fal"] - .35) / 4; s_boom(e["fal"], .7)
    for k in range(4): s_thud(e["fal"] + (k + 1) * d - .06, .5); s_boing(e["fal"] + k * d, 420 - 70 * k, .16)
    s_ng(c[5] + .2, .15); s_riser(e["bk"] - .32, .3, .32); s_boom(e["bk"], .85); s_tada(e["bk"] + .05, .2); s_glint(e["bk"] + .2, .08)
    for k in range(6): s_thud(c[6] + .1 + k * .12, .14)
    s_ok(e["fnd"] - .25, .14); s_boom(e["fnd"], .7); s_glint(e["fnd"] + .1, .1); s_whoosh(e["brk"], .6, .34)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["tr"], 0), (e["dn"] - .3, c[1], 0), (e["cmp"], c[4], .4), (e["fal"], c[5], .4), (e["bk"] - .32, e["bk"], 0), (e["fnd"] - .25, e["fnd"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
