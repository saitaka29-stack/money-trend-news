"""LCC：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[LCC]って、"]), (0, 1, 2, ["[同じ飛行機]なのに"]), (0, 2, 3, ["[なんで安い]の?"]), (1, 0, 1, ["ひみつは、"]), (1, 1, 2, ["[席の数]"]), (2, 0, 1, ["[同じ型]の飛行機でも"]), (2, 1, 2, ["大手の[146席]に対して"]), (2, 2, 3, ["[LCC]は、"]), (2, 3, 4, ["およそ[180席]の", "例があります"]),
    (3, 0, 1, ["飛行機を1回", "[飛ばすお金]を"]), (3, 1, 2, ["[みんなで割る]と"]), (3, 2, 3, ["[人数が多い]ほど"]), (3, 3, 4, ["[1人分]は安くなる"]), (4, 0, 1, ["しかも、"]), (4, 1, 2, ["着いたら[30分]ほどで"]), (4, 2, 3, ["[また出発]"]), (5, 0, 1, ["1日に[何度も]飛んで"]), (5, 1, 2, ["さらに[大勢で割る]", "んです"]), (6, 0, 1, ["安さの[正体]は、"]), (6, 1, 2, ["[割り算]だった"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "LCCは", 140, k); text(im, (540, 316), "[なぜ安い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t); tag(im, (210, 610), "大手", 62, 1, "#5A6BD8"); tag(im, (190, 1020), "LCC", 62, 1, "#2FA36B"); note(im, "※値段は例です")
    elif t < c[2]:
        if t < e["seat"] - .05: tag(im, (540, 215), "ひみつは…", 110, q(c[1] + .03), "#2FA36B")
        else: shout(im, (540, 225), "席の数!!", 185, q(e["seat"]) * w, -4)
    elif t < e["big"] - .1: note(im, "※エアバスA320の場合")
    elif t < c[3]:
        n = round(146 * ease_(t, e["big"] - .1, 1.0)); u = t > e["lcc"] - .05
        if not u: tag(im, (540, 215), "大手の一例", 100, q(e["big"]), "#5A6BD8"); shout(im, (540, 480), f"{n}席", 190, q(e["big"]) * w, -4, "#5A6BD8")
        else:
            tag(im, (250, 130), "大手の一例", 72, 1, "#5A6BD8"); shout(im, (790, 135), "146席", 130, 1, -4, "#5A6BD8"); m = round(180 * ease_(t, e["lcc"] + .1, 1.15)); tag(im, (180, 1000), "LCC", 76, q(e["lcc"]), "#2FA36B"); shout(im, (720, 1010), f"約{m}席!" if t > e["n180"] else f"{m}席", 140, q(e["lcc"]) * w, 4)
        note(im, "※エアバスA320の例。146席は上位クラス8席を含む")
    elif t < c[4]:
        if t < e["share"]: shout(im, (540, 225), "重すぎる…", 155, q(c[3] + .1) * w, -4, "#C9D4FF", "#2B3266")
        elif t < e["many"] - .05: tag(im, (540, 215), "2人で割ると…", 100, q(e["share"]), "#E0483C")
        elif t < e["cheap"] - .05: shout(im, (540, 225), "みんなで割る!", 133, q(e["many"]) * w, 4, "#FF7A00")
        else: shout(im, (540, 225), "1人分が軽い!!", 130, q(e["cheap"]) * w, -4)
        note(im, "※イメージです")
    elif t < c[5]:
        if t < e["arr"]: tag(im, (540, 215), "しかも!", 120, q(c[4] + .05), "#3A86FF")
        elif t < e["dep"] - .05: shout(im, (540, 225), "たった30分!", 150, q(e["arr"]) * w, -4, "#FF7A00")
        else: shout(im, (540, 225), "また出発!!", 170, q(e["dep"]) * w, 5)
        note(im, "※30分は一般的な目安です")
    elif t < c[6]:
        i = min(3, int((t - c[5]) / (c[6] - c[5]) * 4)); a = c[5] + i * (c[6] - c[5]) / 4; shout(im, (540, 225), f"{i + 1}便目!", 190, q(a, .15) * w, (-5, 5)[i % 2], ("#FF3B3B", "#FF7A00", "#35A65A", "#8338EC")[i]); note(im, "※便の数はイメージです")
    elif t < e["div"] - .05: tag(im, (540, 215), "つまり…", 110, q(c[6] + .03), "#8338EC")
    else: shout(im, (540, 225), "割り算!!", 190, q(e["div"]) * w, 4)

# ---------- 音 ----------
MUSIC = ([(65, 69, 72, 76), (67, 71, 74, 79), (64, 67, 71, 76), (69, 72, 76, 81)], [0, 1, 2, None, 3, 2, 1, None], -2)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_jet(0, 1.5, .4); s_pop(e["same"], 420); s_boom(e["why"], .9); s_coin(e["why"] + .1)
    s_pop(c[1] + .05, 300); s_boom(e["seat"], .9); [s_pop(e["seat"] + .12 + .08 * k, 460 + 90 * k, .28) for k in range(2)]
    s_jet(c[2] - .05, 1.5, .4); s_ok(c[2] + .1); [s_tick(e["big"] - .1 + .05 * k, .16) for k in range(20)]; s_thud(e["big"] + .92, .5); s_whoosh(e["lcc"] - .15, .5, .35); [s_tick(e["lcc"] + .1 + .045 * k, .16) for k in range(26)]; s_boom(e["lcc"] + 1.25, .8); s_tada(e["lcc"] + 1.27, .13)
    s_thud(c[3] + .1, .9); s_ng(e["share"], .22); [s_pop(e["many"] + .07 * k, 340 + 60 * k, .25) for k in range(4)]; s_boom(e["cheap"], .7); s_ok(e["cheap"] + .05)
    s_jet(c[4] - .05, .9, .5); s_thud(c[4] + .45, .5); [s_tick(e["arr"] + .1 * k, .2) for k in range(max(3, int((e["dep"] - e["arr"]) / .1)))]; s_jet(e["dep"] - .05, 1.1, .6)
    p = (c[6] - c[5]) / 4; [(s_whoosh(c[5] + p * k, .45, p), s_pop(c[5] + p * k + .03, 360 + 90 * k, .28)) for k in range(4)]
    s_riser(c[6], max(.2, e["div"] - c[6]), .25); s_boom(e["div"], 1.0); s_tada(e["div"] + .05, .17); [s_coin(e["div"] + .25 + .2 * k, .12) for k in range(3)]; s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["why"] - .12, e["why"] + .05, 0), (EV["cut"][3], e["many"], .35), (e["div"] - .12, e["div"] + .05, 0))
