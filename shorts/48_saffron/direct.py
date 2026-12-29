"""サフランはなぜ高い：描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[サフラン]は"]), (0, 1, 2, ["[なぜあんなに高い]の", "でしょうか?"]), (1, 0, 1, ["料理を", "[黄色く染める]"]), (1, 1, 2, ["[世界一高い]とも", "言われるスパイスです"]), (2, 0, 1, ["使うのは"]), (2, 1, 2, ["花の[真ん中]にある"]), (2, 2, 3, ["[赤いめしべ]だけ"]), (3, 0, 1, ["1つの花から"]), (3, 1, 2, ["[たった3本]しか", "取れません"]),
    (4, 0, 1, ["[1グラム]", "集めるのに"]), (4, 1, 2, ["およそ[150もの花]が", "必要です"]), (5, 0, 1, ["しかも"]), (5, 1, 3, ["収穫は年に", "[1〜2週間]ほどで"]), (5, 3, 4, ["ほとんどが[手作業]です"]), (6, 0, 1, ["[値段の正体]は"]), (6, 1, 2, ["[人の手間ひま]です。"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "サフランは", 150, k); text(im, (540, 340), "[なぜ高い!?]", 176, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["drop"]:
        title(im, t)
        if e["sh"] + .1 < t < e["drop"]: shout(im, (700, 640), "これだけ!?", 124, q(e["sh"] + .1) * w, 7)
    elif t < c[2]:
        if t < e["top"] - .1:
            tag(im, (540, 170), "ごはんに入れると…", 88, q(c[1] + .03), "#E07A1F")
            if t > e["yel"]: shout(im, (540, 400), "パァッ!", 190, q(e["yel"]) * w, 5, "#FFB400", "#7A3B00")
        else: shout(im, (540, 240), "世界一高い!?", 150, q(e["top"]) * w, 4); tag(im, (540, 1340), "めしべ", 80, q(e["top"] + .2), "#E0262C"); note(im, "※重さあたり。諸説あります")
    elif t < c[3]:
        if t < e["blow"]: 
            if t > _t(2, 1.0): p = at("th", t); shout(im, (540, 230), "ここだけ!", 160, q(_t(2, 1.0)) * w, 4)
        else: shout(im, (540, 230), "花びらは使いません", 104, q(e["blow"]) * w, -4, "#9B5DE5"); bubble(im, (800, 560), "キャー!", 84, q(e["blow"] + .1), (640, 820), True)
    elif t < c[4]:
        for i, k in enumerate(("a", "b", "d_")):
            a = e["cnt"] - .1 + .22 * i
            if t > a: p = at(k, t); shout(im, (p[0] - 95, p[1] + 90), str(i + 1), 110, q(a), 0, "#FF7A00")
        if t > e["cnt"] + .45: shout(im, (540, 240), "たった3本!!", 160, q(e["cnt"] + .45) * w, 4)
        else: tag(im, (540, 170), "1つの花から…", 92, q(c[3] + .02), "#7B3FC9")
    elif t < c[5]:
        n = int(150 * min(1, max(0, (t - e["h150"] + .25) / 1.05))); r = at("r", t); tag(im, (r[0], r[1] - 40), "1グラム", 72, q(c[4] + .05), "#E0263C")
        if n: shout(im, (540, 240), f"{n}輪" + ("!!" if n == 150 else ""), 200, q(e["h150"] - .25) * (w if n == 150 else 1), 3)
        note(im, "※乾燥後の重さ。花の数は資料により差があります")
    elif t < c[6]:
        if t < e["hnd"] - .1: shout(im, (540, 230), "いそげーっ!!", 160, q(c[5] + .15) * w, 5, "#FF7A00"); tag(im, (540, 440), "花の時期は1〜2週間", 76, q(_t(5, 1.2)), "#7B3FC9")
        else: shout(im, (540, 230), "ほぼ手作業!!", 136, q(e["hnd"]) * w, 4); shout(im, (860, 620), "プチプチ", 84, q(e["hnd"] + .2) * w, -9, "#FF7A00")
    else:
        if t > e["lst"]: shout(im, (540, 230), "手間ひまの値段!!", 118, q(e["lst"]) * w, 4)
        else: tag(im, (540, 190), "高い理由は…", 100, q(c[6] + .03), "#1A1420", YE)
MUSIC = ([(62, 65, 69, 74), (58, 62, 65, 70), (60, 64, 67, 72), (57, 61, 64, 69)], [0, 1, 2, None, 3, 2, 1, None], 0)
def sound():
    c, e = EV["cut"], EV; s_pop(.05, 420, .25); s_riser(.1, max(.2, e["sh"] - .1), .3); s_whoosh(e["sh"], .4, .3); s_boom(e["sh"] + .2, 1); s_boing(e["sh"] + .3, 260, .3); s_glint(e["sh"] + .5, .1)
    s_whoosh(c[1], .3, .3); s_boing(c[1] + .3, 380, .18); s_glint(e["yel"], .18); s_tada(e["yel"] + .05, .12); s_boom(e["top"], .9); s_tada(e["top"] + .1, .15)
    s_whoosh(c[2], .3, .3); s_pop(_t(2, 1.0), 640, .3); s_whoosh(e["blow"], .7, .5); s_boing(e["blow"] + .1, 460, .3); s_whoosh(c[3], .3, .25); [s_pop(e["cnt"] - .1 + .22 * k, 420 + 130 * k, .32) for k in range(3)]; s_boom(e["cnt"] + .45, .8)
    s_whoosh(c[4], .3, .25); [s_tick(e["h150"] - .25 + .035 * k, .3) for k in range(30)]; [s_pop(e["h150"] - .25 + .1 * k, 330 + 40 * k, .14) for k in range(10)]; s_boom(e["h150"] + .8, .95)
    [s_thud(c[5] + .1 + .23 * k, .28) for k in range(12)]; [s_pop(e["hnd"] + .12 * k, 760 + 60 * (k % 3), .18) for k in range(10)]; s_boom(e["hnd"], .7); s_riser(max(c[6], e["lst"] - .6), .55, .3); s_boom(e["lst"], 1); s_tada(e["lst"] + .1, .16); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, e["sh"] + .2, 0), (e["blow"] - .15, e["blow"], 0), (e["h150"] + .65, e["h150"] + .8, 0), (e["lst"] - .3, e["lst"], 0))
