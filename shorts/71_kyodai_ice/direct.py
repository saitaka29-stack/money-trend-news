"""巨大アイス：字幕・描き文字・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
_c = [(0, 0, 1, ["[巨大なアイス]が"]), (0, 1, 2, ["街を[ジュースまみれ]に", "しました"]), (1, 0, .55, ["2005年、"]), (1, .55, 1, ["夏の[ニューヨーク]"]), (2, 0, 1, ["飲み物の会社が"]), (2, 1, 2, ["[約16トン]のアイスで"]), (2, 2, 3, ["[世界記録]に挑戦します"]),
    (3, 0, 1, ["ところが、"]), (3, 1, 2, ["クレーンで起こす途中"]), (3, 2, 3, ["アイスが[どんどん]", "[溶け出し]ました"]), (4, 0, 1, ["道は[ツルツル]"]), (4, 1, 2, ["なんと[消防隊]まで", "出動です"]), (5, 0, 1, ["新商品の宣伝は"]), (5, 1, 2, ["[大失敗]のニュースに", "なりました"]),
    (6, 0, 1, ["大きな本番の前に"]), (6, 1, 2, ["[同じ条件]で"]), (6, 2, 3, ["[小さく試しましょう]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "16トンのアイスが溶けて", 88, k); text(im, (540, 315), "[街が大洪水!?]", 148, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if .22 < t: shout(im, (540, 1370), "ドバァァッ!!", 200, q(.22) * w, 5, "#FF3D7F")
    elif t < c[2]:
        text(im, (540, 170), "[2005年・ニューヨーク]", 94, .8 + .2 * q(c[1]))
        if t > e["hot"]: bubble(im, (270, 800), "あつ〜い…", 66, q(e["hot"]), (250, 980)); shout(im, (800, 890), "ジリジリ", 120, q(e["hot"] + .25) * w, -8, "#FF7A00")
    elif t < c[3]:
        if t > e["rec"] and t < e["chl"]: shout(im, (540, 290), "約16トン!!", 220, q(e["rec"]) * w, 5, "#FF3D7F")
        elif t > e["chl"]: shout(im, (540, 290), "世界記録に挑戦!", 138, q(e["chl"]) * w, 5)
        else: bubble(im, (420, 480), "新商品の宣伝だ!", 66, q(c[2] + .5), (350, 920)) if t > c[2] + .5 else None
        text(im, (540, 1838), "※重さは約16〜18トンと報道に幅があります", 40)
    elif t < c[4]:
        if e["lift"] + .1 < t < e["melt"]: shout(im, (400, 300), "ウィーン…", 170, q(e["lift"] + .1), 6, "#3A86FF")
        if t > e["melt"]:
            shout(im, (430, 250), "ドロドロドロ…", 150, q(e["melt"]) * w, -4, "#FF3D7F")
            if t > e["melt"] + .6: bubble(im, (330, 500), "あ、溶ける…", 70, q(e["melt"] + .6), (520, 760))
    elif t < c[5]:
        if t < e["fir"]: shout(im, (540, 280), "ツルッ!!", 250, q(c[4] + .15) * w, 8, "#FF7A00")
        else: shout(im, (540, 150), "ツルッ!!", 170, 1, 6, "#FF7A00"); shout(im, (540, 1060), "ウーーッ!! ウーーッ!!", 105, q(e["fir"] + .1) * w, 3)
    elif t < c[6]:
        text(im, (540, 200), "次の日の新聞は…", 92, .8 + .2 * q(c[5])) if t < e["bad"] else shout(im, (540, 230), "宣伝のはずが…", 145, q(e["bad"]) * w, 4)
    elif t < e["brk"]:
        text(im, (540, 170), "本番の前に…", 100, .8 + .2 * q(c[6])) if t < e["sml"] else None
        if e["cond"] < t < e["sml"]: tag(im, (300, 480), "同じ暑さで", 66, q(e["cond"]), "#FF7A00")
        if t > e["cond"] + .45 and t < e["sml"]: bubble(im, (360, 640), "あ、溶けた!", 62, q(e["cond"] + .45), (270, 810))
        if t > e["sml"]: shout(im, (540, 210), "小さく試す!!", 165, q(e["sml"]) * w, 5, "#1FBF5B"); bubble(im, (330, 640), "今でよかった!", 60, q(e["sml"] + .3), (270, 810))
    else: title(im, t)

MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 1, 2, None, 3, 2, None, 1], 2)
def s_water(t, d, g=.5): n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(30) / 30, "same") * 2.2; add(sfx, t, z * np.minimum(1, np.arange(n) / R / .08) * np.linspace(1, 0, n) ** 1.2, g)
def s_drip(t, f=700, g=.2): n = int(.09 * R); add(sfx, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(f, f * 2.4, n)) / R) * np.sin(np.pi * np.arange(n) / n) ** 2, g)
def s_siren(t, d, g=.1): n = int(d * R); q = np.arange(n) / R; f = 620 + 260 * np.sin(2 * np.pi * 1.1 * q - 1.5); add(sfx, t, (np.sin(2 * np.pi * np.cumsum(f) / R) + .3 * np.sin(4 * np.pi * np.cumsum(f) / R)) * np.minimum(1, np.minimum(q / .1, (d - q) / .3)), g)
def s_motor(t, d, g=.1): n = int(d * R); q = np.arange(n) / R; add(sfx, t, np.sign(np.sin(2 * np.pi * np.cumsum(60 + 60 * q / d) / R)) * .5 * np.sin(np.pi * np.arange(n) / n) ** .4, g)
def sound():
    c, e = EV["cut"], EV
    s_boom(.2, .9); s_water(.1, 1.9, .9); s_boing(.55, 300, .15); s_tada(c[1] + .05, .08)
    for k in range(16): s_tick(e["hot"] + k * .07, .07)
    s_boing(e["hot"], 200, .2); s_jet(c[2] - .1, .9, .35); s_thud(c[2] + .55, .5); s_pop(c[2] + .5, 440, .25); s_boom(e["rec"], .8); s_tada(e["chl"], .18); s_thud(e["chl"], .4)
    s_motor(e["lift"], e["melt"] - e["lift"], .12); s_sad(e["melt"] + .05, .16)
    for k in range(18): s_drip(e["melt"] - .3 + k * .12, 480 + 60 * (k * 5 % 7), .2)
    s_water(e["melt"] + .5, 1.2, .3); s_boing(c[4] + .12, 520, .4); s_whoosh(c[4] + .1, .5, .5); s_thud(c[4] + .6, .6); s_water(c[4] + .5, .6, .3); s_thud(e["fir"], .4); s_siren(e["fir"], c[5] - e["fir"] - .1, .13); s_water(e["fir"] + .5, 1.2, .2)
    s_whoosh(c[5], .6, .5); s_thud(c[5] + .5, .6); s_boom(e["bad"], .8); s_sad(e["bad"] + .15, .2)
    s_pop(c[6] + .1, 440, .25); [s_drip(e["cond"] + k * .13, 560 + 70 * (k % 3), .18) for k in range(6)]; s_ok(e["sml"], .2); s_tada(e["sml"] + .08, .14); s_whoosh(e["brk"] - .02, .6, .34)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, .5, 0), (e["rec"] - .15, e["rec"], 0), (e["melt"] - .15, e["melt"] + .5, 0), (e["bad"] - .2, e["bad"], 0), (e["fir"], c[5], .4)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
