"""ピザの小さなイス：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[ピザの真ん中]にある、"]), (0, 1, 2, ["この[小さなイス]。"]), (0, 2, 3, ["誰が座るのでしょう?"]), (1, 0, 1, ["実は、"]), (1, 1, 2, ["座るのではなく、"]), (1, 2, 3, ["[天井]を支えています"]), (2, 0, 1, ["熱々のピザの[湯気]で、"]), (2, 1, 2, ["紙の箱の[フタ]は、"]), (2, 2, 3, ["だんだん[沈みます]"]),
    (3, 0, 1, ["そのままだと、"]), (3, 1, 2, ["チーズがフタに", "[ベッタリ]"]), (4, 0, 1, ["そこで、"]), (4, 1, 2, ["アメリカの[女性]が"]), (4, 2, 3, ["[小さな支え]を考え、"]), (4, 3, 4, ["[1985年]に", "特許を取りました"]), (5, 0, 1, ["どんなに[おいしく]", "焼いても、"]), (5, 1, 2, ["[届いた時]に", "崩れていたら、"]), (5, 2, 3, ["[台無し]です"]),
    (6, 0, 1, ["商品は、"]), (6, 1, 2, ["[お客さんに届くまで]が", "商品です"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "ピザの[この小さなイス]", 98, k); text(im, (540, 325), "[誰が座るの!?]", 148, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if t < c[1]:
            if t > e["seat"] + .3: p = at("a", t); bubble(im, (230, p[1] - 75), "ぼく?", 56, q(e["seat"] + .3), (p[0], p[1]))
            if t > e["seat"] + .6: p = at("b", t); bubble(im, (840, p[1] - 75), "わたし?", 56, q(e["seat"] + .6), (p[0], p[1]))
    elif t < c[2]:
        if t < e["no"]: tag(im, (540, 215), "よいしょ…", 92, q(c[1] + .08), "#3E7BD6")
        elif t < e["hold"]: shout(im, (540, 230), "座るなーっ!!", 155, q(e["no"]) * w, 5)
        else: shout(im, (540, 230), "ガシッ!!", 210, q(e["hold"]) * w, 5, "#1FBF5B")
    elif t < c[3]:
        if t < e["sag"]: shout(im, (540, 225), "アツアツ!!", 185, q(e["hot"]) * w, 4, "#FF7A1A")
        elif t < e["sink"]: tag(im, (540, 215), "ふにゃ…", 105, q(e["sag"]), "#8A4B2A")
        else: shout(im, (540, 225), "ゴゴゴゴ…", 175, q(e["sink"]), -4, "#8338EC")
    elif t < c[4]:
        if t < e["fall"]: shout(im, (540, 225), "あぶないっ!!", 150, q(c[3] + .1) * w, 4, "#C9B8FF", "#2B1F52")
        else: shout(im, (540, 225), "ベッタリ!!", 190, q(e["stick"] - .1) * w, 5)
    elif t < c[5]:
        if t < e["idea"]: p = at("w", t); bubble(im, (540, p[1] - 180), "うーん…", 84, q(c[4] + .15), (p[0], p[1] - 10))
        elif t < e["pat"]: shout(im, (540, 215), "ひらめいた!!", 160, q(e["idea"]) * w, 5)
        else: shout(im, (540, 205), "特許ゲット!!", 160, q(e["pat"] + .35) * w, 5); note(im, "※米国の特許。似た発明は以前にもあったとされます")
    elif t < c[6]:
        if t < _t(5, 1) + S[5] - .05: shout(im, (540, 225), "最高の焼き上がり!", 116, q(e["yum"]) * w, 4)
        elif t < e["open"]: tag(im, (540, 215), "お届けでーす!", 92, q(S[5] + _t(5, 1)), "#3E7BD6")
        elif t < e["bad"]: shout(im, (540, 225), "えっ…!?", 190, q(e["open"] + .12) * w, 4, "#C9D4FF", "#26356B")
        else: shout(im, (540, 225), "台無し!!", 210, q(e["bad"]) * w, -5)
    else:
        if t < e["arr"]: tag(im, (540, 215), "商品って、どこまで?", 88, q(e["goods"]), "#3E7BD6")
        else: shout(im, (540, 225), "届くまでが商品!!", 126, q(e["arr"]) * w, 4)

# ---------- 音 ----------
MUSIC = ([(65, 69, 72, 77), (62, 65, 69, 74), (67, 70, 74, 79), (60, 64, 67, 72)], [0, 1, 2, None, 3, 2, None, 1], 0)
def s_fizz(t, d, g=.12): n = int(d * R); add(sfx, t, np.diff(rng.standard_normal(n + 1)) * np.sin(np.pi * np.arange(n) / n), g)
def s_goo(t, d=.5, g=.35): n = int(d * R); q = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(140 + 260 * q + 40 * np.sin(2 * np.pi * 17 * q)) / R) * np.sin(np.pi * np.arange(n) / n), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .14); s_pop(.1, 480, .18); s_pop(e["seat"] + .3, 520, .28); s_pop(e["seat"] + .6, 640, .28); s_boing(e["whom"], 320, .3)
    s_thud(c[1] + .1, .3); s_boing(e["no"], 300, .35); s_whoosh(e["no"] + .05, .5, .5); s_whoosh(e["hold"] - .3, .6, .35); s_boom(e["hold"], .95); s_ok(e["hold"] + .2)
    s_fizz(e["hot"], 2.6, .13); s_goo(e["sag"], .9, .22); n = int(1.0 * R); add(sfx, e["sink"] - .05, np.convolve(rng.standard_normal(n), np.ones(160) / 160, "same") * 5 * np.sin(np.pi * np.arange(n) / n), .5)
    s_boom(e["fall"] + .1, .9); [s_goo(e["stick"] + .2 + k * .22, .35, .3) for k in range(3)]; s_thud(e["fall"] + .14, .5)
    s_pop(c[4] + .15, 420, .25); [s_tick(e["lady"] + .15 + k * .2, .3) for k in range(4)]; s_ok(e["idea"], .22); s_boom(e["idea"], .6); s_pop(e["idea"] + .5, 620, .3); s_thud(e["pat"] + .35, .8); s_tada(e["pat"] + .4, .14)
    s_glint(e["yum"], .14); s_fizz(e["yum"], 1.0, .09); s_coin(S[5] + _t(5, 1), .18); s_whoosh(e["open"], .5, .3); s_sad(e["open"] + .2, .16); s_boom(e["bad"] - .12, .5); s_ng(e["bad"] + .62, .2)
    s_pop(e["goods"], 500, .25); s_riser(e["arr"] - .4, .38, .22); s_boom(e["arr"], .85); s_tada(e["arr"] + .1, .14); s_glint(e["done"], .12); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["whom"] - .15, e["whom"] + .1, 0), (e["hold"] - .25, e["hold"], 0), (e["sink"], e["stick"] + .2, .2), (e["open"] + .1, e["bad"] + .35, 0), (e["arr"] - .15, e["arr"], 0))
