# 福袋の中身：文字・光・効果音（common/cine_post.py から読み込まれる）
C = 1500; E = EV
CAP = [(0, 0, .3, C, ["お正月の[福袋]"]), (0, .38, 1.06, C, ["中には、[お店の狙い]が", "隠れています"]),
    (1, 0, .55, C, ["[売れ残り]を詰めただけ"]), (1, .6, 1.08, C, ["そう思っていませんか？"]),
    (2, 0, .16, C, ["実は…"]), (2, .2, .72, C, ["[福袋のため]に", "用意された商品も多い"]), (2, .72, 1.06, C, ["…と言われています"]),
    (3, 0, .4, C, ["では、[なぜ安く]売るのか"]), (3, .5, .7, C, ["狙いの一つは"]), (3, .72, 1.05, C, ["[お店に来てもらう]こと"]),
    (4, 0, .5, C, ["福袋を買いに来た人は"]), (4, .5, 1.07, C, ["[ほかの売り場]も", "見てくれます"]),
    (5, 0, .42, C, ["袋の中身だけでなく"]), (5, .46, 1.06, C, ["[来てくれること自体]に", "価値がある"]),
    (6, 0, .5, C, ["お得は、", "お店への[招待状]"]), (6, .54, 1.12, 1560, ["だから今年も、", "[福袋が待っています]"])]
LAB = ("ニット", "ぼうし", "バッグ", "マフラー")
def hit(t, a, d=.35): return math.exp(-(t - a) / d * 3) if t >= a else 0
def fx(t):
    o = {}; h = 10 * hit(t, 0, .5) + sum(12 * hit(t, E["drop"] + i * .33 + .5, .25) for i in range(3)) + 20 * hit(t, E["b0"], .4) + 26 * hit(t, E["pop"], .45)
    o["shake"] = (h * math.sin(t * 95), h * math.cos(t * 80)); o["ca"] = 1.5 + h * .35
    w = lambda a, g, d=.4: g * hit(t, a, d) + (g * ease(t, a - .18, .18) if t < a else 0)
    o["flash"] = w(E["b0"], .8) + w(E["d0"], .35, .3) + w(E["e0"], 1., .5) + w(E["f0"], .5, .3) + .5 * hit(t, E["g0"], .3) + .7 * hit(t, E["pop"], .4)
    if t >= E["a2"] or E["g0"] <= t < E["g0"] + 1: o["flashcol"] = (1, .85, .5)
    r = .25 * hit(t, E["b0"], .5) + .55 * ease(t, E["e0"] - .6, .6) * (t < E["e0"]) + .3 * hit(t, E["e0"], .5) + .4 * ease(t, E["f0"] - .3, .3) * (t < E["f0"]) + .3 * ease(t, E["a2"] - .25, .25) * (t < E["a2"]) + .2 * hit(t, E["pop"], .4)
    if r > .015: o["radial"] = r
    if t < E["b0"] or t >= E["a2"]:
        q = 1 + .4 * ease(t, E["pop"], .2) * (1 - ease(t, END - .6, .4)) * (t > E["a2"]); x, y = anchor("top", t); o["beams"] = [((x, min(y, -40)), (540, anchor("base", t)[1]), 70, 470, (1, .82, .55), .16 * q)]
    if t < S[1]: o["dim"] = .55 if int(t * 24) in (14, 15, 18, 47, 48, 50) else 1
    return o
def draw(c, t):
    if t < S[1] - .15:                                          # 冒頭の謎
        a = 1 - ease(t, S[1] - .35, .2); j = 3 * math.sin(t * 31); c.text((540, 250), "福袋の中にいるのは、", 84, alpha=a); k = 1 + .15 * (1 - cl(t / .16)) ** 2
        c.text((540 + j, 420), "誰？", 250, k, col=(255, 236, 236), glowcol=RE, alpha=a, glow=1)
    if E["drop"] + .4 < t < E["puff"]: c.text((540, 330), "売れ残り？", 170, 1 + .5 * (1 - cl((t - E["drop"] - .4) / .14)) ** 2, col=(205, 205, 215), glow=.5)
    if E["puff"] <= t < E["b0"] - .1: c.text((540, 330), "本当に？", 190, 1 + .3 * (1 - cl((t - E["puff"]) / .14)) ** 2, col=(255, 236, 236), glowcol=RE, glow=1)
    if E["b0"] + .25 < t < E["c0"] - .02:
        c.text((540, 210), "福袋専用の商品", 118, alpha=ease(t, E["b0"] + .25, .3), glowcol=YE)
        for i, s in enumerate(LAB):
            b = E["b0"] + .75 + i * .3; q = ease(t, b, .25)
            if q > 0: x, y = anchor(f"l{i}", t); c.line((x + 14, y), (x + 14 + int(60 * q), y), WH, 4, q); c.text((x + 88, y), s, 60, alpha=q, glowcol=YE, anchor="l", w=800)
        c.text((540, 1700), "※主に衣料品の例。中身は店によって異なります", 32, alpha=.75, glow=0, w=500)
    if E["c0"] + .1 <= t < E["d0"] - .05: c.text((540, 330), "なぜ安い？", 180, 1 + .3 * (1 - cl((t - E["c0"] - .1) / .14)) ** 2, glowcol=RE)
    if E["d0"] + .15 < t < E["e0"] - .3:
        u = cl((t - E["d0"] - .1) / 2.1); c.text((540, 270), f"{int(round(5 * 200 ** u)):,}人", 190, glowcol=YE, glow=1)
    if t >= E["pop"] and t < END - .02: c.text((540, 270), "お店で待ってる！", 122, 1 + .5 * (1 - cl((t - E["pop"]) / .14)) ** 2, alpha=1 - ease(t, END - .5, .3), glowcol=YE, glow=1)
def sound():
    s_boom(0, .9); s_braam(0, 32, .28); [s_heart(t, .6) for t in (1.0, 2.0, 3.0, 3.9)]
    for a in (.25, 1.15, 2.6, 3.4): [add(sfx, a + k * .055, nz(.05, 3) * np.exp(-tt(.05) / .015), .16) for k in range(8)]
    for i in range(3): s_whoosh(E["drop"] + i * .33, .5, .3); s_boom(E["drop"] + i * .33 + .48, .55)
    s_whoosh(E["puff"], .5, .5); s_rise(E["b0"] - .9, .9, .35); s_boom(E["b0"], .9); s_ting(E["b0"] + .05, 77, .15)
    for i in range(4): s_tick(E["b0"] + .75 + i * .3, 1300 + 250 * i, .3); s_ting(E["b0"] + .75 + i * .3, (72, 76, 79, 84)[i], .1)
    s_whoosh(E["c0"] - .1, .6, .6); s_heart(E["c0"] + .7, .6); s_boom(E["d0"], .6)
    for i in range(20): s_tick(E["d0"] + .1 + 2.1 * (i / 20) ** .75, 1200 + 90 * i, .15)
    s_rise(E["d0"] + .8, E["e0"] - E["d0"] - .8, .5); s_boom(E["e0"], .9)
    for i in range(4): s_clank(E["e0"] + .25 + i * .62, .22); s_ting(E["e0"] + .27 + i * .62, (76, 79, 81, 84)[i], .12)
    s_whoosh(E["f0"] - .2, .8, .5); s_rise(E["f0"] + .4, 1.4, .3); s_boom(E["f0"] + 1.9, .7); s_whoosh(E["g0"], .6, .5); s_whoosh(S[6] + .5, .55, .5); s_ting(S[6] + 1.0, 84, .18)
    s_heart(E["a2"] + .05, .8); s_boom(E["pop"], 1.); s_braam(E["pop"], 41, .26, 2.); [s_ting(E["pop"] + .05 + k * .07, m, .16) for k, m in enumerate((77, 81, 84, 89))]
    s_sub(0, E["b0"], .16); pad(0, S[1], (41, 47, 53, 56), .032, 90); pad(S[1], E["b0"], (40, 46, 52, 55), .032, 90)
    st = (E["a2"] - E["b0"]) / 128; q = 32 * st
    for k, (r, ch) in enumerate(((41, (53, 60, 65, 68)), (37, (53, 56, 61, 65)), (44, (56, 60, 63, 68)), (39, (55, 58, 63, 67)))):
        a = E["b0"] + k * q; pad(a, a + q, ch, .035, 40); pulse(a, a + q, (r, r, r + 12, r, r + 7, r, r + 12, r), st, .13)
    pad(E["pop"], END, (53, 57, 60, 65, 69), .05, 36); s_sub(E["pop"], END, .12)
