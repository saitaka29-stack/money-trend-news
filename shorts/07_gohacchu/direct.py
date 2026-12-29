"""株の誤発注：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["たった1回の", "[入力ミス]で、"]), (0, 1, 2, ["[400億円以上]が", "消えました"]), (1, 0, 1, ["[2005年]、"]), (1, 1, 2, ["ある[証券会社]が、"]), (1, 2, 3, ["株の[売り注文]を", "出します"]), (2, 0, 1, ["[正しくは]、"]), (2, 1, 2, ["[1株]を、"]), (2, 2, 3, ["[61万円]で売る"]),
    (3, 0, 1, ["ところが", "[入力したのは]、"]), (3, 1, 2, ["[61万株]を、"]), (3, 2, 3, ["[1円]で売る"]), (4, 0, 1, ["[警告]は出ました"]), (4, 1, 2, ["でも、"]), (4, 2, 3, ["[そのまま]", "進んでしまった"]), (5, 0, 1, ["あわてて", "[取り消しても]、"]), (5, 1, 1.55, ["今度は[取引所]の", "システムが"]), (5, 1.55, 2, ["[受けつけない]"]),
    (6, 0, 1, ["ミスを[防ぐ]のは、"]), (6, 1, 2, ["気合いではなく、"]), (6, 2, 3, ["[止まる仕組み]です"])]
else: _c = [(0, 0, .5, ["[One typo] cost", "this company"]), (0, .5, 1, ["over [300 million]", "[dollars]"]), (1, 0, 1, ["In [2005],"]), (1, 1, 2, ["a [brokerage] in Japan", "was selling some stock"]), (2, 0, 1, ["[The plan?]"]), (2, 1, 2, ["Sell [one share],"]), (2, 2, 3, ["for [610,000 yen]"]),
    (3, 0, 1, ["What got [typed?]"]), (3, 1, 2, ["Sell [610,000 shares],"]), (3, 2, 3, ["for [one yen] each"]), (4, 0, 1, ["A [warning] popped up"]), (4, 1, 2, ["But the order", "[went through anyway]"]), (5, 0, 1, ["They rushed", "to [cancel it]"]), (5, 1, 1.55, ["But the [exchange's]", "[system]"]), (5, 1.55, 2, ["[wouldn't accept it]"]),
    (6, 0, 1, ["Don't count on people", "being [perfect]"]), (6, 1, 2, ["Build a system that", "[stops mistakes]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 170), "たった1回の入力ミスで", 88, k); text(im, (540, 325), "[400億円が消えた]", 122, k)
    else: text(im, (540, 170), "ONE TYPO", 130, k); text(im, (540, 325), "[COST $300M+]", 136, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, E = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if E["press"] < t < E["press"] + .5: shout(im, (560, 560), L("ポチッ", "CLICK!"), L(230, 250), q(E["press"], .12), 8, "#FFE03A")
        elif t > E["press"] + .6: shout(im, (540, 1420), L("ギャー!!", "NOOO!!"), L(125, 140), q(E["press"] + .6) * w, 7)
        title(im, t)
        text(im, (540, 1838), L("※2005年の実話。金額はおよその額", "*True story. Approx., at 2005 rates"), 42)
    elif t < c[2]:
        shout(im, (240, 210), "2005", 150, q(c[1] + .1), 8, "#3A86FF"); a = S[1] + _t(1, 2 if JA else 1.5)
        if t > a + .1: tag(im, (at("sh", t)[0], at("sh", t)[1] - 20), L("売り注文", "SELL"), 74, q(a + .1), "#E0263C")
    elif t < c[3]:
        tag(im, (540, 230), L("正しい注文", "THE PLAN"), 110, q(c[2] + .08), "#1FA864")
        if t > E["t1"]: shout(im, (at("a", t)[0], at("a", t)[1] - 90), L("1株", "1 SHARE"), L(170, 120), q(E["t1"]), 5, "#2F7DE8")
        if t > E["t2"]: shout(im, (at("b", t)[0], at("b", t)[1] - 90), L("61万円", "¥610,000"), L(125, 120), q(E["t2"]), -5, "#F07800")
    elif t < c[4]:
        if t < E["sw"]:
            shout(im, (540, 270), L("カタカタ…", "TAP TAP..."), L(150, 160), q(c[3] + .1), 6, "#FF7A00")
            u = ease_(t, c[3] + .35, max(.3, E["sw"] - c[3] - .55)) * math.pi; dx, dy = 250 * math.cos(u), 110 * math.sin(u)      # 数字の入れかわり
            tag(im, (540 - dx, 620 - dy), L("1", "1"), 110, q(c[3] + .1), "#2F7DE8"); tag(im, (540 + dx, 620 + dy), L("61万", "610,000"), L(110, 90), q(c[3] + .1), "#F07800")
        else: shout(im, (540, 270 - (60 if t > E["sw2"] else 0)), L("61万株!?", "610,000?!"), L(210, 240), q(E["sw"]) * w, 5)
        if t > E["sw2"] + .15: shout(im, (300, 1230), L("1円!?", "¥1 EACH?!"), L(180, 125), q(E["sw2"] + .15) * w, -4, "#3A6FD8")
    elif t < c[5]:
        shout(im, (540, 200 - (75 if t > E["b4"] else 0)), L("警告!!", "WARNING!!"), L(230, 210) * (1 if t < E["b4"] else .62), q(c[4] + .05) * w, 5)
        if E["b4"] + .15 < t < E["go"]: bubble(im, (400, 1060), L("いつものやつね", "Not this again."), 56, q(E["b4"] + .15), (at("tr", t) or (300, 1200)))
        elif t >= E["go"]: shout(im, (780, 1080), L("ポチッ", "CLICK"), 170, q(E["go"], .12), 8, "#FFE03A")
    elif t < c[6]:
        n = int((t - c[5]) * 6); u = (t - c[5]) * 6 % 1; x = (-40, 60)[n % 2]
        shout(im, (640 + x, 250 + (n % 3) * 40), L("取消!", "CANCEL!"), L(170, 165), 1.12 - .2 * u, (8, -7)[n % 2])
        if t > E["b5"] + .2: shout(im, (540, 1045), L("受付不可!", "REJECTED!"), L(135, 145), q(E["b5"] + .2) * w, 4, "#3A6FD8")
    elif t < E["b6"]:
        shout(im, (540, 270), L("気合いだー!!", "BE PERFECT!!"), L(150, 165), q(c[6] + .05) * w, 5, "#FF5A1F")
        if t > E["x6"] + .1:
            k = q(E["x6"] + .1); d = ImageDraw.Draw(im); r = 330 * k
            for wd_, cl_ in ((74, BLK), (50, "#FF3B3B")): [d.line((540 - r, 860 - s * r, 540 + r, 860 + s * r), fill=cl_, width=wd_) for s in (1, -1)]
    elif t < E["brk"]:
        if t > E["stop"]: shout(im, (540, 270), L("ストップ!!", "STOP!!"), L(200, 300), q(E["stop"]) * w, 5)
        if t > E["stop"] + .45: tag(im, (540, 470), L("仕組みで止める", "THE SYSTEM STEPS IN"), L(76, 60), q(E["stop"] + .45), "#1FA864")
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(62, 65, 69, 74), (58, 62, 65, 70), (60, 64, 67, 72), (57, 61, 64, 69)], [0, None, 2, 1, 3, 1, 2, None], 0)
def s_key(t, g=.25): add(sfx, t, tone(900, .05, .012, ((1, 1), (2.7, .5))) + .8 * noise(.05, .006), g)
def s_alarm(t, d, g=.12):
    n = int(d * R); z = np.arange(n) / R; add(sfx, t, np.sign(np.sin(2 * np.pi * (780 + 220 * (np.sin(2 * np.pi * 4.5 * z) > 0)) * z)) * .5 * np.minimum(1, (n - np.arange(n)) / 1500), g)
def sound():
    c, e = EV["cut"], EV
    s_riser(.02, e["press"] - .06, .3); s_key(e["press"], .6); s_boom(e["press"] + .1, 1.0)
    for k in range(9): s_coin(e["press"] + .3 + k * .2, .07)
    s_sad(e["press"] + .7, .12); s_whoosh(c[1] - .08, .4, .3)
    for k in range(9): s_key(c[1] + .15 + k * .13, .14)
    s_pop(S[1] + _t(1, 2 if JA else 1.5), 480, .3); s_ok(c[2] + .08, .16); s_pop(e["t1"], 420, .32); s_pop(e["t2"], 560, .32); s_tada(e["t2"] + .15, .08)
    for k in range(int((e["sw"] - c[3]) / .1)): s_key(c[3] + .08 + k * .1, .2)
    s_boom(e["sw"], .8)
    for k in range(16): s_pop(e["sw"] + .1 + k * .055, 300 + 25 * k, .1)
    s_thud(e["sw2"], .4); s_boing(e["sw2"] + .15, 190, .3); s_alarm(c[4] + .05, e["b4"] - c[4] - .05, .15); s_alarm(e["b4"], e["go"] - e["b4"], .04); s_thud(e["b4"], .4); s_key(e["go"], .6); s_boom(e["go"] + .05, .5)
    for k in range(int((c[6] - c[5]) * 6)): s_key(c[5] + (k + .5) / 6, .35 if c[5] + k / 6 < e["b5"] else .1)
    s_ng(e["b5"] + .2, .32); s_ng(e["b5"] + .85, .22); s_whoosh(c[6] - .05, .4, .3); s_boom(c[6] + .05, .5); s_ng(e["x6"] + .1, .34)
    s_whoosh(e["stop"] - .3, .4, .3); s_boom(e["stop"], .85); s_tada(e["stop"] + .25, .18); s_whoosh(e["brk"], .6, .34)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["press"] + .5, 0), (e["sw"] - .12, e["sw"], 0), (c[4], e["b4"], .2), (e["go"] - .1, e["go"] + .4, 0), (e["x6"], e["b6"], .1), (e["stop"] - .25, e["stop"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
