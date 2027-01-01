"""石のお金：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[海に沈んだお金]で、"]), (0, 1, 2, ["[買い物]ができた島が", "あります"]), (1, 0, 1, ["太平洋の[ヤップ島]の", "お金は、"]), (1, 1, 2, ["[巨大な石]でした"]), (2, 0, 1, ["ある日、"]), (2, 1, 2, ["[運ぶ途中]の石が、"]), (2, 2, 3, ["[海の底]へドボン"]),
    (3, 0, 1, ["でも島の人は、"]), (3, 1, 2, ["石は[まだそこにある]と"]), (3, 2, 3, ["[認めた]と", "伝えられています"]), (4, 0, 1, ["[持ち主の名前]だけを", "変えて、"]), (4, 1, 2, ["[使い続けた]んです"]), (5, 0, 1, ["[銀行の残高]も、"]), (5, 1, 2, ["実は[数字の記録]"]), (6, 0, 1, ["[お金の正体]は、"]), (6, 1, 2, ["みんなの[信用]だ"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "海に沈んだお金", 130, k); text(im, (540, 330), "[まだ使える!?]", 148, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if t >= e["loop"] or t < e["use"] - .1:
            title(im, t)
            if t < c[1] and t > e["drop"]: shout(im, (540, 560), "ドーン!!", 150, q(e["drop"]) * w, -6)
        else:
            shout(im, (540, 130), "使えた!!", 150, q(e["use"]) * w, 4, "#FF9A00"); p = at("a", t); bubble(im, (290, 330), "石で払うね", 54, q(e["use"] + .25), (p[0], p[1] - 10)); p = at("b", t); bubble(im, (800, 330), "まいど!", 54, q(e["use"] + .75), (p[0], p[1] - 10)); p = at("s", t); bubble(im, (270, p[1] - 20), "ここだよ~", 52, q(e["use"] + .5), (p[0] - 130, p[1] + 90))
    elif t < c[2]:
        if t < e["big"] - .2: tag(im, (540, 215), "ふつうのお金は…", 90, q(c[1] + .05), "#3E7BD6"); tag(im, (540, 1230), "これくらい", 60, q(c[1] + .4), "#26356B")
        else: shout(im, (540, 225), "デカすぎる!!", 160, q(e["big"]) * w, 5); p = at("i", t); bubble(im, (250, p[1] - 150), "えぇっ!?", 58, q(e["big"] + .25), (p[0], p[1] - 10), True)
        note(im, "※現存する最大の石は直径約3.6m、約4トン")
    elif t < c[3]:
        if t < e["plop"] - .5: tag(im, (540, 215), "石のお金を運ぶ", 92, q(c[2] + .05), "#3E7BD6")
        elif t < e["plop"]: shout(im, (540, 230), "あっ…!!", 180, q(e["plop"] - .5) * w, -5, "#FF9A00")
        else: shout(im, (540, 240), "ドボン!!", 220, q(e["plop"]) * w, 6, "#2F86D6")
    elif t < c[4]:
        if t < e["still"] - .1: tag(im, (540, 215), "お金、消えた…?", 92, q(c[3] + .05), "#5B4A8A")
        elif t < e["agree"]: tag(im, (540, 130), "いや、消えてない", 84, q(e["still"]), "#1FBF5B"); p = at("b", t); bubble(im, (540, 300), "海の底にあるよね?", 56, q(e["still"] + .15), (p[0], p[1] - 10))
        else: shout(im, (540, 170), "ある! ある!!", 150, q(e["agree"]) * w, 4)
        if t > e["still"] + .2: p = at("s", t); bubble(im, (800, p[1] + 30), "いるよ~", 54, q(e["still"] + .4), (p[0] + 140, p[1] + 100))
        note(im, "※島に伝わる話として記録されたものです")
    elif t < c[5]:
        if t < e["n1"]: tag(im, (540, 130), "石は動かない", 90, q(c[4] + .05), "#3E7BD6")
        else: shout(im, (540, 150), "名前だけチェンジ!", 118, q(e["n1"]) * w, 4, "#FF9A00")
        tag(im, at("a", t), "持ち主", 66, q(c[4] + .1), "#FF3B3B")
        for i, (x, n) in enumerate(((230, "Aさん"), (540, "Bさん"), (850, "Cさん"))): tag(im, (x, 810), n, 50, 1, ("#FF9A00", "#2F86D6", "#E8508A")[i])
    elif t < c[6]:
        p = at("p", t); n = 128000 if t < e["rec"] else 128000 + int((fidx(t) * 7919) % 9000) if t < e["rec"] + .35 else 98000
        d = ImageDraw.Draw(im); d.text((p[0], p[1] - 190), "あなたの残高", font=font(56), fill="#26356B", anchor="mm"); d.text((p[0], p[1] - 70), f"{n:,}円", font=font(66), fill="#FF4D4D" if t > e["rec"] else BLK, anchor="mm")
        for j, s in enumerate(("12/25  給料", "12/28  家賃", "12/31  買い物")): d.text((p[0], p[1] + 60 + j * 85), s, font=font(46), fill="#4E5B78", anchor="mm")
        if t < e["rec"]: tag(im, (540, 205), "あなたのお金は?", 92, q(c[5] + .05), "#3E7BD6")
        else: shout(im, (540, 205), "ただの記録!?", 160, q(e["rec"]) * w, 5)
    else:
        if t < e["trust"]: tag(im, (540, 205), "お金の正体は…", 96, q(c[6] + .05), "#8338EC")
        else: shout(im, (540, 215), "みんなの信用!!", 148, q(e["trust"]) * w, 5)
# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 69), (62, 65, 69, 72), (55, 59, 62, 67)], [0, None, 1, 2, None, 3, 2, None], 0)
def tk(a, b, d=.25): [s_tick(a + k * d, .28) for k in range(int((b - a) / d))]
def s_bubble(t, n=8, g=.16): [s_pop(t + k * .07, 300 + 90 * ((k * 5) % 7), g) for k in range(n)]
def s_splash(t, g=.9): s_boom(t, .7); add(sfx, t, noise(1.0, .28, 3), g); s_bubble(t + .2, 9)
def sound():
    c, e = EV["cut"], EV; s_bubble(.02, 5); s_boom(e["drop"], 1.0); s_bubble(e["drop"] + .1, 10, .2); s_whoosh(e["use"] - .15, .5, .3); s_tada(e["use"], .12); s_pop(e["use"] + .25, 480); s_pop(e["use"] + .5, 380); s_coin(e["use"] + .8, .16)
    s_whoosh(c[1], .4, .3); s_coin(c[1] + .2, .14); s_whoosh(e["big"] - .3, .6, .3); s_boom(e["big"], 1.1); s_thud(e["big"], .8); s_boing(e["big"] + .25, 420, .25)
    s_whoosh(c[2], .5, .6); [s_boing(c[2] + .3 + k * .5, 180, .12) for k in range(2)]; s_riser(e["plop"] - .5, .45, .25); s_splash(e["plop"])
    s_sad(c[3] + .05, .13); s_whoosh(e["still"] - .15, .5, .3); s_ok(e["still"]); s_pop(e["still"] + .4, 420); [s_ok(e["agree"] + k * .22, .15) for k in range(3)]; s_tada(e["agree"], .12)
    s_whoosh(c[4], .4, .3); [(s_whoosh(x - .2, .4, .25), s_boing(x, 360 + 60 * i, .25), s_ok(x + .05)) for i, x in enumerate((e["n1"], e["n2"]))]
    s_thud(c[5] + .1, .5); [s_tick(c[5] + .3 + k * .1, .22) for k in range(6)]; s_boom(e["rec"], .9); s_glint(e["rec"], .12); [s_tick(e["rec"] + k * .05, .25) for k in range(7)]; s_ng(e["rec"] + .4, .2)
    tk(c[6] + .1, e["trust"] - .3); s_riser(e["trust"] - .5, .45, .25); s_boom(e["trust"], .9); s_tada(e["trust"] + .1, .15); s_glint(e["trust"] + .3, .1); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (0, e["drop"] + .3, .1), (e["big"] - .25, e["big"] + .15, 0), (e["plop"] - .5, e["plop"] + .5, 0), (e["rec"] - .15, e["rec"] + .05, 0), (e["trust"] - .5, e["trust"], 0))
