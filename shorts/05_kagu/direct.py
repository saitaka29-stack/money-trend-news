"""組み立て家具：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())     # 吹き出し・描き文字・音の部品
if JA: _c = [(0, 0, 1, ["自分で[組み立てた家具]"]), (0, 1, 2, ["なぜか[特別]に", "見えませんか？"]), (1, 0, .46, ["少し[ガタガタ]でも"]), (1, .46, 1, ["なんだか", "[手放せない]"]),
    (2, 0, 1, ["ある実験で、"]), (2, 1, 2, ["箱を[自分で組み立てた人]と"]), (2, 2, 2.5, ["[完成品を渡された人]を"]), (2, 2.5, 3, ["比べました"]),
    (3, 0, 1, ["すると、"]), (3, 1, 2, ["[組み立てた人]のほうが"]), (3, 2, 3, ["[63%も高い]値段を", "つけたんです"]), (4, 0, 1, ["[手間]をかけると、"]), (4, 1, 2, ["[自分の物]という"]), (4, 2, 3, ["気持ちが[強く]なる"]),
    (5, 0, .15, ["だから、"]), (5, .15, .6, ["お客さんに", "[少し参加]してもらう"]), (5, .6, 1, ["商品は[強い]"]), (6, 0, 1, ["[愛着]は、"]), (6, 1, 2, ["[手間]から生まれる。"])]
else: _c = [(0, 0, .55, ["Why does furniture", "[you built yourself]"]), (0, .55, 1, ["feel so [special?]"]), (1, 0, .52, ["Even if it's", "a little [wobbly],"]), (1, .52, 1, ["you [can't let it go]"]),
    (2, 0, .45, ["In one experiment,"]), (2, .45, 1, ["some people", "[built a box]"]), (2, 1, 2, ["Others got one", "[already built]"]), (3, 0, .6, ["The [builders]", "were willing to pay"]), (3, .6, 1, ["[63% more]"]),
    (4, 0, .5, ["Because [effort]"]), (4, .5, 1, ["makes it feel", "[like yours]"]), (5, 0, .42, ["So smart businesses"]), (5, .42, 1, ["let customers do", "[a little of the work]"]), (6, 0, .42, ["People love"]), (6, .42, 1, ["what they", "[help create]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 175), "自分で作った家具は", 100, k); text(im, (540, 325), "[なぜ特別!?]", 160, k)
    else: text(im, (540, 175), "WHY DO WE LOVE", 108, k); text(im, (540, 320), "[WHAT WE BUILD?]", 116, k)
def hits(t0, t1):
    """金づちが当たる時刻"""
    n = 0
    while t0 + n / EV["hw"] < t1: yield n, t0 + n / EV["hw"]; n += 1
def ton(im, t, t0, xy, size=110):
    n = int(max(0, t - t0) * EV["hw"]); u = (max(0, t - t0) * EV["hw"]) % 1
    if t > t0 and u < .7: shout(im, (xy[0] + (90 if n % 2 else -10), xy[1] - 60), (L("トン!", "TAP!"), L("カン!", "BANG!"))[n % 2], size, 1.15 - .3 * u, 10 if n % 2 else -8, "#FFE03A" if n % 2 else "#FF3B3B")
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if t > EV["asm"]:
            shout(im, (250, 640), L("ガシーン!!", "CLUNK!!"), L(96, 140), q(EV["asm"]) * w, 10)
            if t > EV["asm"] + .75: tag(im, (650, 1330), L("わたしの宝物", "PRICELESS"), 72, q(EV["asm"] + .75), "#FF3D7F")
        title(im, t)
    elif t < c[2]:
        x = 14 * math.sin(t * 60)
        if t < EV["b1"]: shout(im, (300 + x, 260), L("ガタ", "WOBBLE"), L(190, 150), q(c[1] + .05), 10); shout(im, (790 - x, 400), L("ガタ", "WOBBLE"), L(190, 150), q(c[1] + .25), -8)
        elif t > EV["b1"] + .2: bubble(im, (330, 1035), L("ずっと一緒!", "Mine forever!"), 60, q(EV["b1"] + .2), (at("hug", t) or (430, 1180)))
    elif t < c[3]:
        h = at("hit", t); ton(im, t, EV["ham2"], (h[0], h[1] - 60)); 
        if t < EV["b2"]: text(im, (540, 200), L("[実験]スタート!", "[EXPERIMENT]"), L(130, 130), q(c[2] + .05))
        tag(im, (h[0] - 10, at("me", t)[1] + 585) if t < EV["b2"] else (240, 120), L("自分で組み立て", "BUILT IT"), 58, q(c[2] + .45), "#FF7A00")
        if t > EV["b2"] + .2 and at("bx", t): tag(im, (800, 1105), L("完成品", "READY-MADE"), 58, q(EV["b2"] + .2), "#3A6FD8"); bubble(im, (330, 1160), L("どうも", "Oh, thanks."), 52, q(EV["b2"] + .6), (at("fr", t)[0], at("fr", t)[1]))
    elif t < c[4]:
        text(im, (540, 190), L("[いくら]で買う?", "HOW MUCH?"), L(120, 124)) if t < EV["r63"] else shout(im, (430, 300), "+63%", L(262, 330), q(EV["r63"]) * w, 7)
        a, b = at("b1", t), at("b2", t)
        tag(im, (a[0], a[1] + 175), L("完成品", "READY-MADE"), 50, q(c[3] + .1), "#6B7890"); tag(im, (b[0], b[1] + 175), L("自分で組み立て", "BUILT IT"), 50, q(c[3] + .2), "#FF3B3B")
        text(im, (540, 1838), L("※箱を使った海外の実験（2012年）", "*Storage box study (2012)"), 40)
    elif t < c[5]:
        h = at("hit", t); ton(im, t, EV["ham4"], (h[0] + 40, h[1] - 40), 100); tt = _t(4, 1) + S[4] if JA else S[4] + D[4] * .5
        if t > tt: shout(im, (540, 185), L("自分の物!!", "IT'S MINE!!"), L(165, 190), q(tt) * w, 5)
    elif t < c[6]:
        if t < EV["b5"]: bubble(im, (700, 500), L("最後はどうぞ!", "Your turn!"), 66, q(c[5] + .15), (at("gv", t)[0] + 70, at("gv", t)[1] + 90)) if t > c[5] + .15 else None
        elif t > EV["b5"] + .45: shout(im, (540, 270), L("完成!!", "DONE!!"), 250, q(EV["b5"] + .45) * w, 6, "#1FBF5B"); bubble(im, (770, 620), L("わたしが作った!", "I made it!"), 58, q(EV["b5"] + .8), (at("buy", t)[0], at("buy", t)[1] - 10), True)
    elif t < EV["brk"]:
        if t < EV["h6"]: shout(im, (540, 280), L("愛着", "LOVE"), 270, q(c[6] + .08) * w, 6, "#FF3D7F")
        else: shout(im, (540, 280), L("手間=愛着!", "EFFORT = LOVE!"), L(185, 175), q(EV["h6"]) * w, 5)
    else:
        title(im, t)

# ---------- 音：トンカンがそのままリズムになる ----------
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, 3, None, 1, 3, None, 2], 0)
def s_wood(t, f=520, g=.4): add(sfx, t, tone(f, .16, .035, ((1, 1), (2.4, .5), (4.1, .25))) + .5 * noise(.16, .012, 2), g)
def s_nail(t, g=.13): add(sfx, t, tone(1650, .3, .07, ((1, 1), (1.51, .6), (2.7, .35))), g); s_wood(t, 380, g * 1.6)
def sound():
    c, e = EV["cut"], EV
    for k in range(5): s_wood(.12 + k * .1, 330 + 70 * k, .16)
    s_boom(e["asm"], .75); s_nail(e["asm"], .12); s_tada(e["asm"] + .1, .07); s_pop(e["asm"] + .75, 520, .3)
    for k in range(int((e["b1"] - c[1]) / .11)): s_wood(c[1] + .05 + k * .11, 240 if k % 2 else 300, .24)
    s_thud(e["b1"], .45); s_boing(e["b1"] + .2, 420, .2); s_whoosh(c[2] - .08, .4, .3)
    for n, t in hits(e["ham2"], c[3] - .1): (s_nail if n % 2 else s_wood)(t, **(dict(g=.10 if t < e["b2"] else .05) if n % 2 else dict(g=.3 if t < e["b2"] else .14)))
    s_thud(e["b2"], .5); s_whoosh(e["b2"] + .15, .35, .4); s_pop(e["b2"] + .55, 380, .3); s_boing(e["b2"] + .6, 200, .14)
    s_whoosh(c[3] - .05, .5, .3); s_riser(e["g3"], .5, .25); s_riser(e["r63"] - .3, .28, .4); s_boom(e["r63"], .9); s_coin(e["r63"] + .12); s_coin(e["r63"] + .3, .15); s_tada(e["r63"] + .42, .12)
    for n, t in hits(e["ham4"], c[5] - .1): (s_nail if n % 2 else s_wood)(t, **(dict(g=.10) if n % 2 else dict(g=.28))); s_pop(t, 260 + 38 * n, .2)
    s_whoosh(c[5] - .05, .5, .3); s_pop(c[5] + .15, 520, .3); s_whoosh(e["b5"], .35, .45); s_boing(e["b5"] + .45, 340, .3); s_tada(e["b5"] + .5, .18); s_glint(e["b5"] + .7, .07)
    s_tada(c[6] + .08, .12); s_boom(e["h6"], .7); s_glint(e["h6"] + .1, .08); s_whoosh(e["brk"], .7, .36)
    for k in range(4): s_wood(e["brk"] + k * .07, 600 - 90 * k, .22)
def gate(tt):
    """BGMを止めて、声と金づちの音を立たせる"""
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["asm"] + .2, 0), (c[1], e["b1"], .35), (e["r63"] - .32, e["r63"], 0), (e["b5"] - .05, e["b5"] + .45, .15), (e["h6"] - .3, e["h6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
