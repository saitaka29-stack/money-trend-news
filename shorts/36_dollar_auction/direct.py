"""参加したら負けのオークション：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["この[千円札]"]), (0, 1, 2, ["あなたなら"]), (0, 2, 3, ["[いくら]で買いますか"]), (1, 0, 1, ["[一番高い値]を", "つけた人のもの"]), (1, 1, 2, ["ただし"]), (1, 2, 3, ["[二番目の人]も"]), (1, 3, 4, ["自分の値を[払います]"]),
    (2, 0, 1, ["最初は[百円]"]), (2, 1, 2, ["[二百円]"]), (2, 2, 3, ["みんな、[得]だと思って"]), (2, 3, 4, ["手を挙げます"]), (3, 0, 1, ["でも[九百円]の人は"]), (3, 1, 2, ["[千円]と言われて"]), (3, 2, 3, ["気づきます"]), (3, 3, 4, ["やめたら"]), (3, 4, 5, ["九百円が[ムダ]になる"]),
    (4, 0, 1, ["だから[千百円]"]), (4, 1, 2, ["相手は[千二百円]"]), (4, 2, 3, ["もう、[止まりません]"]), (5, 0, 1, ["アメリカの授業では"]), (5, 1, 2, ["[20ドル札]が"]), (5, 2, 3, ["[204ドル]まで"]), (5, 3, 4, ["上がったと", "言われています"]),
    (6, 0, 1, ["勝つ人は"]), (6, 1, 2, ["[始める前に]"]), (6, 2, 3, ["[やめる金額]を", "決めています。"])],
   [(0, 0, 1, ["How much", "would you pay"]), (0, 1, 2, ["for this", "[ten dollar bill?]"]), (1, 0, 1, ["The [highest bidder]", "gets it"]), (1, 1, 2, ["But [second place]", "has to pay too"]), (1, 2, 3, ["and gets [nothing]"]), (2, 0, 1, ["It starts at [$1]"]), (2, 1, 2, ["then [$2]"]), (2, 2, 3, ["Everyone thinks", "it's a [bargain]"]),
    (3, 0, 1, ["Then someone", "bids [$10]"]), (3, 1, 2, ["The guy at [$9]", "realizes"]), (3, 2, 3, ["if he [quits]"]), (3, 3, 4, ["he [loses $9]"]), (4, 0, 1, ["So he bids [$11]"]), (4, 1, 2, ["Then [$12]"]), (4, 2, 3, ["And nobody", "[can stop]"]), (5, 0, 1, ["In one American", "classroom"]), (5, 1, 2, ["a [$20 bill]"]), (5, 2, 3, ["reportedly went for"]), (5, 3, 4, ["[$204]"]),
    (6, 0, 1, ["Winners"]), (6, 1, 2, ["pick their", "[quitting price]"]), (6, 2, 3, ["[before] they start."])])
def yen(n): return f"{n * 100:,}円" if JA else f"${n}"
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 150), L("千円札に…", "$10 BILL..."), L(130, 125), k); text(im, (540, 325), L("[1,200円!?]", "[SOLD FOR $12?!]"), L(185, 110), k)
def vs(im, t): f = (t * 1.6) % 1 < .5; shout(im, (250 if f else 830, 1215), yen(11 if f else 12) + "!!", L(120, 160), 1 + .08 * math.sin(t * 24), 9 if f else -9, "#FF3B3B" if f else "#3A86FF")
def draw(im, t):
    t = fidx(t) / T["fps"]; e, c = EV, EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["drop"]: title(im, t); vs(im, t)
    elif t < c[2]:
        if t < e["but"]: tag(im, (540, 170), L("ルール① 1位がもらえる", "RULE 1: TOP BID WINS"), 74, q(c[1] + .05), "#8338EC"); shout(im, (800, 480), L("カンッ!", "BANG!"), 130, q(c[1] + .3), -8, "#FFE03A")
        elif t > e["but"] + .15:
            shout(im, (540, 930), L("2位も払う!!", "2ND PAYS TOO!!"), L(165, 150), q(e["but"] + .15) * w, 4)
            if t > e["pay"]: tag(im, (540, 1500), L("もらえる物は…ゼロ", "GETS: NOTHING"), 70, q(e["pay"]), "#1A1420", YE)
    elif t < c[3]:
        if t > e["all"]: shout(im, (540, 230), L("お得じゃん!!", "WHAT A DEAL!!"), L(170, 180), q(e["all"]) * w, 5)
        else: tag(im, (540, 230), L("オークション開始!", "BIDDING STARTS!"), 88, q(c[2] + .05), "#8338EC")
        a, b = at("a", t), at("b", t)
        if t > c[2] + .15: bubble(im, (a[0] + 60, a[1] - 110), yen(1), 66, q(c[2] + .15), (a[0], a[1] - 15))
        if t > e["two"]: bubble(im, (b[0] - 60, b[1] - 110), yen(2), 66, q(e["two"]), (b[0], b[1] - 15))
    elif t < c[4]:
        if t < e["lose"]:
            if JA and t < e["say"] - .08: tag(im, (540, 330), "いま 900円", 110, q(c[3] + .05), "#3A86FF")
            elif t < e["get"] - .1: shout(im, (540, 320), yen(10) + "!!", L(205, 300), q(e["say"]) * w, 6)
            else:
                shout(im, (300, 130), yen(10) + "!!", 130, 1, 6)
                if t < e["quit"]: shout(im, (790, 900), L("ハッ…!!", "GASP!!"), 150, q(e["get"]), -6, "#3A86FF")
                else: bubble(im, (540, 890), L("やめたら…?", "IF I QUIT...?"), 84, q(e["quit"]), (at("b", t)[0], at("b", t)[1] + 30))
        else: shout(im, (540, 280), L("−900円!!", "−$9!!"), L(200, 330), q(e["lose"]) * w, 6, "#3A86FF")
    elif t < c[5]:
        k = 0 if t < e["go"] else int((t - e["go"]) * 9); a, b = at("a", t), at("b", t); na, nb = (11, 12) if t < e["go"] else (13 + k * 2, 14 + k * 2)
        y = lambda p: p[1] - 60 if p[1] > 480 else p[1] + 640      # 上に出る時は柱の上に置く
        tag(im, (a[0], y(a)), yen(na), 78, q(c[4] + .08), "#3A86FF")
        if t > e["b2"]: tag(im, (b[0], y(b)), yen(nb), 78, q(e["b2"]), "#FF3B3B")
        if t > e["go"]: shout(im, (540, 210), L("止まらない!!", "CAN'T STOP!!"), L(170, 200), q(e["go"]) * w, 5)
    elif t < c[6]:
        if t < e["big"]: tag(im, (540, 190), L("アメリカの授業で…", "IN A U.S. CLASS..."), 88, q(c[5] + .05), "#8338EC")
        else: shout(im, (540, 230), L("204ドル!!", "$204!!"), L(195, 340), q(e["big"]) * w, 6)
        note(im, L("※授業で行われたゲームの、伝えられている記録", "*Reported classroom record, secondhand accounts"))
    else:
        if t > e["limt"]: shout(im, (540, 170), L("撤退ライン!!", "KNOW YOUR LIMIT!!"), L(150, 135), q(e["limt"]) * w, 4, "#1FBF5B")
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, 2, 1, 3, 0, 2, 3, None], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .9); s_riser(max(.3, e["ask"] - .4), .38, .2); s_boom(e["ask"], .5); k = 0
    while .3 + k * .3125 < c[1] - .2: s_boing(.3 + k * .3125, 330 if k % 2 else 250, .09); k += 1
    s_thud(c[1] + .3, 1); s_tada(c[1] + .4, .14); s_whoosh(e["but"] - .08, .45, .3); s_ng(e["but"] + .1, .25); s_boom(e["but"] + .15, .6); s_sad(e["pay"], .18); [s_coin(e["pay"] + k * .2, .1) for k in range(4)]
    s_pop(c[2] + .15, 480, .3); s_pop(e["two"], 600, .3); [s_pop(e["all"] + k * .07, 420 + 70 * k, .22) for k in range(5)]; s_tada(e["all"] + .1, .15)
    s_pop(c[3] + .06, 400, .25); s_boom(e["say"], .9); s_whoosh(e["get"] - .1, .4, .25); s_glint(e["get"], .05); s_boom(e["lose"], .9); s_sad(e["lose"] + .1, .2); [s_coin(e["lose"] + k * .16, .1) for k in range(5)]
    s_thud(c[4] + .1, .7); s_coin(c[4] + .12, .2); s_thud(e["b2"], .8); s_coin(e["b2"] + .02, .22); s_riser(e["go"], .6, .35); [s_coin(e["go"] + k * .1, .1 + .008 * k) for k in range(12)]; s_boom(e["go"] + .62, 1); s_thud(e["go"] + .64, .8)
    s_ring(c[5] + .05, .35, .05); s_pop(e["tw"], 520, .28); s_riser(e["big"] - .5, .48, .3); s_boom(e["big"], 1); s_tada(e["big"] + .1, .16); s_ok(c[6] + .05, .16); s_pop(e["calm"], 620, .3); s_boom(e["limt"], .8); s_tada(e["limt"] + .08, .18); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .35, 0), (e["but"] - .05, e["pay"], .25), (e["get"] - .1, c[4], .12), (e["go"] + .5, e["go"] + .75, 0), (e["big"] - .4, e["big"], 0), (c[6], e["calm"], .3))
