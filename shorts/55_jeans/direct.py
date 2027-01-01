"""ジーンズの金具：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["ジーンズの[この金具]、"]), (0, 1, 2, ["[ただの飾り]じゃ", "ありません"]), (1, 0, 1, ["約[150年前]、"]), (1, 1, 2, ["仕立て屋の", "[デイビスさん]は、"]), (1, 2, 3, ["[破れにくい]作業ズボンを", "頼まれました"]),
    (2, 0, 1, ["そこで、"]), (2, 1, 2, ["[破れやすい]", "ポケットのはしを、"]), (2, 2, 3, ["[金具]で、"]), (2, 3, 4, ["[ガッチリ固定]します"]), (3, 0, 2, ["これが[大人気]!"]), (3, 2, 3, ["でも、"]), (3, 3, 4, ["[特許を取るお金]が", "ありません"]),
    (4, 0, 1, ["そこで、"]), (4, 1, 2, ["[布の仕入れ先]に", "手紙を書きます"]), (4, 2, 3, ["一緒に[特許]を", "取りませんか?"]), (5, 0, 1, ["その相手こそ、"]), (5, 1, 2, ["[リーバイ・ストラウス]", "さんでした"]), (6, 0, 1, ["足りないものは、"]), (6, 1, 2, ["[持っている人と組めば]", "いいのです"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "ジーンズの[この金具]", 104, k); text(im, (540, 325), "[何のため!?]", 168, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22); N = e["not_"]
    if t < c[1] or t >= e["loop"]:
        if N + .2 < t < c[1]: shout(im, (540, 250), "飾りじゃない!!", 150, q(N + .2) * w, 5)
        else: title(im, t)
        if .5 < t < N: shout(im, (850, 1345), "ギクッ!", 130, q(.5) * w, -12, "#FF9A00")
    elif t < c[2]:
        if t < e["ask"]: tag(im, (540, 205), "約150年前のアメリカ", 84, q(c[1] + .05), "#8A4B2A")
        else: shout(im, (540, 215), "またビリビリ!", 150, q(e["ask"]) * w, -4); p = at("c", t); bubble(im, (720, p[1] - 150), "破れないのを!", 60, q(e["ask"] + .35), (p[0], p[1] - 10), True)
    elif t < c[3]:
        if t < e["rip"]: tag(im, (540, 205), "弱いのは…ここ!", 88, q(c[2] + .1), "#3E7BD6")
        elif t < e["pin"]: shout(im, (700, 260), "ビリッ!!", 190, q(e["rip"]) * w, -10)
        elif t < e["pull"]: shout(im, (540, 245), "ガンッ! ガンッ!", 130, q(e["pin"] + .1) * w, 5, "#FF9A00")
        else: shout(im, (540, 235), "ビクともしない!!", 128, q(e["pull"]) * w, 4, "#1FBF5B")
    elif t < c[4]:
        if t < e["but"]: shout(im, (540, 225), "バカ売れ!!", 185, q(e["hit"]) * w, 5)
        elif t < e["poor"]: tag(im, (540, 205), "でも…", 100, q(e["but"] + .05), "#4B5488")
        else: shout(im, (540, 215), "お金がない!!", 165, q(e["poor"]) * w, -4, "#C9D4FF", "#26356B")
    elif t < c[5]:
        if t < e["send"] + .55: tag(im, (540, 205), "カキカキ…", 92, q(e["wr"] + .1), "#FF7A1A")
        else:
            if t < e["ask2"]: shout(im, (540, 170), "届けーっ!!", 140, q(e["send"] + .6) * w, 4, "#FF9A00")
            else: bubble(im, (560, 165), "一緒に特許を!", 84, q(e["ask2"]), (at("t", t)[0], at("t", t)[1] + 5), True)
            tag(im, (250, 1080), "布の仕入れ先", 54, q(e["send"] + .85), "#3E7BD6")
    elif t < c[6]:
        if t < e["rev"]: shout(im, (540, 225), "いったい誰!?", 150, q(e["who"]) * w, 4, "#C9B8FF", "#2B1F52")
        else: shout(im, (540, 215), "あのジーンズの!!", 128, q(e["rev"]) * w, 4)
        note(im, "※1873年に特許。人物の絵はイメージです")
    elif t < e["best"]:
        if t < e["team"]: tag(im, (540, 205), "足りないなら…", 92, q(e["lack"]), "#3E7BD6")
        else: shout(im, (540, 215), "ガシッ!!", 190, q(e["team"]) * w, 5, "#FF9A00")
        for n, s, k in (("a", "アイデア", "#FF7A1A"), ("b", "お金", "#1FBF5B")): p = at(n, t); tag(im, (p[0], p[1] - 50), s, 60, q(e["lack"] + .1), k)
    else: shout(im, (540, 225), "組めば最強!!", 165, q(e["best"]) * w, 5)

# ---------- 音 ----------
MUSIC = ([(62, 65, 69, 74), (58, 62, 65, 70), (60, 64, 67, 72), (57, 61, 64, 69)], [0, None, 1, 2, None, 3, 2, 1], 0)
def s_rip(t, d=.35, g=.5):
    n = int(d * R); q = np.arange(n) / R; add(sfx, t, np.diff(rng.standard_normal(n + 1)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 55 * q))) * .5 * np.exp(-q * 5), g)
def s_clang(t, g=.3): add(sfx, t, tone(620, .7, .16, BELL), g); s_thud(t, .6)
def sound():
    c, e = EV["cut"], EV; N = e["not_"]; s_boom(0, .14); s_pop(.1, 480, .18); s_boing(.5, 300, .3); s_boom(N + .2, .85); s_clang(N + .2, .2)
    [s_tick(c[1] + .1 + k * .17, .3) for k in range(int((e["ask"] - c[1]) / .17))]; s_rip(e["ask"] - .05, .4, .4); s_boom(e["ask"] + .12, .6); s_boing(e["ask"] + .4, 260, .2)
    s_rip(e["rip"], .35, .3); s_boom(e["rip"] + .05, .28); s_clang(e["pin"] + .14, .32); s_clang(e["pin"] + .36, .36); s_glint(e["pin"] + .55, .1); [s_boing(e["pull"] + k * .3, 220 + 30 * k, .15) for k in range(3)]
    s_boom(e["hit"], .9); s_tada(e["hit"] + .1, .14); [s_pop(e["hit"] + .1 + k * .07, 420 + 40 * k, .15) for k in range(9)]; s_sad(e["poor"], .2); [s_coin(e["poor"] + .5 + k * .12, .1) for k in range(3)]
    [s_tick(e["wr"] + k * .08, .3) for k in range(int((e["send"] + .5 - e["wr"]) / .08))]; s_whoosh(e["send"] + .55, .6, .6); s_pop(e["send"] + 1.25, 620, .28); s_boom(e["ask2"], .5); s_ok(e["ask2"] + .1)
    s_riser(e["who"], e["rev"] - e["who"] - .15, .3); s_boom(e["rev"], .95); s_tada(e["rev"] + .1, .14); s_glint(e["rev"] + .3, .1)
    s_pop(e["lack"], 440, .25); s_pop(e["lack"] + .12, 560, .25); s_whoosh(e["team"] - .1, .4, .3); s_clang(e["team"] + .18, .22); s_boom(e["best"], .85); s_tada(e["best"] + .1, .14); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (.42, .62, 0), (e["not_"], e["not_"] + .2, 0), (e["rip"] - .12, e["rip"] + .1, 0), (e["but"], EV["cut"][4], .2), (e["who"], e["rev"], 0), (e["best"] - .15, e["best"], 0))
