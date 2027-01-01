"""ジュース機：字幕・描き文字・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
_c = [(0, 0, 1, ["[4万円]のジュース機が"]), (0, 1, 2, ["[人の手]に負けました"]), (1, 0, 1, ["[専用のパック]を", "入れると"]), (1, 1, 2, ["機械がギュッと", "しぼってくれます"]),
    (2, 0, 1, ["この会社が", "集めたお金は"]), (2, 1, 2, ["なんと"]), (2, 2, 3, ["約[130億円]"]), (3, 0, 1, ["ところが…"]), (3, 1, 2, ["記者がパックを"]), (3, 2, 3, ["[手で]"]), (3, 3, 4, ["しぼってみると…"]),
    (4, 0, 1, ["なんと"]), (4, 1, 1.5, ["[ほとんど同じ]ように"]), (4, 1.5, 2, ["ジュースが", "出てきたのです"]), (5, 0, 1, ["その[約5か月後]"]), (5, 1, 2, ["会社は[販売をやめました]"]), (6, 0, 1, ["すごい機械を作る前に"]), (6, 1, 2, ["お客さんの", "[困りごと]を探しましょう"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "4万円の高級マシン", 108, k); text(im, (540, 320), "[負けた相手は…素手!?]", 100, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if e["sq"] < t < e["lose"]: shout(im, (760, 545), "ギュッ!!", 190, q(e["sq"]) * w, 8)
        if t > e["lose"]: bubble(im, (290, 560), "負けた…", 72, q(e["lose"] + .1), (270, 720))
        else: tag(im, (270, 1390), "約4万円", 72, 1, "#3A6FD8")
        tag(im, (760, 1390), "素手・0円", 72, 1, "#FF3B3B")
    elif t < c[2]:
        if t < e["go"]: tag(im, (830, min(590, max(330, at("pk", t)[1]))), "専用パック", 64, q(c[1] + .15), "#FF7A00"); shout(im, (300, 420), "スポッ!", 150, q(e["drop"] + .1), 8) if t > e["drop"] + .1 else None
        else: shout(im, (540, 130), "ウィィィーン", 140, q(e["go"] + .1) * w, 4, "#3A86FF")
    elif t < c[3]:
        if t < e["yen"]: bubble(im, (300, 380), "未来のジュースだ!", 60, q(c[2] + .35), (250, 800)); bubble(im, (780, 560), "お金出すよ!", 58, q(c[2] + .9), (870, 820))
        else: shout(im, (540, 290), "130億円!!", 240, q(e["yen"]) * w, 5)
        text(im, (540, 1838), "※約1億2000万ドル。当時のレートで換算した目安", 38)
    elif t < c[4]:
        if t < e["hnd"]: bubble(im, (400, 420), "これ、手でいけるのでは…?", 62, q(c[3] + .5), (480, 690))
        elif t < e["prs"]: shout(im, (540, 330), "素手で!?", 210, q(e["hnd"]), 5)
        else: shout(im, (540 + 10 * math.sin(t * 55), 320), "ググググ…", 190, q(e["prs"]), -4, "#FFE03A", "#1A1420")
    elif t < c[5]:
        if t < e["same2"]: shout(im, (540, 290), "ブシャーッ!!", 200, q(e["boom"]) * w, 6, "#FF7A00")
        else:
            tag(im, (290, 1290), "機械", 76, q(e["same2"]), "#3A6FD8"); tag(im, (790, 1290), "素手", 76, q(e["same2"] + .1), "#FF3B3B")
            if t > e["same2"] + .45: shout(im, (540, 310), "ほぼ同じ!!", 215, q(e["same2"] + .45) * w, 6)
    elif t < c[6]:
        tag(im, (540, 150), "約5か月後…", 92, q(c[5] + .1), "#4B5488")
        if t > e["stop"]: shout(im, (540, 370), "販売終了", 200, q(e["stop"]) * w, -5)
    elif t < e["brk"]:
        if t < e["ask"]: bubble(im, (340, 480), "すごい機械、作るぞ!", 62, q(c[6] + .1), (300, 720))
        else:
            bubble(im, (720, 560), "実は、困ってて…", 64, q(e["ask"] + .05), (770, 740))
            if t > e["ask"] + .8: shout(im, (540, 230), "先に聞く!!", 200, q(e["ask"] + .8) * w, 5, "#1FBF5B")
    else: title(im, t); tag(im, (270, 1390), "約4万円", 72, 1, "#3A6FD8"); tag(im, (760, 1390), "素手・0円", 72, 1, "#FF3B3B")

MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, None, 2, 3, None, 2, 1, 2], 0)
def s_squirt(t, d=.5, g=.5): n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(8) / 8, "same"); add(sfx, t, z * np.linspace(1, 0, n) ** 1.5 * (1 + .5 * np.sin(np.arange(n) / R * 2 * np.pi * 30)), g)
def s_motor(t, d, g=.12): n = int(d * R); q = np.arange(n) / R; f = np.minimum(1, q / .4) * 130 + 70; add(sfx, t, np.sign(np.sin(2 * np.pi * np.cumsum(f) / R)) * .5 * np.sin(np.pi * np.arange(n) / n) ** .4, g)
def sound():
    c, e = EV["cut"], EV
    s_whoosh(.02, .4, .28); s_boom(e["sq"], .9); s_squirt(e["sq"] + .02, .5, .4); s_boing(e["sq"] + .1, 300, .2); s_thud(e["lose"] + .5, .5); s_sad(e["lose"] + .6, .08)
    s_whoosh(c[1] - .05, .4, .3); s_pop(c[1] + .15, 520, .25); s_thud(e["drop"] + .2, .5); s_pop(e["drop"] + .12, 300, .3); s_motor(e["go"], c[2] - e["go"] - .1, .1); s_squirt(e["go"] + .15, 1.2, .12)
    for k in range(9): s_coin(c[2] + .15 + k * .19, .06 + .008 * k)
    s_riser(e["yen"] - .45, .42, .35); s_boom(e["yen"], .9); s_tada(e["yen"] + .06, .15); [s_coin(e["yen"] + .15 + k * .09, .1) for k in range(8)]
    s_thud(c[3], .4); s_pop(c[3] + .5, 380, .28); s_boing(e["hnd"], 240, .25); s_riser(e["prs"], e["boom"] - e["prs"] - .06, .5)
    s_boom(e["boom"], 1.0); s_squirt(e["boom"] + .02, .8, .8); s_squirt(e["same2"], .55, .2); s_tada(e["same2"] + .45, .16); s_thud(e["same2"] + .45, .5); s_glint(e["same2"] + .6, .07)
    s_sad(c[5] + .1, .2); s_whoosh(c[5] + .2, .3, .9); s_boom(e["stop"] + .08, .8)
    s_pop(c[6] + .1, 420, .25); s_pop(e["ask"] + .05, 320, .25); s_ok(e["ask"] + .75, .2); s_tada(e["ask"] + .82, .12); s_whoosh(e["brk"] - .02, .6, .34)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["sq"] + .15, 0), (c[3], e["boom"], .12), (e["yen"] - .2, e["yen"], 0), (e["boom"] - .1, e["boom"], 0), (c[5], e["stop"] + .5, .25)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
