"""業務スーパー：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[業務スーパー]は、"]), (0, 1, 1.02, ["なぜ[安い]?"]), (0, 1, 2, ["なぜ[安い]?"]), (0, 2, 3, ["ひみつの1つは、", "この[牛乳パック]"]), (1, 0, 1, ["開けてみると、"]), (1, 1, 2, ["出てくるのは、"]), (1, 2, 3, ["牛乳じゃなくて、"]), (1, 3, 4, ["[水ようかん]"]),
    (2, 0, 1, ["作っているのは、", "もともと[牛乳の工場]"]), (2, 1, 2, ["その[機械]を、", "[そのまま]使っているんです"]), (3, 0, .5, ["だから、[新しい機械]を、"]), (3, .5, 1, ["一から[買わなくていい]"]),
    (4, 0, .5, ["しかも水ようかんは、"]), (4, .5, 1, ["牛乳より[日持ち]する"]), (4, 1, 2, ["だから、"]), (4, 2, 3, ["[ムダ]も減らしやすい"]), (5, 0, 1, ["[おもしろい見た目]は、"]), (5, 1, 2, ["[安く作る工夫]から", "生まれたんです"]),
    (6, 0, 1, ["[新しく買う]前に、"]), (6, 1, 2, ["[今ある物]を使い回す"]), (6, 2, 4, ["それが、", "[安さのひみつ。]"])], [])
CAP.pop(1)
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 170), "業務スーパー", 138, k); text(im, (540, 330), "[なぜ安い!?]", 172, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["h0"] < t < c[1]: shout(im, (850, 560), "これ!!", 130, q(e["h0"]) * w, -9)
    elif t < c[2]:
        if t < e["op"]: text(im, (540, 230), "中身は…[牛乳?]", 118, q(c[1] + .05))
        elif t < e["yo"]: shout(im, (540, 230), "パカッ!!", 190, q(e["op"]) * w, 7)
        else: shout(im, (540, 230), "ようかん!?", 200, q(e["yo"]) * w, 5)
        if t > e["yo"] + .35: p = at("b", t); bubble(im, (840, p[1] - 160), "えーっ!", 62, q(e["yo"] + .35), (p[0], p[1]), True)
    elif t < c[3]:
        if t < e["same"] + .1: tag(im, (540, 190), "もとは牛乳の工場", 80, q(c[2] + .1), "#3A86FF"); p = at("c", t); bubble(im, (250, p[1] - 110), "モ〜", 62, q(c[2] + .5), p)
        else: shout(im, (540, 115), "同じ機械!!", 130, q(e["same"] + .12) * w, -4); tag(im, (150, 330), "牛乳", 60, 1, "#3A86FF"); tag(im, (200, 1010), "ようかん", 60, q(e["same"] + .3), "#C2413B")
    elif t < c[4]:
        if t < e["out"]: tag(im, (540, 230), "新しい機械は高い…", 76, q(c[3] + .2), "#FF7A00")
        else: shout(im, (540, 240), "いりません!", 185, q(e["out"]) * w, 6)
        if t > e["out"] + .5: bubble(im, (760, 480), "ぼくで十分!", 62, q(e["out"] + .5), (640, 640))
    elif t < c[5]:
        m, y = at("m", t), at("y", t); text(im, (540, 190), "[どっちが長持ち?]", 112) if t < e["long"] else shout(im, (540, 200), "長持ち!!" if t < e["bint"] else "ムダが減る!!", 180, q(e["long"] if t < e["bint"] else e["bint"]) * w, 6, "#1FBF5B")
        tag(im, (m[0], m[1] - 40), "牛乳", 54, q(c[4] + .1), "#3A86FF"); tag(im, (y[0], y[1] - 40), "ようかん", 54, q(c[4] + .25), "#C2413B")
        if t > e["bint"] + .3: p = at("b", t); bubble(im, (p[0], p[1] - 90), "ひま…", 50, q(e["bint"] + .3))
        note(im, "※日持ちは未開封の場合。商品により異なります")
    elif t < c[6]:
        if t < e["idea"]: bubble(im, (330, 420), "なんでパックに…?", 60, q(c[5] + .1), (at("b", t)[0], at("b", t)[1] + 160))
        else: shout(im, (540, 235), "なるほど!!", 195, q(e["idea"]) * w, 6)
    else:
        if t < e["use"]: tag(im, (540, 215), "今ある機械で…", 80, q(c[6] + .1), "#3A86FF")
        elif t < e["last"]: shout(im, (540, 235), "使い回す!!", 200, q(e["use"]) * w, 6, "#1FBF5B")
        else: shout(im, (540, 235), "だから安い!!", 180, q(e["last"]) * w, 5)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (62, 65, 69, 74), (57, 60, 64, 69), (55, 59, 62, 67)], [0, 1, 2, 3, None, 2, 1, 2], 0)
def s_mach(t, g=.3): add(sfx, t, tone(110, .2, .06, ((1, 1), (2, .5), (3.2, .3))) + .4 * noise(.2, .03, 3), g)
def sound():
    c, e = EV["cut"], EV; s_whoosh(0, .5, .3); s_boom(e["drop"], .95); s_pop(e["q0"], 520); s_whoosh(e["h0"], .5, .35); s_glint(e["h0"] + .1, .08)
    for k in range(4): s_tick(c[1] + .15 + k * .24, .2)
    s_pop(e["op"], 700, .4); s_whoosh(e["op"], .5, .5); s_boom(e["yo"], .75); s_boing(e["yo"] + .1, 300, .3); s_tada(e["yo"] + .2, .1); s_whoosh(c[2] - .05, .5, .3)
    t = c[2] - 1
    while t < c[3] - .1:
        if t > c[2]: s_mach(t); s_pop(t + .12, 330, .12)
        t += 1 / 1.55
    s_thud(e["same"], .5); s_ok(e["same"] + .15); s_boom(c[3] + .22, .8); s_boing(e["out"], 300, .3); s_whoosh(e["out"], .6, .55); s_tada(e["out"] + .35, .11)
    for k in range(5): s_tick(c[4] + .1 + k * .25, .3)
    s_tada(e["long"], .12); s_sad(e["long"] + .1, .08); s_thud(e["bint"] + .1, .4); s_pop(e["bint"] + .3, 300); s_pop(c[5] + .1, 380); s_glint(e["idea"], .13); s_boing(e["idea"] + .1, 420, .2)
    t = c[6] - 2
    while t < e["loop"]:
        if t > c[6]: s_mach(t, .22); s_pop(t + .12, 420, .12)
        t += 1 / 1.55
    s_boom(e["use"], .5); s_ok(e["use"] + .1); s_boom(e["last"], .5); s_tada(e["last"] + .05, .15); s_coin(e["last"] + .3); s_coin(e["last"] + .55, .14); s_whoosh(e["loop"] - .05, .6, .35)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, e["drop"] + .25, 0), (e["op"], e["yo"], 0), (e["out"] - .25, e["out"], 0), (e["idea"] - .2, e["idea"], 0), (e["last"] - .25, e["last"], 0))
