"""もやしはなぜ安い：描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[もやし]は"]), (0, 1, 2, ["[なぜあんなに安い]の", "でしょうか?"]), (1, 0, 1, ["もやしは", "[畑ではなく]"]), (1, 1, 2, ["建物の中の[工場]で", "育ちます"]), (2, 0, 1, ["[天気]に", "左右されにくく"]), (2, 1, 2, ["[8日ほど]で", "出荷できます"]), (3, 0, 1, ["さらにスーパーが"]), (3, 1, 2, ["お客を呼ぶ", "[目玉]として"]), (3, 2, 3, ["[安く]売ります"]),
    (4, 0, 1, ["ところが"]), (4, 1, 2, ["[原料の豆]は"]), (4, 2, 3, ["大きく[値上がり]", "しました"]), (5, 0, 1, ["[550以上]もあった", "生産者は"]), (5, 1, 2, ["[100ほど]に減ったと", "報じられています"]), (6, 0, 1, ["[安すぎる値段]は"]), (6, 1, 2, ["[作る人を減らします]。"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "もやしは", 150, k); text(im, (540, 340), "[なぜ安い!?]", 176, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["drop"]:
        title(im, t)
        if e["hit"] < t < e["drop"]: shout(im, (540, 640), "工場が消えていく…!?", 98, q(e["hit"] + .75) * w, -4)
        note(im, "※価格は一例です")
    elif t < c[2]:
        if t < e["inn"] - .12:
            tag(im, (540, 170), "畑を探すと…?", 96, q(c[1] + .03), "#8A5A34")
            if t > c[1] + .7: p = at("c", t); bubble(im, (p[0] + 260, p[1] - 90), "いない!?", 84, q(c[1] + .7), (p[0] + 40, p[1] + 20), True)
        else: shout(im, (540, 230), "工場育ちです!", 136, q(e["inn"]) * w, 4, "#FF7A00")
    elif t < c[3]:
        if t < e["d8"]: shout(im, (300, 220), "ザァーッ!!", 130, q(c[2] + .05) * w, -6, "#3A86FF"); bubble(im, (720, 470), "中は平気〜", 72, q(c[2] + .5), (560, 1000))
        else:
            n = 1 + int(7 * min(1, max(0, (t - e["d8"]) / 1.0)) + .01); shout(im, (540, 240), f"{n}日目", 200, q(e["d8"]) * (w if n == 8 else 1), -4, "#FF3B3B" if n == 8 else "#FF7A00")
            if n == 8: tag(im, (540, 440), "出荷できます!", 84, q(e["d8"] + 1.0), "#1FBF5B")
    elif t < c[4]:
        if t < e["sale"]: shout(im, (540, 230), "本日の目玉!!", 150, q(_t(3, 1.0) - .1) * w, 4); note(im, "※お店によって違います")
        else: shout(im, (540, 230), "激安っ!!", 210, q(e["sale"] + .08) * w, 5)
    elif t < c[5]:
        if t > e["upb"]: shout(im, (540, 230), "値上がり!!", 180, q(e["upb"] + .1) * w, 6); f = at("f", t); bubble(im, (f[0] + 40, f[1] - 110), "まじ!?", 76, q(e["upb"] + .4), (f[0], f[1] + 20), True)
        else: tag(im, (540, 190), "原料の「緑豆」", 92, q(c[4] + .15), "#4C9A2A")
    elif t < c[6]:
        u = min(1, max(0, (t - e["dec"] + .1) / 1.15)); n = 55 - sum(1 for k in range(45) if t > e["dec"] - .07 + 1.15 * k / 45)
        text(im, (540, 170), "もやしの生産者", 92, q(c[5] + .02)); shout(im, (540, 340), ("約" if u >= 1 else "") + f"{n * 10}" + ("以上" if n == 55 else ""), 190, q(c[5] + .1) * (w if u >= 1 else 1), 0, "#FF3B3B")
        note(im, "※家1つ=10軒。1995年と2020年代前半の報道から")
    else:
        if t > e["fall"]: shout(im, (540, 240), "ズシーン!!", 170, q(e["fall"]) * w, 5)
        else: tag(im, (540, 190), "ずっと安いままだと…", 82, q(c[6] + .03), "#1A1420", YE)
MUSIC = ([(57, 60, 64, 69), (65, 69, 72, 77), (60, 64, 67, 72), (67, 71, 74, 79)], [0, None, 2, 1, 3, None, 2, 1], 0)
def s_puff(t, g=.3): add(sfx, t, noise(.35, .09, 8), g * 1.6); s_pop(t, 300, g * .7)
def s_rain(t, d, g=.18): n = int(d * R); x = np.convolve(rng.standard_normal(n), np.ones(3) / 3, "same"); add(sfx, t, x * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 4000), g)
def sound():
    c, e = EV["cut"], EV; s_boom(.06, .8); [s_puff(e["hit"] + .24 * k, .34) for k in range(5)]; s_sad(e["hit"] + 1.1, .14)
    s_whoosh(c[1], .3, .3); s_boing(c[1] + .7, 420, .28); s_whoosh(e["inn"] - .2, .45, .35); [s_pop(e["inn"] + .12 + .05 * k, 360 + 45 * k, .2) for k in range(12)]; s_tada(e["inn"] + .3, .13)
    s_rain(c[2], e["d8"] - c[2] + .3); s_boom(c[2] + .1, .6); [s_tick(e["d8"] + .14 * k, .3) for k in range(8)]; s_ok(e["d8"] + 1.0, .2)
    s_whoosh(c[3], .3, .3); s_tada(_t(3, 1.0) - .1, .14); [s_thud(_t(3, 1.0) + .12 * k, .1) for k in range(6)]; s_boom(e["sale"] + .1, 1); s_coin(e["sale"] + .3, .2)
    s_sad(c[4] + .05, .12); s_riser(max(c[4], e["upb"] - .6), .6, .4); s_boom(e["upb"] + .12, 1); s_jet(e["upb"], .8, .5); s_ng(e["upb"] + .4, .25)
    [s_pop(c[5] + .03 * k, 500 + 10 * k, .1) for k in range(14)]; [s_puff(e["dec"] - .1 + 1.15 * k / 15, .05) for k in range(6, 15)]; s_boom(e["dec"] + 1.15, .8)
    s_whoosh(e["fall"] - .3, .4, .4); s_boom(e["fall"], 1); s_thud(e["fall"] + .03, 1); [s_puff(e["fall"] + .35 + .3 * k, .4) for k in (0, 1)]; s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .3, 0), (c[2], e["d8"], .4), (e["upb"] - .2, e["upb"] + .1, 0), (e["dec"] - .1, c[6], .25), (e["fall"] - .3, e["fall"], 0), (e["fall"], e["drop"], .4))
