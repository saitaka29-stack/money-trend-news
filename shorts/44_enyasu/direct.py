"""円安はなぜ：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[円安]は"]), (0, 1, 2, ["[なぜ起こる]の", "でしょうか?"]), (1, 0, 1, ["[大きな理由]の", "ひとつは"]), (1, 1, 2, ["お金の[引っ越し]です"]), (2, 0, 1, ["日本の金利は"]), (2, 1, 2, ["およそ[1.5%]"]), (2, 2, 3, ["アメリカは"]), (2, 3, 4, ["およそ[4%]"]), (3, 0, 1, ["同じお金を", "預けるなら"]), (3, 1, 2, ["[増えやすい方]に"]), (3, 2, 3, ["人が集まります"]),
    (4, 0, 1, ["そのとき"]), (4, 1, 2, ["[円を売って]"]), (4, 2, 3, ["[ドルを買います]"]), (5, 0, 1, ["売られた[円]は", "[安く]なり"]), (5, 1, 2, ["[海外から買う物]は"]), (5, 2, 3, ["[高く]なります"]), (6, 0, 1, ["お金は"]), (6, 1, 2, ["[増えやすい場所]へ"]), (6, 2, 3, ["[動く]のです。"])],
   [(0, 0, 1, ["Why is the Japanese yen", "[so weak?]"]), (1, 0, .5, ["One [big reason]"]), (1, .5, 1, ["money is", "[moving out]"]), (2, 0, .52, ["Interest rates", "in [Japan]"]), (2, .52, 1, ["are about", "[1.5 percent]"]), (2, 1, 2, ["In [America]", "about [4]"]), (3, 0, 1, ["If you can earn", "[more over there]"]), (3, 1, 2, ["you [move your money]", "there"]), (4, 0, 1, ["To do that"]), (4, 1, 1.5, ["people [sell yen]"]), (4, 1.5, 2, ["and [buy dollars]"]),
    (5, 0, 1, ["So the yen", "gets [cheaper]"]), (5, 1, 1.6, ["and everything", "Japan [imports]"]), (5, 1.6, 2, ["[costs more]"]), (6, 0, 1, ["Money goes", "[where it can grow.]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 140), L("円安は", "WHY IS THE YEN"), L(170, 116), k); text(im, (540, 310), L("[なぜ起こる?]", "[SO WEAK?!]"), L(150, 156), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= EV["drop"]:
        title(im, t)
        if EV["fall"] + .3 < t < c[1]: shout(im, (800, 480), L("ゴロゴロ〜!", "NOOO!"), L(92, 130), q(EV["fall"] + .3) * w, -8); m = at("m", t); bubble(im, (330, 1010), L("円が〜!", "My yen!"), 70, q(EV["fall"] + .5), (m[0], m[1] + 10))
    elif t < c[2]:
        if t < EV["move"]: h = at("hs", t); bubble(im, (600, 470), L("みんな、どこへ?", "Where are you going?"), L(82, 70), q(c[1] + .1), (h[0], h[1] + 40))
        else: shout(im, (540, 250), L("お金の引っ越し!!", "MONEY IS MOVING!!"), L(130, 145), q(EV["move"]) * w, 4)
    elif t < c[3]:
        j, u = at("j", t), at("u", t); tag(im, (540, 150), L("金利くらべ", "INTEREST RATES"), L(110, 96), q(c[2] + .05), "#1A1420", YE)
        tag(im, (j[0], j[1] - 130), L("日本", "JAPAN"), 64, q(c[2] + .15), "#E0263C"); tag(im, (u[0], u[1] - 170), L("アメリカ", "USA"), 64, q(c[2] + .25), "#3A6FD8")
        if t > EV["jp"]: shout(im, (j[0], j[1] - 10), "1.5%", 110, q(EV["jp"]), -4, "#FFFFFF", "#E0263C")
        if t > EV["us"]: shout(im, (u[0], u[1] - 30), "4%!!", 190, q(EV["us"]) * w, 5, "#FFE03A", "#3A6FD8")
        note(im, L("※2026年12月の政策金利の目安", "*Approx. policy rates, December 2026"))
    elif t < c[4]:
        a = at("a", t); shout(im, (a[0] + 30, a[1] - 60), L("ちょっと…", "MEH..."), L(74, 90), q(c[3] + .2), -6, "#8E9BC9")
        if t > EV["gro"]: shout(im, (540, 230), L("グングン!!", "GROWING!!"), L(190, 190), q(EV["gro"]) * w, 5, "#1FBF5B")
    elif t < c[5]:
        m = at("m", t); tag(im, (m[0], m[1] - 60), L("両替", "EXCHANGE"), 84, q(c[4] + .05), "#8338EC")
        if t > EV["sel"]: l = at("l", t); tag(im, (max(210, l[0]), 700), L("円を売る", "SELL YEN"), 66, q(EV["sel"]), "#E08A00")
        if t > EV["buyd"]: r = at("r", t); tag(im, (min(850, r[0]), 700), L("ドルを買う", "BUY USD"), 66, q(EV["buyd"]), "#1F9D5B"); shout(im, (540, 230), L("チャリーン!!", "KA-CHING!!"), L(160, 180), q(EV["buyd"]) * w, 5, "#1FBF5B")
    elif t < c[6]:
        if t < EV["imp"] - .1: shout(im, (540, 260), L("円の値段ダウン…", "YEN GOES DOWN..."), L(120, 140), q(EV["che"]), -4, "#3A6FD8"); 
        else:
            shout(im, (540, 200), L("円は安く↓", "CHEAPER YEN"), L(130, 130), 1, -3, "#3A6FD8")
            if t > EV["pri"]: shout(im, (540, 960), L("輸入品は値上がり!!", "IMPORTS COST MORE!!"), L(112, 116), q(EV["pri"]) * w, 3)
            else: tag(im, (540, 1000), L("海外から買う物", "IMPORTED STUFF"), 80, q(EV["imp"]), "#1A1420", YE)
        note(im, L("※円安の理由は、金利差のほかにもあります", "*Rates are a big reason, but not the only one"))
    else:
        shout(im, (540, 210), L("お金は木を選ぶ?", "MONEY PICKS THE TREE"), L(130, 118), q(c[6] + .1), -3, "#3A86FF") if t < EV["tr"] else shout(im, (540, 210), L("増える場所へ!!", "WHERE IT GROWS!!"), L(150, 150), q(EV["tr"]) * w, 5, "#1FBF5B")
MUSIC = ([(57, 60, 64, 69), (65, 69, 72, 77), (60, 64, 67, 72), (67, 71, 74, 79)], [0, 1, 2, None, 3, 2, None, 1], 0)
def s_steps(t, d, g=.4): [s_thud(t + .16 * k, g * (1 if k % 2 else .7)) for k in range(int(d / .16))]
def sound():
    c, e = EV["cut"], EV; s_boom(.02, .7); n = int((c[1] - e["fall"] - .3) / .3); [s_boing(e["fall"] + .3 * k, 420 - 28 * k, .28) for k in range(n)]; s_boom(c[1] - .4, .6)
    s_whoosh(c[1] - .05, .3, .3); s_steps(c[1] + .1, c[2] - c[1] - .3, .4); s_boom(e["move"], .8); s_ring(e["move"] + .05, .4, .05)
    s_whoosh(c[2] - .05, .3, .3); [s_coin(e["jp"] + .07 * k, .16) for k in range(3)]; s_ng(e["jp"] + .4, .15); s_boom(e["us"], 1); [s_coin(e["us"] + .07 * k, .2) for k in range(8)]; s_tada(e["us"] + .1, .1)
    s_whoosh(c[3] - .05, .3, .3); s_riser(e["gro"] - .6, .6, .3); s_boom(e["gro"], .7); s_glint(e["gro"] + .05, .13); s_steps(e["col"] - .2, .6, .4)
    s_whoosh(c[4] - .05, .3, .3); [s_pop(e["sel"] - .1 + .45 * k, 380 - 40 * k, .3) for k in range(3) if e["sel"] + .45 * k < c[5] - .2]; s_ring(e["buyd"] - .02, .25, .08); s_coin(e["buyd"], .35); s_tada(e["buyd"] + .05, .14)
    s_sad(e["che"], .24); s_whoosh(e["imp"] - .15, .4, .3); s_boom(e["pri"], .9); [s_pop(e["pri"] + .08 * k, 500 + 140 * k, .25) for k in range(3)]; s_whoosh(c[6] - .05, .3, .3); s_riser(e["tr"] - .4, .4, .25); s_tada(e["tr"], .15); s_steps(e["mv"] - .4, .6, .35); s_boom(e["mv"], .6); [s_coin(e["mv"] + .15 * k, .14) for k in range(5)]; s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .2, 0), (e["us"] - .15, e["us"], 0), (e["che"], e["imp"] - .1, .15), (e["pri"] - .12, e["pri"], 0), (e["tr"] - .15, e["tr"], 0))
