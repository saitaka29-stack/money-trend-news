"""掃除機と航空券：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["[掃除機]を買うと"]), (0, 1, 2, ["海外行きの", "[航空券]が"]), (0, 2, 3, ["[2枚]ついてくる"]), (1, 0, 1, ["1992年"]), (1, 1, 1.5, ["[イギリス]で"]), (1, 1.5, 2, ["本当にあった", "キャンペーンです"]),
    (2, 0, 1, ["条件は"]), (2, 1, 2, ["[100ポンド以上]の", "買い物をするだけ"]), (3, 0, 1, ["会社は"]), (3, 1, 2, ["[面倒な手続き]で"]), (3, 2, 3, ["[あきらめる人]が多いと", "考えました"]),
    (4, 0, 1, ["ところが"]), (4, 1, 2, ["[予想をはるかに超える]", "申し込みが"]), (4, 2, 3, ["[殺到]します"]), (5, 0, 1, ["かかった費用は"]), (5, 1, 2, ["およそ", "[5000万ポンド]"]), (5, 2, 3, ["幹部は"]), (5, 3, 4, ["[職を失いました]"]),
    (6, 0, 1, ["[おまけ]を出すなら"]), (6, 1, 2, ["[全員分]の費用を"]), (6, 2, 3, ["[計算する]"])]
else: _c = [(0, 0, 1, ["Buy a", "[vacuum cleaner]"]), (0, 1, 2, ["get two [free]", "[plane tickets]"]), (1, 0, 1, ["This really happened", "in [Britain]"]), (1, 1, 2, ["in [1992]"]), (2, 0, .45, ["All you had to do"]), (2, .45, 1, ["was spend [£100]"]),
    (3, 0, .52, ["The company hoped", "most people"]), (3, .52, 1, ["would [give up] on the", "difficult [paperwork]"]), (4, 0, 2, ["Instead, applications", "[poured in]"]), (4, 2, 3, ["[far more]", "than expected"]),
    (5, 0, 1, ["It cost about", "[50 million pounds]"]), (5, 1, 2, ["and top executives", "[lost their jobs]"]), (6, 0, 1, ["Before you offer", "a [freebie]"]), (6, 1, 1.5, ["[do the math]"]), (6, 1.5, 2, ["as if [everyone]", "will claim it"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 175), L("掃除機のおまけが", "FREE WITH A VACUUM:"), L(104, 86), k); text(im, (540, 325), L("[航空券2枚!?]", "[2 PLANE TICKETS?!]"), L(142, 100), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if .2 < t < EV["pl0"]: shout(im, (250, 690), L("ドンッ!!", "BAM!!"), 130, q(.2) * w, 12)
        for k, n in ((EV["pl0"], "a"), (EV["pl1"], "b")):
            if t > k + .15: tag(im, (at(n, t)[0], at(n, t)[1] + 40), L("航空券", "FREE"), 58, q(k + .15), "#FF4D4D")
        if t > EV["pl1"] + .3: bubble(im, (330, 1330), L("本当だよ!", "For real!"), 56, q(EV["pl1"] + .3), (545, 1225))
    elif t < c[2]:
        shout(im, (540, 230), L("1992年", "1992"), L(200, 250), q(c[1] + .1), 6, "#FFE03A", "#FFFFFF"); shout(im, (800, 430), L("実話!!", "TRUE STORY!"), L(140, 110), q(c[1] + .75) * w, -7)
    elif t < c[3]:
        l, r = at("l", t), at("r", t); tag(im, (l[0], l[1] - 70), L("100ポンド〜", "£100"), L(54, 70), q(c[2] + .15), "#3A6FD8")
        if t > EV["tip"] + .1: tag(im, (r[0], r[1] - 30), L("航空券2枚", "2 TICKETS"), 54, q(EV["tip"] + .1), "#FF7A00"); shout(im, (540, 250), L("おまけの方が高い!?", "WORTH WAY MORE?!"), L(108, 118), q(EV["tip"] + .05) * w, 5)
        else: text(im, (540, 230), L("[どっちが高い?]", "[WHICH COSTS MORE?]"), L(110, 86), q(c[2] + .1))
    elif t < c[4]:
        if t < EV["f3"]: text(im, (540, 240), L("会社の[作戦]", "THE [PLAN]"), 130, q(c[3] + .1))
        else: bubble(im, (540, 165), L("どうせ、あきらめるさ", "They'll give up."), L(62, 70), q(EV["f3"] + .1), at("b", t))
        if EV["f3"] + .35 < t < EV["g3"] + .45: shout(im, (270, 1010), L("書類ドサッ!!", "PAPERWORK!!"), L(88, 92), q(EV["f3"] + .35) * w, 6, "#FFE03A", "#FFFFFF")
        if t > EV["g3"] + .45 and at("c", t): bubble(im, (300, 1010), L("もうムリ…", "I quit..."), 54, q(EV["g3"] + .45), (at("c", t)[0] + 30, at("c", t)[1] - 5))
    elif t < EV["b4"]: shout(im, (540, 200), L("ドドドドド!!", "STAMPEDE!!"), L(165, 190), q(c[4] + .05) * w, 5); 
    elif t < c[5]:
        shout(im, (540, 210), L("申し込み殺到!!", "TOO MANY!!"), L(135, 180), q(EV["b4"] + .05) * w, 5)
        if t > EV["b4"] + .45: bubble(im, (330, 560), L("うわぁぁ!", "Nooo!"), 72, q(EV["b4"] + .45), at("b", t), True)
    elif t < c[6]:
        if t < EV["n5"]: shout(im, (330, 330), L("ズゴゴゴ!", "VROOOM!"), 150, q(c[5] + .05) * w, 10, "#2F6BFF")
        elif t < EV["b5"]:
            n = int(5000 * min(1, (t - EV["n5"]) / .7)); s = f"{n:,}万" if JA else f"£{n // 100}"
            text(im, (540, 220), L("およそ", "ABOUT"), 80); shout(im, (540, 390), s + L("ポンド", " MILLION"), L(138, 150), 1 + .12 * (1 - q(EV["n5"] + .7)) if t > EV["n5"] + .7 else 1, 4)
        else:
            shout(im, (540, 190), L("5000万ポンド", "£50 MILLION"), L(120, 140), 1, 4)
            if t > EV["b5"] + .25: shout(im, (800, 1050), L("とほほ…", "FIRED..."), 110, q(EV["b5"] + .25), 6, "#C9D4FF", "#2B3266")
        text(im, (540, 1838), L("※費用はおよその額です", "*Approximate cost"), 40)
    elif t < EV["drop"]:
        if t < EV["c6"]: text(im, (540, 200), L("おまけ代", "FREEBIE COST"), 110, q(c[6] + .1)); text(im, (540, 350), L("× [全員分]", "× [EVERYONE]"), 140, q(EV["a6"])) if t > EV["a6"] else None
        else: shout(im, (540, 270), L("先に計算!!", "DO THE MATH!!"), L(190, 165), q(EV["c6"]) * w, 5)
    else: title(im, t)
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, None, 2, 1, 3, None, 2, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(.05, .45); s_boing(.3, 240, .25)
    for k in (e["pl0"], e["pl1"]): s_jet(k - .15, .7, .4); s_ok(k + .15)
    s_whoosh(c[1] - .1, .5, .4); s_boom(c[1] + .1, .5); [s_pop(c[1] + .3 + k * .4, 300 + 30 * k, .14) for k in range(7)]; s_ok(c[1] + .75)
    s_whoosh(c[2] - .1, .5, .3); s_riser(e["tip"] - .5, .45); s_boom(e["tip"], .9); s_boing(e["tip"] + .1, 200, .35); s_glint(e["tip"] + .15)
    s_whoosh(c[3] - .1, .5, .3); s_thud(e["f3"] + .1, .5); [s_tick(e["f3"] + .12 + k * .045, .32) for k in range(16)]; s_thud(e["f3"] + .8, .5); s_sad(e["g3"] + .45)
    n = int((e["b4"] - c[4]) / .11); [s_thud(c[4] + k * .11, .2 + .3 * k / n) for k in range(n)]
    s_boom(e["b4"], .9); [s_whoosh(e["b4"] + k * .16, .28, .25) for k in range(int((c[5] - e["b4"]) / .16))]; s_ng(e["b4"] + .45, .25)
    s_jet(c[5], e["b5"] - c[5], .35); [s_coin(c[5] + .15 + k * .17, .08) for k in range(int((e["b5"] - c[5]) / .17))]; s_boom(e["n5"] + .7, .9); s_thud(e["b5"] - .1, .35); s_sad(c[6] - .95, .12)
    s_whoosh(c[6] - .1, .5, .3); [s_pop(e["a6"] + k * .06, 420 + 45 * k, .2) for k in range(10)]; [s_tick(e["c6"] - .35 + k * .07, .35) for k in range(5)]; s_boom(e["c6"], .8); s_tada(e["c6"] + .05, .16); s_whoosh(e["drop"] - .1, .5, .4)
def gate(tt):
    e = EV; g = np.ones_like(tt)
    for a, b, v in ((0, S[0] + .6, 0), (e["tip"] - .5, e["tip"], 0), (e["b5"] - .05, e["cut"][6], .2), (e["c6"] - .35, e["c6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
