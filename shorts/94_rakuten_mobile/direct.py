"""楽天モバイル：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
_c = [(0, 0, 1, ["[楽天モバイル]は、"]), (0, 1, 2, ["なぜ[安い]？"]), (1, 0, 1, ["実は、"]), (1, 1, 1.5, ["[スマホ代だけ]で"]), (1, 1.5, 2, ["もうける会社じゃ", "ないんです"]),
    (2, 0, 1, ["楽天には、"]), (2, 1, 2, ["[買い物]、"]), (2, 2, 3, ["[カード]、"]), (2, 3, 4, ["[銀行]、"]), (2, 4, 5, ["[旅行]もあります"]), (3, 0, 1, ["スマホは、"]), (3, 1, 2, ["その大きな[商店街]への", "[入口]です"]),
    (4, 0, 1, ["[契約している人]は、"]), (4, 1, 2, ["していない人より、"]), (4, 2, 3, ["楽天市場で[約5割]", "多く買っていました"]), (5, 0, 1, ["スマホの利益が", "[小さくても]、"]), (5, 1, 2, ["[グループ全体]で", "もうけるねらいです"]),
    (6, 0, 1, ["[安い入口]の奥に、"]), (6, 1, 2, ["[本当の売り場]が", "あるんです"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 185), "楽天モバイル", 158, k); text(im, (540, 360), "[なぜ安い!?]", 172, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .05 * math.sin(t * 22); e = EV
    if t < c[1]: title(im, t)
    elif t < c[2]:
        if t < e["b1"]: tag(im, (540, 250), "スマホ代", 100, q(c[1] + .15), "#22A897")
        else:
            tag(im, (780, 120), "スマホ代", 76, 1, "#22A897"); shout(im, (560, 1030), "まだ奥がある!?", 130, q(e["b1"] + .45) * w, 4, "#FFE03A")
    elif t < c[3]:
        text(im, (540, 140), "楽天の[お店]は…", 110, q(c[2] + .05))
        for i, (n, k) in enumerate(zip(("買い物", "カード", "銀行", "旅行"), ("#FF5A5F", "#3A86FF", "#2FB36A", "#8A4DEB"))):
            if t > e["pops"][i] + .1: p = at(f"s{i}", t); tag(im, (p[0], p[1] - 5), n, 72, q(e["pops"][i] + .1), k)
    elif t < c[4]:
        if t > e["g3"] + .1: shout(im, (540, 190), "ようこそ!!", 170, q(e["g3"] + .1) * w, 5, "#FF3D7F")
        p = at("top", t); tag(im, (540, p[1] - 20), "ここが入口", 80, q(c[3] + .1), "#FF7A00")
    elif t < c[5]:
        a, b = at("a", t), at("b", t); tag(im, (b[0], b[1] + 15), "契約あり", 64, q(c[4] + .1), "#FF3B3B")
        if t > S[4] + P[4][1][0]: tag(im, (a[0], a[1] + 15), "契約なし", 64, q(S[4] + P[4][1][0]), "#6B7890")
        if t > e["r4"]: shout(im, (540, 250), "約1.5倍!!", 225, q(e["r4"]) * w, 6)
        else: text(im, (540, 230), "[買った金額]は?", 125, q(c[4] + .1))
        text(im, (540, 1800), "※2025年12月時点、1年の平均額（楽天の発表）", 42); text(im, (540, 1856), "もともと楽天をよく使う人が多い可能性もあります", 42)
    elif t < c[6]:
        if t < e["b5"]: shout(im, (790, 560), "ちょびっと", 105, q(c[5] + .2), -6, "#5B7BFF")
        else: shout(im, (540, 830), "みんなで貯める!", 130, q(e["b5"] + .2) * w, 4)
    elif t < e["brk"]:
        if t > e["h6"]: shout(im, (540, 250), "本当の売り場!!", 145, q(e["h6"]) * w, 5)
        else: tag(im, (540, 250), "安い入口", 100, q(c[6] + .05), "#FF7A00")
    else: title(im, t)
MUSIC = ([(60, 64, 67, 72), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 71)], [0, None, 2, 1, 3, None, 2, 3], 2)
def s_creak(t, d=.7, g=.16):
    n = int(d * R); z = np.arange(n) / n; f = 190 + 120 * z + 25 * np.sin(z * 40); x = np.sign(np.sin(2 * np.pi * np.cumsum(f) / R)); add(sfx, t, np.convolve(x, np.ones(30) / 30, "same") * np.sin(np.pi * z) * (.6 + .4 * np.sin(z * 90)), g)
def s_bell(t, g=.16): add(sfx, t, tone(1047, .6, .18, BELL), g); add(sfx, t + .16, tone(831, .8, .22, BELL), g)
def sound():
    c, e = EV["cut"], EV; s_boom(.02, .75); s_boing(.1, 300, .28); s_coin(.25, .15)
    s_whoosh(c[1] - .05, .45, .3); [s_coin(c[1] + .6 + i * .16, .10) for i in range(5)]; s_thud(e["b1"], .5); s_creak(e["b1"] + .2); s_glint(e["b1"] + .6, .12)
    s_whoosh(c[2] - .05, .4, .3); s_jet(e["pops"][0] - .05, .3, .25)
    for i, p in enumerate(e["pops"]): s_thud(p + .08, .42); s_pop(p + .1, 330 + 90 * i, .32); s_ok(p + .14, .07)
    s_whoosh(c[3] - .05, .4, .3); s_bell(e["g3"]); s_tada(e["g3"] + .2, .12); [s_pop(e["g3"] + .5 + k * .24, 260 + 40 * (k % 3), .12) for k in range(7) if e["g3"] + .5 + k * .24 < c[4]]
    s_whoosh(c[4] - .05, .4, .3)
    for j in (0, 1): [s_thud(S[4] + P[4][j][0] + .72 + .1 * i, .26) for i in range(4)]
    s_riser(e["r4"] - .35, .33, .35); s_boom(e["r4"], .8); [s_thud(e["r4"] + .48 + .14 * i, .4) for i in (0, 1)]; s_tada(e["r4"] + .15, .16)
    s_whoosh(c[5] - .05, .4, .3); s_coin(c[5] + .2, .12); s_thud(e["b5"], .5); k = e["b5"] + .8
    while k < c[6] - .1: s_coin(k, .07); k += .2
    s_whoosh(c[6] - .05, .5, .5); s_riser(e["h6"] - .35, .33, .25); s_boom(e["h6"], .7); s_tada(e["h6"] + .05, .2); s_glint(e["h6"] + .35, .08); s_whoosh(e["brk"] - .05, .6, .36)
def gate(tt):
    c, e = EV["cut"], EV; g = np.ones_like(tt)
    for a, b, v in ((0, .3, 0), (e["b1"] - .1, e["b1"] + .9, .1), (e["r4"] - .35, e["r4"], 0), (c[5], e["b5"], .3), (e["h6"] - .35, e["h6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
