"""頼み方で値段が変わるコーヒー：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["同じコーヒーなのに"]), (0, 1, 2, ["[頼み方]で"]), (0, 2, 3, ["値段が[5倍]変わります"]), (1, 0, 1, ["フランスのカフェに"]), (1, 1, 2, ["[本当にあった]", "値段表です"]), (2, 0, 1, ["「コーヒー」と", "だけ言うと"]), (2, 1, 2, ["およそ[千円]"]), (3, 0, 1, ["[「お願いします」]を", "つけると"]), (3, 1, 2, ["およそ[600円]"]),
    (4, 0, 1, ["[「こんにちは」]を", "つけると"]), (4, 1, 2, ["なんと"]), (4, 2, 3, ["およそ[200円]"]), (5, 0, 1, ["でも実は"]), (5, 1, 2, ["千円を", "払わされた人は"]), (5, 2, 3, ["[一人もいません]"]), (6, 0, 1, ["[冗談の値段表]が"]), (6, 1, 2, ["お客さんを", "[礼儀正しく]した"]), (6, 2, 3, ["値段は"]), (6, 3, 4, ["[メッセージ]に", "なるんです。"])],
   [(0, 0, 1, ["[Same coffee]"]), (0, 1, 2, ["But the price changes"]), (0, 2, 3, ["with [how you ask]"]), (1, 0, 1, ["This was a", "[real price list]"]), (1, 1, 2, ["at a cafe in [France]"]), (2, 0, 1, ['Just say, "Coffee."']), (2, 1, 2, ["That's almost [$10]"]), (3, 0, 1, ["Add the word", "[please]"]), (3, 1, 2, ["Now it's about [$6]"]),
    (4, 0, 1, ["Say [hello] too"]), (4, 1, 2, ["and it drops", "to about [$2]"]), (5, 0, 1, ["But here's the twist"]), (5, 1, 2, ["[Nobody] was", "ever charged"]), (5, 2, 3, ["the rude price"]), (6, 0, 1, ["It was a [joke]"]), (6, 1, 2, ["and it made", "customers [nicer]"]), (6, 2, 3, ["A price can", "[send a message.]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), L("同じコーヒーが", "SAME COFFEE"), L(120, 124), k); text(im, (540, 335), L("[5倍の値段!?]", "[5X THE PRICE?!]"), L(152, 112), k)
def board(im, t):
    """黒板の値段表"""
    if not at("l0", t) or t < EV["cut"][1] + .22: return
    d = ImageDraw.Draw(im); w = at("r0", t)[0] - at("l0", t)[0]; f = font(max(8, int(w * .088)))
    for i, (a, b) in enumerate(zip(L(("「コーヒー」", "＋お願いします", "＋こんにちは"), ('"Coffee."', "+ please", "+ hello")), ("7€", "4.25€", "1.40€"))): d.text(at(f"l{i}", t), a, font=f, fill=WH, anchor="lm"); d.text(at(f"r{i}", t), b, font=f, fill=YE, anchor="rm")
def draw(im, t):
    t = fidx(t) / T["fps"]; board(im, t); c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= EV["drop"]:
        title(im, t); a, b = at("a", t), at("b", t)
        if a: tag(im, (a[0], a[1]), L("約1000円", "ABOUT $10"), L(74, 66), q(.02) if t < 1 else w if EV["five"] < t < c[1] else 1, "#E0263C"); tag(im, (b[0], b[1]), L("約200円", "ABOUT $2"), L(74, 66), q(.02) if t < 1 else w if EV["five"] < t < c[1] else 1, "#1FA855")
        note(im, L("※当時のレートでの目安", "*Converted at the 2013 rate"))
    elif t < c[2]:
        tag(im, (540, 130), L("フランス・2013年", "FRANCE, 2013"), 86, q(c[1] + .05), "#3A6FD8")
    elif t < c[5]:
        i = 0 if t < c[3] else 1 if t < c[4] else 2; p = EV[("p1", "p2", "p3")[i]]; m = at("me", t)
        if t < p - .16:
            s = (L("コーヒー。", "Coffee."), L("お願いします", "Coffee, please."), L("こんにちは!", "Hello! Coffee, please."))[i]; bubble(im, (540, 330), s, (120, L(110, 92), L(120, 74))[i], q(c[2 + i] + .06), (m[0] + 40, m[1] - 10), i == 0)
        else:
            s = (L("高っ!!", "OUCH!!"), L("下がった!", "CHEAPER!"), L("安っ!!", "SO CHEAP!!"))[i]; shout(im, (L(300, 270), 800), s, L(130, 130), q(p + .1) * w, 9, ("#FF3B3B", "#FF7A00", "#1FBF5B")[i])
        note(im, (L("※7ユーロ", "*€7.00"), L("※4.25ユーロ", "*€4.25"), L("※1.40ユーロ", "*€1.40"))[i] + L("。当時のレートでの目安", " at the 2013 rate"))
    elif t < c[6]:
        if t < EV["zero"]: shout(im, (540, 240), L("でも、実は…", "PLOT TWIST..."), L(160, 175), q(c[5] + .05), 4, "#FFE03A", "#2B3266")
        else: shout(im, (540, 250), L("払った人、0人!!", "NOBODY PAID IT!!"), L(118, 142), q(EV["zero"]) * w, 5)
        note(im, L("※お店の主人の話による", "*According to the cafe owner"))
    elif t < EV["msg"] - .1:
        if t < EV["nice"]: shout(im, (540, 240), L("冗談でした!", "JUST A JOKE!"), L(170, 185), q(c[6] + .05) * w, 6, "#FF7A00")
        elif t > EV["nice"] + .15: bubble(im, (540, 1060), L("こんにちは! お願いします!", "Hello! Coffee, please!"), 60, q(EV["nice"] + .15))
    else:
        b = at("tg", t); shout(im, (540, 200), L("値段=メッセージ!!", "PRICE = MESSAGE!!"), L(108, 146), q(EV["msg"]) * w, 4)
        if t > EV["msg"] + .3: bubble(im, (540, 480), L("やさしく頼んでね", "Be nice!"), L(74, 96), q(EV["msg"] + .3), (b[0], b[1] + 5))
MUSIC = ([(60, 64, 67, 71), (69, 72, 76, 79), (62, 65, 69, 72), (67, 71, 74, 77)], [0, None, 2, 1, 3, None, 1, 2], 0)     # カフェ風
def s_bell(t, g=.12): [add(sfx, t + k * .09, tone(f, .7, .18, BELL), g) for k, f in enumerate((1760, 2217))]
def sound():
    c, e = EV["cut"], EV; s_boom(0, .9); s_glint(.12, .06); s_pop(.02, 420, .2); s_riser(e["five"] - .35, .33, .3); s_boom(e["five"], .9); s_boing(e["five"] + .1, 330, .2)
    s_whoosh(c[1], .4, .35); s_bell(c[1] + .3); s_thud(c[1] + .35, .5)
    s_ng(c[2] + .06, .25); s_whoosh(e["p1"] - .2, .35, .2); s_thud(e["p1"], 1); s_boom(e["p1"], 1); s_ng(e["p1"] + .2, .2)
    s_pop(c[3] + .06, 520, .3); s_whoosh(e["p2"] - .1, .3, .2); s_thud(e["p2"], .8); s_coin(e["p2"] + .1, .22); s_pop(c[4] + .06, 640, .3); s_bell(c[4] + .1); s_riser(e["nan"], max(.2, e["p3"] - e["nan"]), .25); s_thud(e["p3"], .8); s_boom(e["p3"], .6); s_tada(e["p3"] + .08, .18); s_coin(e["p3"] + .1, .2)
    s_boing(c[5] + .05, 220, .25); [s_tick(c[5] + .3 + k * .22, .2) for k in range(int((e["zero"] - c[5] - .4) / .22))]; s_boom(e["zero"], 1); s_tada(e["zero"] + .1, .14); s_boing(c[6] + .05, 420, .25); s_whoosh(e["nice"] - .08, .4, .3); [s_pop(e["nice"] + .12 + k * .1, 480 + 80 * k, .22) for k in range(3)]; s_bell(e["nice"] + .5)
    s_whoosh(e["msg"] - .1, .3, .2); s_boom(e["msg"], .9); s_glint(e["msg"] + .1, .1); s_pop(e["msg"] + .3, 600, .3); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .4, 0), (e["five"] - .35, e["five"], 0), (c[2], e["p1"], .2), (e["p1"], c[3], .4), (e["nan"], e["p3"], .1), (c[5], e["zero"], .12), (e["msg"] - .3, e["msg"], 0))
