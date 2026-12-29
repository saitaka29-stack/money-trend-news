"""レシート宝くじ：描き文字・吹き出し・字幕・音"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["その[レシート]"]), (0, 1, 1.4, ["捨てたら"]), (0, 1.4, 2, ["[5000万円]を", "失うかも"]), (1, 0, 1, ["[台湾]では"]), (1, 1, 1.42, ["レシートに"]), (1, 1.42, 2, ["[宝くじの番号]が", "ついています"]),
    (2, 0, 1, ["始まりは[1951年]"]), (2, 1, 2, ["[売上を隠して]"]), (2, 2, 2.5, ["[税金]をごまかす"]), (2, 2.5, 3, ["お店への[対策]でした"]), (3, 0, 1.5, ["でも[全部のお店]を"]), (3, 1.5, 2, ["見張るのは[無理]"]),
    (4, 0, 3, ["そこでレシートを", "[くじ]にすると"]), (4, 3, 4, ["お客さんが[自分から]"]), (4, 4, 6, ["[「ください!」]と", "言い出しました"]), (5, 0, 1, ["国の[税収]は"]), (5, 1, 2, ["1年で[75%]も増えたと", "言われています"]),
    (6, 0, 1, ["[人を動かす]のは"]), (6, 1, 2, ["見張りよりも"]), (6, 2, 3, ["[ごほうび]です"])]
else: _c = [(0, 0, .45, ["Don't throw", "[that receipt] away!"]), (0, .45, 1, ["It could be worth", "[$300,000]"]), (1, 0, .5, ["In [Taiwan],", "store receipts are"]), (1, .5, 1, ["also [lottery tickets]"]),
    (2, 0, .3, ["It started in [1951]"]), (2, .3, .7, ["because shops were", "[hiding sales]"]), (2, .7, 1, ["to [dodge taxes]"]), (3, 0, 1, ["But [nobody] can"]), (3, 1, 2, ["watch [every shop]"]),
    (4, 0, 1, ["So receipts became", "[lottery tickets]"]), (4, 1, 2, ["and customers", "[asked for them]"]), (5, 0, .72, ["[Tax revenue]", "reportedly jumped"]), (5, .72, 2, ["[75%] in one year"]), (6, 0, 1, ["Want people [to act?]"]), (6, 1, 2, ["Don't watch them"]), (6, 2, 3, ["[Reward them]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 170), "そのゴミ、実は", 104, k); text(im, (540, 325), "[5000万円!?]", 166, k)
    else: text(im, (540, 170), "THIS TRASH COULD BE", 90, k); text(im, (540, 320), "[$300,000?!]", 170, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > e["hit"]:
            if t < e["j1"]: shout(im, (235, 640), L("待って!!", "WAIT!!"), L(130, 170), q(e["hit"]) * w, 10)
            else: bubble(im, (330, 560), L("当たりかも!", "I'm a winner!"), 66, q(e["j1"]), at("f", t), True)
        text(im, (540, 1838), L("※最高賞金1000万台湾ドル(約4900万円)", "*Top prize: NT$10M, Dec 2026 rate"), 40)
    elif t < c[2]:
        text(im, (540, 170), L("[レシート]=[宝くじ]", "[RECEIPT = LOTTERY]"), L(116, 92), q(c[1] + .05)) if t < e["b1"] else None
        if t > c[1] + .5 and t < e["b1"]: shout(im, (300, 480), L("番号つき!", "LUCKY NO.!"), L(110, 120), q(c[1] + .5) * w, 8)
        if t > e["b1"] + .2: shout(im, (540, 1090), L("大当たり!?", "JACKPOT?!"), L(150, 170), q(e["b1"] + .2) * w, -5, "#FFB400")
    elif t < c[3]:
        tag(im, (230, 130), L("1951年", "1951"), 76, q(c[2] + .1), "#8B5A2B")
        if t > e["h2"]:
            s = at("sk", t); shout(im, (s[0] + 60, s[1] - 110), L("コソコソ…", "SNEAKY..."), L(96, 110), q(e["h2"]), 8, "#8338EC")
            if t < e["b2"]: bubble(im, (720, 330), L("売上? ないよ", "Sales? None!"), 62, q(e["h2"] + .25), at("bo", t))
        if t > e["b2"] + .2: bubble(im, (400, 1110), L("税金が…ない!", "Where's the tax?!"), 58, q(e["b2"] + .2), at("gv", t))
    elif t < c[4]:
        if t > e["no"]: shout(im, (540, 270), L("無理!!", "IMPOSSIBLE!!"), L(290, 180), q(e["no"]) * w, 7)
        else: text(im, (540, 200), L("お店、[多すぎ!]", "[TOO MANY] SHOPS!"), L(130, 104), q(c[3] + .05))
    elif t < c[5]:
        if t < e["ask"]: text(im, (540, 190), L("レシートを[くじ]に!", "RECEIPT = [TICKET]"), L(116, 100), q(c[4] + .05)); r = at("reg", t); shout(im, (r[0] - 60, r[1] - 190), L("ジジジ", "BRRRT"), 96, q(c[4] + .4), 8, "#3A86FF") if t > c[4] + .4 else None
        else:
            bubble(im, (290, 210), L("レシートください!", "Receipt, please!"), L(62, 56), q(e["ask"]), None, True); bubble(im, (800, 400), L("わたしにも!", "Me too!"), 60, q(e["ask"] + .3), None, True)
            if t > e["ask"] + .55: bubble(im, (300, 560), L("くださーい!", "Mine! Mine!"), 56, q(e["ask"] + .55), None, True)
    elif t < c[6]:
        text(im, (540, 190), L("国の[税収]", "[TAX REVENUE]"), L(130, 116)) if t < e["r75"] else shout(im, (400, 270), "+75%", L(262, 330), q(e["r75"]) * w, 7)
        a, b = at("a", t), at("b", t); tag(im, a, "1950", 60, q(c[5] + .1), "#6B7890"); tag(im, b, "1951", 60, q(c[5] + .2), "#FF3B3B")
        text(im, (540, 1838), L("※報道などで紹介されている数字", "*Figure as widely reported"), 40)
    elif t < e["brk"]:
        if t < e["b6"]: shout(im, (300, 330), L("見張り…", "WATCHED..."), L(150, 150), q(c[6] + .1), 6, "#6B7890")
        else: shout(im, (540, 900), L("ごほうび!!", "REWARD!!"), L(185, 230), q(e["b6"] + .05) * w, 5)
    else: title(im, t)

MUSIC = ([(57, 60, 64, 69), (65, 69, 72, 77), (60, 64, 67, 72), (55, 59, 62, 67)], [0, None, 2, 3, None, 2, 1, None], 0)
def s_print(t, d, g=.13):
    for k in range(int(d / .045)): add(sfx, t + k * .045, noise(.03, .008) + .4 * tone(880 if k % 2 else 740, .03, .01), g)
def sound():
    c, e = EV["cut"], EV
    s_whoosh(0, .5, .5); s_boom(e["hit"], .9); s_boing(e["hit"] + .05, 300, .22); s_riser(e["j1"] - .3, .28, .3); [s_coin(e["j1"] + k * .16, .16 - .02 * k) for k in range(5)]
    s_whoosh(c[1] - .06, .45, .3); s_pop(c[1] + .5, 480, .3); s_thud(e["b1"], .5); s_tada(e["b1"] + .2, .14)
    s_whoosh(c[2] - .06, .4, .3); [s_coin(e["h2"] + .3 + k * .2, .09) for k in range(5)]; s_thud(e["b2"], .5); s_sad(e["b2"] + .2)
    s_whoosh(c[3] - .06, .45, .3); [s_tick(c[3] + .1 + k * .12, .22) for k in range(int((e["no"] - c[3]) / .12) - 1)]; s_boom(e["no"], .8); s_ng(e["no"] + .12, .2)
    s_whoosh(c[4] - .06, .4, .3); s_print(c[4] + .4, .9); s_riser(e["ask"] - .4, .38, .35); s_boom(e["ask"], .7); [s_pop(e["ask"] + k * .15, 380 + 60 * (k % 4), .25) for k in range(8)]
    s_whoosh(c[5] - .06, .4, .3); s_riser(e["r75"] - .4, .38, .35); s_boom(e["r75"], .9); s_tada(e["r75"] + .1, .14); [s_coin(e["r75"] + .2 + k * .17, .12) for k in range(6)]
    s_thud(c[6], .4); s_sad(c[6] + .15, .12); s_boom(e["b6"], .8); s_tada(e["b6"] + .06, .17); s_glint(e["b6"] + .25, .08); s_whoosh(e["brk"], .7, .4)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["hit"] + .3, 0), (e["no"] - .1, e["no"] + .5, .1), (e["ask"] - .2, e["ask"], 0), (e["r75"] - .3, e["r75"], 0), (e["b6"] - .35, e["b6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
