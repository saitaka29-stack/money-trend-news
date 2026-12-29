"""大きいのに負けたバーガー：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[大きくて]"]), (0, 1, 2, ["[味も評判]"]), (0, 2, 3, ["なのに"]), (0, 3, 4, ["[負けたハンバーガー]が", "あります"]), (1, 0, 1, ["[1980年代]の", "アメリカ"]), (1, 1, 2, ["ライバルは"]), (1, 2, 3, ["[4分の1ポンド]の", "人気バーガー"]),
    (2, 0, 1, ["そこで"]), (2, 1, 2, ["[もっと大きい]"]), (2, 2, 3, ["[3分の1ポンド]を"]), (2, 3, 4, ["[同じ値段]で", "出しました"]), (3, 0, 1, ["ところが"]), (3, 1, 2, ["さっぱり", "[人気が出ません]"]),
    (4, 0, 1, ["お客さんに聞くと"]), (4, 1, 2, ["なんと"]), (4, 2, 3, ["[4分の1の方が大きい]", "と思っていた"]), (4, 3, 4, ["と言われています"]), (5, 0, 1, ["[3より4]の方が"]), (5, 1, 2, ["[大きい数字]だからです"]), (6, 0, 1, ["どんなに良い商品も"]), (6, 1, 2, ["[伝わらなければ]"]), (6, 2, 3, ["[選ばれない。]"])],
   [(0, 0, 1, ["This burger was", "[bigger]"]), (0, 1, 2, ["It [tasted better]"]), (0, 2, 3, ["And it [still lost]"]), (1, 0, 1, ["[1980s] America"]), (1, 1, 2, ["The star was the", "[quarter-pound] burger"]), (2, 0, 1, ["So a rival made a", "[third-pound] burger"]), (2, 1, 2, ["[Same price]"]), (2, 2, 3, ["[More meat]"]),
    (3, 0, 1, ["But almost nobody", "[wanted it]"]), (4, 0, 1, ["When they asked", "customers [why,]"]), (4, 1, 1.45, ["many reportedly", "thought"]), (4, 1.45, 2, ["[1/4] was bigger", "than [1/3]"]), (5, 0, .5, ["Because [four]"]), (5, .5, 1, ["is [bigger] than three"]), (6, 0, 1, ["If people [don't get it,]"]), (6, 1, 2, ["they [won't buy it.]"])])
T3, T4 = L("3分の1", "1/3 LB"), L("4分の1", "1/4 LB")
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 175), L("デカくて同じ値段なのに", "BIGGER. SAME PRICE."), L(86, 92), k); text(im, (540, 325), L("[負けた!?]", "[IT LOST?!]"), L(180, 170), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if EV["land"] < t < EV["ko"]:
            if t < 1.1: shout(im, (330, 620), L("ドスン!!", "WHAM!!"), 120, q(EV["land"]) * w, 10)
            tag(im, (300, 1330), T3, 72, q(.5), "#FF3B3B"); tag(im, (800, 1330), T4, 60, q(.6), "#3A86FF")
        elif t > EV["ko"]: shout(im, (640, 610), "K.O.!!", 210, q(EV["ko"] + .15) * w, 8)
        title(im, t)
    elif t < c[2]: tag(im, (540, 190), T4, 110, q(c[1] + .08), "#3A86FF"); shout(im, (540, 380), L("大人気!!", "SUPERSTAR!!"), L(190, 160), q(c[1] + .35) * w, 6, "#FF3D7F")
    elif t < c[3]:
        s = at("sb", t); tag(im, (s[0], s[1] + 120), T4, 58, 1, "#3A86FF")
        if t > EV["b2"]: tag(im, (at("bb", t)[0], s[1] + 120), T3, 68, q(EV["b2"] + .1), "#FF3B3B")
        if EV["b2"] < t < EV["same"]: shout(im, (400, 270), L("ドォン!!", "BOOM!!"), 170, q(EV["b2"]) * w, 9)
        elif t > EV["same"]: shout(im, (540, 300), L("同じ値段!!", "SAME PRICE!!"), L(180, 165), q(EV["same"]) * w, 5, "#1FBF5B")
    elif t < c[4]:
        if t < EV["shun"]: shout(im, (540, 420), L("シーン…", "SILENCE..."), 150, q(c[3] + .1), 0, "#C9D4FF", "#2B3266")
        else: shout(im, (800, 170), L("シーン…", "SILENCE..."), 90, 1, 0, "#C9D4FF", "#2B3266"); shout(im, (330, 1080), L("ダダダダ!", "ZOOOM!"), 120, q(EV["shun"] + .15) * w, 8, "#FF7A00")
    elif t < c[5]:
        if t < EV["think"]: bubble(im, (350, 440), L("なぜ買わないの?", "Why not this one?"), 60, q(c[4] + .15), (at("a", t)[0], at("a", t)[1] - 20))
        else:
            bubble(im, (650, 130), L("4の方が大きいでしょ?", "4 is bigger, right?"), 58, q(EV["think"] + .1), (at("c", t)[0], at("c", t)[1] - 20), True)
            b, s = at("b", t), at("s", t)
            if b: tag(im, (b[0], 1490), T3, 50, q(EV["think"] + .3), "#FF3B3B"); tag(im, (s[0], 1490), T4, 66, q(EV["think"] + .4), "#3A86FF"); shout(im, (260, 1015), L("しゅるる…", "SHRINK..."), 96, q(EV["think"] + .4), -6, "#8338EC")
        note(im, L("※当時の経営者の回想録による", "*According to the chain's former owner"))
    elif t < c[6]:
        if t < EV["pie"]: shout(im, (540, 330), "3 < 4", 280, q(c[5] + .3) * w, 5, "#3A86FF")
        else: pie(im, t)
    elif t < EV["h6"]: pie(im, t)
    elif t < EV["up"]:
        if t < EV["l6"]: shout(im, (540, 300), L("伝わらない=", "NOT CLEAR ="), 150, q(EV["h6"]) * w, 4, "#C9D4FF", "#2B3266")
        else: shout(im, (540, 300), L("選ばれない!!", "NOT CHOSEN!!"), 165, q(EV["l6"]) * w, 5)
    else: title(im, t)
def pie(im, t):
    q = lambda a: pop(t, a, .2); p = EV["pie"]; a, b, f = at("a", t), at("b", t), at("ab", t); big = t >= EV["cut"][6]
    if a and t > p + .15:
        shout(im, (540, a[1] - (260 if big else 150)), L("本当はこっち!", "THE TRUTH!"), 150 if big else 110, q(p + .3) * (1 + .05 * math.sin(t * 22)), 4, "#FF5A1F"); tag(im, (a[0], min(f[1] + 70, 1530 if not big else 1600)), T3, 70, q(p + .3), "#FF5A1F"); tag(im, (b[0], min(f[1] + 70, 1530 if not big else 1600)), T4, 56, q(p + .45), "#3A86FF"); text(im, (540, min(f[1] + 70, 1530 if not big else 1600)), ">", 110, q(p + .6))
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, None, 3, 1, None, 3, 2], 2)
def sound():
    c, e = EV["cut"], EV; s_boom(e["land"], .85); s_ring(.75, .4, .07); s_pop(.5, 420, .3); s_whoosh(e["ko"] - .15, .5, .3); s_boom(e["ko"] + .18, 1.0); s_thud(e["ko"] + .3, .5); s_ring(e["ko"] + .4, .45, .07)
    s_tada(c[1] + .05, .2); s_glint(c[1] + .4, .1); [s_pop(c[1] + .6 + k * .37, 500 + 60 * (k % 3), .12) for k in range(9) if c[1] + .6 + k * .37 < c[2] - .1]
    s_whoosh(e["b2"] - .3, .5, .3); s_boom(e["b2"], 1.0); s_boing(e["b2"] + .1, 220, .25); s_coin(e["same"]); s_coin(e["same"] + .2, .14); s_sad(c[3] + .1, .2)
    s_whoosh(e["shun"] - .05, .5, .4); [s_tick(e["shun"] + .1 + k * .09, .28) for k in range(int((c[4] - e["shun"]) / .09))]
    s_pop(c[4] + .15, 480, .3); s_boing(e["think"] + .1, 330, .3); s_whoosh(e["think"] + .3, .35, .9); [s_pop(e["think"] + .35 + k * .12, 900 - 90 * k, .18) for k in range(7)]
    s_tada(c[5] + .25, .12); s_thud(c[5] + .3, .4); s_riser(e["pie"] - .4, .4, .3); s_boom(e["pie"] + .02, .6); s_glint(e["pie"] + .3, .13); s_ok(e["pie"] + .5)
    s_ng(e["h6"], .25); s_boom(e["l6"], 1.0); s_thud(e["l6"], .4); s_whoosh(e["up"] - .05, .5, .4)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .75, 0), (e["ko"] - .1, e["ko"] + .55, 0), (c[3] - .05, e["shun"], 0), (e["pie"] - .4, e["pie"], 0), (e["h6"] - .05, e["l6"] + .2, 0))
