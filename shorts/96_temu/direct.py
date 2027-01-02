"""Temu：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[Temu]は、なぜ", "あんなに[安い]のか?"]), (1, 0, 1, ["[ふだん買う物]は、"]), (1, 1, 2, ["工場からお店まで、"]), (1, 2, 3, ["[いくつもの会社]を", "通ります"]), (2, 0, 2, ["Temuは、[工場など]の", "売り手と、"]), (2, 2, 3, ["[お客さん]を、"]), (2, 3, 4, ["[直接に近い形]で", "つなぎます"]),
    (3, 0, 2, ["さらに、[似た商品]の", "売り手どうしに、"]), (3, 2, 3, ["[安さを競わせる]と", "言われています"]), (4, 0, 1, ["[安い値段]を出した", "売り手が、"]), (4, 1, 2, ["[選ばれやすい]"]), (5, 0, 1, ["でも[その裏]で、"]), (5, 1, 2, ["売り手の[もうけ]が、"]), (5, 2, 3, ["[削られる]という", "指摘もあります"]),
    (6, 0, 1, ["[どんな安さも]、"]), (6, 1, 3, ["必ず、[だれかが]", "[支えている]んです"])], [])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "Temuは", 156, k); text(im, (540, 326), "[なぜ安い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t)
    elif t < c[2]:
        if t < e["many"]: tag(im, (540, 215), "ふだん買う物", 104, q(c[1] + .05), "#3A6FD8")
        else: shout(im, (540, 215), "どんどん高く…!", 128, q(e["many"]) * w, 4)
    elif t < c[3]:
        if t < e["dir"] - .1: tag(im, (540, 215), "Temuの場合", 108, q(c[2] + .05), "#2F9E5B")
        else: shout(im, (540, 215), "ほぼ直行!!", 178, q(e["dir"] - .1) * w, 4, "#1F9BE0")
    elif t < c[4]:
        if t < e["fight"]: tag(im, (540, 215), "売り手がズラリ", 100, q(c[3] + .05), "#D9861F")
        else: shout(im, (540, 215), "安さ対決!!", 180, q(e["fight"]) * w, 4)
        note(im, "※値段はイメージです")
    elif t < c[5]:
        if t < e["win"]: tag(im, (540, 215), "一番安いのは…", 100, q(c[4] + .05), "#D8324A")
        else: shout(im, (540, 215), "選ばれた!!", 180, q(e["win"]) * w, 4)
        note(im, "※値段はイメージです")
    elif t < c[6]:
        if t < e["cutp"]: tag(im, (540, 215), "でも、その裏で…", 96, q(c[5] + .05), "#4B5488")
        else: shout(im, (540, 215), "も、もうけが…!" if t > e["sq"] else "ズシーン!!", 126 if t > e["sq"] else 190, q(e["sq"] if t > e["sq"] else e["cutp"] + .14) * w, -4, "#5B6BD8")
    elif t < e["hold"]: tag(im, (540, 215), "安さの下には…", 100, q(c[6]), "#D9861F")
    else: shout(im, (540, 215), "支える人がいる!", 128, q(e["hold"]) * w, 4)
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 3, 2, None, 1, 2, None, 3], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .7); [s_pop(.15 + .12 * k, 420 + 45 * k, .2) for k in range(5)]; s_boom(e["why"], .7); s_boing(e["why"] + .1, 300, .25)
    s_pop(c[1] + .05, 380); n = (S[1] + D[1] - c[1] - .7) / 3; [(s_whoosh(c[1] + .3 + n * (k + .3), .3, .35), s_coin(c[1] + .3 + n * (k + 1), .16), s_pop(c[1] + .3 + n * (k + 1), 360 + 120 * k, .3)) for k in range(3)]
    s_pop(c[2] + .05, 420); s_whoosh(e["dir"] - .6, .7, .45); s_whoosh(e["dir"] - .42, .7, .45); s_thud(e["dir"] - .1, .4); s_tada(e["dir"], .13); [s_whoosh(e["dir"] + .25 * k, .3, .25) for k in range(5)]
    [s_pop(c[3] + .08 * k, 340 + 60 * k, .3) for k in range(3)]; s_ring(e["fight"] - .28, .22, .09); s_boom(e["fight"], .8); [(s_thud(e["fight"] + .12 * k, .35), s_thud(e["fight"] + .6 + .12 * k, .45), s_coin(e["fight"] + .6 + .12 * k, .1)) for k in range(3)]
    s_riser(c[4] + .1, max(.2, e["win"] - c[4] - .15), .3); s_boom(e["win"], .7); s_tada(e["win"] + .05, .2)
    s_sad(c[5] + .05, .16); s_whoosh(e["cutp"] - .1, .5, .25); s_boom(e["cutp"] + .15, 1.1); s_boing(e["sq"], 150, .3); [s_coin(e["sq"] + .1 * k, .09) for k in range(8)]
    s_thud(c[6], .4); s_boom(e["hold"], .7); s_glint(e["hold"] + .1, .1); s_tada(e["last"], .12); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["why"] - .1, e["why"], 0), (e["dir"] - .35, e["dir"] - .1, .1), (e["fight"] - .3, e["fight"], 0), (e["win"] - .2, e["win"], 0), (EV["cut"][5], e["cutp"] + .9, .12), (e["hold"] - .2, e["hold"], 0))
