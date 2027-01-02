"""香水：1万円のびん → 中身は200円 → 9800円はどこへ → びん・箱・広告・会社 → お店 → スマホではにおわない → 欲しい！ → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_brand import *
floor(0, "FFE3EE"); B0 = Perfume(); T0 = Sign("1万円", .95, 3.0, 1.25, "FFD23F", "D8324A"); D0 = Drop(); X0 = mark(False)
A1 = 200; floor(A1, "E4F0FF"); B1 = Perfume(); D1 = Drop(); C1 = [coin(2.0) for _ in range(2)]; G1 = Sign("1万円", .7, 2.3, 1.0, "FFD23F", "D8324A"); cyl(1.15, .5, (A1 + 1.6, -1.2, .25), M("3A86FF"), None, .06)
A2 = 400; floor(A2, "FFF0C9"); P2 = Shock(3); W2 = [coin(1.5) for _ in range(16)]; D2 = Drop()
A3 = 600; floor(A3, "E8E0FF"); K3 = [Perfume(), Gift(), Ad(), Company()]; [box((3.1, 2.0, z * 2), (A3 + x, y, 0), M(c), None, .08) for x, y, z, c in ((-1.65, 1.0, 2.7, "B9A5F0"), (1.65, 1.0, 2.7, "9F87E6"))]; R3 = [coin(1.1) for _ in range(9)]
A4 = 800; floor(A4, "FFE9C7"); S4 = Shop("FFE3EE", "FF5A8A", "お店", "FFFFFF", "D8324A"); R4 = Rain(18); K4 = [coin(1.3) for _ in range(12)]
A5 = 1000; floor(A5, "DCEBF5"); P5 = Shock(2); H5 = Phone("FFE3EE"); I5 = Perfume(); B5 = 1060; floor(B5, "FFF0D9"); Q5 = Perfume(); V5 = Shock(0); G5 = Person(1, "D8324A"); cyl(1.3, 1.1, (B5, -.6, .55), M("FFFFFF"), None, .06); cyl(1.4, .15, (B5, -.6, 1.15), M("FFD23F"), None, .03); H6 = [heart(.34) for _ in range(12)]
A6 = 1200; floor(A6, "FFE3EE"); B6 = Perfume(); C6 = [Shock(0), Shock(2), Shock(5)]; T6 = Sign("1万円", .8, 2.6, 1.1, "FFD23F", "D8324A")
ALL = [B0, T0, D0, X0, B1, D1, C1, G1, P2, W2, D2, K3, R3, S4, R4, K4, P5, H5, I5, Q5, V5, G5, H6, B6, C6, T6]
IN = tm(0, 2); NO = tm(0, 3); LOW = tm(1, 2); GO = tm(2, 1, .35); WHERE = tm(2, 2); AD = tm(3, 1); CO = tm(3, 3); SHOP4 = tm(4, 1); YEN = tm(4, 3); CANT = tm(5, 1); SHOW = tm(5, 2); WANT = tm(6, 1); LOOP = END - .3
events(**{"in": IN, "no": NO, "low": LOW, "go": GO, "where": WHERE, "ad": AD, "co": CO, "shop": SHOP4, "yen": YEN, "cant": CANT, "show": SHOW, "want": WANT, "loop": LOOP})
def hearts(x, y, z, t, t0, w=5, up=3.2):
    for i, h in enumerate(H6):
        u = (t - t0) * .75 - i * .37 % 1 * .7
        if u < 0: continue
        u %= 1; put(h, (x + ((i * .618) % 1 - .5) * w + .2 * math.sin(t * 4 + i), y, z + up * u), 1.25 * math.sin(math.pi * u), .3 * math.sin(t * 5 + i))
def hook(t):
    g = t > IN - .05; n = t > NO - .05; x = -1.05 * ease(t, IN - .05, .25); B0.put((x, -1.2, .2 * abs(math.sin(t * 7)) * (not g)), t, "shock" if n else "grin" if not g else "", 1.5 - .15 * (x < -.5), arm=1 if not g or n else .1, sq=bounce(t, NO, .1))
    T0.put((x, -2.9, .92), 1.0, .04 * math.sin(t * 7))
    if g: u = back(t, IN - .05, .3); D0.put((1.75, -1.9, 0), t, "shock" if n else "", 1.0 * max(.01, u), arm=1 if n else .2)
    if n: X0.put((1.6, -2.6, 3.9), 1.05 * back(t, NO - .05, .2), .06 * math.sin(t * 9))
    return [shot(0, 14.0 - .7 * ease(t, 0, IN), 2.75 + shake(t, NO, .15), 3.9, FULL, ("burst", "FFC2DC", "FF9CC4") if not n else ("burst",))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        g = t > LOW - .05; B1.put((A1 - 1.35, -.9, 0), t, "shock" if g else "", 1.25, arm=.9 if g else .1); G1.put((A1 - 1.35, -2.2, 5.5), 1.05 * back(t, CUT[1], .25), .03 * math.sin(t * 6)); u = back(t, tm(1, 1) - .1, .3) if t > tm(1, 1) - .1 else 0
        h = .5 + (2.5 * (1 - ease(t, tm(1, 1) - .1, .3)))
        if u: D1.put((A1 + 1.6, -1.2, h), t, "shock" if g else "", 1.15, arm=1 if g else .2, sq=bounce(t, LOW, .1))
        if g:
            for i, c in enumerate(C1): v = back(t, LOW + .15 * i, .25); put(c, (A1 + 1.1 + 1.0 * i, -2.7, .62 + 2.5 * (1 - min(1, v))), 2.0 if t > LOW + .15 * i else .001, 0, .25 * math.sin(t * 6 + i))
        return [shot(A1, 14.0, 2.75 + shake(t, LOW, .15), 3.8, FULL, ("dots",) if not g else ("burst", "BFE0FF", "8FC4F5"), dr=(A1 + 1.6, -1.2, 3.4))]
    if t < CUT[3]:
        f = t > GO; w = t > WHERE - .05; P2.go((A2 - .2 + .5 * math.sin(t * 9) * (f and not w), -1.6, 0), t, "shock" if f else "", k=1.55, arm=1 if f else .3, turn=.5 * math.sin(t * 6) if w else 0)
        for i, c in enumerate(W2):
            a = i * .618 * 2 * math.pi; r = 1.1 + 1.5 * ((i * .37) % 1); p = (A2 + (i % 8 - 3.5) * .62, -2.8 + .35 * (i // 8), .35 + .62 * (i // 8)); v = max(0, t - GO - .03 * i); put(c, (p[0] + math.cos(a) * r * v * 2.2, p[1] + .6 * v, p[2] + 6.5 * v + .1 * math.sin(t * 12 + i)), 1.5, v * 3, t * 9 * (v > 0) + i)
        return [shot(A2, 14.0, 2.8, 3.8, FULL, ("burst",) if not w else ("gloom", "B9C6EE", "7584C4"))]
    if t < CUT[4]:
        L = ((-1.95, -.1, 2.7, CUT[3] + .05), (-1.0, -.3, 2.7, CUT[3] + .45), (1.65, .4, 2.7, AD - .05), (0, -2.2, 0, CO - .05)); k = (.78, .62, .95, 1.1)
        L = ((-2.3, .3, 2.7, CUT[3] + .05), (-.95, .0, 2.7, CUT[3] + .5), (1.7, .3, 2.7, AD - .05), (0, -2.4, 0, CO - .05)); k = (.72, .7, 1.05, .98)
        for o, (x, y, z, a), q in zip(K3, L, k):
            if t > a: o.put((A3 + x, y, z), t, "grin" if o is K3[3] else "", q * max(.01, back(t, a, .25)), arm=.9 if t < a + .5 else .3, ph=x)
        for i, c in enumerate(R3):
            (x, y, z, a) = L[(0, 2, 3)[i % 3]]; u = ((t - a) * 1.2 - i // 3 * .33)
            if u > 0: u %= 1; put(c, (A3 + x + .7 * (i // 3 - 1), y - 1.0, z + 4.2 - 2.9 * u), 1.0, 0, t * 9 + i)
        return [shot(A3, 14.4, 2.85 + shake(t, CO, .1), 3.9, FULL, ("dots", "FFF0C4", "FFD88A"))]
    if t < CUT[5]:
        y = t > YEN - .05; u = back(t, CUT[4], .3); S4.put((A4, -.6, 0), t, "grin", (1.15 + .22 * ease(t, YEN - .05, .2)) * max(.05, u), bounce(t, YEN, .1)); R4.fall(A4, t, SHOP4 - .2, 9.5, 1.25) if t > SHOP4 - .2 else None
        for i, c in enumerate(K4): a = SHOP4 + .1 + .06 * i; put(c, (A4 + (i % 6 - 2.5) * 1.0, -3.0 + .2 * (i // 6), .4 + .6 * (i // 6)), 1.3 * back(t, a, .2) if t > a else .001, 0, .2 * math.sin(t * 5 + i))
        return [shot(A4, 14.2, 2.8 + shake(t, YEN, .18), 3.8, FULL, ("dots", "FFE3A6", "FFC861") if not y else ("burst",))]
    if t < CUT[6]:
        e = ease(t, SHOW - .05, .25); u, d = split(e, 900); g = t > CANT - .05; H5.put((A5 + 1.25, -.6, .1), .88, .05 * math.sin(t * 5)); I5.put((A5 + 1.25, -1.1, 1.25), t, "sad" if g else "", .58, arm=0)
        P5.go((A5 - 1.5 + .12 * math.sin(t * 9) * (not g), -1.2, 0), t, "flat" if g else "", k=1.5, arm=.1, rot=.12 * (not g)); r = [shot(A5, 13.6, 2.3 - .2 * e, 3.6, u, ("dots", "D8F1FF", "93D0F2") if not g else ("gloom",), p=(A5 - 1.5, -1.2, 3.4))]
        if e > .02:
            Q5.put((B5, -.6, 1.22), t, "", .82, arm=.9); V5.go((B5 - 2.15, -1.2, .25 * abs(math.sin(t * 8))), t, "laugh", k=1.1, arm=1); G5.put((B5 + 2.15, -.8, 0), t, 1, arm=.5, k=1.1); hearts(B5, -1.6, 2.2, t, SHOW, 5.5, 2.4); r.append(shot(B5, 13.4, 1.25, 2.9, d, ("burst", "FFF3B8", "FFE07A")))
        return r
    w = t > WANT - .05; B6.put((A6, -.4, 1.2 * ease(t, WANT - .05, .25)), t, "" if not w else "grin", 1.3, arm=1, sq=bounce(t, WANT, .1)); T6.put((A6, -1.6, -60 if w else 5.9), back(t, CUT[6], .25), .04 * math.sin(t * 7))
    if w:
        hearts(A6, -1.6, 1.5, t, WANT, 6, 4.5)
        for i, p in enumerate(C6): u = back(t, WANT - .05 + .07 * i, .25) if t > WANT - .05 + .07 * i else 0; p.go((A6 + (-1.95, 0, 1.95)[i], -2.7, -2.6 * (1 - u) - .1 + .2 * abs(math.sin(t * 8 + i))), t, "laugh", k=1.0, arm=1, ph=i)
    return [shot(A6, 14.2, 2.9 + shake(t, WANT, .12), 3.9, FULL, ("dots", "FFE0EC", "FFB3D0") if not w else ("burst", "FFC2DC", "FF9CC4"))]
run(update)
