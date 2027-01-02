"""マンション：1億3613万円の値札に潰される会社員 → 東京の街と平均 → 材料代と人件費で押し上がる → 土地の綱引き、減っていく新築 → 帽子のあやしいビル → 4軒＋豪邸で平均が跳ね上がる → 虫めがねで中身を見る → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_price import *
CT = ("FFC93C", "7CC6F7", "FF9EBB", "9BE0B0", "FF9A4D", "B9A5F0")
floor(0, "FFE3C2"); M0 = Tower(2.3, 5.2, "FFC93C", "FFF3B8", 2, 2.1); N0 = [Tower(1.3, 3.6, c, "FFF3B8", 2, 1.3) for c in ("7CC6F7", "FF9EBB")]; P0 = Shock(3); T0 = Sign("1億3613万円", .8, 5.0, 1.4, "FFD23F", "D8324A")
A1 = 200; floor(A1, "D5E8F7"); T1 = [Tower(1.05, h, CT[i], "FFF3B8", i % 3, 1.15) for i, h in enumerate((3.0, 4.0, 3.2, 4.3, 2.8))]; S1 = Sign("1億3613万円", .84, 5.1, 1.45, "FFD23F", "D8324A"); C1 = Rain(16)
A2 = 400; floor(A2, "FFF0C9"); M2 = Tower(2.0, 3.2, "FFC93C", "FFF3B8", 2, 2.0); K2 = [box((1.15, .9, .5), (0, 0, 0), M(c), None, .05) for c in ("D9773F", "C2602E", "D9773F", "C2602E", "D9773F", "C2602E", "D9773F", "C2602E")]; W2 = Shock(0); helmet(W2); G2 = [arrow("FF3B3B", .7, False) for _ in range(2)]; V2 = Crane()
A3 = 600; floor(A3, "E8F5D8"); L3 = Land(); C3 = [Company("7CC6F7", "3A6FD8", "3A6FD8"), Company("FF9EBB", "D8447F", "D8447F")]; B3 = 660; floor(B3, "E4F0FF"); T3 = [Tower(.95, 2.3, CT[i % 6], "FFF3B8", 2, 1.1) for i in range(8)]
A4 = 800; floor(A4, "4B4470"); M4 = Tower(2.3, 4.0, "B9A5F0", "FFF3B8", 2, 2.1); H4 = empty((0, 0, 0), M4.b); E4 = [drop(1) for _ in range(1)]
cyl(1.5, .16, (0, -.1, 4.9), M("2A2438"), H4, .03); cyl(.95, 1.3, (0, -.1, 5.6), M("2A2438"), H4, .05); cyl(.98, .32, (0, -.1, 5.15), M("E0483C"), H4, .02)
A5 = 1000; floor(A5, "E8F5D8"); H5 = [Home("FFFFFF", c) for c in ("3A86FF", "2EC4B6", "FF7BAC", "8338EC")]; G5 = Home(gold=True); R5 = [coin(1.0) for _ in range(12)]; L5 = box((6.6, .16, .13), (0, 0, 0), M("FF3B3B"), None, .02)
A6 = 1200; floor(A6, "FFF0C9"); D6 = empty(); box((4.3, 2.2, 2.3), (0, 0, 1.15), M("FFD23F"), D6, .08); F6 = SFace(D6, .75, -1.13, 1.25, 1.7); Q6 = [Home("FFFFFF", c) for c in ("3A86FF", "2EC4B6", "FF7BAC", "8338EC")]; U6 = Home(gold=True); P6 = Shock(3); Z6 = lens(.95); LD = empty(); box((4.5, 2.4, .3), (0, 0, 0), M("F0A81E"), LD, .05)
ALL = [M0, N0, P0, T0, T1, S1, C1, M2, K2, W2, G2, V2, L3, C3, T3, M4, E4, H5, G5, R5, L5, D6, Q6, U6, P6, Z6, LD]
WHY = tm(0, 1); AVG = tm(1, 1); MAT = tm(2, 1); WAGE = tm(2, 1.5); LAND = tm(3, .3); SUP = tm(3, 1); LOW = tm(3, 2); BUT = tm(4, 0); TRICK = tm(4, 1); FOUR = tm(5, .1); GOLD = tm(5, 1); JUMP = tm(5, 2); SEE = tm(6, 1); KEY = tm(6, 3); LOOP = END - .3
events(why=WHY, avg=AVG, mat=MAT, wage=WAGE, sup=SUP, low=LOW, trick=TRICK, four=FOUR, gold=GOLD, jump=JUMP, see=SEE, key=KEY, loop=LOOP)
def hook(t, still=False):
    d = 1 if still else cl((t - .04) / .2); p = d >= 1; M0.put((0, 1.0, 0), t, "grin", 1.0, rot=.03 * math.sin(t * 6)); [n.put((q * 2.35, 1.5, 0), t, "grin", 1.0, ph=q) for n, q in zip(N0, (-1, 1))]
    s = .3 * d + (0 if still else bounce(t, .32, .14)); P0.go((0, -2.0, 0), t, "shock", k=1.25, arm=1, sq=s); T0.put((0, -2.2, 2.75 * (1 - .0 * d) * (1 - s * .55) + .2 + 1.3 * (1 - d) + .04 * math.sin(t * 17)), 1.04, .03 * math.sin(t * 9))
    return [shot(0, 14.0 - .7 * ease(t, 0, WHY + .6), 2.75 + (0 if still else shake(t, .32, .2)), 3.9, FULL, ("burst",))]
def update(t):
    gone(*ALL)
    if t < CUT[1]: return hook(t)
    if t >= LOOP: return hook(0, False)
    if t < CUT[2]:
        g = t > AVG - .05
        for i, o in enumerate(T1): a = CUT[1] + .1 * i; o.put((A1 + (i - 2) * 1.28, .3 + .4 * (i % 2), 0), t, "shock" if g else "", 1, g=max(.03, back(t, a, .3)), ph=i, rot=.03 * math.sin(t * 8 + i))
        d = cl((t - AVG + .15) / .15)
        if d > 0: S1.put((A1, -2.0, 1.15 + 7 * (1 - d)), 1.04 + bounce(t, AVG, .1), .025 * math.sin(t * 9)); C1.fall(A1, t, AVG, 9.5, 1.1)
        return [shot(A1, 14.2, 2.8 + shake(t, AVG, .2), 3.9, FULL, ("dots",) if not g else ("burst",))]
    if t < CUT[3]:
        n = 0 if t < MAT - .05 else min(8, 2 + int((t - MAT) * 7)); m = t > WAGE; h = .5 * max(0, n // 2) * ease(t, MAT - .05, .6)
        for i, b in enumerate(K2): b.location = (A2 + (-.6 if i % 2 == 0 else .6), -.5, .25 + .5 * (i // 2)) if i < n else HIDE
        M2.put((A2, -.3, .5 * (n // 2)), t, "shock" if m else "", .95, sq=.06 * math.sin(t * 15) * (n < 8)); W2.go((A2 - 2.15, -1.6, .2 * abs(math.sin(t * 9))), t, "laugh" if m else "hold", k=1.0, arm=1)
        for i, (a, x) in enumerate(((MAT, 2.2), (WAGE, -2.15))):
            if t > a: put(G2[i], (A2 + x, -1.0, (1.5, 4.0)[i] + .2 * math.sin(t * 9 + i)), .7 * (1.5, 1.05)[i] * back(t, a, .2))
        return [shot(A2, 14.2, 2.85 + shake(t, MAT, .1), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not m else ("burst",))]
    if t < CUT[4]:
        if t < SUP - .1:
            x = .4 * math.sin(t * 8); L3.put((A3 + x, -1.4, .5 + .1 * abs(math.sin(t * 12))), t, "shock", .95, arm=.5, rot=.1 * math.sin(t * 9))
            for q, o in zip((-1, 1), C3): o.put((A3 + x + q * 1.95, -.6, 0), t, "grin", .85, arm=.4, rot=q * (.2 + .05 * math.sin(t * 9)), ph=q)
            return [shot(A3, 14.4, 2.75, 3.8, FULL, ("speed", "D8F5C0", "FFFFFF", "9BD97A"))]
        g = t > LOW - .05
        for i, o in enumerate(T3):
            a = SUP + .1 + .11 * ((i * 5) % 8); x, y, z = B3 + (i % 4 - 1.5) * 1.65, .8 - 2.2 * (i // 4), 2.8 * (i < 4) * 0
            keep = i in (5, 6); z = 0
            if keep or t < a: o.put((x, y, z), t, "sad" if g else "", 1.0 if i > 3 else 1.55, ph=i)
            else: v, r = fly(t, a, (x, y, z), ((-1, 1)[i % 2] * 1.5, 0, 9), 8, 5); o.put(v, t, "shock", 1.0 if i > 3 else 1.55, rot=r)
        return [shot(B3, 14.0, 2.6 + shake(t, LOW, .15), 3.7, FULL, ("dots",) if not g else ("gloom",))]
    if t < CUT[5]:
        g = t > TRICK - .05; u = ease(t, CUT[4], .35); M4.put((A4, -.3, -4.6 * (1 - u)), t, "grin", .93, rot=.05 * math.sin(t * 7) * g, sq=bounce(t, TRICK, .1))
        return [shot(A4, 14.0 - 1.2 * ease(t, TRICK, .6), 2.9 + shake(t, TRICK, .15), 3.7, FULL, ("gloom", "5E568F", "3A3466") if not g else ("burst", "B9A5F0", "8C74D9"))]
    if t < CUT[6]:
        g = t > GOLD - .05; j = t > JUMP - .05; d = cl((t - GOLD + .15) / .15)
        for i, o in enumerate(H5): a = FOUR + .22 * i; x = ((-1.98, -.66, .66, 1.98) if not g else (-2.25, -1.2, 1.2, 2.25))[i]; o.put((A5 + x, -1.9 - .25 * g, 3 * (1 - min(1, back(t, a, .22))) if t > a else -60), t, "shock" if g else "", .64 if not g else .5, ph=i, arm=.8 if g else .1, rot=(0 if not g else (-.12, -.06, .06, .12)[i]))
        if d > 0:
            G5.put((A5, .2, 6 * (1 - d)), t, "grin", 1.65, arm=1, sq=bounce(t, GOLD, .12), rot=.03 * math.sin(t * 7))
            for i, c in enumerate(R5): v = (t - GOLD) * .9 - i * .08; v = v % 1 if v > 0 else -1; put(c, (A5 + ((i * .618) % 1 - .5) * 6, -.9, 7.5 - 7.5 * v) if v >= 0 else HIDE, 1.0, 0, t * 8 + i)
        z = 1.5 + (1.7 if j else 0) * ease(t, JUMP - .05, .3) + (.08 * math.sin(t * 20) * j if t < JUMP + .5 else 0); L5.location = (A5, -3.0, z) if t > FOUR + .9 else HIDE
        return [shot(A5, 14.2, 2.8 + shake(t, GOLD, .22) + shake(t, JUMP, .12), 3.8, FULL, ("dots", "E3F7D0", "B5E08F") if not g else ("burst",), v=(A5, -3.0, z + .02), **{f"h{i}": (A5 + (-1.98, -.66, .66, 1.98)[i], -1.9, 2.15) for i in range(4)}, g=(A5, -.9, 5.4))]
    g = t > SEE - .05; e = ease(t, SEE - .05, .35); put(D6, (A6 + .55, .1, 0), 1.0); F6.set(t, "grin" if not g else "shock"); put(LD, (A6 + .55 + 2.1 * e, .2, 2.42 + 1.9 * e), 1, .9 * e)
    if g:
        for i, o in enumerate(Q6): o.put((A6 + .55 + (i - 1.5) * .98, .0 - .2 * (i % 2), 1.0 + 1.35 * back(t, SEE + .05 * i, .3)), t, "", .48, arm=.9, ph=i)
        U6.put((A6 + .55, .7, 1.0 + 2.2 * back(t, SEE + .25, .3)), t, "grin", .95, arm=.9)
    P6.go((A6 - 1.95, -2.2, .2 * abs(math.sin(t * 8)) * (t > KEY)), t, "laugh" if t > KEY else "shock" if g else "", k=1.2, arm=.5); put(Z6, (A6 - .5 + .2 * math.sin(t * 4), -2.7, 1.95 + .15 * math.cos(t * 4)), .66)
    return [shot(A6, 14.2, 2.75 + shake(t, SEE, .12), 3.8, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",), av=(A6 + 1.35, -1.2, .2))]
run(update)
