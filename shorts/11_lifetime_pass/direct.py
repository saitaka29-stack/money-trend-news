"""一生乗り放題の券：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["一度買えば"]), (0, 1, 2, ["[一生]"]), (0, 2, 3, ["飛行機に", "[乗り放題]"]), (0, 3, 4, ["そんな券が"]), (0, 4, 5, ["[本当に]ありました"]), (1, 0, 1, ["[1981年]"]), (1, 1, 2, ["アメリカの航空会社が"]), (1, 2, 3, ["[25万ドル]で", "売り出したんです"]),
    (2, 0, 1, ["すると"]), (2, 1, 2, ["ある男性は"]), (2, 2, 3, ["なんと[1万回以上]も", "飛びました"]), (3, 0, 1, ["会社の負担は"]), (3, 1, 2, ["1年で[100万ドル]を", "超えた"]), (3, 2, 3, ["と言われています"]),
    (4, 0, 1, ["[2008年]"]), (4, 1, 2, ["会社は予約の取り方に", "[違反がある]として"]), (4, 2, 3, ["券を[取り消しました]"]), (5, 0, 1, ["男性は[納得せず]"]), (5, 1, 2, ["[裁判]にまで", "なりました"]), (6, 0, 1, ["[使い放題の値段]は"]), (6, 1, 2, ["[一番使う人]で決まる。"])],
   [(0, 0, 1, ["Buy [one ticket,]"]), (0, 1, 2, ["and [fly free] for the", "rest of your life"]), (0, 2, 4, ["Yes, that was [real]"]), (1, 0, .5, ["In [1981,]", "an American airline"]), (1, .5, 1, ["sold it for", "[$250,000]"]), (2, 0, .45, ["One man used it"]), (2, .45, 1, ["for more than", "[10,000 flights]"]),
    (3, 0, .45, ["It reportedly", "cost the airline"]), (3, .45, 1, ["[over $1 million]", "a year"]), (4, 0, 1, ["In [2008,] the airline", "[canceled his pass,]"]), (4, 1, 2, ["saying he broke", "the [booking rules]"]), (5, 0, 1, ["He [fought back,]"]), (5, 1, 2, ["and it went to [court]"]), (6, 0, 1, ["If you sell [unlimited,]"]), (6, 1, 2, ["price it for the person", "who [uses it most.]"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 175), L("買ったら飛行機が", "ONE TICKET ="), L(104, 118), k); text(im, (540, 325), L("[一生タダ!?]", "[FREE FOR LIFE?!]"), L(170, 114), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if EV["land"] < t < 1.2: shout(im, (300, 690), L("ドーン!!", "BOOM!!"), 140, q(EV["land"]) * w, 10)
        if t > EV["real"]: shout(im, (600, 1430), L("実話です!!", "TRUE STORY!!"), L(170, 150), q(EV["real"]) * w, 5)
        elif t > 1.3: tag(im, (640, 1400), L("一生乗り放題券", "LIFETIME PASS"), 68, q(1.3), "#FF3B3B")
        title(im, t)
    elif t < c[2]:
        tag(im, (540, 170), L("1981年", "1981"), 96, q(c[1] + .08), "#3A86FF")
        if t > EV["pay"]: shout(im, (540, 370), L("25万ドル!!", "$250,000!!"), L(178, 205), q(EV["pay"]) * w, 6)
    elif t < c[3]:
        u = max(0, min(1, (t - EV["c0"]) / (EV["c1"] - EV["c0"]))); n = int(10000 * u ** 2 // 7 * 7) if u < 1 else 10000
        text(im, (540, 165), f"[{n:,}]" + L("回", " FLIGHTS"), L(170, 118), 1 if u < 1 else 1 + .25 * (1 - q(EV["c1"])))
        if u >= 1: shout(im, (250, 330), L("超え!!", "AND MORE!!"), 100, q(EV["c1"]) * w, 8)
        if t > EV["seat"] + .3 and at("m", t): bubble(im, (770, 1110), L("次はどこ行く?", "Where next?"), 56, q(EV["seat"] + .3), (at("m", t)[0] + 90, at("m", t)[1] + 70))
        if at("m", t): note(im, L("※発売後に購入した男性の例", "*A pass holder's reported total"))
    elif t < c[4]:
        if t > EV["b3"]: shout(im, (540, 185), L("年100万ドル超!!", "$1M+ A YEAR!!"), L(135, 150), q(EV["b3"]) * w, 4)
        else: shout(im, (540, 300), L("ジャラララ…", "CLINK CLINK..."), 130, q(c[3] + .1), -6, "#FFE03A")
        if t > EV["b3"] + .4 and at("s", t): shout(im, (830, 1090), L("ひぃぃ!", "EEEK!"), 130, q(EV["b3"] + .4) * w, 10, "#C9D4FF", "#2B3266")
        note(im, L("※金額は記事により差があります", "*Estimates vary by source"))
    elif t < c[5]:
        if t < EV["stamp"] - .3:
            tag(im, (540, 170), L("2008年", "2008"), 96, q(c[4] + .08), "#3A86FF")
            if t > c[4] + .7: bubble(im, (680, 480), L("その券、使えません", "Not anymore, sir."), 60, q(c[4] + .7), (at("s", t)[0], at("s", t)[1] - 10), True)
        elif t > EV["stamp"]: shout(im, (540, 400), L("取り消し!!", "CANCELED!!"), L(190, 185), q(EV["stamp"]) * w, 6)
        note(im, L("※違反は会社側の主張です", "*The airline's claim"))
    elif t < c[6]:
        if t < EV["fight"]: shout(im, (540, 300), L("納得できない!!", "NO WAY!!"), L(145, 220), q(c[5] + .08) * w, 6)
        else: shout(im, (540, 270), L("裁判へ!!", "TO COURT!!"), 200, q(EV["fight"]) * w, 5, "#8338EC")
        note(im, L("※のちに和解したと報じられています", "*Reportedly settled later"))
    elif t < EV["drop"]:
        text(im, (540, 190), L("[使い放題]の値段", "[UNLIMITED] PRICE"), L(116, 100), q(c[6] + .08))
        if t > EV["h6b"]: shout(im, (560, 390), L("この人で決まる!", "SET BY THIS GUY!"), 125, q(EV["h6b"]) * w, 5)
        if t > c[6] + .5: tag(im, (at("low", t)[0], at("low", t)[1] - 60), L("ふつうの人", "MOST PEOPLE"), 50, q(c[6] + .5), "#3A86FF")
    else: title(im, t)
MUSIC = ([(62, 66, 69, 74), (59, 62, 66, 71), (67, 71, 74, 79), (57, 61, 64, 69)], [0, None, 2, 3, None, 2, 1, 3], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(e["land"], .9); s_glint(e["land"] + .2, .12); s_jet(1.0, 1.4, .3); s_pop(1.3, 480, .3); s_boom(e["real"], .8); s_tada(e["real"] + .05, .14)
    s_pop(c[1] + .08, 400, .3); s_whoosh(e["pay"], .35, .5); s_boom(e["pay"], .5); [s_coin(e["pay"] + .1 + k * .16, .16) for k in range(4)]
    s_jet(c[2], 1.3, .4); n = 26; [s_pop(e["c0"] + (e["c1"] - e["c0"]) * (k / n) ** .6, 380 + 24 * k, .13) for k in range(n)]; s_boom(e["c1"], .7); s_tada(e["c1"] + .05, .16); s_whoosh(e["seat"] - .05, .3, .3); s_pop(e["seat"] + .3, 560, .25)
    s_jet(c[3], 1.0, .3); [s_coin(c[3] + .1 + k * .19, .08) for k in range(int((c[4] - c[3] - .2) / .19))]; s_boom(e["b3"], .8); s_sad(e["b3"] + .35, .2)
    s_pop(c[4] + .08, 400, .3); s_ng(c[4] + .7, .3); s_riser(e["stamp"] - .5, .48, .35); s_boom(e["stamp"], 1.1); s_thud(e["stamp"], .7); s_ng(e["stamp"] + .35, .2)
    s_boom(c[5] + .08, .5); s_boing(c[5] + .15, 260, .25); [s_thud(e["fight"] + k * .35, .5) for k in range(3)]; s_boom(e["fight"], .5)
    s_whoosh(c[6], .3, .5); [s_pop(c[6] + .15 + k * .1, 360 + 80 * k, .22) for k in range(8)]; s_boom(e["h6b"], .9); s_glint(e["h6b"] + .1); s_whoosh(e["drop"] - .05, .5, .4)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, e["land"] + .5, 0), (e["real"] - .15, e["real"], 0), (e["b3"] - .05, c[4], .3), (e["stamp"] - .5, e["stamp"] + .6, 0), (e["h6b"] - .25, e["h6b"], 0))
