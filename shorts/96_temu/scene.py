"""Temu：安い値札の雨 → 工場からお店まで値段が上がる階段 → 工場とお客さんが直結 → 安さ対決のリング → 1位だけ売り場へ → 重りにつぶされる工場 → 値札を支える人たち → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_brand import *
floor(0, "FFF0C9"); P0 = Shock(3); T0 = [Price("安", c, .8) for c in ("FFD23F", "FF9A4D", "7CD9FF")]; R0 = [Sign("安", .62, .95, .85, c, "D8324A") for c in ("FFD23F", "FFFFFF", "FFD23F", "FFFFFF", "FFD23F", "FFFFFF", "FFD23F", "FFFFFF")]
A1 = 200; floor(A1, "E4F0FF"); K1 = [Factory(), Company("7CC6F7", "3A6FD8", "3A6FD8"), Company("9BE0B0", "2F9E5B", "2F9E5B"), Shop("FFE9C7", "FF7A1A", "お店", "FFFFFF", "D8324A")]; X1 = (-2.45, -.85, .75, 2.35); Z1 = (0, .95, 1.9, 2.85)
[box((1.6, 2.0, z), (A1 + x, 0, z / 2), M(c), None, .05) for x, z, c in zip(X1[1:], Z1[1:], ("B8CCF0", "9DB8EA", "82A4E2"))]; B1 = parcel(.8); Q1 = [coin(1.1) for _ in range(10)]
A2 = 400; floor(A2, "D9F5EC"); F2 = Factory(); P2 = Shock(2); B2 = [parcel(.75) for _ in range(4)]; H2 = Phone("FFF3DC"); W2 = [Company("7CC6F7", "3A6FD8", "3A6FD8"), Company("9BE0B0", "2F9E5B", "2F9E5B")]
A3 = 600; floor(A3, "8FB8F0"); box((7.2, 4.2, .7), (A3, -.6, .05), M("FFFFFF"), None, .05); [cyl(.13, 2.6, (A3 + q * 3.0, 1.2, 1.5), M("E0483C"), None, .03) for q in (-1, 1)]; [line([(A3 - 3, 1.2, z), (A3 + 3, 1.2, z)], .06, M(c)) for z, c in ((1.3, "FF5A5F"), (1.95, "FFFFFF"), (2.6, "3A86FF"))]
F3 = [Factory("FF9A4D", "C2542B"), Factory("7CD9FF", "2F7FD8"), Factory("9BE07A", "3E9B57")]; S3 = [[Sign(f"{v}円", .58, 1.75, .9, "FFD23F", "D8324A") for v in L] for L in ((500, 380, 250), (480, 350, 200), (520, 400, 300))]
A4 = 800; floor(A4, "FFE3A6"); F4 = [Factory("7CD9FF", "2F7FD8"), Factory("FF9A4D", "C2542B"), Factory("9BE07A", "3E9B57")]; S4 = Sign("200円", .6, 1.9, .95, "FFD23F", "D8324A"); cyl(1.5, 1.2, (A4, -.4, .6), M("FF5A5F"), None, .08); N4 = Sign("1", 1.0, 1.0, 1.0, "FFFFFF", "D8324A"); CN = [coin(1.1) for _ in range(1)]; E4 = [heart(.3) for _ in range(8)]
A5 = 1000; floor(A5, "D5D8EE"); F5 = Factory("7CD9FF", "2F7FD8"); W5 = Weight("E0483C"); C5 = [coin(1.1) for _ in range(8)]
A6 = 1200; floor(A6, "FFF0C9"); T6 = Price("安", "FFD23F", .9); C6 = [Shock(0), Shock(5), Shock(2)]; F6 = [Factory("FF9A4D", "C2542B"), Factory("7CD9FF", "2F7FD8")]
ALL = [P0, T0, R0, K1, B1, Q1, F2, P2, B2, H2, W2, F3, S3, F4, S4, N4, E4, F5, W5, C5, T6, C6, F6, CN]
WHY = tm(0, 1); MANY = tm(1, 2); DIR = tm(2, 3); LINK = tm(2, 1); SAME = tm(3, 1); FIGHT = tm(3, 2); WIN = tm(4, 1); CUTP = tm(5, 1); SQ = tm(5, 2); HOLD = tm(6, 1); LAST = tm(6, 2); LOOP = END - .3
events(why=WHY, many=MANY, dir=DIR, same=SAME, fight=FIGHT, win=WIN, cutp=CUTP, sq=SQ, hold=HOLD, last=LAST, loop=LOOP)
def hook(t):
    g = t > WHY - .05; P0.go((0, -1.9, .25 * abs(math.sin(t * 8)) * g), t, "shock", k=1.5, arm=1 if g else .2, sq=bounce(t, WHY, .1)); T0[0].put((-2.05, .6, 0), t, "grin", .85, arm=1, rot=.06 * math.sin(t * 7)); T0[1].put((2.05, .6, 0), t, "grin", .85, arm=1, rot=-.06 * math.sin(t * 7))
    for i, s in enumerate(R0): u = (t * .55 + (0, 3, 6, 1, 4, 7, 2, 5)[i] / 8 + .07 * i) % 1; s.put((((0, 5, 2, 7, 4, 1, 6, 3)[i] / 7 - .5) * 6.0, 1.6, 7.6 - 6.2 * u), .95, .5 * math.sin(t * 4 + i))
    return [shot(0, 14.0 - .7 * ease(t, 0, WHY + .6), 2.75 + shake(t, WHY, .15), 3.9, FULL, ("burst",))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        u = cl((t - CUT[1] - .3) / (S[1] + D[1] - CUT[1] - .7)) * 3; n = min(2, int(u)); f = ease(u - n, .25, .7); ks = (.66, .6, .6, .42)
        for i, (o, x, z) in enumerate(zip(K1, X1, Z1)):
            a = CUT[1] + .07 * i; o.put((A1 + x, -.2, z + 2 * (1 - min(1, back(t, a, .25)))), t, "grin" if i and u > i - .1 else "", ks[i] * (1.1 if abs(u - i) < .25 else 1))
        h = [z + q for z, q in zip(Z1, (2.3, 2.1, 2.1, 2.4))]; put(B1, (A1 + X1[n] + (X1[n + 1] - X1[n]) * f, -1.5, h[n] + (h[n + 1] - h[n]) * f + .9 * math.sin(math.pi * f)), .8, .4 * math.sin(math.pi * f))
        for i, c in enumerate(Q1):
            k = 1 + i // 4 if i < 8 else 3; v = (t - CUT[1] - .3) / (S[1] + D[1] - CUT[1] - .7) * 3 - k + .1
            if v > 0: put(c, (A1 + X1[k] + (i % 4 - (1.5 if i < 8 else .5)) * .4, -1.6, Z1[k] + .3 + .05 * math.sin(t * 9 + i)), .75 * min(1, v * 5), 0, .3 * math.sin(t * 5 + i))
        return [shot(A1, 14.2, 2.9, 3.9, FULL, ("dots",))]
    if t < CUT[3]:
        g = t > DIR - .1; F2.put((A2 - 2.0, -1.0, 0), t, "", 1.0, arm=.9); sc_ = ease(t, LINK, .3); P2.go((A2 + 2.0, -1.0, .25 * abs(math.sin(t * 8)) * g), t, "laugh" if g else "", k=1.2, arm=1 if g else .2)
        for i, w in enumerate(W2):                                   # 間の会社が飛んでいく
            a = DIR - .55 + .15 * i
            if t < a: w.put((A2 + (-.45, .5)[i], .9, 0), t, "", .75, ph=i)
            else: o, r = fly(t, a, (A2 + (-.45, .5)[i], .9, 0), ((-1, 1)[i] * 2.2, 1, 9), 9, 5); w.put(o, t, "shock", .75, arm=1, rot=r)
        if g:
            for i, b in enumerate(B2):
                u = (t - DIR + .1) * 1.3 - i * .3
                if u > 0: u %= 1.2; put(b, (A2 - 1.6 + 3.2 * min(1, u), -1.9, 1.6 + 2.0 * math.sin(math.pi * min(1, u))) if u < 1 else HIDE, .8, u * 3)
        return [shot(A2, 14.0, 2.75 + shake(t, DIR, .12), 3.8, FULL, ("dots", "D5FAEF", "8FE0C8") if not g else ("speed",), f=(A2 - 2.0, -1, 3.2))]
    if t < CUT[4]:
        g = t > FIGHT - .05
        for i, (o, L) in enumerate(zip(F3, S3)):
            x = A3 + (i - 1) * 2.1; a = CUT[3] + .08 * i; stp = 0 if t < FIGHT + .12 * i else 1 if t < FIGHT + .6 + .12 * i else 2; td = FIGHT + .12 * i + (.6 if stp == 2 else 0); o.put((x, -.8 - .6 * (i == 1), .4 + .2 * abs(math.sin(t * 9 + i * 2)) * g), t, "grin" if g else "", .8 * back(t, a, .25), arm=1 if g else .2, run=.4 * g, rot=.07 * math.sin(t * 11 + i) * g, ph=i)
            L[stp].put((A3 + (i - 1) * 2.0, -2.0 - .6 * (i == 1), (3.9, 4.9, 3.9)[i] - .25 * stp), (.9 if not stp else .9 * back(t, td, .2)) * (t > a + .1), .07 * math.sin(t * 9 + i))
        return [shot(A3, 14.4, 2.85 + shake(t, FIGHT, .12) + shake(t, FIGHT + .6, .1), 4.0, FULL, ("dots", "FFE3A6", "FFC861") if not g else ("burst",))]
    if t < CUT[5]:
        g = t > WIN - .05; F4[0].put((A4, -.4, 1.2 + .3 * abs(math.sin(t * 8)) * g), t, "", 1.05, arm=1 if g else .3); S4.put((A4, -2.0, .75), .95, .05 * math.sin(t * 8))
        for i, q in ((1, -1), (2, 1)): F4[i].put((A4 + q * 2.25, -.2, 0), t, "sad" if g else "", .8, arm=.1, ph=q)
        if g:
            for i, h in enumerate(E4): u = (t - WIN + .1) * .9 - i / 9; u = u % 1 if u > 0 else 0; put(h, (A4 + (i % 4 - 1.5) * 1.5, -1.2, 2.5 + 3.4 * u), 1.3 * math.sin(math.pi * u))
        return [shot(A4, 14.0, 2.75 + shake(t, WIN, .15), 3.8, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",))]
    if t < CUT[6]:
        a = CUTP; d = cl((t - a) / .16); p = t > a + .16; q = ease(t, SQ, .9); h = 2.45 * (1.3 - .3 * p) ; fs = .22 * d + .3 * q + bounce(t, a + .16, .12); F5.put((A5, -1.0, 0), t, "shock" if p and t < a + .7 else "sad", 1.55, arm=.9 if p else .1, sq=fs)
        top = (.16 + 2.95) * 1.55 * (1 - fs) * .78; W5.put((A5, -1.0, top + 6 * (1 - d) ** 1), t, "grin", 1.35)
        for i, c in enumerate(C5):
            u = (t - SQ - .1 * i) * 1.1; s_ = (-1, 1)[i % 2]
            if u > 0: put(c, (A5 + s_ * (1.3 + 2.6 * u), -2.3, .7 + 3.4 * u - 3.4 * u * u), 1.2 if u < 1.3 else .001, 0, t * 9)
        return [shot(A5, 14.0, 2.75 + shake(t, a + .16, .22), 3.8, FULL, ("gloom",), b=(A5, -1, 1.5))]
    g = t > HOLD - .05; z = 2.35 + .07 * math.sin(t * 16); T6.put((A6, -.9, z), t, "grin" if not g else "", 1.35, arm=1, rot=.04 * math.sin(t * 9))
    for i, p in enumerate(C6): u = back(t, CUT[6] + .07 * i, .25); p.go((A6 + (i - 1) * 2.0, -1.5 - .3 * (i == 1), -2 * (1 - min(1, u))), t, "hold", k=1.0, arm=1, ph=i, rot=.05 * math.sin(t * 16 + i))
    for i, o in enumerate(F6): o.put((A6 + (-1, 1)[i] * 1.05, .3, 0), t, "sad" if not g else "", .72, arm=1, ph=i)
    return [shot(A6, 14.2, 2.9 + shake(t, LAST, .12), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",))]
run(update)
