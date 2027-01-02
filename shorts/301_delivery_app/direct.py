"""配達アプリ：描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["配達アプリで", "[払ったお金]は、"]), (0, 1, 2, ["[誰に届く?]"]), (1, 0, 2, ["行き先は、[3つ]"]), (1, 2, 3, ["[お店]と、"]), (1, 3, 4, ["[配達する人]と、"]), (1, 4, 5, ["[アプリの会社]です"]), (2, 0, 2, ["お店は、[売上の35%]ほどを"]), (2, 2, 3, ["[手数料]に払うと", "言われています"]),
    (3, 0, 2, ["だから、店で食べるより"]), (3, 2, 3, ["[高い値段]のことも", "あるんです"]), (4, 0, 1, ["さらに[注文した人]も、"]), (4, 1, 2, ["[サービス料]などを", "払います"]), (5, 0, 2, ["つまりアプリは、", "お店とお客、"]), (5, 2, 3, ["[両方から]お金を", "受け取れる"]), (6, 0, 1, ["[強い]のは、"]), (6, 1, 2, ["人と人が[つながる場所]を"]), (6, 2, 3, ["[持つ会社]です"])],
    [(0, 0, .48, ["You order food", "on an app."]), (0, .48, 1, ["[Who gets]", "[your money?]"]), (1, 0, 1, ["It splits [three ways:]"]), (1, 1, 2, ["the [restaurant,]"]), (1, 2, 3, ["the [rider,]"]), (1, 3, 4, ["and the [app]"]), (2, 0, 1, ["In Japan,"]), (2, 1, 1.5, ["restaurants reportedly", "pay [about 35%]"]), (2, 1.5, 2, ["of the sale", "[as a fee]"]), (3, 0, .5, ["That's why", "the [same meal]"]), (3, .5, 1, ["can [cost more]", "than eating there"]),
     (4, 0, 1, ["And [you] pay too,"]), (4, 1, 2, ["with things like", "a [service fee]"]), (5, 0, .5, ["So the app can"]), (5, .5, 1, ["collect money", "from [both sides]"]), (6, 0, .45, ["The [real power]"]), (6, .45, 1, ["is owning the place", "where [people meet]"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), L("配達アプリの仕組み", "FOOD DELIVERY APPS:"), L(108, 88), k); text(im, (540, 320), L("[お金は誰の物!?]", "[WHO GETS PAID?]"), L(128, 112), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t)
    elif t < c[2]:
        if t < e["s"]: shout(im, (540, 230), L("3つに分かれる!", "SPLIT 3 WAYS!"), L(136, 170), q(c[1] + .1) * w, 4)
        else:
            a, s, col = (e["a"], L("③ アプリの会社", "3. THE APP"), "#D8324A") if t >= e["a"] else (e["r"], L("② 配達する人", "2. THE RIDER"), "#2F9E5B") if t >= e["r"] else (e["s"], L("① お店", "1. THE SHOP"), "#D9861F"); tag(im, (540, 215), s, 112, q(a), col)
    elif t < c[3]:
        if t < e["cutf"]: tag(im, (540, 215), L("お店の売上", "SHOP'S SALES"), 104, q(c[2] + .05), "#D9861F")
        else: shout(im, (540, 230), L("約35%が手数料!?", "ABOUT 35%?!"), L(126, 190), q(e["cutf"]) * w, 4)
        note(im, L("※報道などによる目安。店や契約で変わります", "* Reported estimate. Varies by shop and contract"))
    elif t < c[4]:
        if t < e["up"] - .05: tag(im, (540, 215), L("同じハンバーガー", "SAME BURGER"), 100, q(c[3] + .05), "#3A6FD8")
        else: shout(im, (540, 215), L("アプリは高い!?", "APP PRICE UP!"), L(136, 170), q(e["up"] - .05) * w, 4)
        tag(im, (280, 1485), L("お店で", "IN STORE"), 62, q(c[3] + .2), "#3A6FD8"); tag(im, (800, 1485), L("アプリで", "ON THE APP"), 62, q(c[3] + .3), "#D8324A"); note(im, L("※値段はイメージ。同じ値段の店もあります", "* Example prices. Some shops charge the same"))
    elif t < c[5]:
        if t < e["sv"]: tag(im, (540, 215), L("注文した人も…", "AND YOU..."), 104, q(c[4] + .05), "#D9861F")
        else: shout(im, (540, 230), L("ズシーン!!", "THUD!!"), L(180, 230), q(e["sv"]) * w, -4, "#5B6BD8")
    elif t < c[6]:
        if t < e["both"]: tag(im, (540, 215), L("アプリの立場は…", "SO THE APP..."), 100, q(c[5] + .05), "#3A6FD8")
        else: shout(im, (540, 230), L("両方から!!", "BOTH SIDES!!"), L(190, 190), q(e["both"]) * w, 4)
    elif t < e["hub"]: tag(im, (540, 215), L("一番の強みは…", "REAL POWER..."), 100, q(c[6] + .05), "#D9861F")
    else: shout(im, (540, 215), L("つながる場所!", "THE MEETING PLACE!"), L(146, 126), q(e["hub"]) * w, 4)
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)], [0, None, 2, 1, None, 3, 2, None], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_boing(.15, 280, .3); [s_coin(.3 + .24 * k, .1) for k in range(6)]; s_boom(c[1] + .1, .6)
    for k, a in enumerate((e["s"], e["r"], e["a"])): s_pop(a, 380 + 90 * k, .35); s_ok(a + .03, .12); [s_coin(a + .2 + .15 * j, .07) for j in range(2)]
    [s_coin(c[2] + .04 * k + .25, .05) for k in range(0, 20, 2)]; s_whoosh(e["cutf"] - .1, .6, .5); s_boom(e["cutf"], .8); [s_thud(e["cutf"] + .3 + .05 * k, .15) for k in range(7)]
    s_pop(c[3] + .1, 400); s_riser(e["up"] - .4, .35, .2); s_ng(e["up"], .2); s_boing(e["up"] + .1, 320, .2)
    [s_coin(e["too"] + .2 * k, .1) for k in range(4)]; s_whoosh(e["sv"] - .15, .4, .2); s_boom(e["sv"] + .05, 1.0); s_boing(e["sv"] + .15, 150, .25)
    [s_coin(c[5] + .3 + .2 * k, .09) for k in range(5)]; s_boom(e["both"], .8); s_tada(e["both"] + .05, .15); [s_coin(e["both"] + .2 + .13 * k, .09) for k in range(8)]
    s_glint(c[6] + .1, .1); [s_pop(e["hub"] - .3 + .1 * k, 400 + 60 * k, .25) for k in range(3)]; s_boom(e["hub"], .6); s_tada(e["last"], .13); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["cutf"] - .2, e["cutf"], 0), (e["up"] - .15, e["up"], 0), (e["sv"] - .15, e["sv"] + .5, .05), (e["both"] - .2, e["both"], 0), (e["hub"] - .2, e["hub"], 0))
