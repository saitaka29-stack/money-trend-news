"""売れた瞬間に切り刻まれた絵：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[一億五千万円]の絵が"]), (0, 1, 2, ["[売れた瞬間]"]), (0, 2, 3, ["[切り刻まれました]"]), (1, 0, 1, ["額縁の中に"]), (1, 1, 2, ["[シュレッダー]が", "隠してあったのです"]), (2, 0, 1, ["しかけたのは"]), (2, 1, 2, ["なんと"]), (2, 2, 3, ["絵を描いた[本人]"]),
    (3, 0, 1, ["ところが機械は", "[途中で止まり]"]), (3, 1, 2, ["絵は[半分だけ]", "残りました"]), (4, 0, 1, ["それでも買った人は"]), (4, 1, 2, ["[同じ値段]で", "引き取ります"]), (5, 0, 1, ["[三年後]"]), (5, 1, 2, ["その絵は"]), (5, 2, 3, ["[約29億円]で", "売れました"]),
    (6, 0, 1, ["人は"]), (6, 1, 2, ["物だけでなく"]), (6, 2, 3, ["そこにある[物語]にも"]), (6, 3, 4, ["[お金を払う]のです。"])],
   [(0, 0, 1, ["This painting"]), (0, 1, 2, ["sold for over", "a [million dollars]"]), (0, 2, 3, ["Then it", "[shredded itself]"]), (1, 0, 1, ["There was", "a [shredder]"]), (1, 1, 2, ["hidden [inside]", "the frame"]), (2, 0, 1, ["And the one", "who put it there?"]), (2, 1, 2, ["The [artist himself]"]),
    (3, 0, 1, ["But the machine", "[stopped halfway]"]), (3, 1, 2, ["leaving [half] the", "painting [hanging]"]), (4, 0, 1, ["The buyer", "[kept it] anyway"]), (4, 1, 2, ["at the [full price]"]), (5, 0, 1, ["[Three years] later"]), (5, 1, 2, ["it sold for"]), (5, 2, 3, ["[$25 million]"]), (6, 0, 1, ["People don't just", "pay for [things]"]), (6, 1, 2, ["They pay for", "[the story.]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 105), L("1億5千万円の絵が…", "$1.4M PAINTING..."), L(100, 96), k); text(im, (540, 245), L("[自分で粉々!?]", "[SHREDS ITSELF?!]"), L(150, 106), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; e, c = EV, EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["drop"]:
        title(im, t); shout(im, (195, 1225), L("ガガガガ", "BRRRRR"), L(105, 115), 1 + .07 * math.sin(t * 44), 10, "#C9D4FF", "#2B3266")
        if e["sold"] < t < e["drop"]: tag(im, (850, 1215), L("落札!", "SOLD!"), 86, q(e["sold"]), "#FF3B3B")
        if e["shr"] < t < e["drop"]: shout(im, (540, 700), L("えぇーーっ!?", "WHAAAT?!"), L(175, 200), q(e["shr"]) * w, 6)
    elif t < c[2]:
        if t < e["inn"]: tag(im, (540, 170), L("額縁の中を見ると…", "INSIDE THE FRAME..."), 84, q(c[1] + .05), "#8338EC")
        else: shout(im, (540, 175), L("シュレッダー!!", "A SHREDDER!!"), L(150, 180), q(e["inn"]) * w, 4); shout(im, (540, 1420), L("ギュイーン", "WHIRRRR"), 130, w, 6, "#C9D4FF", "#2B3266")
    elif t < c[3]:
        if t < e["him"]: shout(im, (540, 300), L("犯人は…?", "WHO DID IT?"), L(200, 190), q(c[2] + .1), 0, "#C9D4FF", "#2B3266")
        else: shout(im, (540, 260), L("画家本人!!", "THE ARTIST!!"), L(210, 200), q(e["him"]) * w, 6)
    elif t < c[4]:
        if t < e["stop"]: shout(im, (540, 175), L("ガガガガッ", "BRRRRRR"), L(170, 210), w, 5, "#C9D4FF", "#2B3266")
        else: shout(im, (540, 175), L("ピタッ…", "...CLUNK."), L(220, 220), q(e["stop"]), 0, "#3A86FF")
        if t > e["half"]: tag(im, (540, 1500), L("予定では全部切るはずだった", "PLAN: SHRED ALL OF IT"), L(66, 72), q(e["half"]), "#1A1420", YE)
    elif t < c[5]:
        b = at("b", t)
        if t < e["keep"]: bubble(im, (400, 330), L("こ、壊れた…", "It's... broken"), 78, q(c[4] + .08), (b[0], b[1] - 10))
        elif t < e["fullp"]: shout(im, (540, 270), L("買います!!", "I'LL TAKE IT!!"), L(210, 180), q(e["keep"]) * w, 5, "#1FBF5B")
        else: shout(im, (540, 270), L("値引きなし!!", "FULL PRICE!!"), L(162, 210), q(e["fullp"]) * w, 5, "#FF7A00")
    elif t < c[6]:
        a, b = at("a", t), at("b", t); tag(im, (a[0], a[1] - 75), L("1億5千万円", "$1.4M"), L(52, 70), q(c[5] + .1), "#6B6478")
        if t < e["up"]: tag(im, (540, 190), L("3年後…", "3 YEARS LATER..."), 100, q(c[5] + .05), "#8338EC")
        else:
            shout(im, (540, 160), L("約29億円!!", "$25 MILLION!!"), L(178, 165), q(e["up"] + .3) * w, 5)
            if t > e["up"] + .85: tag(im, (260, 1050), L("約18倍!", "ABOUT 18X!"), L(96, 80), q(e["up"] + .85), "#FF3B3B")
        note(im, L("※手数料込み。円は当時の為替での目安", "*Prices include fees. 2018 vs 2021, approx."))
    else:
        a, b = at("a", t), at("b", t); tag(im, (a[0], a[1] - 70), L("モノ", "THING"), 74, q(c[6] + .1), "#6B6478")
        if t > e["story"]: tag(im, (b[0], b[1] - 80), L("物語", "STORY"), 96, q(e["story"]) * w, "#FF3D7F")
        if t > e["win"]: shout(im, (540, 200), L("物語が値段になる!!", "STORIES SELL!!"), L(104, 180), q(e["win"]) * w, 4)
MUSIC = ([(62, 65, 69, 74), (58, 62, 65, 70), (60, 64, 67, 72), (57, 61, 64, 69)], [0, 1, 2, None, 3, 2, 1, None], 0)
def s_grind(t, d, g=.22):
    """シュレッダーの作動音"""
    n = int(d * R); a = np.arange(n) / R; z = np.convolve(rng.standard_normal(n), np.ones(6) / 6, "same"); add(sfx, t, (z * (.55 + .45 * np.sign(np.sin(2 * np.pi * 27 * a))) + .5 * np.sin(2 * np.pi * 118 * a) + .25 * np.sin(2 * np.pi * 236 * a)) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 900), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .9); s_grind(.12, e["shr"] - .1, .1); s_thud(e["sold"], 1); s_grind(e["shr"], c[1] - e["shr"], .2); s_boom(e["shr"], .9); s_glint(e["shr"] + .05, .05)
    s_whoosh(c[1] + .05, .45, .4); s_boom(e["inn"], .8); s_grind(e["inn"], c[2] - e["inn"], .12); s_sad(c[2] + .1, .12); s_riser(e["him"] - .45, .43, .3); s_boom(e["him"], 1); s_boing(e["him"] + .1, 300, .2); s_tada(e["him"] + .15, .12)
    s_grind(c[3], e["stop"] - c[3], .2); s_thud(e["stop"], 1); s_boing(e["stop"] + .15, 180, .25); s_ng(e["half"], .22); s_pop(c[4] + .08, 380, .25); s_boom(e["keep"], .6); s_ok(e["keep"] + .05, .2); [s_coin(e["fullp"] + k * .1, .14) for k in range(7)]; s_boom(e["fullp"], .5)
    s_glint(c[5] + .05, .1); s_pop(e["yr"], 460, .25); s_riser(e["up"], .85, .4); [s_tick(e["up"] + k * .06, .2) for k in range(14)]; s_boom(e["up"] + .85, 1); s_tada(e["up"] + .9, .2)
    s_pop(c[6] + .1, 420, .25); s_boom(e["story"], .5); [s_coin(e["story"] + k * .09, .13) for k in range(12)]; s_boom(e["win"], .9); s_tada(e["win"] + .08, .18); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .35, 0), (e["shr"] - .12, e["shr"] + .1, 0), (c[2], e["him"], .15), (e["stop"], c[4] + .3, .05), (e["up"] - .15, e["up"] + .85, .2), (e["win"] - .2, e["win"], 0))
