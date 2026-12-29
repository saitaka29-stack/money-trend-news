"""トイレのハエ：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["このトイレの[ハエ]、"]), (0, 1, 2, ["実は、"]), (0, 2, 3, ["[わざと]描かれています"]), (1, 0, 2, ["場所は、オランダの", "[大きな空港]"]), (2, 0, 1, ["悩みは、"]), (2, 1, 3, ["床への[飛び散り]でした"]),
    (3, 0, 2, ["そこで、便器の中に"]), (3, 2, 3, ["[小さなハエの絵]を", "入れたんです"]), (4, 0, 1, ["すると、なぜか"]), (4, 1, 2, ["つい[狙ってしまう]"]), (5, 0, 1, ["担当者の見立てでは"]), (5, 1, 2, ["飛び散りは", "[大きく減った]そうです"]),
    (6, 0, 1, ["人を動かすのは、"]), (6, 1, 2, ["注意書きより"]), (6, 2, 3, ["[ついやりたくなる]", "仕掛けです"])]
else: _c = [(0, 0, 1, ["See this [fly]", "in the urinal?"]), (0, 1, 2, ["It's there", "[on purpose]"]), (1, 0, .6, ["A big airport", "in the [Netherlands]"]), (1, .6, 1, ["had a [problem]"]), (2, 0, 2, ["[Splashes],", "all over the floor"]),
    (3, 0, 1, ["So they put", "a tiny picture"]), (3, 1, 2, ["of a [fly] inside"]), (4, 0, .55, ["And people just"]), (4, .55, 1, ["couldn't help", "[aiming at it]"]), (5, 0, 1, ["The man in charge", "estimated"]), (5, 1, 2, ["that spills", "[dropped a lot]"]),
    (6, 0, 1, ["Want to change", "what people do?"]), (6, 1, 2, ["Don't [nag] them"]), (6, 2, 3, ["[Make it fun]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 175), "トイレの中に", 104, k); text(im, (540, 325), "[なぜハエ!?]", 168, k)
    else: text(im, (540, 175), "WHY IS THERE", 116, k); text(im, (540, 325), "[A FLY IN HERE?!]", 118, k)
def cross(im, c, r, w=12, col="#FF3B3B"):
    """照準"""
    d = ImageDraw.Draw(im); x, y = c
    for o, cc in ((w // 2, BLK), (0, col)):
        d.ellipse((x - r - o, y - r - o, x + r + o, y + r + o), outline=cc, width=w + 2 * o)
        for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1)): d.line((x + a * r * .7, y + b * r * .7, x + a * r * 1.35, y + b * r * 1.35), fill=cc, width=w + 2 * o)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t < EV["why"]: shout(im, (850, 760), L("ドヤッ", "HEY."), L(120, 150), q(.25) * w, -10, "#FFE03A") if t > .25 else None
        else: shout(im, (540, 1400), L("わざとです!!", "ON PURPOSE!!"), L(165, 190), q(EV["why"]) * w, 5)
    elif t < c[2]:
        p = at("pl", t); shout(im, (600, 215), L("ゴォォォ", "WHOOSH"), L(150, 180), q(c[1] + .05) * w, 7, "#3A86FF")
        tag(im, (540, 1440), L("オランダの空港", "AMSTERDAM AIRPORT"), L(76, 66), q(c[1] + .3), "#FF7A00")
    elif t < c[3]:
        shout(im, (300, 240), L("ビチャ", "SPLASH"), L(170, 170), q(c[2] + .1) * w, 9, "#3A9BFF"); shout(im, (790, 430), L("ビチャ", "SPLOSH"), L(170, 150), q(c[2] + .5) * w, -8, "#3A9BFF")
        s = at("st", t); bubble(im, (330, 640), L("またかぁ…", "Not again..."), 62, q(c[2] + .9), (s[0], s[1] - 5)) if t > c[2] + .9 else None
    elif t < c[4]:
        if t < EV["pet"]: s = at("st", t); bubble(im, (560, 330), L("ひらめいた!", "I got it!"), 82, q(c[3] + .15), (s[0] + 30, s[1] - 10), True) if t > c[3] + .15 else None
        else: shout(im, (540, 270), L("ペタッ!!", "STICK!!"), 250, q(EV["pet"]) * w, 7); tag(im, (540, 1440), L("ハエの絵、1匹だけ", "JUST ONE FLY"), 70, q(EV["pet"] + .4), "#FF7A00")
    elif t < c[5]:
        f = at("fly", t)
        if t < EV["hit"]: r = 300 - 170 * ease_(t, c[4], EV["hit"] - c[4]); cross(im, f, r); shout(im, (540, 250), L("じーっ…", "STAAARE..."), L(190, 180), q(c[4] + .05), 5, "#FFE03A")
        else: cross(im, f, 130 + 8 * math.sin(t * 30)); shout(im, (540, 250), L("命中!!", "BULLSEYE!!"), L(270, 210), q(EV["hit"]) * w, 6)
    elif t < c[6]:
        if t < EV["aft"]: tag(im, (540, 230), L("ハエがいない時", "WITHOUT THE FLY"), 78, q(c[5] + .1), "#5B6BB5")
        else:
            tag(im, (230, 90), L("ハエなし", "NO FLY"), 60, 1, "#5B6BB5"); tag(im, (250, 1010), L("ハエあり", "WITH FLY"), 60, q(EV["aft"] + .1), "#FF3D7F"); shout(im, (330, 1165), L("ピカーッ", "SPARKLE"), L(140, 150), q(EV["aft"] + .4) * w, 8, "#FFE03A")
        text(im, (540, 1846), L("※担当者の推定。正式な研究は未確認", "*His own estimate, not a formal study"), 40)
    elif t < EV["back"]:
        g = at("sg", t); d = ImageDraw.Draw(im)
        text(im, (g[0], g[1]), L("[きれいに!]", "[KEEP CLEAN!]"), L(68, 54), q(c[6] + .1) if t < EV["low"] else 1)
        if t < EV["low"]: shout(im, (540, 290), L("スルー…", "IGNORED..."), L(200, 190), q(c[6] + .6) * w, 6, "#8E9BC9") if t > c[6] + .6 else None
        elif t > EV["low"] + .15: shout(im, (900, 200), "×", 230, 1, 0, "#FF3B3B"); shout(im, (540, 900), L("つい見ちゃう!", "CAN'T RESIST!"), L(130, 150), q(EV["low"] + .15) * w, 5, "#FF3D7F")
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(62, 65, 69, 72), (67, 71, 74, 77), (60, 64, 67, 71), (57, 60, 64, 67)], [0, None, 2, 1, None, 3, 2, None], 0)
def s_buzz(t, d, g=.16):
    """ハエの羽音（近づいて離れる）"""
    n = int(d * R); q = np.arange(n) / R; f = 205 + 28 * np.sin(2 * np.pi * 5 * q) + 14 * np.sin(2 * np.pi * 11.3 * q); p = 2 * np.pi * np.cumsum(f) / R
    add(sfx, t, (np.sin(p) + .5 * np.sin(2 * p) + .33 * np.sin(3 * p) + .2 * np.sin(5 * p)) * np.sin(np.pi * np.arange(n) / n) ** .6, g)
def s_drip(t, f=700, g=.28):
    n = int(.13 * R); q = np.geomspace(f, f * 2.6, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .04), g)
def s_squirt(t, d, g=.1):
    n = int(d * R); z = np.diff(rng.standard_normal(n), prepend=0); add(sfx, t, z * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 1500), g)
def sound():
    c, e = EV["cut"], EV
    s_boom(.0, .55); s_buzz(.05, e["why"] - .1, .17); s_pop(.25, 520, .25); s_boom(e["why"], .85); s_boing(e["why"] + .05, 300, .22)
    s_jet(c[1] - .05, D[1] + .3, .5); s_pop(c[1] + .3, 480, .25)
    for k, x in enumerate((.1, .28, .5, .66, .95, 1.2, 1.5, 1.75, 2.05)): s_drip(c[2] + x, 420 + 140 * (k * 5 % 4), .32)
    s_thud(c[2] + .1, .4); s_sad(c[2] + .95, .16)
    s_glint(c[3] + .15, .1); s_buzz(e["pet"] - .75, .75, .2); s_thud(e["pet"], .8); s_boing(e["pet"] + .02, 330, .25); s_tada(e["pet"] + .15, .12)
    for k in range(4): s_tick(c[4] + .08 + k * .26, .22)
    s_riser(e["hit"] - .5, .48, .32); s_squirt(e["aim"], c[5] - e["aim"] - .1, .05); s_boom(e["hit"], .7); s_ok(e["hit"] + .08, .22); s_coin(e["hit"] + .3, .14)
    for k in range(4): s_drip(c[5] + .1 + k * .22, 500 + 90 * (k % 3), .22)
    s_whoosh(e["aft"] - .08, .4, .3); s_glint(e["aft"] + .15, .14); s_tada(e["aft"] + .4, .13)
    for k in range(int((e["low"] - c[6]) / .3)): s_thud(c[6] + .1 + k * .3, .14)
    s_ng(c[6] + .6, .16); s_thud(e["low"], .5); s_tada(e["low"] + .15, .16); s_buzz(e["low"] + .1, e["back"] - e["low"], .1); s_whoosh(e["back"] - .1, .5, .3)
    duck_sfx()
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["why"] + .1, 0), (c[2], c[3], .45), (e["pet"] - .4, e["pet"], 0), (e["hit"] - .45, e["hit"], 0), (e["low"] - .3, e["low"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
