# ギフト券：字幕・ラベル・効果音・曲（common/overlay.py から読み込まれる）。作業フォルダ名が en なら英語版
import os
EN = os.path.basename(os.path.normpath(W)) == "en"
C = 1640
if EN:
    CAP = [(0, .02, .56, 1560, ["There's a [gift card]", "asleep in your drawer"]), (0, .6, 1.06, 1560, ["So where's [the money?]"]),
        (1, 0, .45, C, ["The store [got it]"]), (1, .45, 1.1, C, ["the moment someone", "[bought the card]"]),
        (2, 0, .5, C, ["But it's [not a sale] yet"]), (2, .53, 1.06, C, ["The store still", "[owes you something]"]),
        (3, 0, .2, C, ["Here's the twist"]), (3, .22, .64, C, ["The part they expect", "[nobody to use]"]), (3, .64, 1.05, C, ["slowly turns", "[into sales]"]),
        (4, 0, .33, C, ["At one giant", "[coffee chain]"]), (4, .33, 1.05, C, ["In just [one year]"]),
        (5, 0, .55, C, ["[Cash first],", "product later"]), (5, .56, 1.08, C, ["It's called", "[deferred revenue]"]),
        (6, 0, .24, C, ["Getting [paid first]"]), (6, .24, .5, C, ["makes a business", "[strong]"]), (6, .54, .8, 1560, ["And your gift card?"]), (6, .8, 1.14, 1560, ["[Still asleep]", "in that drawer"])]
    TT, TQ = "FORGOTTEN GIFT CARD", "[Where's the money?]"; TS = (76, 92)
    L = dict(blue="HELD", green="SALES", rope="A PROMISE", unused="WON'T BE USED", one="1. CASH", two="2. PRODUCT", num="OVER", big="$200 million", note="* Starbucks, fiscal 2025 (breakage revenue)", term="DEFERRED REVENUE", sub="paid now, delivered later")
else:
    CAP = [(0, 0, .5, 1560, ["引き出しに眠る", "[ギフト券]"]), (0, .5, 1.07, 1560, ["そのお金", "[今どこにある？]"]),
        (1, 0, .5, C, ["実は、[買った瞬間]に"]), (1, .5, 1.1, C, ["もう[お店]に入っている"]),
        (2, 0, .46, C, ["でも、まだ", "[売上ではありません]"]), (2, .46, 1.06, C, ["[商品を渡す約束]が", "残っているから"]),
        (3, 0, .53, C, ["ところが、[使われない]と", "見込まれる分は"]), (3, .53, 1.05, C, ["少しずつ、お店の", "[売上]に変わっていく"]),
        (4, 0, .34, C, ["ある[アイスのお店]では"]), (4, .34, 1.06, C, ["それが、[たった1年]で"]),
        (5, 0, .55, C, ["商品より先に", "[お金が入る]"]), (5, .56, 1.08, C, ["これを、[前受金]", "といいます"]),
        (6, 0, .4, C, ["[先にもらう]仕組みは", "商売を[強く]する"]), (6, .46, 1.12, 1560, ["だから今日も、ギフト券は", "[引き出しで眠っています]"])]
    TT, TQ = "忘れたギフト券", "[お金はどこへ!?]"; TS = (118, 134)
    L = dict(blue="お預かり", green="売上", rope="約束", unused="使われない見込み", one="①お金", two="②商品", num="およそ", big="3億8千万円", note="※サーティワン 2025年12月期", term="前受金", sub="まえうけきん")
def hold(t, a, b): return a <= t < b
def draw(im, t):
    e = EV
    if t < S[1] - .15: k = 1 + .025 * math.sin(t * 2 * math.pi); text(im, (540, 220), TT, TS[0], k); text(im, (540, 385), TQ, TS[1], k)
    if hold(t, S[2] + .1, S[4] - .15):
        for n, bg_ in (("blue", "#2F80ED"), ("green", GR)): x, y = anchor(n, t); tag(im, (x + (-40 if n == "blue" else 60), y + 95), L[n], 54, pop(t, S[2] + .1), bg_)
    if hold(t, e["sec"], S[3] - .15): tag(im, (540, 640), L["rope"], 70, pop(t, e["sec"]), "#FF3D7F")
    if hold(t, S[3] + .5, e["turn"]): tag(im, (560, 1474), L["unused"], 50, pop(t, S[3] + .5), "#6B6480")
    if hold(t, e["r0"], S[5] - .14):
        q = min(1, (t - e["r0"]) / (e["r1"] - e["r0"])); k = 1 + .16 * max(0, 1 - abs(t - e["r1"] - .06) / .12); m = int(38 * q)
        s = f"${int(200 * q)} million" if EN else ((f"{m // 10}億" if m >= 10 else "") + (f"{m % 10}千万円" if m % 10 else "円"))
        text(im, (540, 235), L["num"], 78, 1, WH); text(im, (540, 390), f"[{L['big'] if q >= 1 else s}]", 138 if EN else 172, k)
        text(im, (540, 1497), L["note"], 36, 1, WH, 6)
    if hold(t, e["in5"] - .72, e["term"] - .05): tag(im, (290, 480), L["one"], 66, pop(t, e["in5"] - .72), "#E89B00")
    if hold(t, e["out5"] + .1, e["term"] - .05): tag(im, (780, 480), L["two"], 66, pop(t, e["out5"] + .1), "#FF3D7F")
    if hold(t, e["term"], S[6] - .14): k = pop(t, e["term"], .28); text(im, (540, 330), f"[{L['term']}]", 92 if EN else 230, k); text(im, (540, 480), L["sub"], 56, k)
# ---------- 音 ----------
PEN5 = [523, 587, 659, 784, 880, 1047, 1175, 1319, 1568, 1760, 2093]
def s_coin(t, f=1568, g=.2): add(sfx, t, tone(f * 1.5, .05, .03, BELL), g * .7); add(sfx, t + .055, tone(f * 2, .5, .13, ((1, 1), (2.01, .35), (3.9, .15))), g)
def s_snore(t, d, g=.14):     # すー、ぴー
    n = int(d * .5 * R); x = np.convolve(rng.standard_normal(n), np.ones(60) / 60, "same") * np.sin(np.pi * np.arange(n) / n) ** 2; add(sfx, t, x * (1 + .6 * np.sin(2 * np.pi * 24 * np.arange(n) / R)), g * 9)
    n = int(d * .38 * R); u = np.arange(n) / n; add(sfx, t + d * .55, np.sin(2 * np.pi * np.cumsum(880 + 260 * np.sin(np.pi * u) + 18 * np.sin(2 * np.pi * 6 * u)) / R) * np.sin(np.pi * u) ** 2, g * .38)
def s_scratch(t, g=.5):      # レコードが止まる音
    n = int(.32 * R); u = np.arange(n) / n; add(sfx, t, (np.sin(2 * np.pi * np.cumsum(1500 * (1 - u) ** 2 * (1 + .5 * np.sin(u * 40)) + 90) / R) * .5 + np.convolve(rng.standard_normal(n), np.ones(9) / 9, "same")) * (1 - u), g)
def s_boing(t, g=.3): n = int(.4 * R); u = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(210 + 130 * np.exp(-u * 9) * np.sin(2 * np.pi * 14 * u)) / R) * np.exp(-u * 8), g)
def s_riser(t0, t1, g=.25): n = int((t1 - t0) * R); u = np.arange(n) / n; add(sfx, t0, (np.sin(2 * np.pi * np.cumsum(180 * 5 ** u) / R) * .35 + np.diff(rng.standard_normal(n), prepend=0) * .22) * u ** 2, g)
def s_reg(t, g=.24): add(sfx, t, noise(.07, .02), g); add(sfx, t + .09, tone(2349, 1.1, .3, BELL), g); add(sfx, t + .09, tone(2960, 1.1, .28, BELL), g * .7)     # チーン
def s_boom(t, g=.9): n = int(.8 * R); u = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(48 + 110 * np.exp(-u * 22)) / R) * np.exp(-u * 5.5), g); add(sfx, t, noise(.5, .12, 3), g * .25)
def sound():
    e = EV; c = END / round(END / 2.1)
    for k in range(round(END / c)):
        t = k * c
        if t + c < e["wake"] + .3 or t >= e["back"] - .3: s_snore(max(t, .02), c)
    for t in np.arange(.05, e["wake"], c / 4): s_tick(t, .16)
    for t in np.arange(math.ceil(e["back"] / (c / 4)) * c / 4 + .05, END - .1, c / 4): s_tick(t, .16)
    s_coin(0.0, 1568, .3)                                             # 1音目から「お金」の音
    s_scratch(e["wake"] - .05, .55); s_boing(e["wake"] + .12, .35); s_pop(e["wake"] + .15, 700, .35)
    s_riser(S[1] - .55, S[1] - .02, .5); s_boom(S[1], .7)               # ここで曲が始まる
    s_whoosh(e["inn"] - .7, .4, .7); s_coin(e["inn"], 1319, .32); s_reg(e["inn"] + .1, .19); s_pop(e["outc"], 520, .4); s_boing(e["outc"] + .5, .2)
    s_whoosh(S[2] - .25, .45, .4); s_whoosh(e["tug"], .3, .4); s_boing(e["tug"] + .5, .5); s_ng(e["tug"] + .6, .32); s_pop(e["sec"], 620, .4); s_ok(e["sec"] + .08, .2)
    s_whoosh(S[3] - .25, .4, .4)
    for k in range(20): add(sfx, S[3] + .1 + k * .22, noise(.09, .025, 2), .16)      # カレンダーをめくる音
    s_pop(S[3] + .5, 330, .3); s_ok(e["turn"] - .3, .2); s_thud(e["turn"] - .12, .4)
    for k, h in enumerate(e["hops"]): s_coin(h + .38, PEN5[k + 2], .26)                # 1枚ごとに音が上がる
    s_whoosh(S[4] - .25, .45, .4); s_pop(S[4], 460, .4)
    r0, r1 = e["r0"], e["r1"]; n = 26
    for k in range(n): u = k / n; add(sfx, r0 + (r1 - r0) * u, tone(PEN5[int(u * 10.9)] * 2, .25, .06, BELL), .09 + .09 * u)
    s_riser(r0, r1, .3); s_boom(r1, 1.0); s_reg(r1, .28); s_tada(r1 + .05, .2)
    s_whoosh(S[5] - .25, .45, .4); s_whoosh(e["in5"] - .7, .35, .6); s_coin(e["in5"], 1319, .32); s_pop(e["out5"] + .05, 440, .4); s_boing(e["out5"] + .55, .22)
    s_boom(e["term"], .9); s_tada(e["term"] + .03, .22)
    s_whoosh(S[6] - .25, .45, .4); s_boing(S[6] + .12, .4); s_ok(S[6] + .4, .25)
    s_scratch(e["back"] - .12, .35)
def bgm():
    """眠っている間はオルゴールだけ。買った瞬間にビートが入り、答えの直前で一瞬止まる"""
    e = EV; bar = END / 16; q = bar / 8; mid = lambda m: 440 * 2 ** ((m - 69) / 12); off = S[1] % bar
    CH = [(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)]; box_, beat = np.zeros(N), np.zeros(N)
    MEL = [3, None, 2, None, 1, 2, None, 0]; ARP = [0, 2, 3, None, 2, 3, 1, 2]
    for b in range(16):
        c = CH[b % 4]
        for k in range(8):
            t = (off + b * bar + k * q) % END
            if MEL[k] is not None: add(box_, t, tone(mid(c[MEL[k]] + 24), .9, .22, ((1, 1), (3, .18), (5.4, .08))), .13, True)
            if ARP[k] is not None: add(beat, t, tone(mid(c[ARP[k]] + 12), .4, .1, MAR), .17, True)
            add(beat, t + q / 2, noise(.05, .014), .05, True); add(beat, t, noise(.04, .01), .03, True)
            if k in ((0, 3, 6, 7) if b % 4 == 3 else (0, 3, 6)): add(beat, t, tone(mid(c[0] - 24), .42, .17, ((1, 1), (2, .5), (3, .25))), .34, True)
            if k % 2 == 0: n = int(.22 * R); u = np.arange(n) / R; add(beat, t, np.sin(2 * np.pi * np.cumsum(50 + 100 * np.exp(-u * 35)) / R) * np.exp(-u * 16), .5, True)     # キック
            if k in (2, 6): add(beat, t, noise(.16, .045, 2), .2, True)                                                                               # クラップ
            if k in (1, 4): [add(beat, t, tone(mid(m), .3, .09, ((1, 1), (2, .3))), .05, True) for m in c]
    ts = np.arange(N) / R; g = np.ones(N)
    def dip(a, b): g[int(a * R):int(b * R)] = 0
    dip(0, S[1]); dip(e["r1"] - .16, e["r1"]); dip(e["term"] - .22, e["term"]); dip(e["back"] - .1, END)
    sl = ((ts < e["wake"] - .05) | (ts > e["back"] + .15)).astype(float); s_ = lambda x: np.convolve(np.pad(x, 480, "wrap"), np.ones(480) / 480, "same")[480:-480]
    g = s_(g); return beat * g * 1.15 + box_ * (.9 * s_(sl) + .45 * g)
