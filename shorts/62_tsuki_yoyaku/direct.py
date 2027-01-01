"""月旅行の予約：文字と音"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
def q_(t): return lambda a, d=.2: pop(t, a, d)
CAP = caps([(0, 0, 1.62, ["昔、[月行きの飛行機]を"]), (0, 1.62, 2, ["予約した人が、"]), (0, 2, 3, ["[9万3000人]いました"]), (1, 0, 1, ["受け付けたのは、"]), (1, 1, 2, ["アメリカの", "[大きな航空会社]です"]), (2, 0, 1, ["人が[月に立った]時代、"]), (2, 1, 2, ["[2000年ごろ]には", "飛べると期待されました"]), (3, 0, 1, ["予約は[無料]で、"]), (3, 1, 2, ["番号入りの", "[会員カード]まで届きます"]),
    (4, 0, 1, ["[世界中で話題]に", "なりましたが、"]), (4, 1, 2, ["会社は[経営が]", "[苦しく]なりました"]), (5, 0, 1, ["1991年に[破産]し、"]), (5, 1, 3, ["月行きは、[一度も]", "飛びませんでした"]), (6, 0, .5, ["[話題]の大きさと、"]), (6, .5, 1, ["[儲け]の大きさは、"]), (6, 1, 2, ["[別物]です"])], [])
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = q_(t); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if t < e["man"] - .05 or t >= c[1]: text(im, (540, 130), "月行きの飛行機、", 112); text(im, (540, 262), "[予約受付中!?]", 138, 1 + .03 * math.sin(t * 9))
        else: shout(im, (540, 130), "9万3000人!!", 148, q(e["man"] - .05) * w, 3)
    elif t < c[2]:
        if t < e["air"] - .05: tag(im, (540, 215), "受け付けたのは…", 88, q(c[1] + .05), "#3A86FF")
        else: shout(im, (540, 205), "航空会社!!", 185, q(e["air"] - .05) * w, 5, "#2F6BFF"); note(im, "※実在したパンナム航空の話です")
    elif t < c[3]:
        if t < e["land"]: tag(im, (540, 205), "1969年", 110, q(c[2] + .05), "#6A3FC0")
        elif t < e["y2k"]: shout(im, (540, 235), "人類、月へ!!", 165, q(e["land"]) * w, 5, "#FFB400")
        else: tag(im, (200, 85), "1969年", 62, 1, "#6A3FC0"); shout(im, (540, 1010), "2000年には…!?", 128, q(e["y2k"]) * w, -3, "#FFB400")
    elif t < c[4]:
        if t < tm_(3, 1) - .08: shout(im, (540, 215), "予約は無料!!", 160, q(e["free"]) * w, 5)
        else: shout(im, (540, 235), "カードも届く!!", 142, q(tm_(3, 1)) * w, -4, "#2F6BFF"); note(im, "※カードの絵はイメージです")
    elif t < c[5]:
        if t < e["hard"]: shout(im, (540, 205), "世界中で話題!!", 142, q(e["talk"]) * w, 5)
        else: tag(im, (190, 85), "話題", 68, 1, "#FF4D5E"); shout(im, (560, 905), "でも、お金が…", 125, q(e["hard"]) * w, -3, "#C9D4FF", "#2B3266")
    elif t < c[6]:
        if t < e["bank"] - .05: tag(im, (540, 185), "1991年", 120, q(c[5] + .05), "#4B5488")
        elif t < e["never"]: shout(im, (540, 185), "破産…", 210, q(e["bank"]) * w, -4, "#2F6BFF")
        else: shout(im, (540, 185), "飛んだ回数 0回", 138, q(e["never"]) * w, 4)
    else:
        if t < e["diff"] - .05:
            b = at("b", t); tag(im, (540, 185), "話題は大きい", 100, q(e["big"]), "#FF4D5E")
            if t > e["small"] - .1: a = at("c", t); tag(im, (a[0] - 10, a[1] - 90), "儲け", 76, q(e["small"] - .1), "#E09A00")
        else: shout(im, (540, 205), "話題≠儲け!!", 168, q(e["diff"] - .05) * w, 5); a = at("c", t); tag(im, (a[0] - 10, a[1] - 90), "儲け", 76, 1, "#E09A00")
def tm_(i, a): return S[i] + _t(i, a)
def s_chime(t, g=.14): [add(sfx, t + k * .16, tone(f, .7, .25, BELL), g) for k, f in enumerate((1047, 1319, 1568))]
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (65, 69, 72, 76), (55, 59, 62, 65)], [0, 1, 2, 3, None, 2, 1, None], 2)
def sound():
    c, e = EV["cut"], EV; s_boom(.03, .7); s_chime(.12); [s_thud(.6 + k * .2, .18) for k in range(9)]; s_boom(e["man"] - .05, 1.0); s_boing(e["man"] + .05, 320, .28)
    s_pop(c[1] + .05, 420); s_boom(e["air"] - .05, .75); s_jet(e["air"], 1.5, .5); s_riser(c[2], e["land"] - c[2], .3); s_boom(e["land"], .8); s_glint(e["land"] + .1)
    s_thud(e["y2k"] - .05, .6); s_jet(e["y2k"], 1.9, .4); s_whoosh(e["free"] - .15, .5, .3); s_boom(e["free"], .8); s_coin(e["free"] + .15); s_whoosh(tm_(3, 1) - .1, .5, .45); s_tada(tm_(3, 1) + .35, .14)
    s_boom(e["talk"], .8); [s_pop(e["talk"] + .1 * k, 420 + 60 * (k % 5), .2) for k in range(9)]; s_thud(e["hard"] - .05, .8); s_sad(e["hard"] + .15)
    s_thud(c[5] + .05, .5); s_boom(e["bank"] - .05, 1.0); s_ng(e["bank"] + .15); s_sad(e["never"], .2)
    n = int(.6 * R); add(sfx, e["big"] - .1, np.sin(2 * np.pi * np.cumsum(np.geomspace(220, 700, n)) / R) * np.sin(np.pi * np.arange(n) / n), .22); s_pop(e["small"] - .1, 300, .3); s_coin(e["small"], .12); s_boom(e["diff"] - .05, 1.0); s_tada(e["diff"] + .05, .14); s_whoosh(e["loop"] - .05, .5, .3)
def gate(tt): e = EV; return gates(tt, (e["man"] - .25, e["man"] - .05, 0), (e["land"] - .15, e["land"], 0), (e["hard"] - .1, e["hard"] + 1.0, .15), (e["bank"] - .25, e["never"] + .6, .1), (e["diff"] - .25, e["diff"] - .05, 0))
