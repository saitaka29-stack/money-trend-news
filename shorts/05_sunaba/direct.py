"""すなば珈琲：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["日本で[1つだけ]、"]), (0, 1, 2, ["[スタバがない県]が", "ありました"]), (1, 0, 1, ["それは、"]), (1, 1, 2, ["砂丘で有名な", "[鳥取県]です"]), (2, 0, 1, ["知事は言いました"]), (2, 1, 2, ["[スタバはない]けど、"]), (2, 2, 3, ["[スナバがある]。"]),
    (3, 0, 1, ["この[ダジャレ]が、"]), (3, 1, 2, ["[全国]で話題になります"]), (4, 0, 1, ["すると地元の会社が、"]), (4, 1, 2, ["本当に", "「[すなば珈琲]」を開店"]), (5, 0, 1, ["スタバが来たあとも、"]), (5, 1, 2, ["県内[12店]まで", "増えました"]),
    (6, 0, 1, ["[足りないもの]は、"]), (6, 1, 2, ["[笑い]に変えれば", "[武器]になるのです。"])]
else: _c = [(0, 0, .45, ["[One prefecture]", "in Japan"]), (0, .45, 1, ["had [no Starbucks]", "at all"]), (1, 0, 1, ["It was [Tottori,]"]), (1, 1, 2, ["famous for its", "giant [sand dunes]"]), (2, 0, 1, ["The governor joked:"]), (2, 1, 2, ["We have [no Sutaba,]"]), (2, 2, 3, ["but we do have", "[Sunaba!]"]), (2, 3, 4, ["That means [sand]"]),
    (3, 0, .4, ["The [pun]"]), (3, .4, 1, ["made news", "[all over Japan]"]), (4, 0, .5, ["So a [local company]"]), (4, .5, 1, ["really opened", "[Sunaba Coffee]"]), (5, 0, 1, ["Starbucks came too,"]), (5, 1, 2, ["but Sunaba grew", "to [12 shops] there"]), (6, 0, 1, ["Turn [what you lack]", "into a [laugh,]"]), (6, 1, 2, ["and it becomes", "[your strength]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    text(im, (540, 165), L("日本で1県だけ", "ONLY ONE PLACE HAD"), L(120, 84), k); text(im, (540, 315), L("[スタバがない!?]", "[NO STARBUCKS?!]"), L(132, 110), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        x, y = at("tt", t); r = 62 + 8 * math.sin(t * 14)
        if t < EV["zm"]: ImageDraw.Draw(im).ellipse((x - r, y - r, x + r, y + r), outline="#FF3B3B", width=13); shout(im, (x - 40, y - 135), L("ここ!", "HERE!"), 92, 1, -6)
        if t > EV["zm"] + .3: shout(im, (540, 1330), L("ここだけ、ない!", "NOT HERE!"), L(130, 200), q(EV["zm"] + .3) * w, 5)
        title(im, t); text(im, (540, 1838), L("※2015年に出店する前のお話です", "*Before the first Starbucks opened there in 2015"), 38)
    elif t < c[2]:
        tag(im, (540, 180), L("鳥取県", "TOTTORI, JAPAN"), L(120, 84), q(c[1] + .08), "#C9702B")
        if t > c[1] + .9: shout(im, (700, 480), L("砂丘!!", "SAND DUNES!!"), L(180, 150), q(c[1] + .9) * w, -6, "#FFE03A")
    elif t < c[3]:
        if t < EV["no"]: bubble(im, (540, 330), L("えー、みなさん", "Ladies and gentlemen..."), L(70, 56), q(c[2] + .15), (at("gv", t)[0], at("gv", t)[1])) if t > c[2] + .15 else None
        elif t < EV["ys"]: shout(im, (540, 1035), L("スタバは、ない!", "NO SUTABA"), L(140, 180), q(EV["no"] + .1), 4, "#8FA2FF"); JA or tag(im, (540, 230), "Sutaba = Starbucks", 62, q(EV["no"] + .1), "#6B7890")
        else: shout(im, (540, 270), L("スナバがある!!", "WE HAVE SUNABA!!"), L(146, 150), q(EV["ys"]) * w, 5); JA or tag(im, (540, 520), "Sunaba = sand pit", 62, q(EV["ys"] + .3), "#C9702B")
    elif t < c[4]:
        shout(im, (540, 230), L("全国で話題!!", "ALL OVER THE NEWS!!"), L(180, 142), q(c[3] + .15) * w, 5)
        if t > EV["tvn"]: x = at("p1", t); shout(im, (230, 1370), L("ワハハ", "HA HA"), 130, q(EV["tvn"]) * w, 9, "#FFE03A"); shout(im, (850, 1390), L("うまい!", "GOOD ONE!"), L(120, 100), q(EV["tvn"] + .25) * w, -8, "#FFE03A")
    elif t < c[5]:
        if t < EV["opn"]: bubble(im, (540, 420), L("本当に作ろう!", "Let's really do it!"), 66, q(c[4] + .15), at("ow", t), True) if t > c[4] + .15 else None
        else: shout(im, (540, 230), L("本当に開店!!", "IT'S REAL!!"), L(162, 230), q(EV["opn"]) * w, 5)
    elif t < c[6]:
        n = 1 + int(11 * min(1, max(0, (t - EV["cnt"]) / max(.5, S[5] + D[5] * .85 - EV["cnt"]))) + 1e-6)
        if t < EV["cnt"]: a = at("cp", t); bubble(im, (720, 1010), L("来ました!", "Hi there!"), 60, q(c[5] + .4), a) if t > c[5] + .4 else None; shout(im, (540, 240), L("スタバも上陸!", "STARBUCKS ARRIVES"), L(160, 150), q(c[5] + .15), 4, "#1FBF5B")
        else: shout(im, (540, 240), L(f"県内{n}店" + ("!!" if n > 11 else ""), f"{n} SHOPS" + ("!!" if n > 11 else "")), L(215, 230), w if n > 11 else 1, 5)
        text(im, (540, 1838), L("※店舗数は公式サイトより（2026年12月時点）", "*Shop count from the official site, Dec 2026"), 38)
    elif t < EV["brk"]:
        if t < EV["win"]: shout(im, (540, 300), L("ない…", "WE LACK..."), L(230, 210), q(c[6] + .08), 5, "#8FA2FF")
        else: shout(im, (540, 250), L("笑いは武器!!", "LAUGH = POWER!!"), L(182, 158), q(EV["win"]) * w, 5)
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 69), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)], [0, 2, 3, None, 2, 1, None, 3], 5)
def sound():
    c, e = EV["cut"], EV
    for k in range(10): s_pop(.02 + k * .04, 380 + 30 * k, .13)
    s_whoosh(e["zm"] - .05, .45, .5); s_boom(e["zm"] + .32, .75); s_sad(e["zm"] + .5, .16)
    s_tada(c[1] + .08, .12); s_boing(c[1] + .9, 330, .24)
    s_ok(c[2] + .15, .14); s_thud(e["no"], .5); s_ng(e["no"] + .25, .3); s_riser(e["ys"] - .28, .26, .3); s_boom(e["ys"], .9); s_boing(e["ys"] + .05, 380, .32); s_tada(e["ys"] + .1, .16)
    for k in range(6): s_pop(c[3] + .05 + .12 * k, 340 + 60 * k, .24)
    for k in range(6): s_boing(e["tvn"] + .16 * k, 420 + 50 * (k % 3), .11)
    s_pop(c[4] + .15, 480, .3); s_riser(e["opn"] - .32, .3, .32); s_boom(e["opn"], .85); s_tada(e["opn"] + .06, .2); s_glint(e["opn"] + .2, .08)
    s_whoosh(c[5] + .05, .4, .35); m = max(.5, S[5] + D[5] * .85 - e["cnt"])
    for k in range(1, 12): s_coin(e["cnt"] + m * k / 11, .11)
    s_boom(e["cnt"] + m, .7)
    s_sad(c[6] + .1, .18); s_riser(e["win"] - .3, .28, .32); s_boom(e["win"], .9); s_tada(e["win"] + .08, .2); s_glint(e["win"] + .15, .1); s_whoosh(e["brk"], .6, .34)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((e["zm"], c[1], .2), (e["no"], e["ys"], .25), (e["ys"] - .28, e["ys"], 0), (e["opn"] - .32, e["opn"], 0), (c[6], e["win"], .15), (e["win"] - .3, e["win"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
