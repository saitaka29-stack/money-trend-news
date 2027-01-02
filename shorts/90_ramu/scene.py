"""ラムー：締め出された辛口 → ○○× → 売れ筋だけ残る → どっさり → 値札ぺしゃんこ → 自社工場 → 売らない物を決める → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_food import *
NM = ("甘口", "中辛", "辛口") if JA else ("MILD", "MEDIUM", "HOT"); CC = ("FFD23F", "FF9A2E", "E8413C")
def trio(): return [Curry(n, c, .52 if JA else (.5, .38, .6)[i], i == 2) for i, (n, c) in enumerate(zip(NM, CC))]
def shelf(x, c="5AA9E6"): e = empty((x, .2, 0)); box((5.0, 1.9, .9), (0, 0, .45), M(c), e, .08); box((5.2, 2.05, .16), (0, 0, .95), M("FFFFFF"), e, .03); box((5.0, .2, 3.6), (0, 1.0, 2.3), M("CFE6F7"), e, .05); return e
# 0
floor(0, "FFE9B8"); shelf(-.0); Q0 = trio()
# 1
A1 = 200; floor(A1, "DCEBF5"); Q1 = trio(); G1 = [mark(i < 2) for i in range(3)]
# 2
A2 = 400; floor(A2, "E4F0FF"); Q2 = trio(); BAR = [cyl(.85, 1, (0, 0, 0), M(c), None, .02) for c in CC]
# 3
A3 = 600; floor(A3, "FFF0C9"); K3 = [o for p in zip(minibox(CC[0], 11), minibox(CC[1], 10)) for o in p]; P3 = Shock(3, "E0483C")
# 4
A4 = 800; floor(A4, "FFE0D6"); V4 = Price(); K4 = [o for p in zip(minibox(CC[0], 6), minibox(CC[1], 6)) for o in p]; D4 = arrow("2F6BFF", .8)
# 5
A5 = 1000; floor(A5, "D9F5EC"); belt(A5); F5 = Filler(); Q5 = [Curry(NM[i % 2], CC[i % 2], .52 if JA else (.5, .38)[i % 2]) for i in range(4)]; C5 = [coin(1.5) for _ in range(3)]; X5 = Sign("間のお金" if JA else "EXTRA COST", .58 if JA else .46, 3.0, .95, "FFD23F", "1A1420")
# 6
A6 = 1200; floor(A6, "FFE3EA"); H6 = House("激安スーパー" if JA else "SUPER CHEAP", size=.5 if JA else .42); Q6 = trio(); CR = empty(); crown(CR, (0, 0, 0), 1.7)
ALL = [Q0, Q1, G1, Q2, BAR, K3, P3, V4, K4, D4, F5, Q5, C5, X5, H6, Q6, CR]
ME_ = tm(0, 2, 1); NOT = tm(1, 2, 1); ONLY = tm(2, 1.25, .45); SAME = tm(3, 1.9, .55); DROP = tm(4, 1, .45); FAC = tm(5, 1, .35); CUTM = tm(5, 2.3, 1); DONT = tm(6, 2, 1); LOOP = END - .3
events(me=ME_, no=NOT, only=ONLY, same=SAME, drop=DROP, fac=FAC, cutm=CUTM, dont=DONT, loop=LOOP)
def hook(t):
    for i in (0, 1): Q0[i].put((-1.35 + 1.95 * i - .1, -.2, 1.03), t, "", 1.02, arm=.9 if t < ME_ else .2, ph=i)
    u = back(t, ME_ - .05, .3) if t > ME_ - .05 else 0
    if t < ME_ - .05: w = ease(t, .05, .4); Q0[2].put((2.55, -2.6, -2.1 + 1.1 * w), t, "sad", 1.0, rot=-.12)
    else: Q0[2].put((mix((2.55, 0, 0), (.55, 0, 0), u)[0], -2.9, 1.3 * math.sin(math.pi * cl((t - ME_) / .4)) - .25), t, "shock", 1.0 + .28 * u, arm=1, sq=bounce(t, ME_ + .35, .2), rot=.06 * math.sin(t * 18))
    return [shot(0, 13.6 - .7 * ease(t, 0, CUT[1]), 2.5 + shake(t, ME_ + .3, .15), 3.8, FULL, ("burst",) if t < ME_ - .05 else ("burst", "FF9C7A", "FF6A4D"), hot=(.9, -2.9, 3.4))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        for i, (p, g) in enumerate(zip(Q1, G1)):
            x = A1 + (i - 1) * 2.15; a = tm(1, 1.3 + .45 * i, .35 + .3 * i) if i < 2 else NOT; s = back(t, a, .22) if t > a else 0
            if i == 2 and t > NOT + .35: q, r = fly(t, NOT + .35, (x, -1, .1), (3.2, -1.5, 9.5), 12, 9); p.put(q, t, "shock", .98, arm=1, rot=r)
            else: p.put((x, -1, .35 * abs(math.sin(t * 9)) * (s > 0 and i < 2)), t, "shock" if i == 2 and s else "", .98, arm=1 if s else .1, ph=i, sq=bounce(t, a, .12) if s else 0)
            if s: g.put((x, -1.4, 4.25 if i < 2 or t < NOT + .35 else 4.25), .95 * s, .08 * math.sin(t * 7 + i))
        return [shot(A1, 15.4, 2.7 + shake(t, NOT, .18), 3.8, FULL, ("dots",) if t < NOT else ("burst", "C9D4FF", "9FB0F0"))]
    if t < CUT[3]:
        r = ease(t, CUT[2], .55)
        for i, (p, b, h) in enumerate(zip(Q2, BAR, (2.6, 2.1, .5))):
            x = A2 + (i - 1) * 2.1; hh = .1 + h * r; f = max(0, t - ONLY) if i == 2 else 0; z = -14 * f * f
            b.location = (x, -.4, hh / 2 + z); b.scale = (1, 1, hh); p.put((x, -.4, hh + z), t, "shock" if f else "sad" if i == 2 else "", .92, arm=1 if f or (i < 2 and t > ONLY) else .1, ph=i)
        return [shot(A2, 15.2, 2.75, 3.8, FULL, ("dots", "DDF5FF", "9FD8F5") if t < ONLY else ("burst", "A5F0E0", "5AD6C0"), hot=(A2 + 2.1, -.4, 2.6), a=(A2 - 1.05, -.4, 5.6))]
    if t < CUT[4]:
        n = 0; P3.go((A3, -2.7, 0), t, "shock" if t > SAME + .15 else "", k=1.0, arm=1 if t > SAME else .2)
        for r, c in enumerate((6, 5, 4, 3, 2, 1)):
            for j in range(c):
                if n >= len(K3): break
                a = (SAME if n >= 6 else CUT[3] + .3) + (n - (6 if n >= 6 else 0)) * .045; u = cl((t - a) / .22) ** 2; o = K3[n]; x = (j - (c - 1) / 2) * 1.17
                if u > 0: o.location = (A3 + x, .3, r * 1.02 + 8 * (1 - u)); o.rotation_euler = (0, .03 * math.sin(n * 5), 0); o.scale = (1, 1, 1 - bounce(t, a + .22, .18))
                n += 1
        return [shot(A3, 14.0, 2.75 + shake(t, SAME + .2, .2) + shake(t, SAME + .6, .15), 3.8, FULL, ("dots", "FFF3C2", "FFD86B") if t < SAME else ("burst",))]
    if t < CUT[5]:
        f = cl((t - DROP) / .2) ** 2; hit = t > DROP + .2; sq = (.55 + bounce(t, DROP + .2, .25)) if hit else 0
        V4.put((A4, -1.2, .05), t, "shock" if t > DROP - .25 else "grin", 1.45, arm=1 if DROP - .25 < t < DROP + .2 else 0, sq=min(.85, sq)); top = .05 + 2.62 * 1.45 * (1 - min(.85, sq)) + .1
        for i, o in enumerate(K4): r, j = divmod(i, 4); o.location = (A4 + (j - 1.5) * 1.17, -1.0, top + r * 1.02 + 7.5 * (1 - f)); o.scale = (1, 1, 1); o.rotation_euler = (0, 0, 0)
        if hit: put(D4, (A4 + 2.35, -2.4, 1.8 - .25 * abs(math.sin(t * 9))), .66 * back(t, DROP + .2, .25))
        return [shot(A4, 14.8, 2.6 + shake(t, DROP + .2, .25), 3.7, FULL, ("dots", "FFE3D6", "FFB59A") if not hit else ("burst",), v=(A4, -1.3, top))]
    if t < CUT[6]:
        d = flow(t, A5, Q5, CUT[5], k=.74, z=.86, sp=2.6, rate=1.7, show=lambda x: x > -.4); g = back(t, FAC - .1, .3) if t > FAC - .1 else .8; F5.put((A5 - .2, .5, 0), t, "", g * .98, dip=d, sq=.06 * d)
        u = max(0, t - CUTM)
        if t > FAC + .3:
            X5.put((A5 + 1.9 * (u > 0) * u * 2.5, -2.9, .95 + 5 * u - 10 * u * u), back(t, FAC + .3, .25) * .8, 5 * u)
            for i, c in enumerate(C5): q = u * (1 + .15 * i); put(c, (A5 + (-2.3, 1.9, 2.55)[i] + (-1, 1, 1.6)[i] * 5 * q, -3.0 + .1 * i, .9 + 6 * q - 9 * q * q), 1.0 * back(t, FAC + .3 + .08 * i, .2), t * 3 * (u > 0), t * 4)
        return [shot(A5, 14.6, 2.75, 3.9, FULL, ("dots", "D8FFF3", "8FE3CC") if u == 0 else ("burst", "A5F0E0", "5AD6C0"))]
    n = t > DONT - .05; H6.put((A6, 1.2, 0), t, "", 0, 1.12, sq=bounce(t, DONT, .1))
    for i in (0, 1): Q6[i].put((A6 - 2.25 + 1.45 * i, -1.3, 0), t, "", .78, arm=1 if t > tm(6, 1, .3) else .2, ph=i)
    Q6[2].put((A6 + 1.55, -2.3, .5 * abs(math.sin((t - DONT) * 8)) if n else 0), t, "" if n else "sad", 1.0 + .22 * (back(t, DONT - .05, .3) if n else 0), arm=1 if n else 0)
    return [shot(A6, 14.9, 2.75 + shake(t, DONT, .12), 3.8, FULL, ("dots", "FFD6E2", "FFA9C2") if not n else ("burst",), hot=(A6 + 1.55, -2.3, 3.6))]
run(update)
