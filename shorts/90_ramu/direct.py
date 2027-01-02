"""ラムー：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[ラムー]は、", "なぜ[安い]?"]), (0, 2, 4, ["ヒントは、", "[カレー売り場]にあります"]), (1, 0, 1, ["[ある記事]によると、"]), (1, 1, 2, ["置くのは", "[甘口]と[中辛]"]), (1, 2, 4, ["[辛口]は、置かない"]), (2, 0, 1, ["理由は、"]), (2, 1, 2, ["[よく売れる物]だけに", "絞るため"]),
    (3, 0, 1, ["[種類]を減らせば、"]), (3, 1, 3, ["同じ物を、[どっさり]", "仕入れられます"]), (4, 0, 1, ["[たくさん]買うから、"]), (4, 1, 2, ["1個あたりの値段を", "[下げやすい]"]), (5, 0, 2, ["しかも、[自社の工場]で", "作る商品もあり、"]), (5, 2, 3, ["[間にかかるお金]も", "減らせます"]),
    (6, 0, 1, ["[安さのひみつ]は、"]), (6, 1, 2, ["何を[売る]かより、"]), (6, 2, 3, ["何を[売らないか]です"])],
   [(0, 0, .5, ["Why is this", "[Japanese supermarket]"]), (0, .5, 1, ["so [cheap?]"]), (0, 1, 2, ["The clue is in", "the [curry aisle]"]), (1, 0, .35, ["One report says"]), (1, .35, 1, ["it sells only", "[mild] and [medium]"]), (1, 1, 2, ["[No hot curry]"]), (2, 0, 1, ["It keeps only", "[what sells best]"]),
    (3, 0, .4, ["[Fewer kinds] means"]), (3, .4, 1, ["it can buy [huge amounts]", "of the same thing"]), (4, 0, .45, ["And [buying more]"]), (4, .45, 1, ["makes each one", "[cheaper]"]), (5, 0, 1, ["It also makes some in", "its [own factories,]"]), (5, 1, 2, ["cutting [extra costs]"]),
    (6, 0, .5, ["The secret to", "[low prices]"]), (6, .5, 1, ["isn't", "[what you sell]"]), (6, 1, 2, ["It's what", "you [DON'T]"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 160), "ラムーは", 140, k); text(im, (540, 322), "[なぜ安い!?]", 166, k)
    else: text(im, (540, 165), "THIS JAPANESE STORE", 88, k); text(im, (540, 305), "[WHY SO CHEAP?]", 118, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["me"] + .3 < t < c[1]: p = at("hot", t); bubble(im, (330, 560), L("オレは!?", "WHAT ABOUT ME?!"), L(96, 66), q(e["me"] + .3) * w, (p[0] - 60, p[1] + 40), True)
    elif t < c[2]:
        if t < e["no"]: tag(im, (540, 215), L("カレー売り場の審査", "CURRY AUDITION"), L(88, 92), q(c[1] + .05), "#3A86FF")
        else: shout(im, (540, 220), L("辛口、不合格!", "HOT: REJECTED!"), L(140, 138), q(e["no"]) * w, 4)
        note(im, L("※記事の紹介例。店や時期で異なります", "*Example from an article; varies by store"))
    elif t < c[3]:
        if t < e["only"]: tag(im, (540, 215), L("売れる数のちがい", "WHICH ONE SELLS?"), 88, q(c[2] + .05), "#7A4BD8")
        else: shout(im, (540, 215), L("売れ筋だけ残す!", "KEEP THE WINNERS!"), L(132, 124), q(e["only"]) * w, 4)
        note(im, L("※イメージ", "*Illustration"))
    elif t < c[4]:
        if t < e["same"]: tag(im, (540, 215), L("種類を減らすと…", "FEWER KINDS…"), 92, q(c[3] + .05), "#FF7A00")
        else: shout(im, (540, 215), L("どっさり!!", "TONS OF IT!!"), L(200, 170), q(e["same"]) * w, 5, "#FF7A00")
    elif t < c[5]:
        if t < e["drop"]: tag(im, (540, 215), L("1個あたりの値段", "PRICE OF EACH ONE"), 88, q(c[4] + .05), "#D8324A")
        elif t > e["drop"] + .2: shout(im, (540, 230), L("ペシャッ!!", "SQUASH!!"), L(190, 200), q(e["drop"] + .2) * w, -5)
    elif t < c[6]:
        if t < e["cutm"]: tag(im, (540, 215), L("自社の工場で作る", "ITS OWN FACTORY"), 92, q(e["fac"] - .1), "#1F9E74")
        else: shout(im, (540, 215), L("間のお金、カット!", "EXTRA COST: CUT!"), L(106, 128), q(e["cutm"]) * w, 4)
    elif t < e["dont"]: tag(im, (540, 215), L("安さのひみつ", "THE SECRET"), 100, q(c[6] + .05), "#D8324A")
    else: shout(im, (540, 215), L("売らない、と決める!", "DECIDE WHAT NOT TO SELL!"), L(96, 88), q(e["dont"]) * w, 4)
# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67)], [0, None, 2, 1, 3, None, 2, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_pop(.1, 420); s_boing(e["me"], 300, .3); s_boom(e["me"] + .32, .8); s_whoosh(e["me"] - .1, .4, .35)
    s_whoosh(c[1] - .05, .4, .3); [s_ok(_t(1, a) + S[1], .16) for a in (L(1.3, .35), L(1.75, .65))]; s_ng(e["no"], .36); s_boom(e["no"] + .35, .6); s_jet(e["no"] + .35, .8, .4)
    s_pop(c[2] + .05, 360); s_riser(c[2], .55, .25); s_thud(e["only"], .5); s_boing(e["only"] + .05, 170, .3); s_tada(e["only"] + .2, .13)
    [s_thud(c[3] + .52 + .045 * k, .22) for k in range(6)]; [s_thud(e["same"] + .22 + .045 * k, .36) for k in range(15)]; s_boom(e["same"] + .25, .8); s_tada(e["same"] + .7, .1)
    s_pop(c[4] + .05, 300); s_whoosh(e["drop"] - .1, .35, .4); s_boom(e["drop"] + .2, 1.1); s_boing(e["drop"] + .25, 150, .3); s_coin(e["drop"] + .55)
    s_whoosh(c[5], .4, .25); [s_pop(c[5] + .3 + .59 * k, 380 + 40 * k, .22) for k in range(5)]; s_coin(e["fac"] + .3, .14); s_boom(e["cutm"], .7); s_coin(e["cutm"] + .05); s_glint(e["cutm"] + .2, .1)
    s_whoosh(c[6] - .05, .4, .3); s_pop(c[6] + .05, 400); s_boom(e["dont"], .9); s_tada(e["dont"] + .05, .16); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["me"] - .2, e["me"] + .05, 0), (e["no"] - .2, e["no"] + .35, .1), (e["drop"] - .15, e["drop"] + .2, 0), (e["dont"] - .25, e["dont"], 0))
