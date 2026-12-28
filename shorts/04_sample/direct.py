# 食品サンプル：背景・描き文字・字幕・効果音（common/page.py から読み込まれる）
s = S; c = C; b1 = 1610
def cap(i, a, z, y, ja, en=None): return (s[i] + a, s[i] + z, y, ja)
J = [cap(0, 0, 2.25, b1, ["この[ラーメン]、", "[9,800円]"]), cap(0, 2.3, 3.85, b1, ["しかも、", "[食べられません]"]),
    cap(1, 0, 1.15, b1, ["正体は…"]), cap(1, 1.15, 3.5, b1, ["お店の前に並ぶ", "[食品サンプル]"]),
    cap(2, 0, .95, b1, ["なぜ、[偽物]に"]), cap(2, .95, 2.95, b1, ["そんな[お金]を", "かけるのでしょう？"]),
    cap(3, 0, c["gl"] - s[3], b1, ["[量]も、[具]も、[見た目]も"]), cap(3, c["gl"] - s[3], 3.0, b1, ["[ひと目]で", "わかるからです"]),
    cap(4, 0, 1.13, b1, ["[日本語が読めない]", "人にも"]), cap(4, 1.13, 2.5, 1715, ["ちゃんと", "[伝わります]"]),
    cap(5, 0, 2.55, b1, ["入る前の「どんな料理？」", "という[不安]を"]), cap(5, 2.55, 3.8, b1, ["[消してくれる]んです"]),
    cap(6, 0, 1.35, b1, ["百の[説明]より"]), cap(6, 1.35, 2.45, b1, ["一つの[見本]"]), cap(6, 2.5, c["loop"] - s[6], b1, ["[偽物]が、[本物]を", "売っています"])]
E_ = [cap(0, 0, 2.95, b1, ["This ramen costs", "[9,800 yen]"]), cap(0, 3.0, 4.8, b1, ["And you", "[can't eat it!]"]),
    cap(1, 0, 1.0, b1, ["It's [fake food]"]), cap(1, 1.0, 3.2, b1, ["made for restaurant", "windows in Japan"]),
    cap(2, 0, 2.28, b1, ["So why pay that much", "for a [fake]?"]),
    cap(3, 0, c["gl"] - s[3], b1, ["The [size], the [toppings],", "the [look]"]), cap(3, c["gl"] - s[3], 3.65, b1, ["You get it all", "[at a glance]"]),
    cap(4, 0, 1.2, b1, ["Can't read [Japanese]?"]), cap(4, 1.2, 2.88, 1715, ["No problem.", "[Just point!]"]),
    cap(5, 0, 1.05, b1, ["It [answers] your questions"]), cap(5, 1.05, 2.58, b1, ["before you even", "[walk in]"]),
    cap(6, 0, 1.0, b1, ["Don't [explain] it."]), cap(6, 1.0, 1.9, b1, ["[Show it.]"]), cap(6, 1.9, c["loop"] - s[6], b1, ["The [fake] sells", "the [real thing]"])]
CAP = E_ if EN else J
_bg = {}
def BG(n, k, t):
    if n == "bite" and t < c["bite"]: n = "loop"
    q = (n, k)
    if q not in _bg:
        f = {"bite": lambda: focus((540, 760), "#FFD23F", k), "loop": lambda: tone("#FFF3C9", "#FFC94D"), "smug": lambda: focus((540, 1330), "#FF8FB3", 5 + k, r0=.22, col="#FFFFFF"),
            "shop": lambda: tone("#8FD3FF", "#FFFFFF"), "worry": lambda: tone("#B9A6E8", "#FFFFFF") if k < 9 else 0, "why": lambda: focus((540, 480), "#7FE0D0", 9 + k, n=90, r0=.27),
            "coin": lambda: rays((540, 1250), "#FFF0B0", "#FFD84D"), "size": lambda: tone("#FFFFFF", "#8FD3FF"), "top": lambda: tone("#FFFFFF", "#FFC94D"), "shine": lambda: rays((540, 1450), "#FFE3EE", "#FFB6D0"),
            "menu": lambda: focus((700, 420), "#C9C3DA", 20 + k, n=80, r0=.28), "point": lambda: rays((330, 1300), "#D8F7C8", "#A9E88F"), "paper": lambda: tone("#FFFFFF", "#B8C4D6"), "sell": lambda: rays((760, 1200), "#FFE9A8", "#FFC94D")}[n]
        _bg[q] = f()
    return _bg[q]
SHAKE = [(c["bite"], 42), (c["price"], 26), (c["no"] + .06, 20), (c["p1"], 12), (c["p2"], 12), (c["p3"], 12), (c["punch"], 40), (c["stamp"], 40)]
def arrow(im, x0, x1, y, k, col=RE):
    d = ImageDraw.Draw(im); m = (x0 + x1) / 2; a, z = m + (x0 - m) * k, m + (x1 - m) * k
    if k < .1: return
    for w, cc, g in ((30, INK, 9), (14, col, 0)):
        d.line((a + 30, y, z - 30, y), fill=cc, width=w)
        for p, q in ((a, 1), (z, -1)): d.polygon([(p - q * g, y), (p + q * (48 + g * .3), y - 36 - g), (p + q * (48 + g * .3), y + 36 + g)], fill=cc)
def twinkle(im, x, y, r, t, ph):
    r = r * max(0, math.sin(t * 7 + ph)); d = ImageDraw.Draw(im)
    if r > 6:
        for g, cc in ((7, INK), (0, "#FFFFFF")): d.polygon([(x + (r + g * 1.6 if i % 2 == 0 else r * .2 + g) * math.cos(math.pi * i / 4), y + (r + g * 1.6 if i % 2 == 0 else r * .2 + g) * math.sin(math.pi * i / 4)) for i in range(8)], fill=cc)
def draw(im, t, k):
    w = 3 * (k - 1)
    if t < PAGES[0]["end"]:
        a = c["bite"]
        if t < a: balloon(im, (800, 210), [tx("あーん", "Aaah~")], 74, 1, (640, 330))
        elif t < c["price"] + .12: star(im, (540, 215), 480, 170, stampk(t, a), "#FFFFFF", 18, k); lett(im, (540, 215), tx("ガキンッ!!", "CLANG!!"), 205, stampk(t, a), RE, 6 + w)
        if t >= c["price"]: star(im, (540, 215), 470, 175, stampk(t, c["price"]), RE, 20, 3); lett(im, (540, 215), tx("9,800円!?", "¥9,800?!"), 185, stampk(t, c["price"]), YE, -4 + w * .4, .5); note(im, (540, 425), tx("※食品サンプル専門店の販売例（税込）", "*Example price at one replica shop, tax included"), 32)
        if t >= c["no"] + .12: lett(im, (540, 1010), tx("食べられない!?", "NOT FOOD!?"), 140, stampk(t, c["no"] + .12), "#FFFFFF", 5 + w * .4, 1, PK)
    elif t < PAGES[1]["end"]:
        a = c["name"]; lett(im, (540, 175), tx("食品サンプル", "FAKE FOOD"), 150, stampk(t, a), YE, -3, .6)
        if t >= a: x, y = anchor("shop.ra", t); balloon(im, (x + 330, y - 190), [tx("ニセモノです！", "I'm fake!")], 58, pop(t, a + .25), (x + 60, y - 15))
    elif t < PAGES[2]["end"]:
        lett(im, (200, 190), tx("なぜ", "WHY"), 190, stampk(t, c["q"] + .1), YE, 12 + w); lett(im, (885, 190), "!?", 260, stampk(t, c["q"] + .28), RE, -12 - w)
        if t > c["coin"] + .15: lett(im, (225, 1090), tx("ドヤァ", "HEH!"), 110, pop(t, c["coin"] + .2), PK, 10 + w)
    elif t < PAGES[3]["end"]:
        for n, a, xy, wd, col in (("size", c["p1"], (170, 130), tx("量", "SIZE"), YE), ("top", c["p2"], (165, 625), tx("具", "TOPPINGS"), "#8CF06A"), ("shine", c["p3"], (230 if EN else 280, 1105), tx("見た目", "LOOK"), "#7FE3FF")):
            lett(im, (xy[0] + (55 if EN and n == "top" else 10), xy[1]), wd, 100 if EN and n == "top" else 150, stampk(t, a + .06), col, 5, .5)
        if t > c["p1"] + .25: q = pop(t, c["p1"] + .25); arrow(im, 175, 905, 470, q)
        if t > c["p2"] + .15:
            for n, wd, i, off in (("cha", tx("チャーシュー", "PORK"), 0, tx((30, -25), (215, -12))), ("nar", tx("なると", "FISH CAKE"), 1, (-60, 70)), ("egg", tx("味玉", "EGG"), 2, (150, 40))):
                x, y = anchor("top." + n, t); lett(im, (max(170, x + off[0]), y + off[1]), wd, 50, pop(t, c["p2"] + .18 + i * .1), "#FFFFFF", 0, 0, RE, ROUND)
        if t > c["p3"]: [twinkle(im, x, y, r, t, p) for x, y, r, p in ((930, 1130, 75, 0), (840, 1290, 44, 2), (170, 1420, 58, 4), (970, 1440, 46, 1))]
        if t >= c["gl"]: star(im, (790, 905), 270, 112, stampk(t, c["gl"]), RE, 16, 4); lett(im, (790, 905), tx("一発！", "GOT IT!"), 108, stampk(t, c["gl"]), YE, -6 + w * .5, .6)
    elif t < PAGES[4]["end"]:
        for i, (x, y, z) in enumerate(((560, 130, 150), (900, 110, 190), (985, 330, 130))): lett(im, (x, y + 8 * math.sin(t * 7 + i * 2)), "?", z, pop(t, s[4] + .15 + i * .16), (YE, "#FFFFFF", PK)[i], (14, -8, -20)[i] + w * 2)
        if t > c["point"] + .2: x, y = anchor("point.ra", t); balloon(im, (290, 1010), [tx("これください！", "This one!")], 66, pop(t, c["point"] + .22), (560, 1130))
    elif t < PAGES[5]["end"]:
        h = c["punch"]
        for i, wd in enumerate((tx("どんな料理？", "What is it?"), tx("量は？", "How big?"), tx("辛い？", "Spicy?"))):
            if t < h: x, y = anchor(f"worry.g{i}", t); balloon(im, (x, y - 185 - (0 if i != 1 else 5)), [wd], 50, pop(t, s[5] + .1 + i * .2), (x, y - 90))
        if h <= t < h + .75: star(im, (540, 330), 430, 210, stampk(t, h), YE, 18, 7 + k); lett(im, (540, 330), tx("ドカーン!!", "POW!!"), 200, stampk(t, h), RE, 8 + w)
        elif t >= h + .75: lett(im, (540, 300), tx("いらっしゃい！", "WELCOME!"), 140, pop(t, h + .75), YE, 4, .8)
    elif t < c["loop"]:
        h = c["stamp"]
        if t < h: lett(im, (tx(780, 700), 180), tx("説明…", "BLAH BLAH"), 110, pop(t, s[6] + .1), "#D5DBE6", -5 + w)
        else: lett(im, (320, 170), tx("ドンッ!!", "BAM!!"), 170, stampk(t, h), RE, 9 + w)
        a = c["sell"]
        if t > a + .1:
            x, y = anchor("sell.fake", t); lett(im, (x + 20, y - 95), tx("ニセモノ", "FAKE"), 74, stampk(t, a + .12), "#FFFFFF", 4, .4, RE); x, y = anchor("sell.real", t); lett(im, (min(930, x + 140), y - 345), tx("本物", "REAL"), 88, stampk(t, a + (.62 if EN else .7)), YE, -4, .4, BL)
            lett(im, (285, 905), tx("ズルズルッ", "SLURP!"), 92, pop(t, a + 1.25), "#7FE3FF", 10 + w)
    else: balloon(im, (800, 210), [tx("あーん", "Aaah~")], 74, pop(t, c["loop"], .12), (640, 330))
CH = [(57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65), (60, 64, 67, 71)]
MUSIC = (CH, 0, [(0, c["bite"] + .3), (s[2] - .2, s[2] + .05), (c["punch"] - .28, c["punch"]), (c["stamp"] - .2, c["stamp"] + .12), (c["loop"], END)])
def sound():
    a = c["bite"]; s_whoosh(.12, .35, .28); s_gakin(a, .55); s_boom(a, .8); s_boing(a + .32, .22)
    s_ban(c["price"], .6); s_coin(c["price"] + .08, .16, -.3); s_coin(c["price"] + .2, .16, .3)
    s_whoosh(c["no"] - .2, .35); s_ban(c["no"] + .08, .7); s_wah(c["no"] + (.95 if EN else .75), .2)
    p = PAGES; s_paper(p[1]["start"], .4); s_whoosh(s[1] + .1, .35, .85); s_tada(c["name"], .2); [s_pop(c["name"] + .1 + i * .12, 380 + 70 * i, .3, (-.4, 0, -.3, .3)[i]) for i in range(4)]
    s_ban(c["q"] + .1, .6, -.3); s_ban(c["q"] + .28, .65, .3); s_ban(c["coin"], .5); [s_coin(c["coin"] + .1 + i * .1, .09, (-1) ** i * .5) for i in range(9)]
    for i, k in enumerate(("p1", "p2", "p3")): s_whoosh(c[k] - .12, .25, .2, (-.5, .5, 0)[i]); s_ban(c[k] + .06, .6, (-.3, .3, 0)[i]); s_bell(c[k] + .1, (784, 988, 1175)[i], .2)
    s_kira(c["p3"] + .3); s_ban(c["gl"], .5); s_tada(c["gl"] + .04, .18)
    s_paper(p[4]["start"], .4); [s_pop(s[4] + .15 + i * .16, 300 - 40 * i, .32, (-.3, .2, .5)[i]) for i in range(3)]; s_whoosh(c["point"] - .15, .3, .2, .5); s_ban(c["point"] + .05, .5); s_bell(c["point"] + .28, 1319, .25); s_bell(c["point"] + .37, 1760, .25)
    s_paper(p[5]["start"], .4); [s_pop(s[5] + i * .2, 200 - 25 * i, .4, (-.5, 0, .5)[i]) for i in range(3)]; s_roll(s[5] + .65, c["punch"] - s[5] - .95, .16)
    s_whoosh(c["punch"] - .25, .55, .27); s_boom(c["punch"], 1.); s_ban(c["punch"], .7); s_kira(c["punch"] + .15); s_ding(c["door"] + .1, .26)
    [s_paper(p[6]["start"] + .08 + i * .06, .28, (-1) ** i * .4) for i in range(14)]; s_whoosh(c["stamp"] - .2, .4, .2); s_boom(c["stamp"], 1.); s_ban(c["stamp"], .5)
    s_whoosh(c["sell"] - .15, .3, .2); s_ban(c["sell"] + .1, .5, -.4); s_ban(c["sell"] + (.62 if EN else .7), .5, .4); s_slurp(c["sell"] + 1.25, .5, .3); s_pop(c["loop"] + .02, 500, .35)
