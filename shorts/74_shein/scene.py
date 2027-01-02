"""SHEIN：巨大工場から小箱が1つ → 服の山に× → 服のオーディション（100〜200着） → 売れたら増える → 売れなければ退場 → 倉庫がスッキリ → 当たりだけ増やす"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_wear import *
K = (("dress", "FF5A8A", "FFF3B0"), ("tee", "3A9BFF", "FFFFFF"), ("tee", "FFB400", "FFFFFF"), ("dress", "8B5CF6", "FFE0F0"), ("tee", "2EC4A6", "FFFFFF"))
wear = lambda i: Wear(*K[i % 5])
# 0
floor(0, "FFE3A6"); F0 = Factory(); C0 = Carton(); D0 = wear(0); U0 = [puff("FFFFFF") for _ in range(4)]
# 1
A1 = 200; floor(A1, "D5C8F2"); H1 = [wear(i) for i in range(9)]; P1 = Shock(1); X1 = [prism([(-2.9, -.38), (2.9, -.38), (2.9, .38), (-2.9, .38)], .5, (0, 0, 0), M("FF2E3E"), None, .08) for _ in (0, 1)]; C1 = Carton(); POS = [(-2.1, 0), (0, 0), (2.1, 0), (-1.5, 1.45), (.6, 1.45), (2.2, 1.45), (-.8, 2.9), (1.1, 2.9), (.1, 4.2)]
# 2
A2 = 400; stage(A2); Q2 = [wear(i) for i in range(3)]; G2 = Sign("100〜200着", .62, 4.0, 1.1, "FFD23F", "D8324A"); N2 = [Sign(str(i + 1), .5, .7, .7, "FFFFFF", "1A1420") for i in range(3)]
# 3
A3 = 600; floor(A3, "FFD6E2"); D3 = wear(0); P3 = [Shock(i) for i in (0, 2, 3, 4)]; M3 = [wear(0) for _ in range(8)]; R3 = Rain(12)
# 4
A4 = 800; stage(A4, "4B5488", "39406B"); T4 = wear(1); E4 = Sign("おしまい", .7, 3.3, 1.15, "2A2438", "FFFFFF")
# 5
A5 = 1000; floor(A5, "E5E9F2"); H5 = [wear(i + 1) for i in range(9)]; P5 = Shock(4, "35A65A"); C5 = Carton(); V5 = [puff("FFFFFF") for _ in range(5)]; [box((.25, 1.4, 5.6), (A5 + q * 3.1, 2.4, 2.8), M("8E99AB")) for q in (-1, 1)]; [box((6.2, 1.4, .2), (A5, 2.4, z), M("AEB9CC")) for z in (1.9, 3.7, 5.5)]
# 6
A6 = 1200; floor(A6, "FFF0C9"); Q6 = [wear(i) for i in (1, 0, 2)]; C6 = [Carton() for _ in range(3)]; M6 = [wear(0) for _ in range(6)]; P6 = Shock(2); B6 = empty(); crown(B6, (0, 0, 0), 1.5)
def off(): gone(F0, C0, D0, U0, H1, P1, X1, C1, Q2, G2, N2, D3, P3, M3, R3, T4, E4, H5, P5, C5, V5, Q6, C6, M6, P6, B6)
OUT = tm(0, .55); WHY = tm(0, 1); PILE = tm(1, .5); CROSS = tm(1, 2); NUM = tm(2, 2); HOT = CUT[3] + .2; MORE = tm(3, 1); END4 = tm(4, 1); MT = tm(5, 1); CLEAR = tm(5, 2); HITP = tm(6, 1); WIN = tm(6, 2); LOOP = END - .3
events(out=OUT, why=WHY, pile=PILE, cross=CROSS, num=NUM, hot=HOT, more=MORE, end4=END4, mt=MT, clear=CLEAR, hitp=HITP, win=WIN, loop=LOOP)
def hook(t):
    o = t > OUT; u = cl((t - OUT) / .38); F0.put((-.3, 1.0, 0), t, "shock" if t > WHY else "grin" if not o else "", 1.06, sq=(.05 * math.sin(t * 34) if not o else bounce(t, OUT, .2)))
    for i, p in enumerate(U0): q = (t * .9 + i * .25) % 1; put(p, (-2.4 + .95 * (i % 2), 1.5, 5.9 + 1.5 * q), .9 * (1 - q) + .1)
    if o: C0.put((1.1 + .1 * u, -.5 - 2.3 * u, 1.3 * math.sin(math.pi * u)), t, "", .62 + .2 * u, rot=6.283 * (1 - u), sq=bounce(t, OUT + .38, .25), arm=1 if t > WHY else 0)
    return [shot(0, 14.2 - .9 * ease(t, OUT, .5), 2.8 + shake(t, OUT, .14), 3.6, FULL, ("burst", "FFE03A", "FFB400") if not o else ("burst", "BFE9FF", "7CC8F5"), c=(1.2, -2.8, 1.3))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        c = t > CROSS; s = cl((t - CROSS - .55) / .25)
        if s < 1:
            for i, w in enumerate(H1):
                a = PILE + .06 * i; q = cl((t - a) / .22) ** 2
                if t > a: x, z = POS[i]; w.put((A1 + x, .4 - .1 * i, z + 7 * (1 - q)), t, "shock" if c else "", .95 * (1 - s) + .01, ph=i, arm=.3)
        else: C1.put((A1, -1.2, 0), t, "", 1.5 * back(t, CROSS + .8, .2), arm=1)
        if t < PILE: P1.go((A1, -1.5, 0), t, "", k=1.4, arm=.6)
        if c and s < 1:
            for o, r in zip(X1, (.72, -.72)): put(o, (A1, -2.4, 2.9), 1.15 * back(t, CROSS, .2), r)
        return [shot(A1, 14.0, 2.85 + shake(t, CROSS, .2), 3.7, FULL, ("dots", "EBDDFF", "B995F5") if not c else ("burst",))]
    if t < CUT[3]:
        n = t > NUM
        for i, (w, g) in enumerate(zip(Q2, N2)):
            a = CUT[2] + .1 + .12 * i; w.put((A2 + (i - 1) * 2.05, -.7, .5 + 4 * (1 - back(t, a, .3)) * (t < a + .3) + .22 * abs(math.sin(t * 9 + i)) * n), t, "", 1.0, arm=1 if n else .2, ph=i, sq=bounce(t, a + .2, .2)); g.put((A2 + (i - 1) * 2.05, -1.5, .95), .75)
        if n: G2.put((A2, -2.0, 4.75), back(t, NUM, .22), .04 * math.sin(t * 8))
        return [shot(A2, 14.0, 2.9 + shake(t, NUM, .1), 3.7, FULL, ("dots", "FFF0C9", "FFC94D"))]
    if t < CUT[4]:
        m = t > MORE
        if not m:
            D3.put((A3, -.8, .3 * abs(math.sin(t * 10))), t, "", 1.45, arm=1); R3.fall(A3, t + 1, CUT[3], 8)
            for i, p in enumerate(P3): p.go((A3 + (-2.3, 2.3, -1.5, 1.5)[i], (-.3, -.3, -2.6, -2.6)[i], .3 * abs(math.sin(t * 11 + i))), t, "", k=.85, arm=1)
        else:
            D3.put((A3, -2.0, .15 * abs(math.sin(t * 9))), t, "", 1.3, arm=1, sq=bounce(t, MORE, .2))
            for i, w in enumerate(M3):
                a = MORE + .08 + .08 * i; x, y, z = ((-2.1, -.8, 0), (2.1, -.8, 0), (-1.1, .8, 1.7), (1.1, .8, 1.7), (-2.4, 1.2, 1.9), (2.4, 1.2, 1.9), (-.9, 2.2, 3.7), (.9, 2.2, 3.7))[i]
                if t > a: w.put((A3 + x, y, z + .15 * abs(math.sin(t * 9 + i))), t, "", .95 * back(t, a, .22), arm=1, ph=i)
        return [shot(A3, 14.0, 2.85, 3.7, FULL, ("dots", "FFE3EE", "FF9CC2") if not m else ("burst",))]
    if t < CUT[5]:
        e = t > END4; u = max(0, t - END4 - .12); T4.put((A4, -.8, .5 - 14 * u * u), t, "shock" if e else "sad", 1.4, arm=1 if e else 0, rot=1.2 * u)
        if e: E4.put((A4, -2.0, 4.4), back(t, END4 + .1, .2), -.05)
        return [shot(A4, 13.6, 2.8 + shake(t, END4 + .1, .14), 3.6, FULL, ("gloom",), q=(A4, -.8, 4.3))]
    if t < CUT[6]:
        c = t > CLEAR - .1; s = cl((t - CLEAR + .1) / .22)
        if t > MT - .1 and s < 1:
            for i, w in enumerate(H5):
                x, z = POS[i]; q = cl((t - MT + .1 - .03 * i) / .18) ** 2; w.put((A5 + x, .2 - .1 * i, z + 7 * (1 - q)), t, "sad" if not c else "shock", .95 * (1 - s) + .01, ph=i)
        if c:
            P5.go((A5 - .9, -1.4, .3 * abs(math.sin(t * 9))), t, "", k=1.3, arm=1); C5.put((A5 + 1.6, -1.4, 0), t, "", 1.0, arm=1)
            for i, v in enumerate(V5): w = cl((t - CLEAR + .1) / .5); put(v, (A5 + 3.2 * w * math.cos(i * 1.26), -.5, 2.6 + 2.4 * w * math.sin(i * 1.26)), 1.3 * (1 - w) + .001)
        elif t < MT - .1: P5.go((A5, -1.5, 0), t, "", k=1.4, arm=.2)
        return [shot(A5, 14.0, 2.85, 3.7, FULL, ("gloom",) if MT - .1 < t and not c else ("dots",) if not c else ("burst", "A5F0E0", "5AD6C0"))]
    h = t > HITP; u = ease(t, HITP, .25)
    if t < WIN:
        for i, (w, c) in enumerate(zip(Q6, C6)):
            x = A6 + (i - 1) * 2.15; hit = i == 1
            c.put((x, -1.6, 0), t, "", .8 * (1 if hit or not h else 1 - u) + .001, ph=i); w.put((x, -.4, 1.15 + (.35 * abs(math.sin(t * 10)) if hit and h else 0)), t, "" if hit or not h else "sad", (.95 + .4 * u) if hit else .95 * (1 - u) + .001, arm=1 if hit and h else .2, ph=i)
        if h:
            put(B6, (A6, -.5, 4.95 + .35 * abs(math.sin(t * 10))), .9 * back(t, HITP, .25))
            for i, w in enumerate(M6):
                a = HITP + .35 + .07 * i; x, y, z = ((-2.2, -.9, 0), (2.2, -.9, 0), (-2.0, .6, 1.9), (2.0, .6, 1.9), (-2.1, 1.4, 3.6), (2.1, 1.4, 3.6))[i]
                if t > a: w.put((A6 + x, y, z), t, "", .9 * back(t, a, .22), arm=1, ph=i)
        return [shot(A6, 14.0, 2.85 + shake(t, HITP, .12), 3.7, FULL, ("dots", "FFF6DC", "FFD98A") if not h else ("burst",))]
    Q6[1].put((A6 - 1.25, -1.4, .25 * abs(math.sin(t * 9))), t, "", 1.4, arm=1); put(B6, (A6 - 1.25, -1.5, 3.75 + .25 * abs(math.sin(t * 9))), .95); P6.go((A6 + 1.75, -1.2, .25 * abs(math.cos(t * 9))), t, "", k=1.25, arm=1)
    return [shot(A6, 13.6, 2.8, 3.6, FULL, ("burst", "FFC9DD", "FF9CC2"))]
run(update)
