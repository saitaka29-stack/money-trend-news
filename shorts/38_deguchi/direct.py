"""出口の看板：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[この扉]を開けた", "お客さんは"]), (0, 1, 2, ["まんまと", "[だまされました]"]), (1, 0, 1, ["昔、"]), (1, 1, 1.45, ["[ニューヨーク]に"]), (1, 1.45, 2, ["[大人気の博物館]が", "ありました"]), (2, 0, 2, ["でも、お客さんが", "なかなか[帰らず]"]), (2, 2, 3, ["外の人が[入れません]"]), (3, 0, 1, ["そこで[館長]は"]), (3, 1, 2, ["[「イーグレスはこちら」]"]), (3, 2, 3, ["という看板を出したと", "言われています"]),
    (4, 0, 1, ["[珍しい動物]かと", "思って進むと"]), (4, 1, 2, ["そこは[外]"]), (4, 2, 3.35, ["イーグレスは、英語で"]), (4, 3.35, 4, ["[「出口」]のことでした"]), (5, 0, .4, ["[中が空けば]"]), (5, .4, 1, ["[次のお客さん]が", "入れる"]), (6, 0, 1, ["[売上]は"]), (6, 1, 2, ["[広さ]だけでなく"]), (6, 2, 3, ["[入れ替わり]で決まる"])],
   [(0, 0, 1, ["Walk through", "[this door]"]), (0, 1, 2, ["and you've been", "[tricked]"]), (1, 0, 1, ["Long ago,"]), (1, 1, 2, ["New York had a hugely", "[popular museum]"]), (2, 0, 1, ["But visitors", "[wouldn't leave,]"]), (2, 1, 2, ["so [nobody else]", "could get in"]), (3, 0, 1, ["So, the story goes,"]), (3, 1, 2, ["the owner", "[put up a sign]"]), (3, 2, 3, ["[This way]", "[to the Egress]"]),
    (4, 0, 1, ["A [rare animal?]"]), (4, 1, 2, ["[Nope.]"]), (4, 2, 3, ["They were [outside]"]), (4, 3, 4, ["Egress just", "means [exit]"]), (5, 0, .4, ["[Empty the room,]"]), (5, .4, 1, ["and the [next customers]", "can come in"]), (6, 0, 1, ["Sales aren't just", "about [space]"]), (6, 1, 2, ["They're about", "[turnover]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), L("この扉を開けたら", "DON'T OPEN"), L(120, 144), k); text(im, (540, 330), L("[だまされる!?]", "[THIS DOOR?!]"), L(150, 144), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= EV["drop"]:
        title(im, t); a = at("g", t)
        if t < EV["tr"] or t >= EV["drop"]: tag(im, (a[0], a[1] - 25), L("この先、イーグレス", "TO THE EGRESS"), L(64, 72), 1, "#B3202E")
        elif t > EV["tr"] + .4: o = at("o", t); shout(im, (250, 1010), L("バタン!", "SLAM!"), L(110, 130), q(EV["tr"] + .35) * w, 9); bubble(im, (800, 1020), L("え、外!?", "Outside?!"), 66, q(EV["tr"] + .55), (o[0] + 40, o[1] + 20), True)
    elif t < c[2]:
        tag(im, (540, 130), L("昔のニューヨーク", "OLD NEW YORK"), 88, q(c[1] + .05), "#3A6FD8")
        if t > c[1] + 1.2: shout(im, (540, 310), L("大人気!!", "SO POPULAR!!"), L(190, 170), q(c[1] + 1.2) * w, 6, "#FF3D7F")
    elif t < c[3]:
        if t < EV["jam"] - .05: shout(im, (540, 230), L("帰らない…!", "THEY WON'T LEAVE"), L(170, 135), q(c[2] + .1) * w, 5, "#FF7A00")
        else: shout(im, (540, 170), L("満員!!", "PACKED!!"), L(200, 220), q(EV["jam"]) * w, 5); o = at("o", t); bubble(im, (400, 1060), L("早く入れて!", "Let us in!"), 66, q(EV["jam"] + .3), (o[0], o[1] + 20), True) if t > EV["jam"] + .3 else None
    elif t < c[4]:
        o = at("o", t)
        if t < EV["put"] - .2: shout(im, (540, 260), L("ひらめいた!", "BIG IDEA!"), L(165, 200), q(c[3] + .15) * w, 6, "#FFE03A", "#5B3FA8")
        elif t > EV["put"] + .55: bubble(im, (330, 880), L("ふっふっふ", "Heh heh heh"), 56, q(EV["put"] + .55), (o[0], o[1] - 10))
        note(im, L("※有名な逸話で、細部には諸説あります", "*A famous anecdote; details vary"))
    elif t < c[5]:
        if t < EV["soto"] - .12: text(im, (540, 120), L("[イーグレス]って何?", "WHAT'S AN [EGRESS?]"), L(100, 84), q(c[4] + .05))
        else:
            o = at("o", t)
            if t < EV["imi"]: shout(im, (540, 250), L("外だった!!", "OUTSIDE!!"), L(180, 210), q(EV["soto"] + .1) * w, 7, "#3A86FF"); shout(im, (260, 560), L("バタン!", "SLAM!"), 120, q(EV["soto"] + .6), -8) if t > EV["soto"] + .6 else None
            else: shout(im, (540, 250), L("イーグレス=出口!!", "EGRESS = EXIT!!"), L(112, 158), q(EV["imi"]) * w, 5)
            if t > EV["soto"] + .9: bubble(im, (760, 480), L("やられた…", "Got me..."), 60, q(EV["soto"] + .9), (o[0], o[1]))
    elif t < c[6]:
        tag(im, (250, 395), L("入口", "IN"), 84, q(c[5] + .1), "#1FA855"); tag(im, (830, 395), L("出口", "OUT"), 84, q(c[5] + .2), "#E0263C")
        if t > EV["next"]: shout(im, (540, 185), L("次の方どうぞ!!", "NEXT, PLEASE!!"), L(136, 160), q(EV["next"]) * w, 4, "#FF7A00")
    else:
        if t < EV["rot"]: text(im, (540, 230), L("売上=[広さ]だけ?", "SALES = [SPACE?]"), L(120, 120), q(c[6] + .05))
        else: shout(im, (540, 230), L("回転率!!", "TURNOVER!!"), L(230, 200), q(EV["rot"], .12) * w, 6)
MUSIC = ([(60, 64, 67, 72), (57, 61, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 2, 1, 2, 3, 2, 1, 2], 0)     # サーカス風
def sound():
    c, e = EV["cut"], EV; s_glint(0, .12); s_pop(.02, 420, .25); s_riser(max(0, e["tr"] - .7), .68, .28); s_whoosh(e["tr"] - .05, .5, .35); s_thud(e["tr"] + .35, 1); s_boom(e["tr"] + .35, .8); s_boing(e["tr"] + .5, 240, .22)
    s_tada(c[1] + .05, .14); [s_pop(c[1] + .25 + k * .12, 420 + 70 * k, .2) for k in range(5)]; s_tada(c[1] + 1.2, .1)
    [s_tick(c[2] + .1 + k * .16, .16) for k in range(int((e["jam"] - c[2] - .1) / .16))]; s_boing(c[2] + .1, 220, .2); s_thud(e["jam"], .8); [s_thud(e["jam"] + .3 + k * .2, .45) for k in range(4)]
    s_glint(c[3] + .15, .12); s_whoosh(e["put"] - .25, .45, .25); s_boom(e["put"], 1); s_thud(e["put"], 1); s_boing(e["put"] + .55, 180, .22)
    s_pop(c[4] + .1, 380, .25); s_boing(c[4] + .25, 420, .25); s_riser(e["soto"] - .45, .42, .28); s_whoosh(e["soto"], .5, .35); s_thud(e["soto"] + .6, 1); s_boom(e["soto"] + .6, .7); s_sad(e["soto"] + .95, .13); s_boom(e["imi"], .9); s_glint(e["imi"] + .1, .1)
    s_whoosh(c[5], .4, .3); s_ok(e["next"], .2); [s_coin(e["next"] + .15 + k * .22, .12) for k in range(4)]; s_pop(c[6] + .05, 440, .25); s_boing(c[6] + .2, 300, .18); s_riser(e["rot"] - .25, .23, .3); s_boom(e["rot"], .9); s_tada(e["rot"] + .05, .16); [s_coin(e["rot"] + .3 + k * .2, .1) for k in range(4)]; s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (e["tr"] - .1, e["tr"] + .5, 0), (e["put"] - .25, e["put"] + .2, 0), (e["soto"] - .1, e["imi"], .12), (e["rot"] - .25, e["rot"], 0))
