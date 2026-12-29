"""テレビの箱：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 2, ["この箱、[テレビ]に", "見えますが、"]), (0, 2, 3, ["中身は[自転車]です。"]), (1, 0, 1, ["[オランダ]の自転車会社は、"]), (1, 1, 2, ["運ぶ途中で[壊れる]ことに"]), (1, 2, 3, ["悩んでいました。"]),
    (2, 0, 1, ["[配送会社]を変えても、"]), (2, 1, 2, ["ほとんど[効果なし]。"]), (3, 0, 1, ["そこで箱に、"]), (3, 1, 2, ["大きな[薄型テレビ]の絵を"]), (3, 2, 3, ["[印刷]したんです。"]),
    (4, 0, 1, ["すると、"]), (4, 1, 2, ["配送中の[破損]が"]), (4, 2, 3, ["[7割から8割]も", "減ったそうです。"]), (5, 0, 1, ["「丁寧に運んで」と", "[頼む]より、"]), (5, 1, 2, ["丁寧に運びたくなる", "[見た目]に変えた。"]),
    (6, 0, 1, ["[人を動かす]のは、"]), (6, 1, 2, ["お願いよりも、"]), (6, 2, 3, ["[見え方]です。"])]
else: _c = [(0, 0, 1, ["This box looks", "like a [TV.]"]), (0, 1, 2, ["But there's", "a [bike] inside."]), (1, 0, 1, ["A [Dutch bike company]", "had a problem."]), (1, 1, 2, ["Its bikes kept", "[breaking] in shipping."]),
    (2, 0, .62, ["Switching", "delivery companies"]), (2, .62, 1, ["[barely helped.]"]), (3, 0, .36, ["So they printed"]), (3, .36, 1, ["a big [flat screen TV]", "on the box."]), (4, 0, .4, ["And shipping [damage]"]), (4, .4, .78, ["dropped by", "[70 to 80 percent,]"]), (4, .78, 1, ["the company says."]),
    (5, 0, 1, ["They didn't [ask]", "people to be careful."]), (5, 1, 1.5, ["They made the box"]), (5, 1.5, 2, ["[look worth]", "being careful with."]), (6, 0, .5, ["To change", "[what people do,]"]), (6, .5, 1, ["change", "[what they see.]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 175), "箱はテレビなのに…", 104, k); text(im, (540, 330), "[中身が違う!?]", 150, k)
    else: text(im, (540, 175), "IT'S A TV BOX...", 116, k); text(im, (540, 325), "[BUT NO TV?!]", 142, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if t < EV["burst"]:
            title(im, t)
            if t > EV["poke"]: shout(im, (840, 720), L("ニョキッ", "POP!"), L(120, 170), q(EV["poke"]) * w, -10, "#FFFFFF", "#FF3B3B")
        else: shout(im, (540, 270), L("自転車!?", "A BIKE?!"), L(230, 230), q(EV["burst"]) * w, 5); shout(im, (250, 1330), L("バリッ!!", "RIIIP!!"), L(140, 150), q(EV["burst"]) * w, 12, "#FFE03A") if t < EV["burst"] + .9 else None
    elif t < c[2]:
        u = ((t - c[1]) / EV["th"]) % 1; h = at("hit", t)
        if u > .74 or (u < .18 and t > c[1] + .5): shout(im, (h[0] - 60, max(190, h[1] - 90)), L("ドサッ!", "THUD!"), 150, w, -8)
        elif .3 < u < .7: shout(im, (330, 230), L("ポイッ", "TOSS!"), 150, w, 8, "#FFE03A")
        if t > EV["b1"] + .2 and at("bk", t): shout(im, (770, 1100), L("ボロボロ…", "BROKEN..."), L(125, 130), q(EV["b1"] + .2), 4, "#5AA9FF"); bubble(im, (250, 1080), L("またか…", "Not again!"), 58, q(EV["b1"] + .55), (at("ow", t)[0], at("ow", t)[1] - 10))
    elif t < c[3]:
        if t < EV["b2"] - .3: tag(im, (540, 250), L("配送会社を変更!", "NEW DELIVERY COMPANY!"), L(96, 72), q(c[2] + .1), "#23A65A"); bubble(im, (330, 640), L("お任せください!", "Leave it to me!"), 60, q(c[2] + .55), at("g", t))
        elif t >= EV["b2"]: shout(im, (540, 300), L("効果なし…", "NO CHANGE..."), L(205, 170), q(EV["b2"]) * w, 5, "#5AA9FF"); shout(im, (800, at("hit", t)[1] - 40), L("ドサッ!", "THUD!"), 130, q(EV["b2"] + .2) * w, -8)
    elif t < c[4]:
        if t < EV["st0"]: bubble(im, (420, 330), L("ひらめいた!", "I've got it!"), 80, q(c[3] + .15), (at("ow", t)[0], at("ow", t)[1] - 150), True)
        elif t < EV["open"]: shout(im, (540, 250), L("ドンッ!!", "STAMP!!"), 230, q(EV["st0"] + .26) * w, 6)
        else: shout(im, (540, 270), L("テレビの箱!!", "TV BOX!!"), L(180, 230), q(EV["open"] + .15) * w, 5)
    elif t < c[5]:
        up = t < EV["b4"]; a, tv = at("a", t), at("tv", t)
        shout(im, (540, 230 if up else 175), L("そぉ〜っと…", "CAREFUL..."), L(170, 170) if up else 125, q(c[4] + .1), 4, "#2F7BE8")
        if up and t > c[4] + .45: bubble(im, (640, 560), L("これ、高いやつ!", "This looks pricey!"), 62, q(c[4] + .45), (a[0] + 40, a[1]))
        if t > EV["drop"]: shout(im, (540, 1045), L("破損 -70〜80%", "-70 TO 80% DAMAGE"), L(135, 118), q(EV["drop"]) * w, 3)
        elif t > EV["b4"] + .2: tag(im, (540, 1045), L("10箱中の破損", "BROKEN BOXES"), 66, q(EV["b4"] + .2), "#E8303A")
        if t > EV["b4"] + .2: text(im, (540, 1862), L("※同社の発表。絵は7割減のイメージ", "*Company claim. Illustration: 70% drop"), 40)
    elif t < c[6]:
        shout(im, (790, 170) if t > EV["b5"] else (540, 300), L("お願い", "ASKING"), 140 if t > EV["b5"] else 210, q(c[5] + .08), 6, "#8893A8"); h = at("hit", t); u = ((t - c[5] + .1) / EV["th"]) % 1
        if u > .74 and h and t < EV["b5"]: shout(im, (h[0] - 40, h[1] - 60), L("ポイッ!", "THUD!"), 130, w, -8)
        if t > EV["b5"] + .2 and at("tv", t): shout(im, (240, 1000), L("見た目", "THE LOOK"), L(150, 118), q(EV["b5"] + .2) * w, 6); bubble(im, (800, 1015), L("大事に運びます!", "Handle with love!"), 50, q(EV["b5"] + .6), (at("g", t)[0] + 40, at("g", t)[1]))
    elif t < EV["brk"]:
        if t < EV["h6"]: text(im, (540, 270), L("[人を動かす]には?", "[HOW TO MOVE PEOPLE]"), L(118, 84), q(c[6] + .05))
        else: shout(im, (540, 270), L("見え方!!", "CHANGE THE VIEW!!"), L(250, 145), q(EV["h6"]) * w, 5)
    else: title(im, t)

MUSIC = ([(60, 64, 67, 71), (62, 65, 69, 72), (57, 60, 64, 67), (55, 59, 62, 67)], [0, None, 2, 1, 3, None, 2, 1], 2)
def s_box(t, g=.4): s_thud(t, g); add(sfx, t, noise(.25, .05, 5), g * .7)
def s_rip(t, g=.35): n = int(.35 * R); x = rng.standard_normal(n) * (np.sin(np.arange(n) / R * 2 * np.pi * 70) > -.2) * env(n, .14); add(sfx, t, np.diff(x, prepend=0), g)
def s_tip(t, g=.13): add(sfx, t, tone(880, .12, .03, MAR), g)
def throws(a, b, t0, g=1):
    k = 0
    while t0 + k * EV["th"] < b:
        s = t0 + k * EV["th"]; k += 1
        if a <= s + .3 * EV["th"] < b: s_whoosh(s + .28 * EV["th"], .35 * g, .4)
        if a <= s + .75 * EV["th"] < b: s_box(s + .75 * EV["th"], .5 * g)
def sound():
    c, e = EV["cut"], EV
    s_boom(0, .6); s_boing(e["poke"], 420, .28); [s_box(e["poke"] + .35 * k, .16) for k in range(1, int((e["burst"] - e["poke"]) / .35) + 1)]
    s_rip(e["burst"]); s_boom(e["burst"], .85); s_ring(e["burst"] + .25, .16, .05); s_ring(e["burst"] + .46, .2, .05); s_boing(e["burst"] + .8, 260, .2)
    throws(c[1], e["b1"], c[1]); throws(e["b1"], c[2] - .1, c[1], .35); s_sad(e["b1"] + .2, .2); s_whoosh(c[1] - .05, .3, .3)
    s_whoosh(c[2] + .05, .4, .5); s_pop(c[2] + .55, 520, .3); s_box(e["b2"] + .12, .7); s_sad(e["b2"] + .35, .24)
    s_glint(c[3] + .15, .1); s_pop(c[3] + .15, 620, .3); s_whoosh(e["st0"], .5, .3); s_boom(e["st0"] + .28, .95); s_whoosh(e["open"], .4, .35); s_tada(e["open"] + .15, .18)
    k = c[4] + .15
    while k < e["b4"]: s_tip(k); s_tip(k + .17, .09); k += .42
    s_whoosh(e["b4"], .4, .3); s_riser(e["drop"] - .45, .42, .32); [s_ok(e["drop"] + i * .06, .07) for i in range(8)]; s_boom(e["drop"], .6)
    throws(c[5], e["b5"], c[5] - .1); s_thud(e["b5"], .45); s_glint(e["b5"] + .2, .1); [s_tip(e["b5"] + .35 + .2 * k, .09) for k in range(int((c[6] - e["b5"] - .4) / .2))]
    s_pop(c[6] + .05, 480, .3); s_boom(e["h6"], .7); s_tada(e["h6"] + .08, .18); s_whoosh(e["brk"], .6, .3); s_box(e["brk"] + .2, .4)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((e["burst"] - .25, e["burst"], 0), (e["b2"] - .1, c[3], .25), (e["st0"], e["open"], 0), (c[4], e["b4"], .4), (e["drop"] - .12, e["drop"], 0), (e["h6"] - .25, e["h6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
