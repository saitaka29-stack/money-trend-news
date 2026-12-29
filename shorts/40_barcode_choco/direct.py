"""チョコを大きくしたバーコード：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["あの、小さな", "[四角いチョコ]"]), (0, 2, 3, ["[大きくした犯人]は"]), (0, 3, 4, ["[バーコード]でした"]), (1, 0, 1, ["[1979年]"]), (1, 1, 2, ["チョコは今より", "[ひとまわり小さく]"]), (1, 2, 3, ["[1個10円]でした"]), (2, 0, 1, ["ところが"]), (2, 1, 2, ["コンビニで"]), (2, 2, 2.5, ["[1個ずつ売る]には"]), (2, 2.5, 3, ["[バーコード]が必要です"]),
    (3, 0, 1, ["でも"]), (3, 1, 2, ["[小さな体]には"]), (3, 2, 3, ["どうしても", "[入りきりません]"]), (4, 0, 1, ["そこで[1993年]"]), (4, 1, 2, ["[3センチ角]に", "大きくして"]), (4, 2, 3, ["値段は[20円]に", "なりました"]), (5, 0, 1, ["すると"]), (5, 1, 2, ["コンビニという", "[新しい売り場]が増え"]), (5, 2, 3, ["[売上]も広がりました"]), (6, 0, 1, ["売れる商品は"]), (6, 1, 2, ["[売り場に合わせて]"]), (6, 2, 3, ["[形を変える]んです。"])],
   [(0, 0, 1, ["This [tiny chocolate]", "got bigger"]), (0, 1, 2, ["and a [barcode]", "did it"]), (1, 0, 1, ["In [1979]"]), (1, 1, 2, ["this Japanese candy", "was [smaller]"]), (1, 2, 3, ["and cost just [10 yen]"]), (2, 0, .55, ["But to sell them", "[one by one]"]), (2, .55, 1, ["in convenience stores"]), (2, 1, 2, ["each piece needed", "a [barcode]"]),
    (3, 0, 1, ["And on that", "[tiny body]"]), (3, 1, 2, ["the barcode", "just [didn't fit]"]), (4, 0, 1, ["So in [1993]"]), (4, 1, 2, ["they made it", "[3 centimeters] wide"]), (4, 2, 3, ["and priced it", "at [20 yen]"]), (5, 0, 1, ["That opened a whole", "[new place to sell]"]), (5, 1, 2, ["and [sales grew]"]), (6, 0, 1, ["Great products", "[change their shape]"]), (6, 1, 2, ["to fit [where", "they are sold.]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), L("チョコが巨大化!?", "WHO MADE IT"), L(120, 128), k); text(im, (540, 335), L("[犯人は誰だ!?]", "[BIGGER?!]"), L(142, 172), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= EV["drop"]:
        if EV["cul"] < t < EV["rev"]: shout(im, (540, 250), L("犯人は…!?", "THE CULPRIT...?"), L(180, 150), q(EV["cul"]), -4, "#FFE03A", "#2B1F4F")
        elif EV["rev"] <= t < c[1]: shout(im, (540, 250), L("バーコード!?", "A BARCODE?!"), L(160, 180), q(EV["rev"]) * w, 5)
        else: title(im, t)
        if EV["big"] < t < EV["cul"] - .1: shout(im, (300, 620), L("ドンッ!!", "BOOM!!"), L(190, 200), q(EV["big"]) * w, 9)
    elif t < c[2]:
        tag(im, (540, 130), L("1979年", "JAPAN, 1979"), L(120, 100), q(c[1] + .05), "#8A5A34"); b = at("c", t); bubble(im, (b[0], b[1] - 120), L("小さいでしょ?", "I'm tiny!"), L(58, 66), q(c[1] + .5), (b[0], b[1] + 10))
        if t > EV["yen"]: y = at("y", t); tag(im, (y[0] - 40, 400), L("10円!", "10 YEN!"), 110, q(EV["yen"]) * w, "#E0263C")
    elif t < c[3]:
        if t > EV["bz"]: shout(im, (540, 230), L("ブブーッ!!", "BZZZT!!"), L(180, 220), q(EV["bz"]) * w, 5); r = at("r", t); bubble(im, (r[0] - 60, 560), L("バーコードは?", "Where's your barcode?"), L(68, 58), q(EV["bz"] + .25), (r[0], r[1] + 10), True)
        else: tag(im, (540, 140), L("コンビニのレジ", "CONVENIENCE STORE"), L(90, 78), q(c[2] + .05), "#1F9D5B")
    elif t < c[4]:
        if t > EV["ovr"]:
            shout(im, (540, 260), L("はみ出たーっ!!", "TOO WIDE!!"), L(136, 190), q(EV["ovr"]) * w, 5); a, b = at("l", t), at("r", t)
            for x, s in ((a[0], 1), (b[0], -1)): shout(im, (x + s * 60, 800), L("ムギュ", "SQUISH"), L(76, 72), q(EV["ovr"] + .25) * w, 14 * s, "#FF7A00")
        else: tag(im, (540, 150), L("貼ってみよう!", "LET'S TRY IT ON!"), L(96, 84), q(c[3] + .02), "#E8527A")
    elif t < c[5]:
        if t < EV["gro"]: shout(im, (540, 260), L("ゴゴゴゴ…", "RRRUMBLE..."), L(170, 170), q(c[4] + .15) * w, -4, "#FF7A00"); tag(im, (540, 470), L("1993年", "1993"), 100, q(c[4] + .25), "#1A1420", YE)
        else:
            shout(im, (540, 230), L("でっかくなった!!", "LEVEL UP!!"), L(124, 190), q(EV["gro"]) * w, 5); a, b = at("l", t), at("r", t); d = ImageDraw.Draw(im); y = a[1] + 70; k = q(EV["gro"] + .4)
            if k > .3:
                d.line((a[0], y, b[0], y), fill=BLK, width=14)
                for x, s in ((a[0], 1), (b[0], -1)): d.polygon([(x, y), (x + s * 40, y - 28), (x + s * 40, y + 28)], fill=BLK)
                tag(im, (540, y + 6), L("3センチ", "3 cm"), 60, k, "#3A6FD8")
            if t > EV["p20"]: tag(im, (540, 470), L("1個20円", "NOW 20 YEN"), 92, q(EV["p20"]) * w, "#E0263C")
    elif t < c[6]:
        if t < EV["up"] + .1 or not JA: r = at("r", t); shout(im, (300, 200), L("ピッ!", "BEEP!"), 170, q(c[5] + .4) * w, 8, "#1FBF5B")
        if t > EV["up"] + .2: shout(im, (540, 960), L("新しい売り場!!", "NEW SHELVES!!"), L(118, 140), q(EV["up"] + .2) * w, 4)
    else:
        if t < EV["pit"]: bubble(im, (540, 430), L("この形なら、いける!", "This shape will fit!"), L(70, 74), q(c[6] + .2), (at("c", t)[0], at("c", t)[1] - 40))
        else: shout(im, (540, 250), L("ピタッ!!", "PERFECT FIT!!"), L(220, 150), q(EV["pit"]) * w, 5)
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (67, 71, 74, 79)], [0, 1, 2, 3, 2, 1, 2, None], 0)     # はずむ感じ
def s_beep(t, g=.16): add(sfx, t, tone(2093, .16, .2, ((1, 1), (3, .2))), g)
def sound():
    c, e = EV["cut"], EV; s_pop(0, 520, .25); s_riser(.12, .38, .3); s_boom(e["big"], 1); s_boing(e["big"] + .1, 180, .35); s_whoosh(e["cul"] - .15, .4, .35); s_sad(e["cul"] + .1, .12); s_boom(e["rev"], 1); s_tada(e["rev"] + .1, .1)
    s_whoosh(c[1], .3, .3); s_pop(c[1] + .5, 620, .25); s_coin(e["yen"], .24); s_whoosh(c[2] - .05, .35, .35); s_boing(c[2] + .3, 420, .2); s_beep(e["bz"] - .45, .1); s_ng(e["bz"], .45); s_boom(e["bz"], .5)
    s_whoosh(e["ovr"] - .3, .5, .3); s_thud(e["ovr"], 1); s_boing(e["ovr"] + .05, 220, .4); [s_pop(e["ovr"] + .5 + k * .3, 300 - 20 * k, .16) for k in range(3)]
    s_riser(c[4], max(.4, e["gro"] - c[4]), .5); s_boom(e["gro"], 1); s_tada(e["gro"] + .1, .18); s_pop(e["gro"] + .4, 700, .25); s_coin(e["p20"], .26)
    s_beep(c[5] + .4, .22); s_ok(c[5] + .5); s_whoosh(e["up"] - .1, .45, .3); [s_pop(e["up"] + .05 + k * .05, 380 + 60 * k, .15) for k in range(8)]; s_boom(e["up"] + .2, .6)
    s_pop(c[6] + .2, 520, .25); s_boing(e["fit"], 330, .25); s_whoosh(e["pit"] - .25, .4, .25); s_thud(e["pit"], 1); s_boom(e["pit"], .7); s_glint(e["pit"] + .1, .12); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .5, 0), (e["cul"], e["rev"], .1), (e["bz"], c[3], .15), (e["ovr"], c[4], .3), (e["gro"] - .15, e["gro"], 0), (e["pit"] - .25, e["pit"], 0))
