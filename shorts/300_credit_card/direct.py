"""クレジットカード：描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["カードで[1000円]払うと"]), (0, 1, 2, ["お店に1000円は", "[届きません]"]), (1, 0, 2, ["途中で、[平均およそ27円]が"]), (1, 2, 3, ["[消える]んです"]), (2, 0, 2, ["犯人は、[手数料]"]), (2, 2, 4, ["払っているのは、", "[お店]です"]),
    (3, 0, 1, ["[カード会社]は、"]), (3, 1, 2, ["お金を[先に立てかえ]て"]), (3, 2, 3, ["[手数料]を受け取ります"]), (4, 0, 1, ["それでも[お店が使う]のは"]), (4, 1, 2, ["[現金がない人]も、"]), (4, 2, 3, ["[買ってくれる]から"]), (5, 0, 1, ["[お客さん]が増えるなら、"]), (5, 1, 3, ["手数料は、", "[集客の費用]になる"]), (6, 0, 1, ["[無料]に見えても、"]), (6, 1, 3, ["たいてい[ほかの誰か]が", "払っています"])],
    [(0, 0, 1, ["Pay a [thousand yen]", "by card,"]), (0, 1, 2, ["and the shop [never]", "gets a thousand yen"]), (1, 0, 1, ["On average in Japan,"]), (1, 1, 2, ["about [27 yen]", "[disappears]"]), (2, 0, 1, ["The culprit?"]), (2, 1, 1.35, ["[A fee.]"]), (2, 1.35, 2, ["And the [shop]", "is paying it"]), (3, 0, 1, ["The card company", "[pays the shop first,]"]), (3, 1, 2, ["and [keeps the fee]"]),
     (4, 0, 1, ["So why do shops", "[accept it?]"]), (4, 1, 2, ["People [without cash]", "can [still buy]"]), (5, 0, 1, ["If it brings in", "[more customers,]"]), (5, 1, 2, ["the fee is a", "[marketing cost]"]), (6, 0, 1, ["When something", "looks [free,]"]), (6, 1, 2, ["[someone else]", "is usually paying"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), L("クレジットカードの仕組み", "CREDIT CARDS:"), L(84, 120), k); text(im, (540, 320), L("[お金が消える!?]", "[WHO REALLY PAYS?]"), L(132, 104), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t)
    elif t < c[2]:
        if t < e["gone"]: tag(im, (540, 215), L("お店に届く前に…", "ON THE WAY..."), 96, q(c[1] + .05), "#3A6FD8")
        else: shout(im, (540, 230), L("27円が消えた!!", "27 YEN GONE!!"), L(138, 170), q(e["gone"]) * w, 4)
        note(im, L("※加盟店手数料の平均2.65%で計算した目安（2023年）", "* Based on a 2.65% average fee (Japan, 2023)"))
    elif t < c[3]:
        if t < e["fee"]: tag(im, (540, 215), L("犯人は…", "THE CULPRIT..."), 110, q(c[2] + .05), "#4B5488")
        elif t < e["pay"] - .1: shout(im, (540, 230), L("手数料!!", "A FEE!!"), L(200, 230), q(e["fee"]) * w, 4)
        else: shout(im, (540, 230), L("お店が払ってた!?", "THE SHOP PAYS?!"), L(124, 150), q(e["pay"] - .1) * w, -3, "#5B6BD8")
    elif t < c[4]:
        if t < e["take"]: tag(im, (540, 215), L("① 先に立てかえ", "1. PAYS FIRST"), 100, q(c[3] + .05), "#2F9E5B")
        else: tag(im, (540, 215), L("② 手数料をもらう", "2. KEEPS THE FEE"), 100, q(e["take"]), "#D8324A")
    elif t < c[5]:
        if t < e["noc"]: tag(im, (540, 215), L("なぜ、それでも使う?", "SO WHY ACCEPT IT?"), 92, q(c[4] + .05), "#D9861F")
        elif t < e["buy"]: shout(im, (540, 230), L("現金がない!", "NO CASH!"), L(160, 200), q(e["noc"]) * w, -4, "#5B6BD8")
        else: shout(im, (540, 230), L("買えた!!", "SOLD!!"), L(200, 230), q(e["buy"]) * w, 4)
    elif t < c[6]:
        if t < e["ad"]: tag(im, (540, 215), L("お客さんが増えた!", "MORE CUSTOMERS!"), 96, q(c[5] + .05), "#FF3D7F")
        else: shout(im, (540, 230), L("宣伝費と同じ!", "IT'S MARKETING!"), L(140, 150), q(e["ad"]) * w, 4)
    elif t < e["who"]: tag(im, (540, 215), L("お客さんは無料?", "FREE FOR YOU?"), 100, q(c[6] + .05), "#D9861F")
    else: shout(im, (540, 230), L("払う人がいる!", "SOMEONE PAYS!"), L(144, 160), q(e["who"]) * w, 4)
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 2, None, 3, 1, None, 2, 3], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); [s_coin(.12 + .2 * k, .13) for k in range(6)]; s_boing(.55, 300, .28); s_pop(c[1] + .05, 420); s_whoosh(e["gone"] - .1, .5, .4); [s_pop(e["gone"] + .22 * k, 420 + 60 * k, .25) for k in range(3)]; s_whoosh(e["zap"] - .25, .4, .3); s_ng(e["zap"], .22)
    s_sad(c[2] + .02, .1); s_boom(e["fee"], .9); s_boing(e["fee"] + .15, 160, .25); s_whoosh(e["pay"] - .15, .4, .35); [s_coin(e["pay"] + .3 + .18 * k, .1) for k in range(4)]
    s_pop(c[3] + .05, 360); [s_whoosh(e["adv"] + .13 * k, .3, .25) for k in range(4)]; [s_coin(e["take"] + .1 + .16 * k, .13) for k in range(6)]
    s_pop(c[4] + .05, 400); s_ng(e["noc"], .2); s_ring(e["buy"] - .25, .18, .08); s_ok(e["buy"], .2); s_tada(e["buy"] + .1, .15)
    [s_pop(c[5] + .1 + .18 * k, 380 + 50 * k, .25) for k in range(6)]; s_whoosh(e["ad"] - .2, .4, .3); s_boom(e["ad"], .6); s_tada(e["ad"] + .05, .15)
    s_glint(c[6] + .1, .1); s_whoosh(e["who"] - .2, .6, .4); s_boom(e["who"], .8); [s_coin(e["who"] + .25 + .18 * k, .1) for k in range(5)]; s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["gone"] - .15, e["gone"], 0), (EV["cut"][2], e["fee"], .1), (e["noc"], e["buy"] - .05, .2), (e["ad"] - .2, e["ad"], 0), (e["who"] - .2, e["who"], 0))
