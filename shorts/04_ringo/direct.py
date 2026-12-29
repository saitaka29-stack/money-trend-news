"""落ちないりんご：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["[台風]で、"]), (0, 1, 2, ["りんごの[9割]が", "落ちました"]), (1, 0, 1, ["[1991年]、"]), (1, 1, 1.5, ["収穫直前の[青森]で"]), (1, 1.5, 2, ["起きた[実話]です"]),
    (2, 0, 1, ["畑は[壊滅]"]), (2, 1, 2, ["農家は[頭を抱えました]"]), (3, 0, .58, ["でも、[枝に残った]", "りんごを見て"]), (3, .58, 1, ["[ひらめきます]"]),
    (4, 0, 1, ["これは、"]), (4, 1, 2, ["[落ちないりんご]だ"]), (4, 2, 3, ["[受験生]に届けよう!"]), (5, 0, 1, ["神社で[縁起物]として", "売ると"]), (5, 1, 2, ["たちまち[完売]", "したそうです"]),
    (6, 0, 1, ["[味]ではなく"]), (6, 1, 2, ["[意味]を届けたから"]), (6, 2, 3, ["[選ばれた]のです。"])]
else: _c = [(0, 0, .45, ["A typhoon", "knocked down"]), (0, .45, 1, ["[90%] of the apples"]), (1, 0, .56, ["It really happened", "in [Aomori, Japan]"]), (1, .56, 1, ["right before", "the [1991 harvest]"]),
    (2, 0, 1, ["The orchards", "were [ruined]"]), (2, 1, 2, ["The farmers were", "in [despair]"]), (3, 0, 1, ["Then"]), (3, 1, 1.45, ["they [noticed]"]), (3, 1.45, 2, ["the apples", "[still hanging on]"]),
    (4, 0, .42, ["In Japanese,", "[\"to fall\"]"]), (4, .42, 1, ["also means", "[to fail an exam]"]), (4, 1, 2, ["So these were"]), (4, 2, 3, ["apples that", "[never fail!]"]),
    (5, 0, .36, ["[Shrines] sold them", "to students"]), (5, .36, .62, ["as [lucky charms]"]), (5, .62, 1, ["and they reportedly", "[sold out fast]"]), (6, 0, 1, ["They didn't sell", "[flavor]"]), (6, 1, 2, ["They sold [meaning]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    text(im, (540, 170), L("残ったりんごが", "WHY DID STUDENTS"), L(112, 92), k); text(im, (540, 325), L("[なぜ完売!?]", "[WANT THIS ONE?]"), L(168, 104), k)
_rn = np.random.default_rng(7).uniform(0, 1, (70, 3))
def rain(im, t):
    d = ImageDraw.Draw(im)
    for x, y, z in _rn:
        y = (y + t * (2.2 + z)) % 1.15 * 1920 - 150; x = (x * 1500 - y * .28) % 1250 - 60; l = 90 + 90 * z; d.line((x, y, x - l * .28, y + l), fill="#E4ECFF", width=5)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        rain(im, t); h = at("hero", t)
        if EV["drop"] < t: shout(im, (270, 1060), L("ドドドッ!!", "THUD!!"), L(130, 190), q(EV["drop"] + .1) * w, 9); shout(im, (900, 850), L("9割", "-90%"), L(170, 150), q(EV["drop"] + .35) * w, -8, "#FFE03A")
        if t > EV["drop"] + .75: bubble(im, (815, 520), L("落ちない…!", "Not today!"), 58, q(EV["drop"] + .75), (h[0] + 95, h[1] - 60), True)
        title(im, t)
        text(im, (540, 1838), L("※落ちた割合は、当時を伝える記事の数字です", "*As reported in later accounts of the storm"), 38)
    elif t < c[2]:
        if t >= EV["b1"]: rain(im, t)
        tag(im, (540, 140), L("1991年 青森", "AOMORI, 1991"), 92, q(c[1] + .08), "#FF3B3B")
        if t < EV["b1"]: bubble(im, (720, 640), L("もうすぐ収穫!", "Almost harvest!"), 60, q(c[1] + .35), (at("fm", t)[0] + 50, at("fm", t)[1] - 20)) if t > c[1] + .35 else None
        else: shout(im, (800, 760), L("ゴゴゴ…", "RUMBLE"), L(140, 150), q(EV["b1"] + .15) * w, -8, "#8FA2FF")
    elif t < c[3]:
        if t < EV["b2"]: shout(im, (540, 330), L("壊滅…", "RUINED..."), L(230, 230), q(c[2] + .08), 5, "#8FA2FF")
        elif t > EV["b2"] + .22: shout(im, (850, 900), L("ガーン!!", "NOOO!!"), L(140, 170), q(EV["b2"] + .22) * w, -9)
    elif t < c[4]:
        a = at("ap", t)
        if t < EV["idea"]:
            shout(im, (a[0] - 10, a[1] - 330), L("ぶらーん", "HANG ON"), L(130, 130), q(c[3] + .1), 7, "#FFE03A")
            if t > c[3] + .55: bubble(im, (260, 640), L("あれ…?", "Huh...?"), 62, q(c[3] + .55), (330, 990))
        else: shout(im, (540, 290), L("ピカーン!!", "BINGO!!"), L(200, 270), q(EV["idea"]) * w, 6)
    elif t < c[5]:
        if (t < EV["mid"]) == JA:
            a = c[4] if JA else EV["mid"]; shout(im, (540, 270), L("落ちない!!", "NEVER FAILS!!"), L(210, 185), q(a + (.45 if JA else 1.2)) * w, 5)
            tag(im, (540, 1370), L("合格ハチマキ", "合格 = PASS"), 66, q(a + .3), "#E8202E")
        elif JA:
            if t > EV["mid"] + .4: bubble(im, (640, 480), "これは落ちない!", 66, q(EV["mid"] + .4), (at("st", t)[0], at("st", t)[1] - 30), True)
        else:
            tag(im, (540, 200), "落ちる (ochiru)", 84, q(c[4] + .1), "#7A4DD8"); shout(im, (290, 430), "FALL", 190, q(c[4] + .75), 8, "#8FA2FF"); f = S[4] + D[4] * .30
            if t > f: shout(im, (760, 560), "= FAIL!", 200, q(f) * w, -7)
    elif t < c[6]:
        tag(im, (540, 200), L("合格祈願のりんご", "LUCKY CHARM APPLES"), L(80, 72), q(c[5] + .08), "#E8202E") if t < EV["out"] else shout(im, (540, 230), L("即 完売!!", "SOLD OUT!!"), L(230, 220), q(EV["out"]) * w, 5)
        if c[5] + .5 < t < EV["out"]: bubble(im, (800, 480), L("ください!", "Me! Me!"), 58, q(c[5] + .5), (860, 1000), True)
    elif t < EV["brk"]:
        a, b = at("b1", t), at("b2", t); tag(im, (a[0], a[1] + 165), L("味", "FLAVOR"), L(78, 58), q(c[6] + .1), "#6B7890")
        if t > EV["mean"]: tag(im, (b[0], b[1] + 165), L("意味", "MEANING"), L(78, 58), q(EV["mean"]), "#E8202E"); shout(im, (540, 290), L("意味で売れた!", "MEANING SELLS!"), L(152, 175), q(EV["mean"] + .15) * w, 5)
    else: rain(im, t); title(im, t)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, None, 2, 3, None, 1, 3, 2], 0)
def s_wind(t, d, g=.4):
    n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(70) / 70, "same") * 3; q = np.arange(n) / R; add(sfx, t, z * (.6 + .4 * np.sin(2 * np.pi * 1.7 * q)) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (.08 * R)), g)
def sound():
    c, e = EV["cut"], EV
    s_wind(0, c[1], .5); s_boom(.0, .6)
    for k in range(9): s_thud(e["drop"] + .55 + k * .075, .34); s_pop(e["drop"] + k * .075, 700 - 40 * k, .12)
    s_boom(e["drop"] + .6, .8); s_boing(e["drop"] + .8, 460, .26)
    s_glint(c[1] + .05, .07); s_wind(e["b1"] - .1, c[2] - e["b1"], .55); s_boom(e["b1"] + .1, .6)
    s_sad(c[2] + .1, .2); s_boom(e["b2"] + .15, .85)
    s_boing(c[3] + .1, 300, .2); s_boing(c[3] + .55, 380, .16); s_riser(e["idea"] - .35, .33, .3); s_glint(e["idea"], .16); s_tada(e["idea"] + .08, .16)
    a = c[4] if JA else e["mid"]; s_whoosh(a - .05, .5, .3); s_boom(a + (.45 if JA else 1.2), .8); s_tada(a + (.5 if JA else 1.25), .14)
    if JA: s_whoosh(e["mid"], .5, .3); s_ok(e["mid"] + .42, .2); s_boing(e["mid"] + .42, 360, .2)
    else: s_pop(c[4] + .1, 420, .3); s_pop(c[4] + .75, 360, .3); s_ng(S[4] + D[4] * .30, .28)
    s_whoosh(c[5] - .05, .5, .3); m = e["out"] - c[5] - .5
    for i in range(8): s_coin(e["out"] - .1 - (7 - i) * m / 8, .09)
    s_boom(e["out"], .8); s_tada(e["out"] + .05, .18)
    s_whoosh(c[6] - .05, .4, .3); s_riser(e["mean"] - .3, .28, .32); s_boom(e["mean"], .85); s_glint(e["mean"] + .15, .1); s_wind(e["brk"], END - e["brk"], .5)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["drop"] + .6, 0), (e["b1"], c[3], .45), (e["idea"] - .35, e["idea"], 0), (e["mean"] - .32, e["mean"], 0), (e["brk"], END, 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
