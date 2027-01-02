"""シャトレーゼ：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
_c = [(0, 0, 1, ["[シャトレーゼ]の", "ケーキは、"]), (0, 1, 2, ["なぜ[安い]のか"]), (1, 0, 1, ["ふつう、"]), (1, 1, 2, ["材料は[いくつもの会社]を", "通って届きます"]), (2, 0, 1, ["通るたびに、"]), (2, 1, 2, ["少しずつ", "[値段が上がります]"]),
    (3, 0, 1, ["シャトレーゼは、"]), (3, 1, 2, ["[卵や果物]の多くを、"]), (3, 2, 3, ["農家から[直接]", "仕入れます"]), (4, 0, 1, ["[作る]のも、[運ぶ]のも、"]), (4, 1, 2, ["[自分たち]でやります"]),
    (5, 0, 1, ["[間]が減るから、"]), (5, 1, 2, ["安くても", "[利益が残ります]"]), (6, 0, 1, ["安さは、", "[がまん]ではなく、"]), (6, 1, 2, ["[仕組み]で作れます。"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 180), "[シャトレーゼ]は", 122, k); text(im, (540, 345), "[なぜ安い!?]", 168, k)
def name(im, p, s, n=62):
    if p and 170 < p[0] < 910: tag(im, p, s, n, 1, "#3F5596")
def draw(im, t):
    t = fidx(t) / T["fps"]; e = EV; c = e["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > e["hit"] + .7: a = at("a", t); bubble(im, (250, 1330), "なんで?", 62, q(e["hit"] + .7), (a[0], 1190))
    elif t < c[3]:
        text(im, (540, 180), "ふつうの買い方", 104) if t < c[2] else text(im, (540, 180), "[値段がどんどん上がる]", 92)
        for i in range(3): name(im, at(f"h{i}", t), "会社")
        for i, h in enumerate(e["h"]):
            if h < t < h + .95: shout(im, (540 + 170 * (i % 2 * 2 - 1), 420), ("チャリン!", "また上がる!", "まだ上がる!")[i], (150, 130, 130)[i], q(h) * w, 7 if i % 2 else -7)
    elif t < c[4]:
        if t < e["go"]:
            text(im, (540, 180), "シャトレーゼは…", 108); a = at("fm", t); bubble(im, (330, 560), "直接どうぞ!", 64, q(c[3] + .3), (a[0], a[1] - 5))
        else:
            shout(im, (540, 250), "農家から直行!!", 145, q(e["go"]) * w, 5)
            for i in range(3): name(im, at(f"h{i}", t), "会社")
            if t > e["go"] + .6: a = at("h1", t); bubble(im, (640, 560), "素通り!?", 60, q(e["go"] + .6), (max(200, min(900, a[0])), a[1] - 40))
        text(im, (540, 1838), "※卵・果物などの多く。すべての材料ではありません", 42)
    elif t < c[5]:
        tag(im, (230, 90), "作る", 84, q(c[4] + .05), "#FF3D7F")
        if t > e["car"]: tag(im, (230, 1065), "運ぶ", 84, q(e["car"]), "#3A6FD8"); shout(im, (720, 1120), "ブーン!", 120, q(e["car"] + .15) * w, 6)
    elif t < c[6]:
        if t < e["fall"] + .28:
            text(im, (540, 150), "値段の[中身]", 120)
            for i, o in enumerate(e["out"]):
                if t < o + .2: text(im, at(f"b{i+1}", t), "会社", 62)
            if t > e["out"][0]: shout(im, (540, 350), "スポーン!", 140, q(e["out"][0]) * w, -6)
        else: shout(im, (540, 270), "安いのに", 190, q(e["fall"] + .28), -4); shout(im, (540, 510), "もうかる!!", 210, q(e["keep"]) * w, 5, "#1FBF5B")
        text(im, at("m", t), "材料など", 60); text(im, at("p", t), "[利益]", 76); text(im, (540, 1838), "※仕組みをわかりやすくしたイメージ図です", 42)
    elif t < e["brk"]:
        if t < e["sys"]: text(im, (540, 250), "がまんの安さ…?", 118, q(c[6] + .05)); a = at("ck", t); bubble(im, (760, 800), "つらい…", 64, q(c[6] + .45), (a[0] + 70, a[1] + 40))
        else: shout(im, (540, 270), "仕組みの力!!", 175, q(e["sys"]) * w, 5)
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (62, 65, 69, 74), (64, 67, 71, 76), (55, 59, 62, 67)], [0, 1, 2, None, 3, 2, None, 1], 3)
def sound():
    e, c = EV, EV["cut"]
    s_whoosh(.02, .5, .5); s_boom(e["hit"], .7); s_tada(e["hit"] + .08, .1); s_pop(e["hit"] + .7, 430, .3); s_whoosh(c[1] - .05, .4, .3)
    for i, h in enumerate(e["h"]): s_boing(h - .55, 300, .12); s_thud(h, .35); s_coin(h + .03, .24 + .03 * i)
    s_sad(e["h"][2] + .25, .16); s_whoosh(c[3] - .05, .4, .3); s_pop(c[3] + .3, 520, .28); s_boing(e["rdy"], 320, .16); s_boing(e["rdy"] + .18, 400, .16); s_thud(e["rdy"] + .4, .3); s_thud(e["rdy"] + .58, .3)
    s_riser(e["go"] - .3, .3, .25); s_jet(e["go"], c[4] - e["go"], .5); s_boom(e["go"], .5); [s_whoosh(e["go"] + x, .3, .25) for x in (.85, 1.15, 1.4)]
    for k in range(int((c[5] - c[4]) / .35)): s_tick(c[4] + .1 + k * .35, .12); s_pop(c[4] + .2 + k * .35, 360, .1)
    s_whoosh(e["car"] - .05, .5, .35); s_jet(e["car"], c[5] - e["car"], .22); s_ok(e["car"] + .1, .08)
    for i, o in enumerate(e["out"]): s_pop(o, 380 + 130 * i, .42); s_whoosh(o, .35, .3)
    s_boom(e["fall"] + .28, .7); s_coin(e["keep"], .26); s_coin(e["keep"] + .2, .2); s_tada(e["keep"] + .1, .14)
    s_sad(c[6] + .05, .18); s_boom(e["sys"], .8); s_tada(e["sys"] + .08, .15); s_glint(e["sys"] + .2, .07); [s_tick(e["sys"] + .3 + k * .12, .09) for k in range(8)]; s_whoosh(e["brk"] - .05, .6, .34)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((e["hit"], e["hit"] + .3, .1), (e["h"][2], c[3], .35), (e["fall"], e["fall"] + .28, 0), (c[6], e["sys"], .2)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
