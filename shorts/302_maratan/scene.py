"""マーラータン：はかりの上のどんぶり → 決めるのはあなた → 50種類の棚 → 重さで値段 → 自分の一杯 → 全員ちがう一杯 → 売上と宣伝 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_pay import *
floor(0, "FFE3C2"); B0 = Bowl(tops=(0, 2, 3, 5, 1)); Z0 = Scale_(); F0 = [Food(KINDS[i]) for i in (7, 4, 6, 0)]
A1 = 200; floor(A1, "FFE9F0"); S1 = Shop("FFE9C7", "D8324A", J("お店", "SHOP"), "FFFFFF", "C2261C", J(.8, .7)); P1 = Shock(3); crown(P1.b, (0, .02, 2.0), 1.1); T1 = tongs(); X1 = mark(False); B1 = Bowl()
A2 = 400; floor(A2, "E4F0FF"); box((7.4, .3, 6.2), (A2, 1.6, 3.1), M("B5713A"), None, .05); F2 = []
for r in range(4): box((7.0, 1.5, .18), (A2, .8, .55 + 1.45 * r), M("D99A5B"), None, .03); F2 += [Food(KINDS[(r * 3 + i) % 8]) for i in range(5)]
P2 = Shock(3); T2 = tongs()
A3 = 600; floor(A3, "FFF0C9"); Z3 = Scale_(); B3 = Bowl(tops=(1, 0, 3, 2, 5)); G3 = [Sign(J(f"{v}円", f"¥{v:,}"), .95, 3.1, 1.3, "FFD23F", "D8324A") for v in (400, 700, 1000, 1400)]; D3 = [Food(KINDS[i]) for i in (1, 0, 3, 2, 5)]
A4 = 800; floor(A4, "FFE3EA"); P4 = Shock(3); B4 = Bowl(tops=(0, 2, 5, 3)); H4 = [heart(.36) for _ in range(8)]
A5 = 1000; floor(A5, "D9F5EC"); P5 = [Shock(i) for i in (0, 5, 2)]; B5 = [Bowl("D8324A", (2, 2, 5)), Bowl("3A6FD8", (3, 0, 4), "F7E3B5"), Bowl("2F9E5B", (7, 1, 6))]; N5 = [Phone("BFE9FF") for _ in range(3)]
A6 = 1200; floor(A6, "FFE3C2"); B6 = Bowl(tops=(0, 2, 3, 5, 1)); R6 = Rain(12); N6 = [Phone("FFD0DD") for _ in range(2)]; M6 = [Bowl("D8324A", (2, 5)), Bowl("3A6FD8", (3, 0), "F7E3B5")]; H6 = [heart(.36) for _ in range(8)]
ALL = [B0, Z0, F0, S1, P1, T1, X1, B1, F2, P2, T2, Z3, B3, G3, D3, P4, B4, H4, P5, B5, N5, B6, R6, N6, M6, H6]
WHY = tm(0, 1, .45); NO = tm(1, 2, .35); YOU = tm(1, 3, .76); PICK = tm(2, 1, .45); WEI = tm(3, 1, .55); ADDS = [tm(3, 1, .55), tm(3, 2, .78), tm(3, 2.5, 1.0), tm(3, 3, 1.3), tm(3, 3.4, 1.6)]; OWN = tm(4, 1, .4); FAIR = tm(4, 2, 1); DIFF = tm(5, 1, .4); SNAP = tm(5, 2, 1.4); SALE = tm(6, 1, .65); FREE = tm(6, 2, 1); LOOP = END - .3
events(why=WHY, no=NO, you=YOU, pick=PICK, wei=WEI, adds=ADDS, own=OWN, fair=FAIR, diff=DIFF, snap=SNAP, sale=SALE, free=FREE, loop=LOOP)
def hook(t):
    sq = bounce(t, .2, .12); Z0.put((0, -.2, 0), t, "", 1.05, arm=.6, sq=sq * .4); Z0.needle(.75 + .2 * math.sin(t * 9)); B0.put((0, -.5, 2.45 * (1 - sq * .4)), t, "shock", 1.05, arm=1, sq=sq, rot=.03 * math.sin(t * 9)); B0.deco(t)
    for i, f in enumerate(F0): q = (-1, 1)[i % 2]; f.put((q * (2.45 + .2 * (i // 2)), -1.6 + 1.4 * (i // 2), (.5 + .7 * (i // 2)) * abs(math.sin(t * 6 + i))), t, "", .88, arm=1, ph=i)
    return [shot(0, 14.0 - .6 * ease(t, 0, 2), 3.05 + shake(t, .2, .15), 3.9, FULL, ("burst",))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        g = t > YOU - .05; n = NO < t
        if not g: S1.put((A1, .4, 0), t, "sad" if n else "", 1.2, sq=bounce(t, CUT[1] + .1, .1)); B1.put((A1 + .2, -2.4, 0), t, "", .75, arm=.3); X1.put((A1, -2.4, 4.6), 1.5 * back(t, NO, .2) if n else .001, .05 * math.sin(t * 9))
        else: P1.go((A1, -1.6, .3 * abs(math.sin(t * 8))), t, "laugh", k=1.9, arm=1, sq=bounce(t, YOU, .14)); put(T1, (A1 + 1.75, -2.3, 2.9 + .3 * abs(math.sin(t * 8))), 1.3, .3 + .15 * math.sin(t * 12)); B1.put((A1 - 2.0, -2.2, 0), t, "", .62, arm=1)
        return [shot(A1, 14.0, 2.75 + shake(t, NO, .1) + shake(t, YOU, .2), 3.8, FULL, ("dots", "FFD0DD", "FFA3BC") if not g else ("burst",))]
    if t < CUT[3]:
        for i, f in enumerate(F2):
            r, c = divmod(i, 5); a = CUT[2] + .025 * i; w = abs(math.sin(t * 7 + i * 1.7)); f.put((A2 + (c - 2) * 1.32, .45, .65 + 1.45 * r + .18 * w), t, "", .78 * back(t, a, .2) if t > a else .001, arm=1 if t > PICK else .2, ph=i)
        x = A2 - 1.2 + 2.4 * ease(t, PICK, .9); P2.go((x, -2.4, .2 * abs(math.sin(t * 8))), t, "laugh" if t > PICK else "", k=.95, arm=.7); put(T2, (x + .95, -2.6, 1.7), 1.0, .4 + .3 * math.sin(t * 14))
        return [shot(A2, 14.2, 2.95, 4.0, FULL, ("dots",))]
    if t < CUT[4]:
        n = sum(t > a + .3 for a in ADDS); v = sum(.19 * ease(t, a + .25, .3) for a in ADDS); hit = sum(bounce(t, a + .3, .1) for a in ADDS if t > a + .3); Z3.put((A3, -.2, 0), t, "", 1.05, arm=.4); Z3.needle(.03 + v + .01 * math.sin(t * 20)); B3.put((A3, -.5, 2.45), t, "" if n < 4 else "shock", 1.0, arm=1 if n > 3 else .3, sq=min(.2, hit)); B3.deco(t, n)
        for i, (f, a) in enumerate(zip(D3, ADDS)):
            u = (t - a + .25) / .55
            if 0 < u < 1: q = (-1, 1)[i % 2]; f.put((A3 + q * 3.0 * (1 - u), -1.2, 4.3 + 1.8 * math.sin(math.pi * u)), t, "", .9, arm=1, rot=q * 3 * u)
        k = (0, 0, 1, 2, 2, 3)[n]; G3[k].put((A3 + 1.75, -2.6, .95), .75 * (1 + .2 * bounce(t, ADDS[max(0, n - 1)] + .3, 1)), .05 * math.sin(t * 9))
        return [shot(A3, 14.4, 2.9 + .4 * hit, 4.0, FULL, ("dots", "FFF0C4", "FFD88A") if n < 4 else ("burst",))]
    if t < CUT[5]:
        g = t > OWN - .05; B4.put((A4, -2.3, .05 + .15 * abs(math.sin(t * 7))), t, "", .95, arm=.6); B4.deco(t); P4.go((A4, -.1, 1.55 + .2 * abs(math.sin(t * 7)) * g), t, "laugh" if g else "", k=1.7, arm=1 if t > FAIR else .3); [put(h, (A4 + (i % 4 - 1.5) * 1.7, -1.0, 1.8 + 4.2 * ((t * .7 + i / 8) % 1)), 1.4 * math.sin(math.pi * ((t * .7 + i / 8) % 1)) * g) for i, h in enumerate(H4)]
        return [shot(A4, 14.0 - .8 * ease(t, OWN, .4), 2.75 + shake(t, OWN, .1), 3.8, FULL, ("burst", "FFC2D1", "FF9DB5"))]
    if t < CUT[6]:
        g = t > SNAP - .05
        for i, (p, b, n) in enumerate(zip(P5, B5, N5)):
            x = A5 + (i - 1) * 2.15; a = CUT[5] + .1 * i; k = back(t, a, .25) if t > a else .001; b.put((x, -2.2 - .3 * (i == 1), 0), t, "", .68 * k, arm=.5, ph=i); b.deco(t, 9 if t > DIFF - .3 else 0); p.go((x, .2, 1.3 + .25 * abs(math.sin(t * 8 + i)) * g), t, "laugh" if g else "", k=1.1 * k, arm=1 if g else .2, ph=i)
            if g: n.put((x + .35, -1.0, 3.95), .25 * back(t, SNAP + .12 * i, .2) if t > SNAP + .12 * i else .001, .15)
        return [shot(A5, 14.2, 2.85 + shake(t, SNAP, .1), 3.9, FULL, ("dots", "D5FAEF", "8FE0C8") if not g else ("burst", "A5F0E0", "5AD6C0"))]
    g, f = t > SALE - .05, t > FREE - .05; B6.put((A6, -1.2, .4 * abs(math.sin(t * 7)) * g), t, "", 1.45 + .1 * bounce(t, SALE, 1), arm=1); B6.deco(t)
    if g: R6.fall(A6, t, SALE - .1, 9, 1.1)
    if f:
        for i, (n, m) in enumerate(zip(N6, M6)): q = (-1, 1)[i]; k = back(t, FREE + .15 * i, .25) if t > FREE + .15 * i else .001; n.put((A6 + q * 2.15, -2.6, 2.9), .48 * k, q * .1); m.put((A6 + q * 2.15, -3.1, 3.6), t, "", .26 * k, arm=1); m.deco(t)
        [put(h, (A6 + (i % 4 - 1.5) * 1.6, -2.9, 3.6 + 3 * ((t * .8 + i / 8) % 1)), 1.1 * math.sin(math.pi * ((t * .8 + i / 8) % 1))) for i, h in enumerate(H6)]
    return [shot(A6, 14.0, 2.75 + shake(t, SALE, .12) + shake(t, FREE, .12), 3.8, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",))]
run(update)
