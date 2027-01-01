"""チェスロボット：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["[人間に勝つ]", "チェスロボット"]), (0, 1, 2, ["なんと、", "[250年前]の機械です"]), (1, 0, 1, ["扉を開けても"]), (1, 1, 2, ["見えるのは", "[歯車だけ]"]), (2, 0, 1, ["なのに[強い]"]), (2, 1, 2, ["あの[ナポレオン]まで", "[負けました]"]),
    (3, 0, 1, ["「[機械が考えている！]」"]), (3, 1, 2, ["と、ヨーロッパは", "[大さわぎ]"]), (4, 0, .5, ["ところが[正体]は"]), (4, .5, 1, ["[箱の中]に隠れた"]), (4, 1, 2, ["[チェスの達人]"]), (5, 0, .36, ["扉が開くたびに"]), (5, .36, .66, ["[すべる椅子]で"]), (5, .66, 1, ["[逃げていた]んです"]),
    (6, 0, 1, ["すごい商品ほど"]), (6, 1, 2, ["[箱の中]を確かめる"]), (6, 2, 2.45, ["それが、"]), (6, 2.45, 3, ["[だまされない人]の", "習慣です。"])]
else: _c = [(0, 0, .5, ["A robot that"]), (0, .5, 1, ["[beats humans]", "at chess"]), (0, 1, 2, ["Built [250 years ago]"]), (1, 0, 1, ["Open the doors,"]), (1, 1, 2, ["and all you see", "is [gears]"]), (2, 0, 1, ["Yet it was [brilliant]"]), (2, 1, 2, ["It even beat", "[Napoleon]"]),
    (3, 0, 1, ["\"A [thinking] machine!\""]), (3, 1, 2, ["Europe [went wild]"]), (4, 0, 1, ["The [truth?]"]), (4, 1, 1.55, ["A [chess master]"]), (4, 1.55, 2, ["was hiding", "[inside the box]"]), (5, 0, .5, ["Every time", "a door opened,"]), (5, .5, 1, ["he [slid away]", "on a moving seat"]),
    (6, 0, 1, ["The more [amazing]", "the product,"]), (6, 1, 2, ["the harder you should", "[look inside]"]), (6, 2, 3, ["That's how you", "[don't get fooled.]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 170), "ナポレオンに勝った", 104, k); text(im, (540, 325), "[250年前のAI!?]", 138, k)
    else: text(im, (540, 170), "IT BEAT NAPOLEON", 100, k); text(im, (540, 310), "[A 250-YEAR-OLD AI?!]", 90, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > e["land"]: shout(im, (235, 1390) if t > 1.2 else (300, 1390), L("ドンッ!!", "BAM!!"), L(150, 180), q(e["land"]) * w if t < 1.5 else 0, 12)
        y = S[0] + P[0][1][0] + .15
        if t > y: tag(im, (540, 1400), L("1770年に公開", "Shown in 1770"), 84, q(y), "#FF7A00")
        elif t > e["land"] + .35: bubble(im, (760, 800), L("つ、強い!", "It's good!"), 62, q(e["land"] + .35), at("nap", t), True)
    elif t < c[2]:
        text(im, (540, 185), L("中を見せます", "LOOK INSIDE"), 108, q(c[1] + .1)) if t < e["open"] else text(im, (540, 185), L("[歯車だけ!]", "[JUST GEARS!]"), 138, q(e["open"] + .2))
        if e["open"] < t < e["open"] + .8: shout(im, (540, 420), L("パカッ!", "CLACK!"), 170, q(e["open"]) * w, 8)
        if t > e["open"] + .9: bubble(im, (540, 1330), L("人はいないな…", "No one in there..."), 62, q(e["open"] + .9), (540, 1450))
    elif t < c[3]:
        if t < e["lose"]: shout(im, (540, 380), L("カカカカッ!", "TAP TAP TAP!"), 165, q(c[2] + .05) * w, 7, "#2F6BFF")
        else:
            shout(im, (820, 190), L("勝ち!", "WIN!"), 150, q(e["lose"]) * w, -8, "#FF3B3B"); shout(im, (270, 1120), L("ガーン…", "NOOO..."), 130, q(e["lose"] + .2), 8, "#C9D4FF", "#2B3266")
    elif t < c[4]:
        bubble(im, (540, 190), L("機械が考えてる!?", "It's THINKING?!"), L(84, 84), q(c[3] + .1) * (1 + .03 * math.sin(t * 20)), None, True)
        if t > e["wild"] + .2: shout(im, (540, 1040), L("ザワザワ!", "WOOOW!"), 150, q(e["wild"] + .2) * w, 5)
    elif t < c[5]:
        if t > e["rev"]:
            m = at("ma", t)
            if t < e["mas"]: shout(im, (540, 330), L("ギクッ!!", "GULP!!"), 250, q(e["rev"]) * w, 7)
            else: shout(im, (540, 330), L("中に人!!", "A HUMAN!!"), L(250, 220), q(e["mas"]) * w, 5)
            if t > e["mas"] + .15: tag(im, (m[0], 1420), L("チェスの達人", "CHESS MASTER"), 64, q(e["mas"] + .15), "#FF7A00")
        else: text(im, (540, 230), L("その[正体]は…", "THE [TRUTH]..."), 120, q(c[4] + .1))
    elif t < c[6]:
        n = int((t - e["sl"]) / e["sp"]); f = (t - e["sl"]) / e["sp"] - n
        shout(im, (540, 220), L("シャーッ!", "SWOOSH!"), 200, q(c[5] + .05) * w if f < .6 else 0, 8 if n % 2 else -8, "#2F6BFF")
        m = at("md", t); d = -1 if n % 2 else 1
        if f < .42 and m:
            g = ImageDraw.Draw(im)
            for k in range(4): y = m[1] - 130 + k * 75; x = m[0] - d * 120; g.line((x, y, x - d * (150 + 50 * (k % 2)), y), fill=BLK, width=18); g.line((x, y, x - d * (150 + 50 * (k % 2)), y), fill=WH, width=8)
        if f > .5: bubble(im, (540, 1480), L("バレてない…!", "They can't see me!"), 58, 1, (m[0], m[1] + 90))
        text(im, (540, 1850), L("※見た目はイメージです", "*Robot design is illustrative"), 38)
    elif t < e["drop"] - .2:
        if t < e["popn"]:
            shout(im, (720, 850), L("キラーン!", "SHINY!"), 120, q(c[6] + .15) * w, 8, "#FFE03A", "#FFFFFF"); text(im, (540, 220), L("[すごい商品]", "[AMAZING PRODUCT]"), L(140, 96), q(c[6] + .1))
        elif t < e["msg"]: bubble(im, (400, 560), L("バ、バレた!", "Busted!"), 84, q(e["popn"] + .1), (at("m2", t)[0] - 70, at("m2", t)[1] + 20), True); shout(im, (540, 250), L("ポンッ!!", "POP!!"), 210, q(e["popn"]) * w, 7)
        else: text(im, (540, 200), L("[箱の中]を", "ALWAYS"), 130, q(e["msg"])); shout(im, (540, 410), L("確かめろ!!", "LOOK INSIDE!!"), L(200, 170), q(e["msg"] + .15) * w, 5)
    else: title(im, t)
MUSIC = ([(62, 65, 69, 74), (58, 62, 65, 70), (60, 64, 67, 72), (57, 61, 64, 69)], [0, 2, 1, 3, None, 2, 3, 1], 0)
def sound():
    c = EV["cut"]; e = EV; s_boom(e["land"] - .03, .75); s_boing(e["land"] + .1, 330, .3); s_pop(e["land"] + .35, 500, .25); s_glint(S[0] + P[0][1][0], .1)
    s_whoosh(c[1] - .1, .4, .35); s_thud(e["open"], .5); s_ok(e["open"] + .15); [s_tick(e["open"] + .2 + k * .09, .22) for k in range(18)]; s_pop(e["open"] + .9, 360, .2)
    s_whoosh(c[2] - .05, .5, .3); [s_tick(c[2] + .1 + k * .1, .45) for k in range(int((e["lose"] - c[2]) / .1))]; s_boom(e["lose"], .6); s_thud(e["lose"] + .42, .8); s_sad(e["lose"] + .5)
    s_tada(c[3] + .05, .13); s_whoosh(e["wild"], .4, .3); [s_boing(e["wild"] + .15 + k * .14, 300 + 45 * k, .2) for k in range(6)]
    s_thud(c[4], .5); s_riser(e["rev"] - .5, .48, .25); s_boom(e["rev"], 1.0); s_ng(e["rev"] + .15, .3); s_tada(e["mas"], .12)
    k = 0
    while e["sl"] + k * e["sp"] < c[6] - .2: u = e["sl"] + k * e["sp"]; s_whoosh(u, .65, .3); s_thud(u + .24, .35); s_pop(u + .1, 300 + 60 * (k % 2), .2); k += 1
    s_glint(c[6] + .15); s_riser(e["popn"] - .35, .33, .2); s_pop(e["popn"], 300, .5); s_boom(e["popn"], .6); s_boing(e["popn"] + .12, 280, .35); s_boom(e["msg"] + .15, .5); s_ok(e["msg"] + .2); s_whoosh(e["drop"] - .25, .6, .4)
def gate(tt):
    """BGMを止めて言葉を立たせる場所"""
    e = EV; g = np.ones_like(tt)
    for a, b, v in ((0, S[0] + .6, .0), (e["lose"] - .05, e["lose"] + .5, .0), (e["cut"][4], e["rev"] + .25, .0), (e["popn"] - .4, e["popn"] + .05, .0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
