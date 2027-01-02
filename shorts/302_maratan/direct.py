"""マーラータン：描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[マーラータン]は、", "なぜ[人気?]"]), (1, 0, 2, ["実は、[中身]を決めるのは"]), (1, 2, 3, ["[お店]ではなく、"]), (1, 3, 4, ["[あなた]です"]), (2, 0, 1, ["[50種類以上]の具材から"]), (2, 1, 2, ["[好きな物]を選べる", "お店もあります"]), (3, 0, 2, ["値段は、[重さ]で決まる"]), (3, 2, 4, ["入れるほど、", "[高くなる]んです"]),
    (4, 0, 2, ["それでも、", "[自分で選んだ]から"]), (4, 2, 3, ["[納得しやすい]"]), (5, 0, 2, ["しかも、[全員ちがう一杯]に", "なるから"]), (5, 2, 3, ["[写真]を見せたくなる"]), (6, 0, 1, ["[選ぶ楽しさ]が、"]), (6, 1, 2, ["[売上]にも、"]), (6, 2, 3, ["[宣伝]にもなっています"])],
    [(0, 0, .55, ["Why are [so many people]", "in Japan"]), (0, .55, 1, ["lining up for", "this [spicy soup?]"]), (1, 0, .74, ["Because the shop", "[doesn't decide]"]), (1, .74, 1, ["[You do.]"]), (2, 0, .5, ["Some shops let you"]), (2, .5, 1, ["pick from over", "[50 ingredients]"]), (3, 0, 1, ["The price depends", "on [weight]"]), (3, 1, 2, ["The more you add,", "[the more you pay]"]),
     (4, 0, 1, ["But you [chose it]", "[yourself,]"]), (4, 1, 2, ["so it [feels fair]"]), (5, 0, 1, ["And every bowl", "is [different,]"]), (5, 1, 2, ["so people want to", "[share a photo]"]), (6, 0, 1, ["The [fun of choosing]", "brings in [sales,]"]), (6, 1, 2, ["and [free advertising]"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 150), L("マーラータンは", "MALATANG:"), L(136, 140), k); text(im, (540, 310), L("[なぜ人気!?]", "[WHY SO POPULAR?]"), L(156, 104), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t)
    elif t < c[2]:
        if t < e["you"]: tag(im, (540, 215), L("中身を決めるのは…", "WHO DECIDES?"), 100, q(c[1] + .05), "#FF3D7F")
        else: shout(im, (540, 240), L("あなた!!", "YOU!!"), L(220, 280), q(e["you"]) * w, 4)
    elif t < c[3]: shout(im, (540, 215), L("50種類以上!!", "OVER 50!!"), L(166, 210), q(c[2] + .1) * w, 3); note(im, L("※具材の数はお店によって違います", "* Varies by shop"))
    elif t < c[4]:
        if t < e["adds"][3] + .3: tag(im, (540, 215), L("値段は「重さ」", "PRICED BY WEIGHT"), L(108, 90), q(c[3] + .05), "#2F9E5B")
        else: shout(im, (540, 215), L("入れすぎた!?", "TOO MUCH?!"), L(160, 190), q(e["adds"][3] + .3) * w, -4)
        note(im, L("※値段はイメージです", "* Example prices"))
    elif t < c[5]:
        if t < e["fair"]: shout(im, (540, 215), L("自分だけの一杯!", "MY OWN BOWL!"), L(134, 170), q(e["own"]) * w, 4, "#FF3D7F")
        else: shout(im, (540, 215), L("なら、納得!", "WORTH IT!"), L(170, 210), q(e["fair"]) * w, -3)
    elif t < c[6]:
        if t < e["snap"]: tag(im, (540, 215), L("全員ちがう!", "ALL DIFFERENT!"), L(124, 100), q(e["diff"] - .2), "#3A6FD8")
        else: shout(im, (540, 215), L("パシャ!!", "SNAP!!"), L(200, 230), q(e["snap"]) * w, 4)
        u = t - e["snap"]
        if 0 <= u < .17: im.paste(Image.blend(im, Image.new("RGB", im.size, "#FFFFFF"), .75 if u < .09 else .35))
    elif t < e["sale"]: tag(im, (540, 215), L("選ぶ楽しさが…", "THE FUN OF CHOOSING"), L(108, 84), q(c[6] + .05), "#D9861F")
    elif t < e["free"]: shout(im, (540, 215), L("売上アップ!!", "SALES UP!!"), L(160, 200), q(e["sale"]) * w, 4)
    else: shout(im, (540, 215), L("宣伝にもなる!!", "FREE ADS TOO!!"), L(140, 170), q(e["free"]) * w, -3, "#FF3D7F")
MUSIC = ([(57, 60, 64, 69), (55, 59, 62, 67), (53, 57, 60, 65), (52, 56, 59, 64)], [0, 3, None, 2, 3, None, 1, 2], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(.18, .7); s_boing(.3, 250, .3); [s_pop(.6 + .2 * k, 400 + 50 * k, .22) for k in range(4)]; s_pop(c[1] + .05, 360); s_ng(e["no"], .25); s_riser(e["you"] - .35, .3, .2); s_boom(e["you"], .8); s_tada(e["you"] + .05, .2)
    [s_pop(c[2] + .025 * k, 300 + 30 * k, .12) for k in range(20)]; s_glint(e["pick"], .1); [s_tick(e["pick"] + .22 * k, .25) for k in range(5)]
    [(s_whoosh(a - .2, .3, .3), s_thud(a + .3, .35), s_tick(a + .36, .2), s_coin(a + .4, .09)) for a in e["adds"]]; s_ng(e["adds"][3] + .45, .15)
    s_glint(e["own"], .13); s_ok(e["fair"], .2); [s_pop(c[5] + .1 * k + .05, 380 + 70 * k, .28) for k in range(3)]; [(s_tick(e["snap"] + .14 * k, .5), s_ring(e["snap"] + .14 * k, .06, .04)) for k in range(3)]; s_glint(e["snap"] + .1, .1)
    s_boom(e["sale"], .6); [s_coin(e["sale"] + .13 * k, .09) for k in range(7)]; s_tada(e["free"], .18); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["no"], e["you"] - .02, .08), (e["adds"][3] + .1, e["adds"][3] + .35, 0), (e["snap"] - .15, e["snap"], 0), (e["sale"] - .2, e["sale"], 0))
