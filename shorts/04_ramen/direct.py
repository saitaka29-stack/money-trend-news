# 食品サンプル：英語を大きく・日本語を小さく。字幕・ラベル・効果音（common/overlay.py から読み込まれる）
CAP = []
Y0 = 1320
# (文, 開始割合, 終了割合, 英語, 日本語)
SUB = [(0, 0, .56, ["This ramen can cost", "[10x more] than a real one"], "このラーメン、本物の10倍することも"),
    (0, .56, 1.06, ["…and you", "[can't eat it]"], "でも、食べられません"),
    (1, 0, .5, ["It's a display", "in a shop window…"], "正体は、お店の前に飾る"), (1, .5, 1.09, ["It's [fake food]!"], "食品サンプル"),
    (2, 0, .42, ["Many are", "[made by hand]"], "多くは職人さんの手作り"), (2, .42, 1.06, ["Noodles, toppings,", "[one by one]"], "麺も具も、一つずつ作ります"),
    (3, 0, .38, ["So why pay", "[so much]"], "でも、なぜ偽物に"), (3, .38, 1.08, ["for something", "[fake]?"], "そこまでお金をかけるのか？"),
    (4, 0, .42, ["Can't read the menu?", "[No problem]"], "言葉がわからなくても"), (4, .42, 1.06, ["You see [exactly]", "what you'll get"], "何が出てくるか、ひと目でわかる"),
    (5, 0, .42, ["Real ramen", "[goes soggy fast]"], "本物はすぐのびるけど"), (5, .42, 1.06, ["The fake one sells", "[for years]"], "サンプルは何年もお客さんを呼び続ける"),
    (6, 0, .40, ["Don't explain it.", "[Show it.]"], "説明するより、見せる"), (6, .40, 1.14, ["And this ramen", "[never gets soggy]"], "だから今日も、のびません")]
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 2, None, 3, 1, None, 2, 3], 3)
def fit(s, size, w=900):
    n = font(size).getlength(s.replace("[", "").replace("]", "")); return int(size * min(1, w / n))
def draw(im, t):
    if t < S[0] + D[0] * .56:
        k = 1 + .025 * math.sin(t * 6)
        text(im, (540, 250), "Why is the", 92, k); text(im, (540, 390), "[FAKE one $100?]", 122, k); text(im, (540, 505), "偽物のほうが高い!?", 60, k)
    for i, a, b, en, ja in SUB:
        s, e = S[i] + D[i] * a, S[i] + D[i] * b
        if s <= t < e:
            z = min(fit(l, 88) for l in en); k = .85 + .15 * pop(t, s, .15); n = len(en); y = Y0 + (100 if n == 1 else 0)
            for j, l in enumerate(en): text(im, (540, y + j * 104), l, z, k)
            text(im, (540, y + n * 104 - 8), ja, fit(ja, 50), k)
    d = ImageDraw.Draw(im)
    if t < S[1] - .15 or t > EV["loop"]:
        d.text((540, 1610), "*Rough example. Prices vary. ※価格は目安です", font=font(30), fill=WH, anchor="mm", stroke_width=4, stroke_fill=DK)
    for a in (EV["tap0"], EV["tap1"]):
        for q in (0, .32):
            u = (t - a - q) / .28
            if 0 <= u < 1:
                x, y = anchor("clink", t)
                for j in range(8):
                    g = j * math.pi / 4; r1, r2 = 60 + 70 * u, 95 + 110 * u
                    d.line((x + r1 * math.cos(g), y + r1 * math.sin(g), x + r2 * math.cos(g), y + r2 * math.sin(g)), fill=YE, width=int(12 * (1 - u)) + 2)
        if a <= t < a + .8: text(im, (640, 330), "CLINK!", 130, pop(t, a, .15), YE)
    x, y = anchor("fake", t)
    if S[1] + D[1] * .5 < t < S[2] - .15: tag(im, (540, 420), "PLASTIC! 樹脂", 66, pop(t, S[1] + D[1] * .5), RE)
    if S[3] - .15 <= t < S[4] - .15:
        if t > EV["coin"][0]: x, y = anchor("c1", t); tag(im, (x, y - 110), "x1", 62, pop(t, EV["coin"][0]), GR)
        if t > EV["coin"][10]: x, y = anchor("c10", t); tag(im, (x, y - 80), "x10", 76, pop(t, EV["coin"][10]), RE)
    if S[4] - .15 <= t < S[5] - .15:
        if t < EV["smile"] - .1: x, y = anchor("man", t); text(im, (x + 10, y - 150 + 10 * math.sin(t * 8)), "???", 130, 1, WH)
        else: x, y = anchor("win", t); tag(im, (x, y - 260), "THIS ONE! これ!", 54, pop(t, EV["smile"]), RE)
    if S[5] - .15 <= t < S[6] - .15:
        if t < EV["years"]: x, y = anchor("real", t); t > EV["sog"] + .3 and tag(im, (x, y - 300), "10 min later", 48, pop(t, EV["sog"] + .3), "#3A6FD8")
        elif t > EV["years"] + .3: text(im, (540, 400), "[Years later…]", 104, pop(t, EV["years"] + .3)); text(im, (540, 500), "何年たっても", 54)
def s_clink(t, g=.3): add(sfx, t, tone(2350, .35, .05, ((1, 1), (1.52, .6), (2.8, .4))) + .5 * noise(.35, .006), g)
def sound():
    s_pop(.12, 500, .25)
    for a in (EV["tap0"], EV["tap1"]): s_whoosh(a - .5, .3, .4); s_clink(a); s_clink(a + .32, .24)
    for i in range(1, 7): s_whoosh(S[i] - .35, .4, .4)
    s_whoosh(EV["loop"] - .2, .4, .4); s_tada(S[1] + D[1] * .5)
    for k, u in enumerate(EV["drop"]): s_pop(u, 360 + k * 60, .32)
    s_ok(EV["drop"][5] + .3)
    for k, u in enumerate(EV["coin"]): add(sfx, u, tone(1500 + k * 70, .3, .06, BELL), .13)
    s_ng(S[4] + .5, .22); s_ok(EV["smile"]); s_pop(EV["smile"] + .1, 520); s_pop(EV["smile"] + .6, 600)
    s_ng(EV["sog"] + .5, .25)
    for k in range(6): s_tick(EV["years"] + k * .15, .25)
    s_tada(EV["years"] + 1.0); s_ok(S[6] + .4)
