"""さおだけ屋：誰もいない道を走る竿のトラック → ひみつの看板が「本業」に → 町の金物屋 → 配達のついでに竿をのせる → 車も人ももうある → たまに1本売れてもうけ → ついでの王様"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_trip import *
# 0
floor(0, "D9DDE8"); K0 = Kei(label="さおだけ"); P0 = Pole(); X0 = Person(5); H0 = [Tower(2.2, h, c, face=False, top=2) for h, c in ((3.2, "FFD9A6"), (3.9, "BFD8F5"), (3.0, "F5C6D0"))]
# 1
A1 = 200; floor(A1, "E9DCF7"); F1 = Flip("ひみつ", "本業", .85, 3.2, 1.4, "4B5488", "FF3B3B", "FFFFFF", "FFFFFF"); P1 = Shock(5); Q1 = Pole(); R1 = Shock(1)
# 2
A2 = 400; floor(A2, "FFE3A6"); B2 = Shop("FFE9C7", "2FA36B", "金物屋", "2FA36B", "FFFFFF", .85); P2 = Shock(5); N2 = [nabe(), nejis(), hammer()]
# 3
A3 = 600; floor(A3, "AEB6C9"); K3 = Kei(); H3 = [Tower(2.2, h, c, face=False, top=2) for h, c in ((3.4, "FFD9A6"), (4.2, "BFD8F5"), (3.2, "F5C6D0"), (3.8, "CDEBC0"))]; C3 = [Carton() for _ in range(2)]
# 4
A4 = 800; floor(A4, "C9E8B5"); K4 = Kei(); P4 = Shock(5); S4 = [Sign(s, .5, 2.4, .9, "FF7A1A", "FFFFFF") for s in ("車 ある!", "人 いる!")]; W4 = Price(["追加の費用"], "FF8A7A", .48); 
# 5
A5 = 1000; floor(A5, "FFE0CC"); G5 = Shock(2); P5 = Pole(); O5 = Shock(5); R5 = Rain(14); S5 = Sign("もうけ", .7, 2.5, 1.05, "FFD23F", "D8324A")
# 6
A6 = 1200; floor(A6, "FFE3A6"); K6 = Kei(); O6 = Shock(5); P6 = [Pole() for _ in range(2)]; R6 = Rain(12); S6 = Sign("本業", .8, 2.4, 1.1, "2FA36B", "FFFFFF"); crown(O6.b, (0, .05, 2.05), 1.1); T6 = Sign("ついで", .72, 2.6, 1.05, "FF3B3B", "FFFFFF")
def off(): gone(K0, P0, X0, H0, F1, P1, Q1, R1, B2, P2, N2, K3, H3, C3, K4, P4, S4, W4, G5, P5, O5, R5, S5, K6, O6, P6, R6, S6, T6)
NOB = tm(0, 1); WHY = tm(0, 2); MAIN = tm(1, 1); SAID = tm(1, 2); SHOP = tm(2, 1); LOAD = tm(3, 1); MAN = tm(4, .5); HAVE = tm(4, 1); COST = tm(4, 2); ZERO = tm(4, 3); SELL = tm(5, 1); GAIN = tm(5, 2); WIN = tm(6, 1); LOOP = END - .3
events(nob=NOB, why=WHY, main=MAIN, said=SAID, shop=SHOP, load=LOAD, man=MAN, have=HAVE, cost=COST, zero=ZERO, sell=SELL, gain=GAIN, win=WIN, loop=LOOP)
def street(L, x0, t, v, n):
    for i, h in enumerate(L): h.put((x0 - 5.5 + ((i * 3.2 - t * v) % (3.2 * n)), 3.4, 0), t)
def hook(t):
    n = t > NOB; w = t > WHY; street(H0, 0, t, 2.2 * (not n), 3)
    K0.put((.72, .6, 0), t, "shock" if w else "sad", 1.0, run=.5); P0.put((-2.05, -1.6, 0), t, "shock" if w else "sad", 1.0, arm=1 if w else 0, rot=-.06 + .05 * math.sin(t * 36) * w, sq=bounce(t, WHY, .12))
    return [shot(0, 13.6 - .4 * ease(t, 0, 2), 2.95 + shake(t, WHY, .14), 3.6, FULL, ("gloom", "B9C3E0", "7C88B8") if not w else ("burst",), p=(-2.05, -1.6, 4.3))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        m = t > MAIN + .05; F1.put((A1, -1.0, 4.9), ease(t, MAIN - .1, .28), 1.1 * back(t, CUT[1], .22), .03 * math.sin(t * 6)); P1.go((A1, -.9, .2 * abs(math.sin(t * 9)) * m), t, "" if m else "hold", k=1.35, arm=1 if m else .1); Q1.put((A1 - 2.2, -.6, 0), t, "shock" if m else "", .95, arm=m); R1.go((A1 + 2.2, -.6, 0), t, "shock" if m else "flat", k=1.1, arm=m)
        return [shot(A1, 13.6, 2.85 + shake(t, MAIN + .1, .14), 3.6, FULL, ("dots", "E3DCF7", "B9A3EE") if not m else ("burst",))]
    if t < CUT[3]:
        s = t > SHOP - .05
        if s:
            B2.put((A2, .6, 0), t, "", 1.3 * back(t, SHOP - .05, .28), sq=bounce(t, SHOP + .05, .14)); P2.go((A2 - 2.1, -1.7, .2 * abs(math.sin(t * 9))), t, "", k=1.05, arm=1)
            for i, o in enumerate(N2): put(o, (A2 + (.3, 1.35, 2.5)[i], -2.0 + .1 * i, (.0, 0, 1.75)[i] + .3 * abs(math.sin(t * 8 + i))), (.85, .8, .6)[i] * back(t, SHOP + .1 + .08 * i, .2), .1 * math.sin(t * 9 + i))
        else: P2.go((A2, -1.2, 0), t, "", k=1.7, arm=.6)
        return [shot(A2, 13.6, 2.85 + shake(t, SHOP + .05, .12), 3.6, FULL, ("dots", "FFF3C4", "FFD060") if not s else ("burst",))]
    if t < CUT[4]:
        street(H3, A3, t, 5.5, 4); l = t > LOAD - .1; K3.put((A3 - .05, -.3, 0), t, "shock" if 0 < t - LOAD < .45 else "", 1.2, [6 * (1 - cl((t - LOAD + .1 - .06 * i) / .18) ** 2) for i in range(5)])
        for i, c in enumerate(C3): c.put((A3 - 1.9 + 1.2 * i, .1, 1.55), t, "", .78, ph=i, bob=0)
        return [shot(A3, 13.6, 2.85 + shake(t, LOAD + .1, .12) + shake(t, LOAD + .3, .08), 3.6, FULL, ("speed",))]
    if t < CUT[5]:
        if t < COST - .05:
            K4.put((A4 - .75, .9, 0), t, "", 1.0, run=.3); S4[0].put((A4 - 1.35, -.8, 5.35), back(t, CUT[4] + .05, .2), -.05)
            if t > MAN - .1: P4.go((A4 + 2.15, -1.6, .2 * abs(math.sin(t * 9))), t, "", k=1.15 * back(t, MAN - .1, .22), arm=1); S4[1].put((A4 + 1.45, -1.6, 4.75), back(t, MAN, .2), .06)
            return [shot(A4, 13.6, 2.85 + shake(t, HAVE, .1), 3.6, FULL, ("dots", "E3F7D5", "A7DB88") if t < HAVE else ("burst", "C9F0A8", "8ED46A"))]
        z = t > ZERO - .05; k = 1.5 if not z else 1.5 - 1.05 * back(t, ZERO - .05, .25); W4.put((A4 - .9 * (not z), -1.0, 0), t, "shock" if z else "grin", k, arm=1, sq=bounce(t, ZERO, .2)); P4.go((A4 + 2.1, -1.0, 0) if not z else (A4 + 1.9, -1.0, .3 * abs(math.sin(t * 10))), t, "shock" if not z else "", k=1.2, arm=1); K4.put((A4 - 1.2, 2.6, 0), t, "", .9, run=.2)
        return [shot(A4, 13.6, 2.85 + shake(t, COST, .1), 3.6, FULL, ("burst", "FFC9A8", "FF9C7A") if not z else ("burst", "A5F0E0", "5AD6C0"))]
    if t < CUT[6]:
        g = t > GAIN - .05; s = ease(t, SELL - .1, .45); j = hop(t, SELL - .1, .45, 1.3)
        O5.go((A5 - 2.1, -.9, .25 * abs(math.sin(t * 9)) * g), t, "" if s > .5 else "flat", k=1.15, arm=1 if s > .5 else 0); G5.go((A5 + 2.3, -.9, .25 * abs(math.cos(t * 9)) * (s > .5)), t, "", k=1.15 * back(t, CUT[5] + .1, .25), arm=1 if s > .5 else .5)
        P5.put((A5 - .7 + 1.3 * s, -1.5, j), t, "shock" if 0 < s < 1 else "", 1.08, arm=1 if s > 0 else 0, rot=6.283 * s if 0 < s < 1 else .05 * math.sin(t * 9))
        if g: R5.fall(A5, t + 1.5, GAIN - .2, 8); S5.put((A5 - .3, -2.6, 5.3), back(t, GAIN - .05, .22), -.05)
        return [shot(A5, 13.6, 2.85 + shake(t, GAIN, .12), 3.6, FULL, ("dots", "FFEFE3", "FFC2A0") if not g else ("burst",))]
    w = t > WIN - .05; K6.put((A6 - .55, .5, 0), t, "", 1.02, None if w else [9] * 5, run=.5); S6.put((A6 - 1.55, -1.4, .75), .85 * back(t, CUT[6], .2)); O6.go((A6 + 2.3, -1.5, .25 * abs(math.sin(t * 9)) * w), t, "", k=1.15, arm=1)
    if w: [p.put((A6 + q, .2, 3.05 + .25 * abs(math.sin(t * 9 + q))), t, "", .5, arm=1) for p, q in zip(P6, (-2.0, -.6))]; T6.put((A6 - .6, -2.0, 5.3), .9 * back(t, WIN, .2), -.06); R6.fall(A6, t + 1.4, WIN - .2, 8)
    return [shot(A6, 13.6, 2.85 + shake(t, WIN, .12), 3.6, FULL, ("dots", "FFF3C4", "FFD060") if not w else ("burst",))]
run(update)
