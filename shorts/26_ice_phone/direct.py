"""赤い電話：描き文字・吹き出し・字幕・音"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["この[赤い電話]を取ると"]), (0, 1, 2, ["[とんでもない物]が", "届きます"]), (1, 0, 2, ["「はい、[アイス専用]", "ダイヤルです」"]), (2, 0, 1, ["[白い手袋]のスタッフが"]), (2, 1, 2, ["[銀のお盆]でアイスを", "運んでくる"]), (2, 2, 3, ["しかも、[無料]"]),
    (3, 0, 1, ["ここは[ロサンゼルス]の"]), (3, 1, 2, ["[元アパート]の", "小さなホテル"]), (4, 0, 1, ["[豪華]ではないのに"]), (4, 1, 2, ["口コミで[市内トップクラス]", "になったんです"]),
    (5, 0, 1, ["[専門家]が注目したのは"]), (5, 1, 2, ["[建物]ではなく"]), (5, 2, 3, ["この[忘れられない一瞬]", "でした"]), (6, 0, 1, ["[記憶に残る一瞬]が"]), (6, 1, 2, ["[最高の広告]になる"])]
else: _c = [(0, 0, 1, ["Pick up this", "[red phone]"]), (0, 1, 2, ["and [something amazing]", "shows up"]), (1, 0, 2, ["\"Hello,", "[Popsicle Hotline!]\""]), (2, 0, 1, ["A staff member", "in [white gloves]"]), (2, 1, 3, ["brings you popsicles", "on a [silver tray]"]), (2, 3, 4, ["And it's [free!]"]),
    (3, 0, 1, ["This is a small", "[Los Angeles hotel]"]), (3, 1, 2, ["that used to be", "[an apartment building]"]), (4, 0, 1, ["It [isn't fancy]"]), (4, 1, 2, ["but it became one of the", "[top-rated hotels] in the city"]),
    (5, 0, 1, ["Experts say it's not", "about [the building]"]), (5, 1, 2, ["It's about", "[moments like this]"]), (6, 0, 1, ["One [unforgettable moment]"]), (6, 1, 2, ["is the [best ad]", "you can make"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 170), "この赤い電話", 116, k); text(im, (540, 325), "[取ってみて!!]", 150, k)
    else: text(im, (540, 170), "WOULD YOU", 120, k); text(im, (540, 320), "[PICK IT UP?!]", 150, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["brk"]:
        title(im, t); x = 12 * math.sin(t * 60)
        if t < e["pick"] or t >= e["brk"]: shout(im, (850 + x, 560), L("ジリリリ!!", "RIIING!!"), L(105, 120), w, -9); shout(im, (230 - x, 640), L("ジリリ!", "RIIING!"), L(84, 96), w, 10)
        else: shout(im, (300, 560), L("ガチャ!", "CLICK!"), 130, q(e["pick"]) * w, 9, "#FFB400")
    elif t < c[2]:
        text(im, (540, 180), L("[アイス専用]ダイヤル", "[POPSICLE] HOTLINE"), 104, q(c[1] + .05)); s = at("st", t)
        bubble(im, (700, 420), L("何味にします?", "Which flavor?"), 64, q(c[1] + .35), (s[0] + 60, s[1] + 40)) if t > c[1] + .35 else None
    elif t < c[3]:
        x = 12 * math.sin(t * 50)
        if t < e["free"]:
            shout(im, (330 + x, 300), L("ダダダダ!!", "ZOOOOM!!"), L(160, 180), q(c[2] + .1), 8, "#3A86FF")
            if t > c[2] + 1.2: bubble(im, (250, 510), L("アイスです!", "Coming through!"), 56, q(c[2] + 1.2), at("st", t))
        else: shout(im, (540, 1000), L("無料!!", "FREE!!"), L(250, 270), q(e["free"] + .05) * w, 6)
    elif t < c[4]:
        tag(im, (540, 150), L("ロサンゼルス", "LOS ANGELES"), 76, q(c[3] + .05), "#3A86FF"); h = at("ho", t)
        if t > e["r3"]: tag(im, (h[0], h[1] - 40), L("元アパート", "EX-APARTMENT"), 66, q(e["r3"]), "#E8590C"); bubble(im, (430, 420), L("ちっちゃ!", "So tiny!"), 62, q(e["r3"] + .5), at("l", t)) if t > e["r3"] + .5 else None
    elif t < c[5]:
        if t < e["b4"]: text(im, (540, 200), L("[口コミ]の順位は…?", "[REVIEW RANKING?]"), 112, q(c[4] + .05))
        else: shout(im, (540, 230), L("355軒中 4位!", "#4 OF 355!"), L(142, 190), q(e["b4"]) * w, 5); bubble(im, (290, 520), L("負けた…!?", "I lost?!"), 60, q(e["b4"] + .5), at("lt", t)) if t > e["b4"] + .5 else None
        tag(im, at("l", t), L("高級ホテル", "LUXURY"), 48, q(c[4] + .1), "#6B7890"); tag(im, at("h", t), L("元アパート", "EX-APARTMENT"), 48, q(c[4] + .2), "#E8590C")
        text(im, (540, 1838), L("※2018年ごろの口コミサイト順位。今とは違う場合があります", "*Review-site rank around 2018. May differ today"), 38)
    elif t < c[6]:
        if t > c[5] + .5 and t < e["b5"]: bubble(im, (330, 300), L("ひみつは…?", "The secret?"), 64, q(c[5] + .5), at("dc", t))
        nb = _t(5, 1) + S[5] if JA else S[5] + D[5] * .36
        if t > nb: h = at("h", t); shout(im, (h[0], h[1] - 20), L("ここじゃない!", "NOT THIS!"), L(88, 110), q(nb), -8, "#6B7890")
        if t > e["b5"] + .1: shout(im, (540, 960), L("この一瞬!!", "THIS MOMENT!!"), L(170, 165), q(e["b5"] + .1) * w, 5, "#FF3D7F")
    else:
        if t < e["h6"]: bubble(im, (300, 420), L("ねえ聞いて!", "Guess what!"), 62, q(c[6] + .1), at("a", t)); bubble(im, (790, 560), L("アイスが来た!", "Popsicles came!"), 54, q(c[6] + .5), at("b", t)) if t > c[6] + .5 else None
        else: shout(im, (540, 280), L("最高の広告!!", "BEST AD EVER!!"), L(165, 165), q(e["h6"]) * w, 5)

MUSIC = ([(60, 64, 67, 71), (62, 65, 69, 72), (57, 60, 64, 67), (55, 59, 62, 65)], [0, 2, None, 3, 1, None, 2, 3], 2)
def sound():
    c, e = EV["cut"], EV
    s_ring(.02, e["pick"] - .05, .16); s_thud(0, .4); s_nailish(e["pick"]); s_boom(e["pick"], .7); s_tada(e["pick"] + .1, .13); [s_pop(e["pick"] + .12 + k * .05, 380 + 50 * k, .2) for k in range(8)]
    s_whoosh(c[1] - .06, .35, .3); s_ok(c[1] + .1, .14); [s_pop(c[1] + .4 + k * .2, 480 + 90 * k, .2) for k in range(3)]
    s_jet(c[2] - .05, 1.0, .5); [s_thud(c[2] + .1 + k * .21, .22) for k in range(int((e["free"] - c[2]) / .21))]; s_boom(e["free"], .85); s_tada(e["free"] + .06, .17); s_glint(e["free"] + .2, .08)
    s_whoosh(c[3] - .05, .4, .3); s_boing(c[3] + .08, 300, .25); s_pop(e["r3"], 520, .3); s_boing(e["r3"] + .5, 200, .15)
    s_whoosh(c[4] - .05, .4, .3); s_riser(e["b4"] - .4, .38, .35); s_boom(e["b4"], .9); [s_glint(e["b4"] + .1 + k * .12, .035) for k in range(5)]; s_sad(e["b4"] + .75, .1)
    s_whoosh(c[5] - .05, .4, .3); s_pop(c[5] + .5, 420, .25); s_ng(e["b5"] - .75, .2); s_boom(e["b5"], .7); s_glint(e["b5"] + .15, .1)
    s_whoosh(c[6] - .05, .4, .3); s_pop(c[6] + .1, 460, .3); s_pop(c[6] + .5, 560, .3); s_boom(e["h6"], .85); s_tada(e["h6"] + .06, .17); s_ring(e["brk"], END - e["brk"] - .01, .15)
def s_nailish(t): add(sfx, t, noise(.12, .015, 2) + .5 * tone(1200, .12, .03), .4)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["pick"] + .1, 0), (e["free"] - .25, e["free"], 0), (e["b4"] - .3, e["b4"], 0), (e["b5"] - .25, e["b5"], 0), (e["h6"] - .3, e["h6"], 0), (e["brk"], 99, 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
