"""ビール：3本の缶、1本だけ高い → 税金のコインが落ちてくる → 麦が少ないほど税金の塔が低い → 会社が麦を飛ばす → エンドウ豆が飛びこむ → 塔が同じ高さに → ルールの看板が裏返る → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_price import *
CC = (("ビール", "FFC93C", .6, True), ("発泡", "7CD9FF", .78, False), ("豆", "9BE07A", .95, False))
def cans(): return [Can(a, b, size=s, foam=f) for a, b, s, f in CC]
floor(0, "FFE3C2"); C0 = cans(); T0 = Sign("高い!", .85, 2.5, 1.25, "FFD23F", "D8324A"); O0 = [Sign("安い", .64, 1.5, .9, "FFFFFF", "2F7FD8") for _ in range(2)]
A1 = 200; floor(A1, "FFF0C9"); C1 = Can("ビール", "FFC93C", foam=True); G1 = Sign("税金", 1.1, 3.2, 1.6, "D8324A", "FFFFFF"); R1 = Rain(16)
A2 = 400; floor(A2, "E4F0FF"); C2 = cans(); Q2 = [Stack(13, .62) for _ in range(3)]; W2 = [Mugi() for _ in range(4)]
A3 = 600; floor(A3, "FFF0C9"); K3 = Company(); W3 = [Mugi() for _ in range(5)]; C3 = Can("発泡酒", "7CD9FF", size=.66); B3 = Can("ビール", "FFC93C", foam=True)
A4 = 800; floor(A4, "E8F5D8"); C4 = Can("豆の酒", "9BE07A", size=.66); P4 = [Pea() for _ in range(5)]; W4 = Mugi()
A5 = 1000; floor(A5, "E4F0FF"); C5 = cans(); Q5 = [Stack(13, .68) for _ in range(3)]; L5 = box((6.4, .2, .14), (0, 0, 0), M("FF3B3B"), None, .02)
A6 = 1200; floor(A6, "FFE9C7"); F6 = Flip("旧ルール", "新ルール", .78, 4.0, 1.35, "FFFFFF", "D8324A", "1A1420", "FFFFFF"); C6 = cans(); D6 = [cyl(1.0, 2, (0, 0, 0), M(c), None, .06) for c in ("FF5A5F", "3A86FF", "2EC4B6")]; H6 = [heart(.3) for _ in range(8)]
ALL = [C0, T0, O0, C1, G1, R1, C2, [q.o for q in Q2], W2, K3, W3, C3, B3, C4, P4, W4, C5, [q.o for q in Q5], L5, F6, C6, D6, H6]
WHY = tm(0, 1); TAX = tm(1, 1); LESS = tm(2, 1); CHEAP = tm(2, 2); CO = tm(3, .1); CUTM = tm(3, 1); BORN = tm(3, 1.55); PEA = tm(4, 1); POP = tm(4, 1.6); OCT = tm(5, .35); SAME = tm(5, 1); RULE = tm(6, .3); SELL = tm(6, 1); LOOP = END - .3
events(why=WHY, tax=TAX, less=LESS, cheap=CHEAP, co=CO, cutm=CUTM, born=BORN, pea=PEA, pop=POP, oct=OCT, same=SAME, rule=RULE, sell=SELL, loop=LOOP)
def hook(t):
    g = t > WHY - .15
    for i, (c, x, y) in enumerate(zip(C0, (0, -2.1, 2.1), (-1.2, .5, .5))): c.put((x, y, (.25 * abs(math.sin(t * 8)) * g if i == 0 else 0)), t, "shock" if i == 0 else "grin", 1.32 if i == 0 else .98, arm=.02 if i == 0 else .2, ph=i, rot=.04 * math.sin(t * 9 + i), sq=bounce(t, WHY, .08) if i == 0 else 0)
    T0.put((0, -2.4, 4.95), .9, .05 * math.sin(t * 8)); [o.put((q * 2.2, -1.0, 3.25), .95, .07 * math.sin(t * 7 + q)) for o, q in zip(O0, (-1, 1))]
    return [shot(0, 14.0 - .7 * ease(t, 0, WHY + .5), 2.75 + shake(t, WHY, .12), 3.9, FULL, ("burst",))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        d = cl((t - TAX + .13) / .13); g = d >= 1; C1.put((A1, -.8, 0), t, "shock" if g else "sad", 1.5, arm=1 if g else .1, sq=.2 * g + bounce(t, TAX, .12))
        if d > 0: G1.put((A1, -1.3, (4.45 if g else 4.45 + 5 * (1 - d))), 1.15, .05 * math.sin(t * 10))
        if g: R1.fall(A1, t, TAX, 9.5, 1.2)
        return [shot(A1, 14.0, 2.85 + shake(t, TAX, .22), 3.8, FULL, ("gloom", "B9C6EE", "7584C4") if not g else ("burst",))]
    if t < CUT[3]:
        hs = (11, 6.7, 4)
        for i, (c, q) in enumerate(zip(C2, Q2)):
            x = A2 + (i - 1) * 2.15; u = ease(t, CHEAP - .1 + .18 * i, .45); z = .24 * hs[i] * u if t > CHEAP - .1 else 0
            if t > CHEAP - .1: q.put((x, .2, 0), hs[i] * u)
            c.put((x, .2, z), t, "" if i or t < CHEAP else "shock", .85, ph=i, arm=.9 if i and t > CHEAP + .4 else .2)
        k = 0
        for i, n in enumerate((3, 1, 0)):
            for j in range(n): a = LESS + .1 * k + .1; x = A2 + (i - 1) * 2.15 + (j - (n - 1) / 2) * .38 + .12 * (i == 0); W2[k].put((x, -2.5 - .25 * (j % 2), 0), t, "", .46 * max(.01, back(t, a, .22)) if t > a else .001, ph=k, arm=.6); k += 1
        return [shot(A2, 14.4, 2.75 + shake(t, CHEAP, .1), 3.9, FULL, ("dots",), **{f"c{i}": (A2 + (i - 1) * 2.15, -2.5, 0) for i in range(3)})]
    if t < CUT[4]:
        g = t > CUTM - .05; b = t > BORN - .05; e = ease(t, BORN - .05, .25); K3.put((A3 - 1.7, -.4, 0), t, "grin" if g else "", 1.2, arm=1 if g else .3, run=.3 * g)
        if not b: B3.put((A3 + 1.3, -.8, 0), t, "shock" if g else "", 1.25, arm=.9 if g else .2, rot=.08 * math.sin(t * 24) * g)
        else: C3.put((A3 + 1.3, -.8, .25 * abs(math.sin(t * 8))), t, "", 1.25 * back(t, BORN - .05, .25), arm=1)
        for i, w in enumerate(W3):
            a = CUTM + .1 * i
            if t < a: w.put((A3 + 1.3 + (i - 2) * .5, -2.3 - .15 * (i % 2), 0), t, "shock" if g else "", .5, ph=i)
            elif i < 4: p, r = fly(t, a, (A3 + 1.3 + (i - 2) * .5, -2.3, 0), ((-2.2, 1.6, -1.2, 2.4)[i], .0, 11), 11, 8); w.put(p, t, "shock", .8, arm=1, rot=r)
            else: w.put((A3 + 2.55, -2.5, 0), t, "sad", .72)
        return [shot(A3, 14.0, 2.75 + shake(t, CUTM, .12) + shake(t, BORN, .12), 3.8, FULL, ("dots", "FFF0C4", "FFD88A") if not b else ("burst", "BFE9FF", "7CD0F5"))]
    if t < CUT[5]:
        g = t > POP - .05; C4.put((A4, -.6, .2 * abs(math.sin(t * 8)) * g), t, "" if g else "shock", 1.5, arm=1 if g else .3, sq=sum(bounce(t, PEA + .45 + .18 * i, .05) for i in range(5)))
        for i, p in enumerate(P4):
            a = PEA - .15 + .18 * i; x0 = A4 + (i - 2) * 1.25
            if g: p.put((A4 + (-2.5, -1.75, 2.5, 1.75, 0)[i], -1.9 - .5 * (i % 2), .25 * abs(math.sin(t * 9 + i))), t, "", .68 if i < 4 else .001, arm=1, ph=i)
            else:
                u = cl((t - a) / .6); p.put((x0 + (A4 - x0) * u, -2.3 + 1.6 * u, 5.6 * math.sin(math.pi * .78 * u)), t, "grin" if u < .05 else "", .72 if u < 1 else .001, arm=1 if u else .2, rot=u * 6, ph=i)
        return [shot(A4, 14.0, 2.8 + shake(t, POP, .15), 3.8, FULL, ("dots", "E3F7D0", "B5E08F") if not g else ("burst", "E9FFC9", "B5E86F"))]
    if t < CUT[6]:
        e = ease(t, SAME - .08, .28); g = t > SAME
        for i, (c, q) in enumerate(zip(C5, Q5)):
            x = A5 + (i - 1) * 2.15; h = (9, 6.7, 6.7)[i]; h += (7.7 - h) * e + .25 * math.sin(t * 24 + i) * (OCT < t < SAME); q.put((x, 0, 0), h); c.put((x, 0, .24 * h), t, "shock" if g else "", .85, arm=1 if g else .2, ph=i)
        L5.location = (A5, -1.3, 1.9) if g else HIDE
        return [shot(A5, 14.4, 2.85 + shake(t, SAME, .2), 3.9, FULL, ("dots",) if not g else ("burst",))]
    u = ease(t, RULE, .45); g = t > SELL - .05; e = ease(t, SELL - .05, .35); F6.put((A6, -1.3, 5.25), u, 1.0 + bounce(t, RULE + .45, .1), .03 * math.sin(t * 7))
    for i, (c, d) in enumerate(zip(C6, D6)):
        x = A6 + (i - 1) * 2.15; h = (.5, 1.1, .8)[i] + ((1.3, .45, .6)[i] - (.5, 1.1, .8)[i]) * e; d.location = (x, 0, h - 1.0); c.put((x, 0, h + .2 * abs(math.sin(t * 8)) * (g and i == 0)), t, ("sad", "grin", "")[i] if not g else ("", "shock", "")[i], .82, arm=(.1, .9, .3)[i] if not g else (1, .5, .3)[i], ph=i)
    if g:
        for i, h in enumerate(H6): v = (t - SELL) * .9 - i / 9; v = v % 1 if v > 0 else 0; put(h, (A6 - 2.15 + (-.85, .85)[i % 2], -1.5, 1.4 + 2.4 * v), .8 * math.sin(math.pi * v))
    return [shot(A6, 14.3, 2.8 + shake(t, SELL, .12), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",))]
run(update)
