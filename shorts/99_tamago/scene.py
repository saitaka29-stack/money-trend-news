"""卵：王さまになった卵 → 値札314円が落ちてくる → ニワトリが消えて巣が空に → 増やせばいい！の想像 → ひよこが5か月かけて育つ → エサ代と電気代の重り → 下がらない値札 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_zaiko import *
floor(0, "FFE08A"); E0 = Egg("FFE9B0", True); P0 = [Shock(1), Shock(0)]; cyl(1.5, 1.5, (0, .2, .75), M("D8324A"), None, .08); cyl(1.7, .25, (0, .2, 1.5), M("FFD23F"), None, .06); G0 = [coin(1.0) for _ in range(10)]; T0 = Sign("高", .9, 1.2, 1.2, "FFD23F", "D8324A")
A1 = 200; floor(A1, "D9F5EC"); E1 = [Egg(("FFF1DC", "F3CDA0")[(i + i // 5) % 2]) for i in range(10)]; box((6.0, 2.2, .9), (A1, -.6, .45), M("9DB8EA"), None, .1); T1 = Sign("314円", 1.15, 3.9, 1.6, "FFD23F", "D8324A"); U1 = arrow("E0483C", 1.25, False)
A2 = 400; floor(A2, "F3DDB0"); N2 = [(A2 + (i % 3 - 1) * 2.15, .8 - .9 * (i // 3), 0.15 + 2.55 * (2 - i // 3)) for i in range(9)]; [box((6.9, 1.5, .18), (A2, 1.0 - .9 * r, 2.55 * (2 - r) + .02), M("C98A4B"), None, .03) for r in range(3)]; [nest(x, y, z, 1.0) for x, y, z in N2]; H2 = [Hen() for _ in range(9)]; C2 = [cloud() for _ in range(9)]
A3 = 600; floor(A3, "D9F2B8"); P3 = Shock(4); tophat(P3, "D9A441", "E0483C", 1.0); M3 = minihens(33); hills(A3)
A4 = 800; floor(A4, "D9F2B8"); hills(A4); K4 = Chick(); H4 = Hen(); E4 = Egg(); S4 = [Sign(f"{i}か月", .95, 3.7, 1.5, "FFFFFF", "D8324A") for i in range(6)]
A5 = 1000; floor(A5, "C9CEE6"); H5 = Hen(); W5 = [Weight("C2772B"), Weight("4B5FC9")]; L5 = [Sign("エサ代", .7, 2.3, .95, "FFD23F"), Sign("電気代", .7, 2.3, .95, "FFF6A8")]
A6 = 1200; floor(A6, "FFF0C9"); T6 = Price("卵", "FFD23F", .85); P6 = [Shock(1), Shock(5)]; K6 = Chick(); R6 = [line([(0, 0, 0), (0, 0, 2.9)], .07, M("FFFFFF")) for _ in (0, 1)]
ALL = [E0, P0, G0, T0, E1, T1, U1, H2, C2, P3, M3, K4, H4, E4, S4, H5, W5, L5, T6, P6, K6, R6]
WHY = tm(0, 1); YEN = tm(1, .55); TOP = tm(1, 1); SICK = tm(2, 0); LOST = tm(2, 1); IDEA = tm(3, 1); CHI = tm(4, 1); FIVE = tm(4, 2); FEED = tm(5, 0); POW = tm(5, .5); HIGH = tm(5, 1); NOW = tm(6, 0); LAST = tm(6, 1); LOOP = END - .3
events(why=WHY, yen=YEN, top=TOP, sick=SICK, lost=LOST, idea=IDEA, chi=CHI, five=FIVE, feed=FEED, pow=POW, high=HIGH, now=NOW, last=LAST, loop=LOOP)
def hook(t):
    g = t > WHY - .05; E0.put((0, 0, 1.62 + .2 * abs(math.sin(t * 7)) * g), t, "grin", k=1.45, arm=1 if g else .2, rot=.05 * math.sin(t * 7), sq=bounce(t, WHY, .12)); T0.put((1.95, -.3, 4.5), 1.0, .15 + .1 * math.sin(t * 6))
    for i, p in enumerate(P0): p.go(((-1, 1)[i] * 2.15, -1.9, .25 * abs(math.sin(t * 8 + i)) * g), t, "shock", k=1.15, arm=1 if g else .3, ph=i)
    for i, c in enumerate(G0): u = (t * .5 + i * .37) % 1; put(c, (((i * .618) % 1 - .5) * 6.2, 1.6, 8 - 7.5 * u), 1, 0, t * 5 + i)
    return [shot(0, 14.0 - .7 * ease(t, 0, WHY + .6), 2.75 + shake(t, WHY, .15), 3.9, FULL, ("burst",))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        d = cl((t - YEN) / .16); g = t > TOP
        for i, o in enumerate(E1): o.put((A1 + (i % 5 - 2) * 1.12, -.2 - .95 * (i // 5), .92), t, "shock" if t > YEN + .1 else "", k=.64 * back(t, CUT[1] + .04 * i, .22), ph=i, arm=.8 if t > YEN else 0, sq=bounce(t, YEN + .16, .15), rot=.05 * math.sin(t * 9 + i) * g)
        if d > 0: T1.put((A1, -.3, 4.0 + 6 * (1 - d) + .15 * math.sin(t * 9) * g), 1.15 + .12 * bounce(t, YEN + .16, 1), .04 * math.sin(t * 8))
        if g: put(U1, (A1 + 2.2, .9, 5.9 + .5 * abs(math.sin(t * 8))), 1.0 * back(t, TOP, .2))
        return [shot(A1, 14.0, 2.9 + shake(t, YEN + .15, .16), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not d else ("burst",))]
    if t < CUT[3]:
        g = t > LOST; order = (4, 0, 8, 2, 6, 1, 3, 5)
        for i, o in enumerate(H2):
            j = order.index(i) if i in order else 99; b = LOST + .16 * j; x, y, z = N2[i]
            if t < b: o.put((x, y - .1, z + .1), t, "shock" if g else ("sad" if t > SICK + .3 else ""), k=.78, ph=i, bob=.5, rot=.03 * math.sin(t * 25 + i) * (t > SICK + .3))
            elif t < b + .5: u = (t - b) / .5; put(C2[i], (x, y - .6, z + .9 + .6 * u), 1.1 * math.sin(math.pi * (.25 + .75 * u)))
        return [shot(A2, 15.6, 3.4 + shake(t, LOST, .12), 4.2, FULL, ("dots", "E4E0F4", "B9B3DE") if not g else ("gloom",), last=(A2, -1, 2))]
    if t < CUT[4]:
        g = t > IDEA; P3.go((A3, -2.4, .35 * abs(math.sin(t * 9)) * g), t, "laugh" if g else "", k=1.35, arm=1 if g else .2, rot=0 if g else .08 * math.sin(t * 4))
        if g:
            for i, o in enumerate(M3): b = IDEA + .025 * (i * 7 % 33); r = i // 11; o.location = (A3 + (i % 11 - 5) * .68 + .3 * (r % 2), 2.0 - 1.3 * r, .22 * abs(math.sin(t * 10 + i)) + .95 * (2 - r) * .9); o.scale = (max(.001, 1.25 * back(t, b, .2)) if t > b else .001,) * 3
        return [shot(A3, 13.8, 2.7 + shake(t, IDEA, .12), 3.8, FULL, ("dots",) if not g else ("burst",))]
    if t < CUT[5]:
        m = 5 * cl((t - CHI + .1) / (FIVE - CHI - .1)); n = int(m); f = t > FIVE; grow = .62 + .11 * m
        if t > CHI - .3: S4[n].put((A4, -.8, 5.1), 1.15 * (1 + .18 * math.exp(-8 * (m - n) * (FIVE - CHI) / 5) * (t > CHI)), .03 * math.sin(t * 5))
        if m < 5: K4.put((A4, -1.3, .15 * abs(math.sin(t * 9))), t, "", k=1.35 * grow * (1 if t > CHI else 1.25) * back(t, CUT[4] + .05, .3), run=.5, arm=.3, rot=.06 * math.sin(t * 9))
        else: H4.put((A4 + .0 - .7 * ease(t, FIVE + .25, .2), -1.0, .5 * hop(t, FIVE + .2, .35, 1)), t, "", k=1.35, arm=1, sq=bounce(t, FIVE, .16)); q = back(t, FIVE + .35, .25); E4.put((A4 + 1.75, -1.9, 0), t, "", k=.72 * q if t > FIVE + .35 else .001, arm=1)
        return [shot(A4, 13.8, 2.8 + shake(t, FIVE, .12), 3.8, FULL, ("dots",) if m < 5 else ("burst",))]
    if t < CUT[6]:
        h = lambda b: cl((t - b) / .16); hit = bounce(t, FEED + .3, .15) + bounce(t, POW + .16, .15); sq = .1 * h(FEED + .15) + .14 * h(POW) + hit; tp = 2.95 * 1.45 * (1 - sq); H5.put((A5, -1.2, 0), t, "shock" if t < HIGH and t > FEED + .15 else "sad", k=1.45, arm=1, sq=sq, rot=.02 * math.sin(t * 30))
        for i, (w, l, b) in enumerate(zip(W5, L5, (FEED + .15, POW))):
            d = h(b); z = tp - .25 + 1.72 * i + 6 * (1 - d); x = A5 + .05 * math.sin(t * 20 + i) * (t > HIGH)
            if d > 0: w.put((x, -1.0, z), t, "grin", k=1.15); l.put((x + (-1, 1)[i] * 1.95, -1.9, z + 1.0), .88, .06 * (-1) ** i)
        return [shot(A5, 14.6, 3.2 + shake(t, FEED + .3, .16) + shake(t, POW + .15, .18), 4.0, FULL, ("gloom",))]
    g = t > LAST; pull = .18 * abs(math.sin(t * 7)); T6.put((A6, -.2, 3.75 - pull + .1 * g * math.sin(t * 12)), t, "grin" if g else "", k=1.35, arm=.2, rot=.05 * math.sin(t * 7))
    for i, (p, r) in enumerate(zip(P6, R6)): q = (-1, 1)[i]; p.go((A6 + q * 2.0, -1.2, 0), t, "shock" if g else "hold", k=1.15, arm=1, rot=-q * (.1 + .08 * math.sin(t * 7)), sq=.12 * abs(math.sin(t * 7)), ph=i); r.location = (A6 + q * 1.35, -.8, 1.55 - pull); r.rotation_euler = (0, -q * .18, 0)
    K6.put((A6, -2.1, .25 * abs(math.sin(t * 10))), t, "", k=.95 * back(t, NOW + .2, .3) if t > NOW + .2 else .001, arm=1, run=.6)
    return [shot(A6, 14.2, 2.95 + shake(t, LAST, .14), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not g else ("burst",), c=(A6, -2.6, 1.8))]
crisp(); run(update)
