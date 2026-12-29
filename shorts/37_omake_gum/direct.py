"""おまけに負けた商品：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[おまけ]に負けて"]), (0, 1, 2, ["[消えた商品]が", "あります"]), (1, 0, 2, ["1891年、[アメリカ]で"]), (1, 2, 3, ["ある男が[石けん]を", "売り始めました"]), (2, 0, 1, ["[おまけ]に付けたのは"]), (2, 1, 2, ["お菓子作りに使う"]), (2, 2, 3, ["[ふくらし粉]"]), (3, 0, 1, ["すると男は"]), (3, 1, 2, ["[石けんをやめて]"]), (3, 2, 3, ["[ふくらし粉]を", "売り始めます"]),
    (4, 0, 1, ["今度は"]), (4, 1, 2, ["おまけに[ガムを2つ]"]), (4, 2, 3, ["これがまた", "[人気]になりました"]), (5, 0, 1, ["そこで男は"]), (5, 1, 2, ["[ガムを主役]に変え"]), (5, 2, 3, ["[世界的なガム会社]を", "作ったんです"]), (6, 0, 1, ["[次の主力商品]は"]), (6, 1, 2, ["[お客さんの反応]が", "教えてくれる"])],
   [(0, 0, .5, ["This product [lost]"]), (0, .5, 1, ["to its own", "[free gift]"]), (1, 0, 1, ["In [1891],"]), (1, 1, 2, ["a man in Chicago", "started selling [soap]"]), (2, 0, 1, ["His [free gift?]"]), (2, 1, 2, ["[Baking powder]"]), (3, 0, 1, ["So he [quit soap,]"]), (3, 1, 2, ["and sold", "[baking powder] instead"]),
    (4, 0, .22, ["Then he added"]), (4, .22, .64, ["[two packs of gum]", "for free"]), (4, .64, 1, ["And people", "[loved the gum]"]), (5, 0, 1, ["So he [switched again,]"]), (5, 1, 2, ["and built a", "[world-famous]", "gum company"]), (6, 0, .45, ["Your [customers]", "will show you"]), (6, .45, 1, ["your next", "[big product]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), L("おまけに負けて", "BEATEN BY ITS OWN"), L(130, 100), k); text(im, (540, 330), L("[消えた商品!?]", "[FREE GIFT?!]"), L(152, 146), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= EV["drop"]:
        title(im, t); on = EV["kick"] <= t < c[1]
        if on: shout(im, (300, 560), L("ドカーン!!", "KA-POW!!"), L(140, 170), q(EV["kick"], .12) * w, 10)
        tag(im, (540, 1318), L("おまけ", "FREE GIFT") if on else L("商品", "PRODUCT"), 84, 1, "#1FA855" if on else "#3A6FD8")
    elif t < c[2]:
        tag(im, (540, 130), L("1891年 アメリカ", "CHICAGO, 1891"), 88, q(c[1] + .05), "#8E5528"); m = at("m", t)
        if t > c[1] + .9: bubble(im, (330, 420), L("石けんだよ～!", "Get your soap!"), 64, q(c[1] + .9), (m[0], m[1]))
    elif t < c[3]:
        a, b = at("s", t), at("c", t); tag(im, (a[0], a[1] - 20), L("商品", "PRODUCT"), 58, q(c[2] + .05), "#E8558C")
        if t < EV["new"]: shout(im, (540, 260), L("おまけは…?", "AND FOR FREE..."), L(150, 155), q(c[2] + .1) * w, 5, "#FF7A00")
        else: shout(im, (540, 260), L("ボフッ!!", "POOF!!"), L(200, 240), q(EV["new"], .12) * w, 8, "#3A86FF"); tag(im, (b[0], b[1] - 60), L("ふくらし粉", "BAKING POWDER"), L(60, 46), q(EV["new"] + .2), "#1FA855")
    elif t < c[4]:
        if t < EV["swap"]: tag(im, (540, 170), L("主役", "THE STAR"), 100, q(c[3] + .05), "#E8558C")
        else: shout(im, (540, 270), L("主役交代!!", "NEW STAR!!"), L(170, 210), q(EV["swap"], .12) * w, 7)
    elif t < c[5]:
        if t < EV["two"] - .15: tag(im, (540, 170), L("おまけ、第2弾", "FREE GIFT #2"), 92, q(c[4] + .05), "#1FA855")
        elif t < EV["love"]: shout(im, (540, 260), L("ガム×2!!", "GUM x2!!"), L(200, 240), q(EV["two"]) * w, 7, "#1FBF5B")
        else: shout(im, (540, 250), L("大人気!!", "SO POPULAR!!"), L(210, 190), q(EV["love"]) * w, 6, "#FF3D7F"); b = at("c", t); bubble(im, (540, 520), L("え、また?", "Wait... again?"), 62, q(EV["love"] + .4), (b[0], b[1] + 15))
    elif t < c[6]:
        if EV["main"] < t < EV["world"]: shout(im, (540, 230), L("また主役交代!!", "SWITCHED AGAIN!!"), L(130, 150), q(EV["main"], .12) * w, 6)
        elif t >= EV["world"]: shout(im, (540, 230), L("世界へ!!", "WORLDWIDE!!"), L(230, 200), q(EV["world"]) * w, 6, "#1FBF5B")
    else:
        if t < EV["tell"]: text(im, (540, 230), L("[次に売る物]は?", "[WHAT'S NEXT?]"), L(134, 126), q(c[6] + .05))
        else: a = at("c", t); shout(im, (540, 230), L("答えはお客さん!!", "ASK THE CROWD!!"), L(116, 160), q(EV["tell"]) * w, 5, "#FF3D7F"); bubble(im, (320, 560), L("これがいい!", "We want this!"), 64, q(EV["tell"] + .25), (a[0], a[1] - 5), True)
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (67, 71, 74, 79)], [0, 2, None, 3, 1, None, 2, 3], 0)     # 市場のにぎわい
def sound():
    c, e = EV["cut"], EV; s_pop(0, 420, .3); s_glint(.04, .08); s_whoosh(e["kick"] - .28, .5, .3); s_boom(e["kick"], L(.6, 1)); s_thud(e["kick"], L(.5, .8)); s_boing(e["kick"] + .12, 300, .3); s_tada(e["kick"] + .35, .09)
    s_whoosh(c[1], .35, .35); [s_pop(c[1] + .25 + k * .33, 620 + 70 * (k % 4), .13) for k in range(int((c[2] - c[1] - .3) / .33))]; s_coin(c[1] + .9, .12)
    s_boing(c[2] + .1, 420, .2); s_whoosh(e["new"] - .25, .4, .25); s_thud(e["new"], 1); s_boom(e["new"], .6); s_ok(e["new"] + .2, .16)
    s_tada(c[3] + .05, .07); s_whoosh(e["swap"] - .28, .5, .3); s_boom(e["swap"], 1); s_thud(e["swap"], .8); s_boing(e["swap"] + .12, 280, .3)
    s_pop(c[4] + .05, 520, .25); [(s_whoosh(e["two"] + .22 * k - .2, .3, .2), s_thud(e["two"] + .22 * k, .8), s_pop(e["two"] + .22 * k + .05, 560 + 140 * k, .3)) for k in (0, 1)]; s_tada(e["love"], .18); [s_pop(e["love"] + .1 + k * .13, 480 + 60 * k, .18) for k in range(5)]; s_boing(e["love"] + .4, 200, .2)
    s_riser(e["main"] - .35, .33, .3); s_boom(e["main"], 1); s_tada(e["main"] + .08, .16); s_whoosh(e["world"] - .1, .6, .5); s_glint(e["world"], .12); s_boom(e["world"], .6)
    s_pop(c[6] + .05, 440, .25); s_riser(e["tell"] - .28, .26, .3); s_boom(e["tell"], .8); s_tada(e["tell"] + .05, .16); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, e["kick"] + .2, .15), (e["new"] - .3, e["new"] + .1, 0), (e["swap"] - .3, e["swap"] + .1, 0), (e["main"] - .35, e["main"], 0), (e["tell"] - .28, e["tell"], 0))
