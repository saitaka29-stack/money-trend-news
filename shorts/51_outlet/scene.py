"""アウトレット：値札が裏返る → 専用に作る工場 → 飾りが飛ぶ → なぜ別に？ → 定価の店がガラガラ → 商品も場所も分ける → 2つの答え"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_world import *
simple = lambda: Bag("3A86FF", "1F4FA8", False)
# 0
floor(0, "FFE3EA"); G0 = Bag(); FL = Flip("50%OFF", "売れ残り?", .72, 3.3, 1.15, "FFD23F", "FFFFFF", "D8324A", "1A1420"); RA0 = Rain(8)
# 1
A1 = 200; floor(A1, "DCEBF5"); F1 = Filler("FF8A3D"); belt(A1); L1 = [simple() for _ in range(5)]; S1 = Sign("アウトレット専用", .5, 3.9, .85, "FFD23F", "C2261C")
# 2
A2 = 400; floor(A2, "FFF0C9"); G2 = Bag(); H2 = simple(); PUF = [puff("FFFFFF") for _ in range(4)]
# 3
A3 = 600; floor(A3, "E3F0FF"); P3 = Shock(3); G3 = Bag(); H3 = simple()
# 4
A4 = 800; floor(A4, "CDEFD9"); S4 = Shop("FFF3DC", "FF5A5F", "安い店", "FF3B3B", "FFFFFF", .85); C4 = Crowd(12); G4 = Bag(); B4 = 860; floor(B4, "A9B2CF"); S5 = Shop("E8E2F2", "7C7796", "定価の店", "3A3550", "FFFFFF", .72); LEAF = [ball(.13, HIDE, M("C98A5B"), None, (1.4, .4, .8), 10) for _ in range(4)]
# 5
A5 = 1000; floor(A5, "D9E3F2"); S6 = Shop("FFF3DC", "D8324A", "街の店", "D8324A", "FFFFFF", .85); G5 = Bag(); BD = [Tower(1.1, h, c, "FFFFFF", 2, face=False) for h, c in ((4.6, "9FB4D8"), (5.4, "B7A8DC"))]
B5 = 1060; floor(B5, "BFE3A8"); S7 = Shop("E8F6FF", "3A86FF", "アウトレット", "3A86FF", "FFFFFF", .56); H5 = simple(); TR = []
for x in (-3.0, 3.0): e = empty((B5 + x, 1.4, 0)); cyl(.16, 1.2, (0, 0, .6), M("8A5A33"), e); ball(.85, (0, 0, 1.8), M("4FAE5B"), e, (1, .8, 1.15)); TR.append(e)
# 6
A6 = 1200; floor(A6, "FFE3EA"); G6 = Bag(); H6 = simple(); C6 = [Shock(0), Shock(5)]; RA6 = Rain(12)
def off(): gone(G0, FL, RA0, F1, L1, S1, G2, H2, PUF, P3, G3, H3, S4, G4, S5, LEAF, S6, G5, BD, S7, H5, G6, H6, C6, RA6); C4.put([], 0)
DROP = .3; TURN = tm(0, 1); NOT = tm(0, 1.55); BORN = tm(1, .5); OFF_ = tm(2, .3); COST = tm(2, .68); WHY = tm(3, .3); FULLP = tm(4, 1); SPL = tm(5, .45); LEFT = tm(6, 1); CUS = tm(6, 1.45); LOOP = END - .3
events(drop=DROP, turn=TURN, no=NOT, born=BORN, off=OFF_, cost=COST, why=WHY, fullp=FULLP, spl=SPL, left=LEFT, cus=CUS, loop=LOOP)
def hook(t):
    u = ease(t, TURN - .1, .3); n = t > NOT; G0.put((0, -1.6, 1.5 * (1 - cl((t + .15) / (DROP + .15)) ** 2)), t, "shock" if n else "", 1.35, arm=.3 + .7 * n, sq=bounce(t, DROP, .25), rot=.06 * math.sin(t * 32) if n else 0)
    FL.put((0, -1.2, 4.85), u, .95, .06 * math.sin(t * 6)); return [shot(0, 14.0 - 1.0 * ease(t, 0, CUT[1]), 2.95 + shake(t, DROP, .16) + shake(t, NOT, .12), 3.7, FULL, ("burst", "FFB3C7", "FF8FAE"), f=(0, -1.4, 4.85), g=(0, -2, 2.5))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        d = flow(t, A1, L1, CUT[1] - 2, sp=2.4, rate=1.6, k=.66, show=lambda x: x > -.3); F1.put((A1, 0, 0), t, "" if t < BORN else "grin", 1, d, .06 * d); S1.put((A1, -.7, 5.75), back(t, CUT[1] + .1, .3))
        return [shot(A1, 14.4, 2.9, 3.8, FULL, ("dots",) if t < BORN else ("burst",), b=(A1 + 1.6, -.9, 2.6))]
    if t < CUT[3]:
        G2.strip(t, [OFF_ + .22 * i for i in range(4)]); g = back(t, COST - .1, .3) if t > COST - .1 else 0
        if g: H2.put((A2, -1.4, .5 * abs(math.sin((t - COST) * 6))), t, "", 1.35, arm=1)
        else: G2.put((A2, -1.4, 0), t, "" if t < OFF_ else "shock", 1.35, arm=.3, rot=.05 * math.sin(t * 30) if t > OFF_ else 0)
        for i, p in enumerate(PUF): u = cl((t - COST + .1) / .45); p.location = (A2 + (1 if i % 2 else -1) * (.8 + 1.8 * u), -2.4, .8 + 1.9 * (i // 2) + .4 * u) if 0 < u < 1 else HIDE; p.scale = (1.5 * math.sin(math.pi * u) + .01,) * 3
        return [shot(A2, 13.6, 2.75 + shake(t, COST, .1), 3.6, FULL, ("dots", "FFE3A6", "FFC861") if not g else ("burst", "A5F0E0", "5AD6C0"), g=(A2, -1.8, 4.2))]
    if t < CUT[4]:
        P3.go((A3, -2.2, 0), t, "", arm=0, k=1.45, rot=.12 * math.sin(t * 4)); G3.put((A3 - 1.85, -.2, 1.3 + .12 * math.sin(t * 5)), t, "", .78); H3.put((A3 + 1.85, -.2, 1.3 + .12 * math.cos(t * 5)), t, "", .78)
        return [shot(A3, 13.8, 2.75, 3.7, FULL, ("dots", "D5E6FF", "9CC3F7"), p=(A3, -2.3, 3.6))]
    if t < CUT[5]:
        e = ease(t, FULLP - .1, .22); u, d = split(e, 900); S4.put((A4 + .3, 0, 0), t, "", 1.2 - .1 * e, sq=.05 * abs(math.sin(t * 9))); G4.put((A4 - 1.7, -1.0, 0), t, "", .7, arm=1)
        C4.put([(A4 - 3.0 + 1.05 * (i % 6) + .4 * (i // 6) + 7 * (1 - ease(t, CUT[4] + .15 + .05 * i, .5)), -2.4 - 1.1 * (i // 6)) for i in range(12)], t, 1.0, .35, 9)
        r = [shot(A4, 14.4, 2.9 - .5 * e, 4.3, u, ("dots", "FFE3A6", "FFC861"), s=(A4, -.5, 5.4))]
        if e > .02:
            S5.put((B4, 0, 0), t, "sad", .88); [setattr(l, "location", (B4 + 4 - (t * 3 + i * 2) % 8, -2 - i * .3, .3 + .3 * abs(math.sin(t * 5 + i)))) for i, l in enumerate(LEAF)]; r.append(shot(B4, 13.8, 1.0, 2.8, d, ("gloom",), zz=(B4 + 1.6, -1, 3.6)))
        return r
    if t < CUT[6]:
        e = ease(t, SPL - .1, .22); u, d = split(e, 900); S6.put((A5 + .5, .3, 0), t, "", 1.1); G5.put((A5 - 1.7, -1.5, .2 * abs(math.sin(t * 7))), t, "", .82, arm=1); [b.put((A5 + x, 3.2, 0), t) for b, x in zip(BD, (-2.6, 2.9))]
        r = [shot(A5, 14.2, 2.4, 3.7, u, ("dots",), s=(A5 + .5, -.5, 5.2))]
        if e > .02: S7.put((B5 + .5, .3, 0), t, "", .88); H5.put((B5 - 1.7, -1.5, .2 * abs(math.cos(t * 7))), t, "", .7, arm=1); r.append(shot(B5, 13.8, 1.0, 2.9, d, ("dots", "D3F7E9", "8FE3C4"), o=(B5 + .5, -.5, 5.0)))
        return r
    c = t > CUS - .1; a = back(t, LEFT - .15, .3) if t > LEFT - .15 else 0; b = back(t, CUS - .1, .3) if c else 0
    if a: G6.put((A6 - 1.6, -.6, 1.7 + .15 * abs(math.sin(t * 7))), t, "", .92 * a, arm=1)
    if b: H6.put((A6 + 1.6, -.6, 1.7 + .15 * abs(math.cos(t * 7))), t, "", .92 * b, arm=1)
    for i, p in enumerate(C6): p.go((A6 + (-1.6, 1.6)[i], -2.3, .4 * abs(math.sin(t * 8 + i)) * (1 if (a, b)[i] else 0)), t, "", arm=1 if (a, b)[i] else 0, k=1.0)
    RA6.fall(A6, t, CUS, 9) if c else None
    return [shot(A6, 14.2, 2.75 + shake(t, CUS, .1), 3.8, FULL, ("dots", "FFD6E2", "FFA9C2") if not c else ("burst", "FFE03A", "FFB400"), a=(A6 - 1.6, -.7, 4.2), b=(A6 + 1.6, -.7, 4.2))]
run(update)
