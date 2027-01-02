"""株：過去最高なのに落ちる会社くん → 買いたい/売りたいで株価が動く → 90点 → みんなは95点を期待 → 売り → すべり落ちる → 期待との差"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_market import *
def bars(x, L, cs="9AD0FF"): return [box((1.35, 1.3, 1), (x + a, 0, .5), M(cs), None, 0) for a in L]
def bar(o, h): h = max(.02, h); o.scale = (1, 1, h); o.location.z = h / 2
# 0
floor(0, "FFE9B8"); X0 = (-2.5, -1.1, .3, 1.75); BA = bars(0, X0[:3]) + bars(0, X0[3:], "FF6B6B"); C0 = Company(); S0 = Sign("過去最高!", .6, 2.9, .9, "FF3B3B", "FFFFFF"); D0 = arrow()
# 1
A1 = 200; floor(A1, "DCEBF5"); PL = box((2.0, 1.6, 1), (A1, .6, .5), M("FFD23F"), None, 0); K1 = Sign("株価", 1.0, 2.5, 1.5, "FFFFFF", "1A1420"); CB, CS = Crowd(9), Crowd(9); SB = Sign("買いたい", .5, 2.3, .8, "FF3B3B", "FFFFFF"); SS = Sign("売りたい", .5, 2.3, .8, "2F6BFF", "FFFFFF"); U1, V1 = arrow("FF3B3B", down=False), arrow()
# 2
A2 = 400; floor(A2, "E7C79A"); box((6.0, .2, 3.1), (A2, 2.0, 3.6), M("2F7D5B"), None, .03); box((6.3, .15, 3.4), (A2, 2.1, 3.6), M("B5713A"), None, .03); C2 = Company(); T2 = Sign("90点", 1.25, 3.3, 2.0, "FFFFFF", "E0302E"); CF = [box((.22, .05, .22), HIDE, M(CL[i % 6]), None, 0) for i in range(26)]
# 3
A3 = 600; floor(A3, "FFF0C9"); C3 = Company(); T3 = Sign("90点", .85, 2.3, 1.3, "FFFFFF", "E0302E"); B3 = 660; floor(B3, "A9B2CF"); P3 = [Shock(i) for i in (0, 1, 3)]; N3 = [Sign("95点", .72, 1.85, 1.1, "FFD23F", "1A1420") for _ in P3]
# 4
A4 = 800; floor(A4, "D5DDF0"); P4 = [Shock(i) for i in (2, 4, 5)]; K4 = [Sign("株", .75, 1.15, 1.15, "FFF6DC", "D8324A") for _ in range(9)]
# 5
A5 = 1000; C5 = Company(); SL = [(-3.9, 5.3), (-2.2, 5.9), (-1.0, 4.0), (-.1, 4.5), (1.3, 1.9), (2.0, 2.3), (4.4, -1.2)]
for (a, b), (c, d) in zip(SL, SL[1:]): prism([(a, -6), (c, -6), (c, d), (a, b)], 1.6, (A5, .2, 0), M("BFD9FF"), None, 0); line([(A5 + a, -.65, b), (A5 + c, -.65, d)], .16, M("2F6BFF"))
# 6
A6 = 1200; floor(A6, "FFE3EA"); E6, R6 = box((1.9, 1.3, 1), (A6 - 1.6, 0, .5), M("FFD23F"), None, 0), box((1.9, 1.3, 1), (A6 + 1.6, 0, .5), M("FF8FA0"), None, 0); G6 = box((1.9, 1.2, 1), HIDE, M("7FA4FA"), None, 0); C6 = Company(); P6 = Shock(3)
def off():
    gone(C0, S0, D0, K1, SB, SS, U1, V1, C2, T2, CF, C3, T3, P3, N3, P4, K4, C5, C6, P6, G6); CB.put([], 0); CS.put([], 0)
FALL = tm(0, 1); SOLD = tm(0, 3); BUY = tm(1, 1); SELL = tm(1, 2); P90 = tm(2, 1); WOW = tm(3, 0); BUT = tm(3, 1); E95 = tm(3, 3.1); GAS = tm(4, 1); THROW = tm(4, 1.4); GOOD = tm(5, 1); DROP = tm(5, 2); ONLY = tm(6, 1); GAP = tm(6, 2); LOOP = END - .3
events(fall=FALL, sold=SOLD, buy=BUY, sell=SELL, p90=P90, wow=WOW, but=BUT, e95=E95, gas=GAS, throw=THROW, good=GOOD, drop=DROP, only=ONLY, gap=GAP, loop=LOOP)
def hook(t):
    f = cl((t - FALL + .05) / .32) ** 2; h = 2.6 - 2.3 * f; n = t > FALL - .05
    for o, v in zip(BA, (.8, 1.4, 2.0, h)): bar(o, v)
    C0.put((X0[3], 0, h), t, "shock" if n else "", .82, arm=1, rot=(.1 * math.sin(t * 30) if n else .05 * math.sin(t * 7)), sq=bounce(t, FALL + .27, .25)); S0.put((X0[3] - .55, -1.1, h + 3.15), .95, .05 * math.sin(t * 6))
    if n: put(D0, (-1.75, -.9, 4.1 - .25 * abs(math.sin(t * 8))), 1.25 * back(t, FALL - .05, .25))
    return [shot(0, 14.0 - .8 * ease(t, 0, CUT[1]), 2.85 + shake(t, FALL + .27, .2), 3.6, FULL, ("burst",) if not n else ("burst", "A9C4FF", "7FA4FA"))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        u, d = ease(t, BUY + .1, .5), ease(t, SELL + .1, .5); h = 1.6 + 1.7 * u - 2.45 * d; bar(PL, h); K1.put((A1, .2, h + .85), 1, .04 * math.sin(t * 9))
        L = [(-3.05 + .78 * (i % 3), -2.3 - .95 * (i // 3)) for i in range(9)]; gb, gs = ease(t, BUY - .1, .35), ease(t, SELL - .1, .35)
        CB.put([(A1 + x - 4 * (1 - gb) - 4 * gs, y) for x, y in L], t, 1, .4, 10); CS.put([(A1 - x + 5 * (1 - gs), y) for x, y in L], t, 1, .4, 10)
        if gb and not gs: SB.put((A1 - 1.5, -1.9, 2.75), back(t, BUY, .25)); put(U1, (A1 + 2.25, 0, 3.5 + .25 * abs(math.sin(t * 8))), .95 * back(t, BUY + .1, .25))
        if gs: SS.put((A1 + 1.5, -1.9, 3.15), back(t, SELL, .25)); put(V1, (A1 - 2.25, 0, 3.4 - .25 * abs(math.sin(t * 8))), .95 * back(t, SELL + .1, .25))
        return [shot(A1, 14.0, 2.75 + shake(t, SELL + .55, .12), 3.9, FULL, ("dots",) if not gb else ("dots", "FFE0E0", "FF9C9C") if not gs else ("dots", "D6E2FF", "8FB0FA"))]
    if t < CUT[3]:
        g = t > P90 - .05; C2.put((A2, -1.0, .35 * abs(math.sin(t * 8)) * g), t, "", 1.1, arm=1 if g else .2)
        if g:
            T2.put((A2, -.6, 4.75), 1.05 * back(t, P90 - .05, .25), .06 * math.sin(t * 8))
            for i, c in enumerate(CF): u = t - P90; v = random.Random(i); c.location = (A2 + v.uniform(-3, 3), v.uniform(-2.5, -1), v.uniform(5.5, 10) - 2.6 * u); c.rotation_euler = (t * 5 + i, t * 4, i)
        return [shot(A2, 13.6, 2.75, 3.6, FULL, ("dots", "FFF2C2", "FFD36B"))]
    if t < CUT[4]:
        e = ease(t, BUT - .1, .22); u, d = split(e, 880); C3.put((A3, -.3, .4 * abs(math.sin(t * 9)) * (1 - .7 * e)), t, "", 1.15 - .2 * e, arm=1); T3.put((A3 + 1.95 - .1 * e, -1.5, 1.4), .85, .1 * math.sin(t * 9))
        r = [shot(A3, 13.6, 2.6 - .5 * e, 3.6, u, ("burst",))]
        if e > .02:
            n = t > E95 - .1
            for i, (p, s) in enumerate(zip(P3, N3)):
                x = B3 + (i - 1) * 2.05; p.go((x, -.5, 0), t, "flat", k=.95, arm=1 if n else 0)
                if n: s.put((x, -.9, 2.95 + .08 * math.sin(t * 7 + i)), .98 * back(t, E95 - .1 + .07 * i, .22), .05 * math.sin(t * 6 + i))
            r.append(shot(B3, 13.4, .7, 2.6, d, ("gloom",)))
        return r
    if t < CUT[5]:
        g, w = t > GAS - .1, t > THROW
        for i, p in enumerate(P4): p.go((A4 + (i - 1) * 2.1, -1.2, 0), t, ("angry" if w else "shock") if g else "", k=1.05, arm=1 if g else .6, rot=.06 * math.sin(t * 28 + i) if g and not w else 0, sq=bounce(t, GAS, .2))
        for j, k in enumerate(K4):
            i, n = j % 3, j // 3; a = THROW + .09 * i + .2 * n
            if not w and n == 0: k.put((A4 + (i - 1) * 2.1, -1.9, 2.95 + .08 * math.sin(t * 6 + i) + .4 * g), .95)
            elif t > a: q, s_ = fly(t, a, (A4 + (i - 1) * 2.1, -1.9, 3.2), ((i - 1) * 1.2 + (n - 1) * .8, -1.2, 6.5)); k.put(q, .95, s_)
        return [shot(A4, 13.8, 2.55 + shake(t, GAS, .15), 3.6, FULL, ("dots",) if not g else ("gloom",) if not w else ("burst", "A9C4FF", "7FA4FA"))]
    if t < CUT[6]:
        q = cl((t - DROP + .12) / .75) ** 1.4; n = t > DROP - .12
        x, z = along(SL[1:], length(SL[1:]) * .6 * q); C5.put((A5 + x + .05, -.1, z + .1), t, "shock" if n else "", .78, arm=1, rot=.5 + .1 * math.sin(t * 25) if n else .05 * math.sin(t * 9))
        return [shot(A5 - .35 + .45 * q, 14.2, 3.1 - .6 * q, 3.9, FULL, ("speed",) if n else ("dots", "FFF2C2", "FFD36B"))]
    g = t > GAP - .1; a, b = ease(t, CUT[6] + .1, .35), ease(t, ONLY - .1, .35); bar(E6, 3.35 * a); bar(R6, 2.35 * b); k = back(t, GAP - .1, .25) if g else 0
    P6.go((A6 - 1.6, -.1, 3.35 * a), t, "flat" if g else "", k=.72); C6.put((A6 + 1.6, 0, 2.35 * b + k), t, "shock" if g else "", .6, arm=.8)
    if g: G6.location = (A6 + 1.6, 0, 2.35 + .5 * k); G6.scale = (1, 1, k)
    return [shot(A6, 14.0, 2.75 + shake(t, GAP, .15), 3.8, FULL, ("dots", "FFD6E2", "FFA9C2") if not g else ("burst",), e=(A6 - 1.6, -.7, 1.2), r=(A6 + 1.6, -.7, 1.2), g=(A6 + 1.6, -.7, 2.85))]
run(update)
