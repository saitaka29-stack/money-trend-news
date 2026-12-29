"""世界初と言われるデジカメ：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, .52, ["世界初と言われる", "[デジカメ]を作ったのは、"]), (0, .52, 1, ["世界初と言われる", "[デジカメ]を作ったのは、"]), (0, 1, 2, ["[フィルムの会社]でした。"]), (1, 0, 1, ["[1975年]、"]), (1, 1, 2, ["コダックの[若い技術者]が"]), (1, 2, 3, ["[完成]させます。"]),
    (2, 0, 1, ["[白黒]で、"]), (2, 1, 2, ["1枚の保存に、"]), (2, 2, 3, ["[23秒]もかかりました。"]), (3, 0, 1, ["でも会社は、"]), (3, 1, 2, ["これを、"]), (3, 2, 3, ["[商品にしませんでした]。"]), (4, 0, 1, ["[フィルム]で、"]), (4, 1, 2, ["[大きく稼いでいた]からだと"]), (4, 2, 3, ["言われています。"]),
    (5, 0, 1, ["やがて時代は", "[デジタル]になり、"]), (5, 1, 2, ["[2012年]、"]), (5, 2, 3, ["会社は[経営破綻]しました。"]), (6, 0, 1, ["[次の柱]は、"]), (6, 1, 2, ["今の柱が[元気なうち]に"]), (6, 2, 3, ["[育てる]ものです。"])]
else: _c = [(0, 0, .62, ["What many call", "the [first digital camera]"]), (0, .62, 1, ["was built by", "a [film company.]"]), (1, 0, .24, ["In [1975,]"]), (1, .24, .7, ["a [young engineer]", "at Kodak"]), (1, .7, 1, ["made it [work.]"]), (2, 0, 1, ["[Black and white.]"]), (2, 1, 2, ["And [23 seconds]", "to save one photo."]),
    (3, 0, .5, ["But the company"]), (3, .5, 1, ["[didn't turn it into]", "[a product.]"]), (4, 0, .45, ["Many say it was", "because [film]"]), (4, .45, 1, ["was making", "[so much money.]"]), (5, 0, 1, ["Then the world", "went [digital.]"]), (5, 1, 1.38, ["And in [2012,]"]), (5, 1.38, 2, ["Kodak filed", "for [bankruptcy.]"]),
    (6, 0, .42, ["Build your", "[next big thing,]"]), (6, .42, 1, ["while your current one", "is [still strong.]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 165), "デジカメを発明して", 106, k); text(im, (540, 305), "[なぜ破綻!?]", 158, k)
    else: text(im, (540, 165), "INVENTED THE", 112, k); text(im, (540, 290), "[DIGITAL CAMERA.]", 108, k); text(im, (540, 415), "WENT BANKRUPT.", 100, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > EV["drop"]: shout(im, (250, 1420), L("ドサーッ!!", "CRASH!!"), L(130, 150), q(EV["drop"]) * w, 8) if t < EV["drop"] + 1.1 else tag(im, (540, 1470), L("上に乗っているのはフィルム", "THAT'S CAMERA FILM ON TOP"), 56, q(EV["drop"] + 1.1), "#1F8F5B")
    elif t < c[2]:
        if t < EV["done"]: shout(im, (540, 250), L("1975年", "1975"), L(230, 300), q(c[1] + .05), 4, "#FFE03A"); shout(im, (690, 660), L("カチャカチャ", "TINKER TINKER"), L(90, 86), q(c[1] + .4) * w, -8, "#FFFFFF", "#2C6FC9")
        else: shout(im, (540, 270), L("できた!!", "IT WORKS!!"), L(250, 200), q(EV["done"]) * w, 6)
    elif t < c[3]:
        if t < EV["b2"]: shout(im, (400, 420), L("カシャッ!", "CLICK!"), 180, q(EV["shot"]) * w, 8) if t > EV["shot"] else None
        else:
            n = min(23, int(23 * ease_(t, EV["b2"] + .1, (c[3] - EV["b2"]) * .7) + .5)); bubble(im, (400, 175), L("まだ〜?", "Done yet?"), 74, q(EV["b2"] + .3), (at("m", t)[0] - 90, at("m", t)[1] + 60)); shout(im, (560, 1000), L(f"{n}秒…", f"{n} SEC..."), L(200, 180), q(EV["b2"] + .1) * w, 4)
    elif t < c[4]:
        if t < EV["slam"]: bubble(im, (400, 330), L("しまっておこう", "Let's hide this."), 72, q(c[3] + .2), (at("k", t)[0] - 10, at("k", t)[1] + 40))
        else: shout(im, (540, 250), L("お蔵入り!!", "SHELVED!!"), L(215, 210), q(EV["slam"]) * w, 5, "#5AA9FF")
    elif t < c[5]:
        shout(im, (540, 270), L("ガッポリ!!", "CHA-CHING!!"), L(220, 175), q(EV["rich"]) * w, 6) if t > EV["rich"] else text(im, (540, 250), L("主役は[フィルム]", "[FILM] WAS KING"), L(120, 112), q(c[4] + .05))
    elif t < c[6]:
        if t < EV["cr1"]: shout(im, (560, 260), L("デジタルの波!!", "DIGITAL WAVE!!"), L(150, 150), q(EV["wave"]) * w, 5, "#2F7BE8") if t > EV["wave"] else None
        else: shout(im, (540, 200), L("2012年", "2012"), L(190, 230), q(EV["cr1"]) * w, 4, "#FFE03A"); shout(im, (540, 430), L("経営破綻", "BANKRUPT"), L(210, 200), q(EV["fall"]) * w, -4) if t > EV["fall"] else None
        text(im, (540, 1862), L("※破綻の原因は1つではありません", "*There were many causes, not just this one"), 42)
    elif t < EV["brk"]:
        l, s = at("l", t), at("s", t)
        tag(im, (l[0], l[1] - 40), L("今の柱", "NOW"), 60, q(c[6] + .1), "#1F8F5B"); tag(im, (s[0], s[1] - 60), L("次の柱", "NEXT"), 60, q(c[6] + .3), "#2C6FC9")
        if t > EV["h6"]: shout(im, (540, 260), L("元気なうちに!!", "START EARLY!!"), L(160, 170), q(EV["h6"]) * w, 4)
    else: title(im, t)

MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 1, 2, None, 3, 2, None, 1], 0)
def s_click(t, g=.3): add(sfx, t, noise(.05, .008), g); add(sfx, t + .07, noise(.09, .02, 2), g * .9)
def s_wood(t, g=.4): add(sfx, t, tone(210, .3, .06, ((1, 1), (2.4, .5), (4.1, .25))) + .5 * noise(.3, .03, 4), g)
def s_water(t, d, g=.1): n = int(d * R); q = np.arange(n) / R; add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(10) / 10, "same") * (1 + .5 * np.sin(2 * np.pi * 9 * q)) * np.sin(np.pi * np.arange(n) / n) ** .4, g)
def sound():
    c, e = EV["cut"], EV
    s_pop(.05, 420, .25); s_riser(.15, e["drop"] - .17, .2); s_boom(e["drop"], .9); [s_wood(e["drop"] + .1 * k, .3) for k in range(4)]; s_thud(e["drop"] + .4, .6); s_sad(e["drop"] + .7, .14)
    s_boom(c[1] + .05, .4)
    k = c[1] + .3
    while k < e["done"] - .2: s_tick(k, .2); s_click(k + .11, .06); k += .24
    s_tada(e["done"], .2); s_glint(e["done"] + .1, .08)
    s_click(e["shot"], .4); s_glint(e["shot"] + .05, .04); s_whoosh(e["b2"], .35, .3)
    k = e["b2"] + .15; n = 0
    while k < c[3] - .1: add(sfx, k, tone(1100 if n % 2 else 820, .09, .03, MAR), .18); k += .15; n += 1
    s_whoosh(e["inn"], .4, .35); s_wood(e["inn"] + .33, .4); s_whoosh(e["slam"] - .2, .4, .22); s_boom(e["slam"], .8); s_wood(e["slam"], .7); s_click(e["slam"] + .2, .35); s_sad(e["slam"] + .45, .18)
    k = c[4] + .05; n = 0
    while k < c[5] - .1: s_coin(k, .07 if k < e["rich"] else .1); k += (.21, .13, .29)[n % 3]; n += 1
    s_boom(e["rich"], .5); s_tada(e["rich"] + .05, .15)
    s_jet(c[5] + .1, max(.8, e["cr1"] - c[5]), .5); s_boom(e["cr1"], .95); [s_wood(e["cr1"] + .15 + .13 * k, .4) for k in range(5)]; s_boom(e["fall"], .7); s_sad(e["fall"] + .25, .22)
    s_water(c[6] + .1, max(.4, e["h6"] - c[6] - .1), .16); s_riser(e["grow"], .55, .2); s_pop(e["grow"] + .55, 500, .3); s_boom(e["h6"], .55); s_tada(e["h6"] + .05, .2); s_whoosh(e["brk"], .6, .3)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["drop"] + .3, 0), (e["b2"], c[3], .25), (e["slam"] - .1, c[4], 0), (e["cr1"] - .1, c[6], .2), (e["h6"] - .25, e["h6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
