# 1円玉の赤字ミステリー：文字・光・効果音（common/cine_post.py から読み込まれる）
C = 1500; E = EV
CAP = [(0, 0, .15, C, ["1円玉。"]), (0, .2, .72, C, ["実は、作るのに", "[約3円]かかる"]), (0, .72, 1.06, C, ["…と言われています"]),
    (1, 0, .5, C, ["1円を作るのに、[3円]"]), (1, .57, 1.06, C, ["どう見ても、[赤字]"]),
    (2, 0, .5, C, ["でも、1円玉の仕事は"]), (2, .5, 1.08, C, ["[一度きり]では", "終わりません"]),
    (3, 0, .37, C, ["お店から、お客さんへ"]), (3, .4, .7, C, ["また、別のお店へ"]), (3, .73, 1.06, C, ["[何度も]使われます"]),
    (4, 0, .4, C, ["もし1円玉がなければ"]), (4, .46, 1.07, C, ["おつりが[ぴったり]", "払えません"]),
    (5, 0, .45, C, ["[作る値段]だけでは"]), (5, .45, 1.08, C, ["本当の価値は", "見えないんです"]),
    (6, 0, .47, C, ["価値は、[使われた回数]で", "決まる"]), (6, .6, .82, C, ["だから、1円玉は"])]
LAB = (("作る値段", "red"), ("おつり", 0), ("買い物", 0), ("何度も使う", 0))
def hit(t, a, d=.35): return math.exp(-(t - a) / d * 3) if t >= a else 0
def fx(t):
    o = {}; h = 26 * hit(t, E["red"], .4) + 34 * hit(t, E["win"], .5) + 14 * hit(t, 0, .4) + 12 * hit(t, E["cost"] + .5, .3)
    o["shake"] = (h * math.sin(t * 95), h * math.cos(t * 80)); o["ca"] = 1.5 + h * .35
    o["flash"] = .9 * hit(t, E["win"], .5) + .35 * hit(t, E["red"], .3) + max(hit(t, E["d0"], .5), ease(t, E["d0"] - .22, .22) if t < E["d0"] else 0) + .7 * hit(t, E["b0"], .3) + .5 * hit(t, E["f0"], .3)
    if E["red"] <= t < E["red"] + .5: o["flashcol"] = (1, .15, .15)
    r = .5 * ease(t, E["c0"] + 1.05, .5) * (t < E["d0"]) + .25 * hit(t, E["b0"], .5) + .3 * hit(t, E["c0"], .3) + .45 * ease(t, E["f0"] + 1.95, .5) * (t < E["g0"]) + .22 * hit(t, E["f0"], .8) + .25 * ease(t, E["leap"], .4) * (t < E["b0"]) + .2 * hit(t, E["win"], .4)
    if r > .015: o["radial"] = r
    if t < E["leap"] or t >= E["g0"]:
        x, y = anchor("lamp", t); q = 1.6 if t < S[2] else .8
        if E["g0"] <= t < E["win"]: q = .5
        o["beams"] = [((x, y), (540, anchor("table", t)[1]), 50, 420, (1, .82, .55) if t < E["red"] or t > S[5] else (1, .3, .25) if t < S[2] - .1 else (.6, .78, 1), .13 * q)]
    if t > END - .5: o["dim"] = 1 - .25 * ease(t, END - .5, .5)
    return o
def draw(c, t):
    if t < S[1] - .15:                                          # 冒頭の謎
        a = 1 - ease(t, S[1] - .35, .2); c.text((540, 270), "1円玉を1枚作ると", 82, alpha=a); k = 1 + .15 * (1 - cl(t / .16)) ** 2
        c.text((540, 440), "赤字!?", 230, k, col=(255, 236, 236), glowcol=RE, alpha=a, glow=1)
        if t > E["cost"] + .5: x, y = anchor("cost", t); c.text((max(x, 215), y - 95), "約3円※", 78, 1 + .4 * (1 - cl((t - E["cost"] - .5) / .15)) ** 2, alpha=a, glowcol=RE)
        if t > E["cost"]: c.text((540, 1700), "※推計による目安。製造原価は公表されていません", 30, alpha=.75 * a, glow=0, w=500)
    if E["red"] <= t < S[2] - .12: c.text((540, 270), "赤字", 280, 1 + .9 * (1 - cl((t - E["red"]) / .13)) ** 2, col=(255, 236, 236), glowcol=RE, glow=1.1)
    if S[2] <= t < E["leap"]: c.text((540, 400), "でも、", 170, alpha=ease(t, S[2], .3), glowcol=BL)
    if E["c0"] <= t < E["c0"] + 1.15:
        u = cl((t - E["c0"]) / 1.05); n = int(round(1024 ** u)); c.text((540, 400), f"{n:,}回", 190, glowcol=BL, glow=1)
    if E["e0"] + .5 < t < E["f0"] - .05:
        for i, (s, r) in enumerate(LAB):
            b = E["e0"] + .5 + i * .32; q = ease(t, b, .25)
            if q > 0: x, y = anchor(f"l{i}", t); col = RE if r else WH; c.line((x + 14, y), (x + 14 + int(70 * q), y), col, 4, q); c.text((x + 92, y), s, 56, alpha=q, col=col, glowcol=RE if r else BL, anchor="l", w=800)
    if E["f0"] + .5 < t < E["f0"] + 2.0: c.text((540, 520), "価値を決めるのは", 80, alpha=ease(t, E["f0"] + .5, .3), glowcol=BL)
    if t >= E["win"] and t < END - .02: c.text((540, 340), "無罪", 340, 1 + 1.1 * (1 - cl((t - E["win"]) / .13)) ** 2, alpha=1 - ease(t, END - .4, .3), glowcol=YE, glow=1.1)
def sound():
    s_boom(0, .9); s_braam(0, 33); [s_heart(t, .5) for t in (1.1, 3.2, 4.0)]
    for i in range(3): s_clank(E["cost"] + i * .16 + .18, .3)
    s_boom(E["cost"] + .5, .5); s_whoosh(S[1] - .15, .6, .5); s_heart(S[1] + .8, .6); s_rise(E["red"] - .8, .8, .25); s_boom(E["red"], 1.); s_braam(E["red"], 32, .45, 1.6)
    s_ting(S[2] + .05, 76, .14); s_heart(S[2] + .7, .5); s_rise(E["leap"] - 1.2, 1.2, .3); s_whoosh(E["leap"], .8, .7); s_boom(E["b0"], .7)
    for a, m in ((E["b0"] + 1.4, 84), (E["b1"] + .98, 88)): s_ting(a, m, .2); s_whoosh(a - .7, .6, .3)
    for i in range(18): s_tick(E["c0"] + 1.05 * (i / 18) ** .7, 1500 + 90 * i, .16)
    s_rise(E["c0"] + .2, E["d0"] - E["c0"] - .2, .5); s_boom(E["d0"], .8); s_whoosh(E["gone"], .4, .4); s_ting(E["gone"], 64, .12); s_boom(S[4] + 1.8, .4)
    s_whoosh(E["e0"], .6, .5)
    for i in range(4): s_tick(E["e0"] + .5 + i * .32, 1300 + 250 * i, .3); s_ting(E["e0"] + .5 + i * .32, 72 + i * 4, .08)
    s_boom(E["f0"], .6); s_whoosh(E["f0"], 1.1, .6); s_rise(E["f0"] + 1.4, .95, .4); s_heart(E["g0"] + .1, .8); s_heart(E["g0"] + .9, .9)
    s_boom(E["win"], 1.1); s_braam(E["win"], 41, .3, 2.); [s_ting(E["win"] + .05 + k * .07, m, .16) for k, m in enumerate((77, 81, 84, 89))]
    s_sub(0, S[2], .16); pad(0, S[2], (41, 48, 53, 56), .03, 90); pad(S[2], E["b0"], (41, 48, 53, 58), .035, 60)
    st = (E["f0"] + 2.0 - E["b0"]) / 88; q = 22 * st
    for k, (r, ch) in enumerate(((41, (53, 60, 65, 68)), (37, (53, 56, 61, 65)), (44, (56, 60, 63, 68)), (39, (55, 58, 63, 67)))):
        a = E["b0"] + k * q; pad(a, a + q, ch, .035, 40); pulse(a, a + q, (r, r, r + 12, r, r + 7, r, r + 12, r), st, .13)
    pad(E["win"], END, (53, 57, 60, 65, 69), .05, 36); s_sub(E["win"], END, .12)
