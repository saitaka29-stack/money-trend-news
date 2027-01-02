"""LCC：値段の違う同じ飛行機 → 席くん登場 → 146席と180席を上から見る → 飛ばすお金をみんなで持つ → 30分でまた出発 → 何度も飛ぶ → ÷の王様"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_trip import *
OT, GR = "5A6BD8", "2FA36B"
# 0
floor(0, "FFE3A6"); J0 = [Jet(OT), Jet(GR)]; S0 = [Sign("3万円", .66, 2.3, 1.0, "5A6BD8", "FFFFFF"), Sign("1万円", .66, 2.3, 1.0, "FF3B3B", "FFFFFF")]
# 1
A1 = 200; floor(A1, "C9E8B5"); X1 = Seat(GR); Y1 = [Seat(c) for c in ("FF7A1A", OT)]
# 2：同じ型 → 席の数（上から）
A2 = 400; floor(A2, "C9D4E8"); J2 = [Jet(OT), Jet(GR)]; E2 = Sign("同じ型", .75, 3.0, 1.1, "FF7A1A", "FFFFFF")
AU, AD = 500, 600
def cabin(x, c, big):
    """上から見た客室。big 列だけ大きい席（4席×2列）、あとは6席×列"""
    box((40, 40, .2), (x, 0, -.6), M("8FD8FF" if c == OT else "FFE9A0"), bevel=0); b = empty((x, 0, 0)); box((17.4, 4.3, .5), (0, 0, -.1), M("FFFFFF"), b, .5); ball(2.15, (8.6, 0, -.1), M("FFFFFF"), b, (1.1, 1, .2), 32); [box((3.0, 3.2, .2), (-.5, q * 3.5, -.3), M(c), b, .1) for q in (-1, 1)]; L = []
    if big: L += [(7.9 - 1.0 * r, y, .72) for r in range(2) for y in (-1.45, -.62, .62, 1.45)] + [(6.0 - .6 * r, y, .44) for r in range(23) for y in (-1.6, -1.08, -.56, .56, 1.08, 1.6)]
    else: L += [(8.25 - .57 * r, y, .44) for r in range(30) for y in (-1.6, -1.08, -.56, .56, 1.08, 1.6)]
    me = {}; o_ = []
    for X_, y, k in L:
        if k not in me: q = box((k, k, .3), HIDE, M(c if k < .5 else "FFB400"), bevel=.05); me[k] = q
        o = bpy.data.objects.new("s", me[k].data); sc.collection.objects.link(o); m = o.modifiers.new("b", "BEVEL"); m.width = .05; m.segments = 2; o.parent = b; o.location = HIDE; o_.append((o, (X_, y, .3)))
    return o_
U2, D2_ = cabin(AU, OT, True), cabin(AD, GR, False); assert (len(U2), len(D2_)) == (146, 180)
# 3
A3 = 800; floor(A3, "FFD6C2"); B3 = Block("飛行機を飛ばすお金", "E0483C", 5.9, 1.5, .58); P3 = [Shock(i) for i in range(6)]; F3 = Flip("1人分 高い", "1人分 安い", .55, 3.3, 1.0, "E0483C", "2FA36B", "FFFFFF", "FFFFFF")
# 4
A4 = 1000; floor(A4, "C9D4E8"); J4 = Jet(GR); K4 = Clock(); P4 = [Shock(i) for i in range(4)]; C4 = [Case(c) for c in ("FF7A1A", "3A86FF", "FFB400", "FF6FA0")]; L4 = [cloud() for _ in range(3)]
# 5
A5 = 1200; floor(A5, "BFE3A8"); J5 = Jet(GR); L5 = [cloud() for _ in range(3)]; G5 = Crowd(18)
# 6
A6 = 1400; floor(A6, "FFE3A6"); V6 = Div(); crown(V6.b, (0, 0, 3.4), 1.25); S6 = Sign("安さの正体", .62, 4.0, 1.15, "4B5488", "FFFFFF"); J6 = Jet(GR); P6 = [Shock(i) for i in (0, 1)]; R6 = Rain(12); X6 = Sign("???", 1.5, 4.0, 2.6, "2A2438", "FFD23F")
def off(): gone(J0, S0, X1, Y1, J2, E2, B3, P3, F3, J4, K4, P4, C4, L4, J5, L5, G5.i, V6, S6, J6, P6, R6, X6)
SAME = tm(0, 1); WHY = tm(0, 2); SEAT = tm(1, 1); BIG = tm(2, 1); LCC = tm(2, 2); N180 = tm(2, 3); SHARE = tm(3, 1); MANY = tm(3, 2); CHEAP = tm(3, 3); ARR = tm(4, 1); DEP = tm(4, 2); MORE = tm(5, 1); DIV = tm(6, 1); LOOP = END - .3
events(same=SAME, why=WHY, seat=SEAT, big=BIG, lcc=LCC, n180=N180, share=SHARE, many=MANY, cheap=CHEAP, arr=ARR, dep=DEP, more=MORE, div=DIV, loop=LOOP)
def hook(t):
    w = t > WHY; s = t > SAME
    J0[0].put((-.25, 1.3, 4.35 + .08 * math.sin(t * 5)), t, "shock" if w else "", .84); J0[1].put((-.25, -.2, 1.45 + .08 * math.sin(t * 5 + 1)), t, "grin" if w else "", .92)
    S0[0].put((1.75, -.9, 5.45), .78 * back(t, -.3, .2), -.05 + .04 * math.sin(t * 20) * w); S0[1].put((1.6, -1.5, .6), .88 * (1 + .12 * w * abs(math.sin(t * 9))), .05)
    return [shot(0, 13.6 - .4 * ease(t, 0, 2), 2.95 + shake(t, WHY, .14), 3.3, FULL, ("speed",) if not w else ("burst",))]
def fill(L, t, a, d):
    n = len(L)
    for i, (o, p) in enumerate(L): u = cl((t - a - d * i / n) / .12); o.location = (p[0], p[1], p[2] + 1.2 * (1 - u)) if u > 0 else HIDE
def top(x, poly, bgd): return dict(cam=((x + .3, 0, 0), (x + .3, -9, 38)), poly=poly, bg=bgd, anc={})
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        s = t > SEAT - .05; 
        if s: X1.put((A1, -1.2, 0), t, "", 1.75 * max(.05, back(t, SEAT - .05, .22)), arm=1, sq=bounce(t, SEAT, .12)); [y.put((A1 + q * 2.2, .9, 0), t, "", 1.0 * back(t, SEAT + .12, .22), arm=1, ph=q) for q, y in zip((-1, 1), Y1)]
        else: X6.put((A1, -1.0, 2.2), 1 + .04 * math.sin(t * 24), .04 * math.sin(t * 30))
        return [shot(A1, 13.6, 2.75 + shake(t, SEAT, .14), 3.6, FULL, ("dots", "E3F7D5", "A7DB88") if not s else ("burst",))]
    if t < BIG - .1:
        J2[0].put((A2 - .1, 1.0, 4.0 + .07 * math.sin(t * 6)), t, "", .92); J2[1].put((A2 - .1, -.3, 1.35 + .07 * math.sin(t * 6 + 1)), t, "", .95); E2.put((A2, -2.0, 5.6), back(t, CUT[2] + .05, .22), .03 * math.sin(t * 7))
        return [shot(A2, 13.6, 2.75, 3.3, FULL, ("speed",))]
    if t < CUT[3]:
        fill(U2, t, BIG - .1, .9); fill(D2_, t, LCC + .1, 1.1); e = ease(t, LCC - .12, .25); u, d = split(e, 850, 40); r = [top(AU, u, ("dots",))]
        return r + ([top(AD, d, ("dots",))] if e > .02 else [])
    if t < CUT[4]:
        m = t > MANY - .05; c = t > CHEAP - .05; r = ease(t, MANY - .05, .3); B3.put((A3, -.6, 2.05 + .55 * r + .06 * math.sin(t * 20) * (1 - r)), 1, .05 * math.sin(t * 11) * (1 - r), bounce(t, SHARE, .1))
        for i, p in enumerate(P3):
            if i < 2: p.go((A3 + (-1.2, 1.2)[i] * (1 + .15 * r), -1.2, .12 * abs(math.sin(t * 9 + i)) * r), t, "" if m else "hold" if t < SHARE else "shock", k=1.05, arm=1, sq=.1 * (1 - r) + .04 * math.sin(t * 20) * (1 - r), ph=i)
            elif m: e = ease(t, MANY - .05 + .07 * i, .3); q = (-2.55, 2.55, -.45, .45)[i - 2]; p.go((A3 + q + (1 - e) * 5 * (1 if q > 0 else -1), (-.6, -.6, -2.3, -2.3)[i - 2], .12 * abs(math.sin(t * 9 + i))), t, "", k=1.0 if i < 4 else .8, arm=1, ph=i)
        F3.put((A3, -1.0, 5.25), ease(t, CHEAP - .05, .28), back(t, SHARE, .2), .03 * math.sin(t * 7))
        return [shot(A3, 13.8, 2.75 + shake(t, CUT[3] + .1, .12) + shake(t, CHEAP, .1), 3.6, FULL, ("gloom", "E8B9A8", "B56F5C") if not m else ("dots", "FFF3C4", "FFD060") if not c else ("burst",))]
    if t < CUT[5]:
        d = t > DEP - .05; v = max(0, t - DEP + .05); a = ease(t, CUT[4] - .1, .55)
        J4.put((A4 - 4.5 * (1 - a) + 9 * v * v + 1.5 * v, .8, 1.45 + 3.0 * (1 - a) + 5.5 * v * v), t, "grin" if d else "", 1.1, .12 * (1 - a) - .35 * cl(v * 3))
        if not d: K4.put((A4 + 1.3, -.8, 4.9), 12 * max(0, t - ARR), 1.0 * back(t, ARR, .2))
        for i, (p, c) in enumerate(zip(P4, C4)):
            u = (t - ARR) * 6.5 - i * 1.1; g = 1 if i % 2 else -1; x = A4 - g * 4.2 + g * u
            if t > ARR and abs(x - A4) < 4.2: y = -1.3 - .55 * i; p.go((x, y, .2 * abs(math.sin(t * 16 + i))), t, "", k=.8, arm=.6, turn=g * .5); c.put((x - g * .7, y - .2, 0), .6, .15 * g)
        for i, c in enumerate(L4): put(c, (A4 - 2.5 + 2.4 * i, 4, 4.6 + .7 * (i % 2)), .8)
        return [shot(A4, 13.8, 2.75 + shake(t, CUT[4] + .45, .12), 3.6, FULL, ("dots",) if not d else ("speed",))]
    if t < CUT[6]:
        h = t - CUT[5]; per = (CUT[6] - CUT[5]) / 4; i = int(h / per); u = h / per - i; q = 1 if i % 2 == 0 else -1; J5.put((A5 + q * (-6 + 12 * u), .2, 4.1 - .5 * math.sin(math.pi * u)), t, "grin", .95, -.06 * math.cos(math.pi * u)); J5.o.scale.x *= q
        for j, c in enumerate(L5): put(c, (A5 - 2.4 + 2.3 * j, 4, 5.0 + .6 * (j % 2)), .8)
        n = min(18, 3 + 5 * i + int(5 * u)); G5.put([(A5 + ((j * 7 % 6) - 2.5) * 1.05 + .25 * (j // 6 % 2), -2.1 + 1.0 * (j // 6)) for j in range(n)], t, .95, .35, 9)
        return [shot(A5, 13.6, 2.75, 3.9, FULL, ("speed", "BFE9FF", "FFFFFF", "8FD0F2"))]
    d = t > DIV - .05
    if not d: S6.put((A6, -1.4, 5.0), back(t, CUT[6], .2), .03 * math.sin(t * 8)); X6.put((A6, -1.0, 2.2), 1 + .04 * math.sin(t * 24), .04 * math.sin(t * 30))
    else:
        V6.put((A6, -1.3, .25 * abs(math.sin(t * 9))), t, "", 1.3 * back(t, DIV - .05, .22), arm=1); [p.go((A6 + q * 2.35, -1.9, .3 * abs(math.sin(t * 9 + q))), t, "", k=.85, arm=1) for q, p in zip((-1, 1), P6)]; R6.fall(A6, t + 1.4, DIV - .2, 8)
    return [shot(A6, 13.6, 2.75 + shake(t, DIV, .14), 3.6, FULL, ("dots", "E3DCF7", "B9A3EE") if not d else ("burst",))]
run(update)
