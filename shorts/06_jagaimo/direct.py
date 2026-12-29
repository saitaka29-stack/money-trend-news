"""わざと盗ませたジャガイモ：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["なぜ[兵士]が、"]), (0, 1, 2, ["[ジャガイモ]を", "守っているのでしょう？"]), (1, 0, 1, ["昔の[フランス]で、"]), (1, 1, 2, ["ジャガイモは", "[嫌われ者]でした"]), (2, 0, 1, ["そこで[ある男]が、"]), (2, 1, 1.5, ["畑に[見張り]を"]), (2, 1.5, 2, ["立てたと", "[言われています]"]),
    (3, 0, 1, ["すると[町の人]は、"]), (3, 1, 2, ["よほど[貴重な物]だと", "思いました"]), (4, 0, 1, ["しかも[夜]は、"]), (4, 1, 2, ["見張りが[いない]"]), (4, 2, 4, ["実は、[わざと]です"]),
    (5, 0, 1, ["みんなが[こっそり]", "持ち帰り、"]), (5, 1, 2, ["ジャガイモは", "[広まった]、"]), (5, 2, 3, ["という[伝説]です"]), (6, 0, 1, ["人は、"]), (6, 1, 2, ["[守られている物]ほど、"]), (6, 2, 3, ["[欲しくなる。]"])]
else: _c = [(0, 0, .5, ["Why are [soldiers]"]), (0, .5, 1, ["guarding", "[a potato?]"]), (1, 0, 1, ["Back in the [1700s],"]), (1, 1, 2, ["many people in France", "[hated potatoes]"]), (2, 0, 2, ["So, [legend says],"]), (2, 2, 3, ["one man put [guards]", "around his potato field"]),
    (3, 0, 1, ["And people thought:"]), (3, 1, 2, ["whatever's in there", "must be [really valuable!]"]), (4, 0, 1, ["But [at night],"]), (4, 1, 2, ["the guards [went home]"]), (4, 2, 3, ["[On purpose.]"]),
    (5, 0, 1, ["People [sneaked in],"]), (5, 1, 2, ["took the", "potatoes [home],"]), (5, 2, 3, ["and the potato", "[caught on]"]), (5, 3, 4, ["That's the [legend]"]), (6, 0, 1, ["[Guard] something,"]), (6, 1, 2, ["and people", "[want it more.]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 170), "ジャガイモ1個に", 108, k); text(im, (540, 325), "[なぜ護衛!?]", 170, k)
    else: text(im, (540, 170), "WHY GUARD", 120, k); text(im, (540, 325), "[A POTATO?!]", 158, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, E = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if E["hit"] < t < E["hit"] + .75: shout(im, (540, 560), L("ガキーン!!", "CLANG!!"), L(170, 210), q(E["hit"]) * w, 6)
        if t > E["hit"] + .95: bubble(im, (540, 1360), L("え、ぼく？", "Who, me?"), 72, q(E["hit"] + .95), (at("po", t)[0] + 30, at("po", t)[1] + 60))
        title(im, t)
    elif t < c[2]:
        x = 10 * math.sin(t * 50)
        shout(im, (250 + x, 250), L("イヤ!", "YUCK!"), 150, q(c[1] + .2), 10, "#8338EC"); shout(im, (820 - x, 330), L("ムリ!", "NOPE!"), 150, q(c[1] + .45), -8, "#8338EC")
        if t > E["b1"] + .2: shout(im, (235, 1090), L("しくしく…", "SOB..."), L(92, 120), q(E["b1"] + .2), 5, "#3A9BFF")
    elif t < c[3]:
        if t < E["drops"][0]: bubble(im, (400, 560), L("ひらめいた!", "I've got it!"), 76, q(c[2] + .2), (at("man", t)[0] + 20, at("man", t)[1] + 40), True)
        else: n = sum(t > x for x in E["drops"]); shout(im, (540, 270), L("ドン!" * n, "BAM! " * n), L((250, 165, 118)[n - 1], (250, 200, 160)[n - 1]), q(E["drops"][n - 1]) * w, 5)
        if t > E["drops"][2] + .5: tag(im, (690, 520), L("立入禁止", "KEEP OUT"), 78, q(E["drops"][2] + .5), "#E0263C")
        if t > c[2]: text(im, (540, 1830), L("※諸説あり", "*Legend. Accounts vary."), 44)
    elif t < c[4]:
        if t < E["b3"]: shout(im, (540, 330), L("じーっ…", "STARE..."), 210, q(c[3] + .15), 6, "#FF7A00"); bubble(im, (600, 1290), L("何がある？", "What's in there?"), 70, q(c[3] + .45), (560, 1040))
        elif t > E["b3"] + .2: shout(im, (L(230, 260), 1130), L("お宝!?", "TREASURE?!"), L(125, 110), q(E["b3"] + .2) * w, 5)
    elif t < c[5]:
        lv = _t(4, 1) + S[4] - .1
        if lv < t < E["b4"]: shout(im, (540, 420), L("シーン…", "SILENCE..."), L(200, 170), q(lv + .15), 4, "#FFFFFF", "#3A4A9A")
        elif t < E["b4"]: bubble(im, (400, 330), L("おつかれ〜", "Good night!"), 78, q(c[4] + .2), (430, 640))
        elif t > E["b4"] + .15: shout(im, (270, 1180), L("ニヤリ", "HEH HEH"), L(160, 140), q(E["b4"] + .15) * w, 10, "#FFE03A")
    elif t < c[6]:
        n = int((t - c[5]) * 4.5) % 2; shout(im, ((300, 760)[n], (210, 280)[n]), L("コソ", "TIPTOE"), L(150, 120), 1, (8, -6)[n], "#7FE0FF")
        if t > E["b5"] + .2: shout(im, (540, 1010), L("うまい!!", "YUM!!"), 170, q(E["b5"] + .2) * w, 5)
        if t > E["l5"]: tag(im, (540, 1500), L("※伝説です。諸説あり", "*Legend. Accounts vary."), 48, q(E["l5"]), "#5A4A8A")
    elif t < E["brk"]:
        if t > E["g6"]: shout(im, (540, 280), L("ほしい!!", "WANT!!"), L(250, 290), q(E["g6"]) * w, 5)
        else: tag(im, (540, 300), L("見張り中", "GUARDED"), 110, q(c[6] + .1), "#E0263C")
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, 2, 1, 3, 2, None, 1, 2], 0)
def s_step(t, g=.2): add(sfx, t, tone(140, .1, .03, ((1, 1), (2.3, .4))) + .6 * noise(.1, .012, 4), g)
def s_clang(t, g=.2): add(sfx, t, tone(1180, .9, .2, ((1, 1), (1.47, .8), (2.09, .6), (3.3, .4))), g)
def sound():
    c, e = EV["cut"], EV
    s_whoosh(.05, .6, .35); s_boom(e["hit"], .8); s_clang(e["hit"], .2); s_boing(e["hit"] + .3, 330, .2); s_pop(e["hit"] + .95, 520, .3)
    s_whoosh(c[1] - .08, .4, .3); s_ng(c[1] + .2, .25); s_ng(c[1] + .5, .2); s_thud(e["b1"], .45); s_sad(e["b1"] + .1, .16)
    s_ok(c[2] + .2, .16)
    for i, x in enumerate(e["drops"]): s_whoosh(x - .25, .35, .25); s_boom(x, .55 + .1 * i); s_clang(x + .02, .05)
    s_pop(e["drops"][2] + .5, 380, .3); s_whoosh(c[3] - .05, .4, .3)
    for i in range(4): s_pop(c[3] + .08 + i * .1, 380 + 90 * i, .24)
    s_thud(e["b3"], .4); s_glint(e["b3"] + .2, .12); s_tada(e["b3"] + .25, .1)
    for k in range(int((e["b4"] - c[4]) / .175)): s_step(c[4] + .3 + k * .175, max(.03, .22 - .02 * k))
    for k in range(3): add(sfx, c[4] + .1 + k * .55, tone(4200, .22, .06, ((1, 1), (1.02, .8))), .05)
    s_thud(e["b4"], .45); s_boing(e["b4"] + .15, 190, .22)
    for k in range(int((e["b5"] - c[5]) / .2)): s_step(c[5] + .05 + k * .2, .13); s_pop(c[5] + .05 + k * .2, 700 if k % 2 else 900, .06)
    s_thud(e["b5"], .4); s_tada(e["b5"] + .15, .16); s_boing(e["b5"] + .3, 420, .16); s_whoosh(c[6] - .05, .4, .3); s_clang(c[6] + .2, .1)
    s_riser(e["g6"] - .3, .28, .3); s_boom(e["g6"], .8)
    for k in range(5): s_pop(e["g6"] + .05 + k * .07, 420 + 80 * k, .2)
    s_whoosh(e["brk"], .6, .34)
def gate(tt):
    """BGMを止めて、声と効果音を立たせる"""
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["hit"] + .25, 0), (e["b1"] - .02, c[2], .35), (e["drops"][0] - .25, e["drops"][2] + .2, .15), (c[4], e["b4"] + .1, .3), (e["g6"] - .3, e["g6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
