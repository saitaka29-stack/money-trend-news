"""海賊の補償：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["海賊は、"]), (0, 1, 1.45, ["[右腕]をなくすと"]), (0, 1.45, 2, ["[お金がもらえました]"]), (1, 0, 1, ["その額、なんと"]), (1, 1, 2, ["[銀貨600枚]"]), (2, 0, 1, ["左腕は[500枚]、"]), (2, 1, 2, ["目は[100枚]と、"]), (2, 2, 3, ["先に[契約書]で", "決めていたんです"]),
    (3, 0, 1, ["お金の出どころは、"]), (3, 1, 2, ["みんなで[奪った宝]"]), (4, 0, 1, ["[分ける前]に、"]), (4, 1, 2, ["まず[ケガ人の分]を", "取っておく"]), (5, 0, 2, ["だから[危険な船]でも、"]), (5, 2, 3, ["安心して[仲間]に", "なれたと考えられます"]), (6, 0, 1, ["[人を集める]のは、"]), (6, 1, 2, ["勇気より", "[安心の約束]だ"])], [])
INK, RED, BLU = "#3B2A1A", "#C2261C", "#1F5FBF"
def ink(im, xy, s, size, col): ImageDraw.Draw(im).text(xy, s, font=font(size), fill=col, anchor="mm")
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "海賊の右腕は", 140, k); text(im, (540, 335), "[銀貨600枚!?]", 142, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if t >= e["loop"]: title(im, t)
        elif t < e["pay"]:
            title(im, t)
            if t > e["drop"]: shout(im, (300, 620), "ポンッ!!", 150, q(e["drop"]) * w, 12)
        else: shout(im, (540, 250), "お金が出た!!", 160, q(e["pay"]) * w, 5, "#FF9A00")
    elif t < c[2]:
        n = int(600 * ease_(t, c[1] + .1, e["six"] - c[1] + .15))
        if t < e["six"]: tag(im, (540, 215), f"銀貨 {n}枚…", 100, q(c[1] + .05), "#3E7BD6")
        else: shout(im, (540, 235), f"銀貨{n}枚!!", 165, q(e["six"]) * w, 4)
    elif t < e["cont"] - .1:
        if t > e["left"]: tag(im, (540, 205), "体に値段表!?", 104, q(e["left"]), "#8338EC")
        p = at("s5", t); tag(im, (p[0], p[1] - 130), "左腕", 62, q(e["left"] + .08), "#FF4D4D")
        if t > e["eye"]: p = at("s1", t); tag(im, (p[0], p[1] - 115), "目", 62, q(e["eye"] + .05), "#FF4D4D")
    elif t < c[3]:
        if at("ti", t):
            ink(im, at("ti", t), "ケガの約束", 78, RED)
            for j, (a, b) in enumerate((("右腕", "600枚"), ("左腕", "500枚"), ("右足", "500枚"), ("左足", "400枚"), ("目", "100枚"))): ink(im, at(f"l{j}", t), a, 66, INK); ink(im, at(f"r{j}", t), b, 66, BLU)
        text(im, (540, 130), "先に決めてある!", 96, q(e["cont"] + .1)); note(im, "※17世紀のカリブ海の記録より")
    elif t < c[4]:
        if t < e["open"]: tag(im, (540, 215), "お金はどこから?", 92, q(c[3] + .05), "#3E7BD6")
        else: shout(im, (540, 235), "お宝どーん!!", 158, q(e["open"]) * w, 5, "#FF9A00")
    elif t < c[5]:
        if t < e["wait"]: bubble(im, (790, 560), "山分けだ!", 62, q(c[4] + .2), (at("n", t)[0], at("n", t)[1] - 10))
        elif t < e["give"]: shout(im, (540, 250), "待ったー!!", 185, q(e["wait"]) * w, -5)
        else: shout(im, (540, 240), "ケガ人が先!!", 155, q(e["give"]) * w, 5, "#1FBF5B"); p = at("hh", t); bubble(im, (290, p[1] - 150), "助かる…!", 58, q(e["give"] + .4), (p[0], p[1] - 10))
    elif t < e["join"] - .1:
        shout(im, (540, 230), "ゴロゴロ…ドーン!!", 104, q(c[5] + .05) * w, -5, "#FFE03A", "#2B1F52")
    elif t < c[6]:
        shout(im, (540, 225), "仲間になる!!", 158, q(e["join"]) * w, 5, "#FF9A00"); p = at("a", t); bubble(im, (290, 640), "入ります!", 60, q(e["join"] + .45), (p[0], p[1] - 20)); p = at("c", t); bubble(im, (800, 560), "ようこそ!", 60, q(e["join"] + .85), (p[0], p[1] - 40))
        note(im, "※原典の記録をもとにした解釈です")
    else:
        if t < e["prom"]: tag(im, (540, 215), "人を集めるのは…", 92, q(c[6] + .05), "#8338EC")
        else:
            shout(im, (540, 200), "安心の約束!!", 160, q(e["prom"]) * w, 4)
            if at("ti", t) and t > e["prom"] + .12: ink(im, at("ti", t), "契約書", 72, RED); ink(im, (at("ti", t)[0] + 30, at("l0", t)[1] + 10), "ケガしても安心", 62, INK)
# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, 2, None, 1, 3, None, 2, 1], 0)
def tk(a, b, d=.25): [s_tick(a + k * d, .28) for k in range(int((b - a) / d))]
def jara(a, n=10, g=.1): [s_coin(a + k * .07 + .03 * (k % 2), g) for k in range(n)]
def sound():
    c, e = EV["cut"], EV; s_boom(0, .2); s_whoosh(e["drop"] - .3, .6, .3); s_boom(e["drop"], 1.0); s_boing(e["drop"] + .1, 420, .3); s_tada(e["pay"], .12); jara(e["pay"] + .05, 9)
    s_whoosh(c[1], .4, .3); jara(c[1] + .1, 10, .07); s_riser(e["six"] - .5, .45, .2); s_boom(e["six"], .9); jara(e["six"] + .05, 12, .1); s_glint(e["six"] + .2, .1)
    s_whoosh(c[2], .4, .3); s_pop(e["left"], 420, .3); s_ok(e["left"] + .08, .12); s_pop(e["eye"], 560, .3); s_boing(e["eye"] + .05, 380, .18); s_whoosh(e["cont"] - .2, .6, .4); s_thud(e["cont"] + .1, .5); [s_tick(e["cont"] + .5 + k * .09, .2) for k in range(8)]; s_thud(e["cont"] + 1.15, .8)
    s_thud(c[3] + .25, .9); tk(c[3] + .4, e["open"] - .1, .12); s_boom(e["open"], .8); s_glint(e["open"] + .05, .15); jara(e["open"] + .1, 14)
    [s_pop(c[4] + .1 + k * .14, 380 + 50 * k, .18) for k in range(3)]; s_whoosh(e["wait"] - .25, .5, .3); s_boom(e["wait"], 1.0); s_ng(e["wait"] + .1, .2); s_whoosh(e["give"], .4, .3); s_thud(e["give"] + .35, .6); s_coin(e["give"] + .4, .18); s_ok(e["give"] + .5)
    for k in (0, .55, 1.0): s_boom(c[5] + .05 + k, .7 - .2 * k); add(sfx, c[5] + .05 + k, noise(.6, .18, 8), .5)
    s_jet(c[5], 1.3, .3); s_whoosh(e["join"] - .35, .4, .3); [s_thud(e["join"] + .1 + k * .16, .1) for k in range(4)]; s_tada(e["join"] + .1, .04); s_pop(e["join"] + .45, 520, .12); s_pop(e["join"] + .85, 420, .12)
    tk(c[6] + .1, e["prom"] - .3); s_riser(e["prom"] - .5, .45, .25); s_boom(e["prom"], .9); s_tada(e["prom"] + .1, .14); jara(e["prom"] + .3, 8, .07); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (0, e["drop"] + .35, .1), (e["six"] - .15, e["six"] + .05, 0), (e["open"] - .15, e["open"], 0), (e["wait"] - .15, e["wait"] + .5, 0), (e["prom"] - .5, e["prom"], 0))
