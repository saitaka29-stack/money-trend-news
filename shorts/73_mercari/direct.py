"""メルカリ：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
_c = [(0, 0, 1, ["メルカリで払った[お金]は"]), (0, 1, 2, ["[すぐ]相手に", "[届きません]"]), (1, 0, 1, ["[知らない人同士]だと、"]), (1, 1, 2, ["どちらも[先に動く]のが", "[怖い]からです"]),
    (2, 0, 1, ["そこで、"]), (2, 1, 2, ["メルカリが[間に入って]"]), (2, 2, 3, ["お金を[預かります]"]), (3, 0, 1, ["[品物]が届いて、"]), (3, 1, 2, ["[評価]が終わると、"]), (3, 2, 3, ["[売った人]へ渡ります"]),
    (4, 0, 1, ["メルカリは、"]), (4, 1, 2, ["売れた金額の"]), (4, 2, 3, ["[10%]を[手数料]で", "もらいます"]), (5, 0, 1, ["つまり、"]), (5, 1, 2, ["売っているのは、", "[物]ではなく"]), (5, 2, 3, ["[安心]です"]),
    (6, 0, 1, ["[不安]を消せば、"]), (6, 1, 2, ["それが[仕事]になります。"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 180), "[メルカリ]の仕組み", 108, k); text(im, (540, 335), "[お金が届かない!?]", 118, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; e = EV; c = e["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > e["stop"]: a = at("cn", t); shout(im, (a[0], a[1] - 250), "ピタッ!!", 170, q(e["stop"]) * w, 7)
        if t > e["hey"]: a = at("sel", t); bubble(im, (880, a[1] - 130), "お金は…?", 50, q(e["hey"]), (a[0] + 10, a[1] - 15))
    elif t < c[2]:
        s, b = at("sel", t), at("buy", t); tag(im, (190, 70), "売る人", 56, q(c[1] + .05), "#FF3B3B"); tag(im, (190, 1050), "買う人", 56, q(c[1] + .15), "#0E9F8E")
        if t < e["sca"]: bubble(im, (760, 260), "先に払って!", 70, q(c[1] + .15), (s[0] + 130, s[1] + 110), True); bubble(im, (330, 1165), "先に送って!", 60, q(c[1] + .6), (b[0] - 130, b[1] + 120), True)
        else: x = 10 * math.sin(t * 50); shout(im, (760 + x, 260), "こわい…", 150, q(e["sca"]), 6, "#8FA4FF"); shout(im, (300 - x, 1165), "こわい…", 110, q(e["sca"] + .2), -6, "#8FA4FF")
    elif t < c[3]:
        if t > e["land"]:
            if t < e["dep"]: shout(im, (540, 330), "ドーン!!", 250, q(e["land"]) * w, 7); bubble(im, (540, 640), "わたしが預かる!", 66, q(e["land"] + .45), at("top", t))
            else:
                text(im, (540, 250), "[お金は預かり中]", 118, q(e["dep"] + .1))
                if t > e["dep"] + .8: shout(im, (540, 560), "ガチャン!", 160, q(e["dep"] + .8) * w, -6, "#FFE03A")
    elif t < c[4]:
        for n, a, s, col in ((0, c[3], "① 品物が届く", "#3A6FD8"), (1, e["ok"], "② 評価する", "#1FA35B"), (2, e["pay"], "③ お金が届く", "#FF7A00")):
            if t > a: tag(im, (540, 130 + 125 * n), s, 72, q(a), col)
        if t > e["pay"] + .65: shout(im, (800, 700), "やった!", 130, q(e["pay"] + .65) * w, 8)
        text(im, (540, 1838), "※基本の流れ。条件により、評価の前に受け取れる人もいます", 36)
    elif t < c[5]:
        text(im, (540, 190), "1000円で売れたら…", 100) if t < e["take"] + .5 else shout(im, (540, 230), "100円!!", 250, q(e["take"] + .5) * w, 6)
        if t > e["take"] + .5: a = at("sf", t); bubble(im, (790, a[1] - 110), "手数料だよ", 58, q(e["take"] + .6), (a[0], a[1] + 30))
        text(im, (540, 1838), "※販売手数料は売れた値段の10%。売った人が払います", 40)
    elif t < c[6]:
        if t < e["ans"]:
            text(im, (540, 210), "売っているのは", 110, q(c[5] + .05)); text(im, (540, 365), "[どっち?]", 150, q(c[5] + .2)); a, b = at("pc", t), at("sh", t); tag(im, (a[0], 690), "物", 76, q(c[5] + .3), "#6B7890") if t < e["no"] else None; tag(im, (b[0], 690), "安心", 76, q(c[5] + .4), "#22A565")
            if t > e["no"]: shout(im, (a[0] + 10, 700), "ブブー!", 130, q(e["no"]), -8, "#8FA4FF")
        else: shout(im, (540, 310), "安心!!", 310, q(e["ans"]) * w, 6, "#1FBF5B")
    elif t < e["brk"]:
        if t < e["clr"]: text(im, (540, 250), "[不安]", 190, q(c[6] + .05))
        elif t < e["wrk"]: shout(im, (540, 300), "ポーン!!", 230, q(e["clr"]) * w, 6)
        else: shout(im, (540, 300), "仕事になる!", 185, q(e["wrk"]) * w, 5); tag(im, (540, 530), "これが「エスクロー」", 70, q(e["wrk"] + .35), "#3543B8")
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, None, 2, 3, 1, None, 3, 2], 2)
def s_screech(t, g=.16): n = int(.28 * R); add(sfx, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(2400, 1300, n) * (1 + .05 * rng.standard_normal(n))) / R) * env(n, .12), g)
def s_lock(t, g=.4): add(sfx, t, tone(240, .2, .04, ((1, 1), (2.7, .6), (5.1, .4))) + .6 * noise(.2, .012, 2), g); add(sfx, t + .09, tone(150, .3, .07, ((1, 1), (2.3, .5))), g)
def sound():
    e, c = EV, EV["cut"]
    s_whoosh(.05, .6, .5); s_screech(e["stop"] - .05); s_boom(e["stop"], .65); s_boing(e["hey"], 230, .2)
    s_whoosh(c[1] - .05, .4, .3); s_pop(c[1] + .15, 380, .3); s_pop(c[1] + .6, 460, .3); s_sad(e["sca"], .2)
    for k in range(6): s_tick(e["sca"] + .5 + k * .09, .07)
    s_riser(e["land"] - .5, .48, .3); s_boom(e["land"], 1.0); s_thud(e["land"], .5); s_pop(e["land"] + .45, 520, .28); s_whoosh(e["dep"] - .05, .35, .5); s_coin(e["dep"] + .55, .2); s_lock(e["dep"] + .8)
    s_whoosh(c[3] + .05, .4, .7)
    for k in range(3): s_thud(c[3] + .2 + k * .22, .22)
    s_ok(e["ok"], .1); [s_pop(e["ok"] + k * .07, 480 + 80 * k, .18) for k in range(5)]; s_lock(e["pay"] - .12, .25); s_whoosh(e["pay"] + .05, .35, .5); s_coin(e["pay"] + .65, .24); s_tada(e["pay"] + .7, .12)
    for k in range(10): s_coin(c[4] + .1 + k * .06, .05)
    s_pop(e["ten"] + .05, 600, .2); s_whoosh(e["take"], .4, .5); s_coin(e["take"] + .48, .26); s_boom(e["take"] + .5, .55)
    s_whoosh(c[5] - .05, .4, .3); s_pop(c[5] + .3, 360, .25); s_pop(c[5] + .4, 480, .25); s_ng(e["no"], .22); s_boom(e["ans"], .8); s_tada(e["ans"] + .08, .16); s_glint(e["ans"] + .2, .08)
    s_sad(c[6] + .02, .12); s_boom(e["clr"], .6); s_boing(e["clr"] + .02, 400, .2); s_tada(e["wrk"], .12)
    for k in range(7): s_coin(e["wrk"] + .15 + k * .13, .07)
    s_whoosh(e["brk"], .6, .34)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, .1, 1), (e["stop"], e["stop"] + .45, 0), (e["sca"], e["land"], .3), (e["ans"] - .25, e["ans"], 0), (c[6], e["clr"], .25)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
