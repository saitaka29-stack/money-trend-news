"""切った食パンの禁止：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["[切った食パン]は、"]), (0, 1, 2, ["売ったら[禁止]"]), (0, 2, 3, ["そんな国がありました"]), (1, 0, 2, ["[1943年]、戦争中の"]), (1, 2, 3, ["[アメリカ]です"]), (2, 0, 1, ["切ったパンは", "[乾きやすく]"]), (2, 1, 2, ["[分厚い包み紙]が", "必要でした"]),
    (3, 0, 1, ["その紙を[節約]しようと"]), (3, 1, 3, ["[国]が禁止したんです"]), (4, 0, 2, ["すると、[毎朝]", "パンを切る家庭から"]), (4, 2, 3, ["[不満]が続出"]), (5, 0, 2, ["禁止は[2か月]も", "たたずに"]), (5, 2, 3, ["[終わりました]"]), (6, 0, 1, ["一度知った[便利さ]は"]), (6, 1, 3, ["もう[手放せません]"])]
else: _c = [(0, 0, .5, ["Selling [sliced bread]"]), (0, .5, 1, ["was once [banned]", "in America"]), (1, 0, 1, ["It was [1943],"]), (1, 1, 2, ["in the middle", "of [the war]"]), (2, 0, 1, ["Sliced bread", "[dries out] faster,"]), (2, 1, 2, ["so it needed", "[thicker wrapping]"]),
    (3, 0, 1, ["To [save that paper],"]), (3, 1, 2, ["the government", "[banned it]"]), (4, 0, 1, ["Families had to slice", "bread [every morning]"]), (4, 1, 2, ["and they were", "[not happy]"]), (5, 0, 1, ["In less than", "[two months],"]), (5, 1, 2, ["the ban was [gone]"]), (6, 0, 1, ["Once people taste", "[convenience],"]), (6, 1, 2, ["they never want", "to [go back]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 130), "食パンを切って売ったら", 88, k); text(im, (540, 275), "[禁止!?]", 180, k)
    else: text(im, (540, 130), "SLICED BREAD WAS", 98, k); text(im, (540, 275), "[ILLEGAL?!]", 172, k)
def strokes(t0, t1):
    n = 0
    while t0 + n / EV["kw"] / 2 < t1: yield n, t0 + n / EV["kw"] / 2; n += 1
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > EV["asm"]:
            if t < EV["asm"] + .9: shout(im, (560, 1420), L("ガシャーン!!", "CLANG!!"), L(150, 200), q(EV["asm"]) * w, 6)
            else: tag(im, (600, 1420), L("罪名：切れてる", "CRIME: BEING SLICED"), L(76, 62), q(EV["asm"] + .9), "#FF3B3B")
    elif t < c[2]:
        tag(im, (540, 200), L("1943年 アメリカ", "AMERICA, 1943"), L(84, 92), q(c[1] + .1), "#3A6FD8")
        if t > c[1] + 1.1: bubble(im, (690, 740), L("いつものください", "The usual, please!"), 60, q(c[1] + 1.1), at("mom", t))
    elif t < c[3]:
        if t < EV["b2"]: shout(im, (540, 260), L("パサパサ…", "SO DRY..."), L(190, 220), q(c[2] + .5) * w, -5, "#FF7A00")
        else: tag(im, (at("wb", t)[0] + 30, 1040), L("分厚い包み紙", "THICK WRAP"), 56, q(EV["b2"] + .3), "#3A6FD8"); bubble(im, (790, 1130), L("出番だ!", "My turn!"), 56, q(EV["b2"] + .75), at("rl", t))
    elif t < c[4]:
        if t < EV["st"]: bubble(im, (330, 560), L("紙がもったいない!", "Save the paper!"), 58, q(c[3] + .15), at("gov", t))
        else: shout(im, (560, 280), L("禁止!!", "BANNED!!"), L(330, 235), q(EV["st"]) * w, 7)
    elif t < c[5]:
        n = int((t - c[4]) * EV["kw"] * 2); u = (t - c[4]) * EV["kw"] * 2 % 1
        if u < .8 and t < EV["b4"]: shout(im, (320 if n % 2 else 740, 330 if n % 2 else 430), L(("ギコ", "ギコ")[n % 2], ("SAW", "SAW")[n % 2]), 170, 1.1 - .2 * u, 10 if n % 2 else -8, "#FFE03A" if n % 2 else "#FF3B3B")
        if t > EV["b4"] + .1: tag(im, (290, 130), L("毎朝たいへん!", "EVERY MORNING"), 56, 1, "#FF7A00"); shout(im, (540, 1070), L("切ったパンを返せー!!", "WE WANT SLICED!!"), L(92, 126), q(EV["b4"] + .1) * w, -3)
    elif t < c[6]:
        if t < EV["fr"]: tag(im, (540, 220), L("1月18日 → 3月8日", "JAN 18 → MAR 8"), 84, q(c[5] + .1), "#6B7890")
        else: shout(im, (540, 260), L("釈放!!", "FREE!!"), L(300, 300), q(EV["fr"]) * w, 6, "#1FBF5B")
    elif t < EV["brk"]:
        if t < EV["h6"]: text(im, (540, 330), L("やっぱり[これ!]", "[THIS IS IT!]"), L(130, 140), q(c[6] + .1))
        else: shout(im, (540, 270), L("便利サイコー!!", "SO CONVENIENT!!"), L(140, 150), q(EV["h6"]) * w, 5)
    else: title(im, t)

SFXDUCK, VOL = .62, 1.35     # 声を優先する
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 2, None, 3, 1, None, 2, 3], 0)
def s_clang(t, g=.3): add(sfx, t, tone(420, 1.0, .28, ((1, 1), (1.51, .8), (2.43, .6), (3.77, .5), (5.1, .3))), g)
def s_saw(t, up, g=.2):
    n = int(.15 * R); z = np.convolve(rng.standard_normal(n), np.ones(5) / 5, "same") * 1.6; add(sfx, t, z * np.sin(np.pi * np.arange(n) / n) * (1 + .7 * np.sign(np.sin(2 * np.pi * (95 if up else 75) * np.arange(n) / R))), g)
def s_whistle(t, g=.09): n = int(.32 * R); k = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * (2300 * k + 6 * np.sin(2 * np.pi * 28 * k))) * np.minimum(1, (n - np.arange(n)) / 1500), g)
def sound():
    c, e = EV["cut"], EV
    s_whistle(.08); s_whoosh(e["asm"] - .25, .4, .3); s_boom(e["asm"], .8); s_clang(e["asm"], .32); s_clang(e["asm"] + .14, .14); s_pop(e["asm"] + .9, 480, .3)
    s_whoosh(c[1] - .06, .35, .35); s_glint(c[1] + .1, .05); [s_pop(c[1] + .1 + k * .2, 300 + 40 * k, .1) for k in range(4)]; s_pop(c[1] + 1.1, 520, .3)
    s_whoosh(c[2] - .06, .35, .35); [add(sfx, c[2] + .5 + k * .09, noise(.07, .015), .12) for k in range(8)]; s_sad(c[2] + .7, .13); s_thud(e["b2"], .45); [s_thud(e["b2"] + .4 + k * .22, .35) for k in range(4)]; s_boing(e["b2"] + .78, 380, .2)
    s_whoosh(c[3] - .06, .35, .35); s_pop(c[3] + .15, 420, .3); s_riser(e["st"] - .7, .65, .3); s_boom(e["st"], 1.0); s_ng(e["st"] + .15, .2)
    for n, t in strokes(c[4], c[5] - .1): s_saw(t, n % 2, .13 if t < e["b4"] else .04)
    s_thud(e["b4"], .5); k = e["b4"] + .1
    while k < c[5] - .15: s_thud(k, .3); s_pop(k + .17, 210, .15); k += .35
    s_whoosh(c[5] - .06, .35, .35); s_tick(c[5] + .2, .2); s_tick(c[5] + .5, .2); s_tick(c[5] + .8, .2); s_whoosh(e["fr"] - .05, .6, .35); s_clang(e["fr"], .16); s_boom(e["fr"], .6); s_tada(e["fr"] + .08, .18)
    s_whoosh(c[6] - .06, .3, .3); [s_tick(c[6] + .15 + k * .12, .16) for k in range(int((e["h6"] - c[6] - .15) / .12))]; add(sfx, e["h6"], tone(2093, 1.1, .3, BELL), .2); s_boing(e["h6"] + .02, 420, .3); s_boom(e["h6"], .5); s_tada(e["h6"] + .12, .14); s_whoosh(e["brk"], .6, .4)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["asm"] + .25, 0), (e["st"] - .5, e["st"], 0), (c[5], e["fr"], .3), (e["h6"] - .35, e["h6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
