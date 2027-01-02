"""卵：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["卵は、[なぜ高い]の", "でしょうか?"]), (1, 0, 1, ["1パックの平均は", "[314円]"]), (1, 1, 2, ["[過去最高]です"]), (2, 0, 1, ["[鳥の病気]で、"]), (2, 1, 2, ["[500万羽以上]が", "失われました"]), (3, 0, 1, ["それなら、"]), (3, 1, 2, ["ニワトリを", "[増やせばいい]"]),
    (4, 0, 1, ["でも、"]), (4, 1, 2, ["ひよこが", "[卵を産むまで]、"]), (4, 2, 3, ["[5か月ほど]", "かかります"]), (5, 0, 1, ["[エサ代]や[電気代]も、"]), (5, 1, 2, ["[高いまま]です"]), (6, 0, 1, ["[すぐに増やせない物]", "は、"]), (6, 1, 2, ["[すぐに安く]", "ならないのです"])], [])
CAP = [(i, a, b, y, ["[すぐに増やせない]", "物は、"] if l[-1] == "は、" else l) for i, a, b, y, l in CAP]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 150), "卵は", 150, k); text(im, (540, 310), "[なぜ高い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t)
    elif t < c[2]:
        if t < e["top"]: tag(im, (540, 215), "1パックの平均", 108, q(c[1] + .05), "#3A6FD8")
        else: shout(im, (470, 215), "過去最高!!", 168, q(e["top"]) * w, 4)
        note(im, "※10個入りの全国平均（農水省・2026年12月発表）")
    elif t < c[3]:
        if t < e["lost"]: tag(im, (540, 175), "鳥インフルエンザ", 104, q(c[2] + .05), "#7A5FC0")
        else: shout(im, (540, 215), "500万羽以上…", 138, q(e["lost"]) * (1 + .02 * math.sin(t * 9)), -3, "#5B6BD8")
        note(im, "※処分の対象。ニワトリ以外もふくむ（2025〜26年）")
    elif t < c[4]:
        if t < e["idea"]: tag(im, (540, 215), "それなら…", 120, q(c[3] + .05), "#2F9E5B")
        else: shout(im, (540, 215), "増やせばいい!!", 144, q(e["idea"]) * w, 4)
    elif t < c[5]:
        if t < e["five"]: tag(im, (540, 215), "でも、育つまで…", 100, q(c[4] + .05), "#D9861F")
        else: shout(im, (540, 215), "やっと1個め!", 148, q(e["five"] + .3) * w, 4)
        note(im, "※目安です")
    elif t < c[6]:
        if t < e["high"]: tag(im, (540, 215), "まだある、高い理由", 96, q(c[5] + .05), "#4B5488")
        else: shout(im, (540, 215), "お、重い〜!", 158, q(e["high"]) * w, -4, "#5B6BD8")
    elif t < e["last"]: tag(im, (540, 130), "値段を下げたいのに…", 88, q(c[6]), "#D9861F")
    else: shout(im, (540, 130), "下がらない!!", 150, q(e["last"]) * w, 4)
    if c[6] + .8 <= t < e["loop"]: bubble(im, (540, 965), "大人になるまで待って〜", 52, q(c[6] + .8))
MUSIC = ([(62, 66, 69, 74), (59, 62, 66, 71), (67, 71, 74, 79), (57, 61, 64, 69)], [0, None, 2, 1, 3, None, 2, 1], 0)
def s_cluck(t, g=.14):
    for k, (f, d) in enumerate(((620, .07), (640, .07), (900, .2))): n = int(d * R); z = np.arange(n) / R; add(sfx, t + k * .12, np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(np.pi * z / d))) / R)) * np.sin(np.pi * z / d) * .5, g)
def s_peep(t, g=.12):
    for k in (0, 1): n = int(.09 * R); add(sfx, t + .14 * k, np.sin(2 * np.pi * np.cumsum(np.geomspace(2600, 3600, n)) / R) * np.sin(np.pi * np.arange(n) / n), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .7); [s_coin(.2 + .25 * k, .08) for k in range(4)]; s_boom(e["why"], .7); s_boing(e["why"] + .1, 300, .25)
    [s_pop(c[1] + .05 + .04 * k, 360 + 40 * k, .15) for k in range(10)]; s_whoosh(e["yen"] - .1, .5, .25); s_boom(e["yen"] + .15, 1.0); s_riser(e["top"] - .25, .25, .2); s_tada(e["top"], .16)
    s_cluck(c[2] + .1); s_cluck(c[2] + .6, .09); s_sad(e["lost"] + .1, .15); [(s_pop(e["lost"] + .16 * k, 700 - 50 * k, .25), s_whoosh(e["lost"] + .16 * k, .15, .25)) for k in range(8)]
    s_pop(c[3] + .05, 380); s_glint(e["idea"] - .1, .12); s_boom(e["idea"], .7); [s_pop(e["idea"] + .05 * k, 400 + 25 * k, .14) for k in range(16)]; s_cluck(e["idea"] + .4)
    s_peep(c[4] + .15); n = (e["five"] - e["chi"]) / 5; [(s_tick(e["chi"] + n * k, .2), s_pop(e["chi"] + n * k, 420 + 60 * k, .22)) for k in range(5)]; s_peep(e["chi"] + .5); s_boom(e["five"], .6); s_cluck(e["five"] + .1, .13); s_ok(e["five"] + .4, .18)
    s_whoosh(e["feed"], .5, .25); s_boom(e["feed"] + .3, .9); s_whoosh(e["pow"] - .1, .5, .25); s_boom(e["pow"] + .15, 1.0); s_boing(e["high"], 150, .3)
    [s_boing(c[6] + .1 + .45 * k, 220 + 30 * k, .14) for k in range(3)]; s_peep(c[6] + .8); s_boom(e["last"], .8); s_ng(e["last"] + .1, .2); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["why"] - .1, e["why"], 0), (e["yen"] - .15, e["yen"] + .15, 0), (e["lost"] - .2, e["cut"][3], .12), (e["idea"] - .2, e["idea"], 0), (e["five"] - .2, e["five"], 0), (e["cut"][5], e["high"], .2), (e["last"] - .2, e["last"], 0))
