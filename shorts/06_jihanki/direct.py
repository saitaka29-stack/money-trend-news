# 深夜の自動販売機：文字・光・効果音（common/cine_post.py から読み込まれる）
C = 1500; E = EV
CAP = [(0, 0, .7, C, ["深夜の道に、ぽつんと光る", "[自動販売機]"]), (0, .72, 1.04, C, ["店員は、[ゼロ]です"]),
    (1, 0, .3, C, ["飲み物の自販機は"]), (1, .36, .76, C, ["日本に[約200万台]"]), (1, .76, 1.05, C, ["…と言われています"]),
    (2, 0, .38, C, ["なぜ、こんなに増えたのか"]), (2, .48, 1.05, C, ["ヒントは、[役割分担]"]),
    (3, 0, .42, C, ["[場所]と[電気]を出すのは"]), (3, .5, 1.06, C, ["土地やお店の[持ち主]"]),
    (4, 0, .28, C, ["[機械]の用意と[補充]は"]), (4, .31, .68, C, ["[飲料会社]や[運営会社]"]), (4, .74, 1.02, C, ["よくある形です"]),
    (5, 0, .55, C, ["売れたら、持ち主にも", "[手数料]が入る"]), (5, .62, 1.06, C, ["だから、[置く場所]が", "広がりました"]),
    (6, 0, .38, C, ["全部を一人で", "[持たなくていい]"]), (6, .46, 1.1, 1560, ["だから今夜も、", "自販機は[光っています]"])]
OR = (255, 190, 80); LAB = (("場所", "own", 0), ("電気", "own", .35), ("機械", "ope", 0), ("補充", "ope", .35))
def hit(t, a, d=.35): return math.exp(-(t - a) / d * 3) if t >= a else 0
def fx(t):
    o = {}; h = 12 * hit(t, 0, .4) + 18 * hit(t, E["split"], .4) + 24 * hit(t, E["join"], .45) + 8 * hit(t, E["lit"], .3)
    o["shake"] = (h * math.sin(t * 95), h * math.cos(t * 80)); o["ca"] = 1.5 + h * .35
    w = lambda a, g, d=.4: g * hit(t, a, d) + (g * ease(t, a - .2, .2) if t < a else 0)
    o["flash"] = w(E["b0"], .8) + w(E["c0"], .9) + .3 * hit(t, E["split"], .3) + w(E["d0"], .3, .3) + w(E["e0"], .5, .3) + w(E["c1"], .4, .3) + .9 * hit(t, E["join"], .5) + w(E["a2"], .5, .3); o["flashcol"] = (.8, .93, 1)
    r = .5 * ease(t, E["b0"] - .4, .4) * (t < E["b0"]) + .3 * hit(t, E["b0"], .4) + .55 * ease(t, E["c0"] - .5, .5) * (t < E["c0"]) + .25 * hit(t, E["c0"], .4) + .2 * hit(t, E["split"], .4) + .3 * hit(t, E["e0"], .5) + .25 * hit(t, E["join"], .5)
    if r > .015: o["radial"] = r
    if t < E["b0"] - .1 or t >= E["a2"]: x, y = anchor("lamp", t); o["beams"] = [((x, y), (x - 40, anchor("foot", t)[1] + 120), 14, 230, (1, .82, .55), .16)]
    if t < 2 and int(t * 24) in (9, 10, 13): o["dim"] = .6
    return o
def big(c, y, s, size, t, a, col=WH, g=None, al=1): c.text((540, y), s, size, 1 + .3 * (1 - cl((t - a) / .14)) ** 2, col=col, alpha=al, glowcol=g, glow=1)
def draw(c, t):
    if t < E["b0"] - .1:
        a = 1 - ease(t, S[1] - .1, .25); c.text((540, 240), "誰もいないのに、売れる", 80, alpha=a); c.text((540, 400), "店員、[ゼロ]", 168, 1 + .12 * (1 - cl(t / .16)) ** 2, alpha=a, glowcol=BL, glow=1)
    if E["b0"] + .1 < t < E["c0"] - .15:
        k = cl((t - E["b0"]) / (E["c0"] - E["b0"] - .9)); n = int(round(2e6 ** k)); s = "約200万台※" if k >= 1 else f"{n:,}台"; c.text((540, 300), s, 165, glowcol=BL, glow=1); c.text((540, 1700), "※2025年末の約195万〜218万台（調査により異なる）をもとにした目安", 29, alpha=.8, glow=0, w=500)
    if E["c0"] + .1 < t < E["split"] - .05: big(c, 300, "なぜ、増えた？", 135, t, E["c0"] + .1, g=BL)
    if E["split"] + .1 < t < E["d0"] - .05:
        big(c, 200, "役割分担", 150, t, E["split"] + .1, g=BL)
        for i, (s, ev, d) in enumerate(LAB):
            b = E[ev] + d; q = ease(t, b, .25)
            if q > 0: x, y = anchor(f"l{i}", t); col = OR if i < 2 else BL; c.line((x + 12, y), (x + 12 + int(45 * q), y), col, 4, q); c.text((x + 68, y), s, 60, alpha=q, col=WH, glowcol=col, anchor="l", w=800)
        for k, ev, s, col in (("ow", "own", "持ち主", OR), ("op", "ope", "会社", BL)):
            q = ease(t, E[ev] + .3, .25); x, y = anchor(k, t); c.text((x, y - 30), s, 54, alpha=q, col=col, w=900)
        if t > E["ope"]: c.text((540, 1700), "※よくある設置の形です。契約によって異なります", 32, alpha=.8, glow=0, w=500)
    if E["d0"] + .1 < t < E["e0"] - .05:
        x, y = anchor("cu", t); c.text((max(x, 170), y - 60), "お客さん", 48, alpha=ease(t, E["d0"] + .1, .2), w=800); x, y = anchor("od", t); c.text((min(x, 910), y - 60), "持ち主", 48, alpha=ease(t, E["d0"] + .1, .2), col=OR, w=800)
        if t > E["fee"] + .5: big(c, 330, "+手数料", 160, t, E["fee"] + .5, OR, OR)
    if E["e0"] + .15 < t < E["c1"] - .05: big(c, 330, "置く場所が広がる", 116, t, E["e0"] + .15, g=BL); c.text((540, 1700), "※増えた理由の一つです", 32, alpha=.8, glow=0, w=500)
    if E["join"] <= t < E["a2"] - .05: big(c, 330, "役割を、分ける。", 118, t, E["join"], g=YE)
    if t >= E["lit"] and t < END - .02: big(c, 330, "今夜も、営業中。", 118, t, E["lit"], g=BL, al=1 - ease(t, END - .45, .3))
def sound():
    n = nz(END, 3); add(mus, 0, n * np.where((np.arange(len(n)) / R < E["b0"]) | (np.arange(len(n)) / R > E["a2"]), .012, 0))      # 雨
    s_boom(0, .8); s_braam(0, 34, .24); [s_tick(q, 3200, .2) for q in (.38, .42, .54)]; s_heart(2.2, .5); s_ting(S[0] + 3.55, 84, .14); s_rise(E["b0"] - .9, .9, .35); s_boom(E["b0"], .8)
    d = E["c0"] - E["b0"] - .9
    for i in range(24): s_tick(E["b0"] + d * (i / 24) ** .75, 1200 + 80 * i, .15)
    s_boom(E["b0"] + d, .7); s_rise(E["c0"] - .9, .9, .4); s_boom(E["c0"], .7); s_heart(E["c0"] + .8, .5); s_whoosh(E["split"] - .1, .6, .6); s_boom(E["split"], .8); s_clank(E["split"], .3)
    for ev, m in (("own", 76), ("ope", 81)):
        for k in (0, 1): s_tick(E[ev] + k * .35, 1500 + 300 * k, .3); s_ting(E[ev] + k * .35, m + 3 * k, .11)
    s_whoosh(E["d0"] - .1, .5, .4); s_whoosh(E["coin"], .5, .3); s_ting(E["coin"] + .55, 91, .18); s_clank(E["coin"] + .95, .35); s_whoosh(E["fee"], .5, .3); [s_ting(E["fee"] + .55 + k * .07, m, .16) for k, m in enumerate((84, 88, 91))]
    s_boom(E["e0"], .6); [(s_tick(E["e0"] + .1 + i * .33, 1500 + 200 * i, .3), s_ting(E["e0"] + .12 + i * .33, (76, 79, 84, 88)[i], .12)) for i in range(4)]
    s_whoosh(E["c1"], .5, .4); s_rise(E["c1"] - .1, .85, .4); s_boom(E["join"], 1.); s_braam(E["join"], 41, .26, 1.8); s_whoosh(E["a2"] - .2, .5, .4)
    for i in range(4): s_clank(E["lit"] + i * .16, .22); s_ting(E["lit"] + i * .16, (77, 81, 84, 89)[i], .16)
    s_sub(0, E["b0"], .16); pad(0, E["b0"], (40, 47, 52, 55, 59), .032, 80)
    st = (E["join"] - E["b0"]) / 152; q = 38 * st
    for k, (r, ch) in enumerate(((40, (52, 59, 64, 67)), (36, (52, 55, 60, 64)), (43, (55, 59, 62, 67)), (38, (54, 57, 62, 66)))):
        a = E["b0"] + k * q; pad(a, a + q, ch, .035, 40); pulse(a, a + q, (r, r + 12, r, r + 7, r, r + 12, r + 10, r + 7), st, .12)
    pad(E["join"], END, (52, 56, 59, 64, 68), .045, 38); s_sub(E["join"], END, .12)
