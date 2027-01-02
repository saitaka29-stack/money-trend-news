"""消えた湖：大渦に飲まれる湖くん → 湖で石油を掘る → 2コマで地下の塩の鉱山 → 天井が抜けて水 → 渦に船も木も → 全員無事／3200万ドルの重り → ミス？地図？ → 同じ地図を見る → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_drain import *
shore(0); W0 = Whirl(); B0 = Basin(); L0 = Drop("3FA9FF"); SH = [Ship("E0483C"), Ship("3A5BD9"), Ship("2F9E5B")]; TR = [Pine() for _ in range(3)]; RG = Rig()
A1 = 200; floor(A1, "5DB8F0"); box((18, .3, 1.0), (A1, 3.6, .2), M("8FD08A"), bevel=0); hills(A1); R1 = Rig(); box((4.0, 2.6, .35), (A1 + .7, -.2, .55), M("C98A4B"), None, .05); [cyl(.16, 1.0, (A1 + .7 + x, y, .1), M("8A5A33"), None, .02) for x in (-1.7, 1.7) for y in (-1.3, .9)]
P1 = Shock(3, "3A86FF"); WV = [box((1.1, .3, .04), (A1 + x, y, .03), M("FFFFFF"), None, .02) for x, y in ((-2.6, -2.2), (2.5, -2.9), (-.6, -3.4), (-2.9, .4), (1.2, -4.4), (-2.0, -5.0))]; SP1 = Splash(10)
A2 = 400; saltmine(A2); M2 = [helmet(Shock(0)), helmet(Shock(4)), helmet(Shock(3), "FF9A4D")]; D2 = Drill(); SP2 = Splash(18); CO = empty(); cyl(.95, 6, (0, 0, 3), M("3FA9FF"), CO, 0); [box((.12, .1, 5.6), (x, -.93 + abs(x) * .35, 2.9), M("FFFFFF"), CO, .02) for x in (-.5, .1, .55)]
PU = cyl(1, .25, (0, 0, 0), M("3FA9FF"), None, .05); CR = [box((.55, .5, .5), (0, 0, 0), M("B9C4E2"), None, .05) for _ in range(8)]; HO = cyl(1.25, .1, HIDE, M("1A1420"), None, 0)
A4 = 800; floor(A4, "D9F2C4"); hills(A4); M4 = [helmet(Shock(i), c) for i, c in ((0, "FFD23F"), (4, "FFD23F"), (3, "FF9A4D"), (1, "FFD23F"), (5, "FFD23F"))]
A5 = 1000; floor(A5, "D5D8EE"); C5 = Company("7CC6F7", "3A6FD8", "3A6FD8"); W5 = Weight("E0483C"); S5 = Sign("3200万ドル", .78, 4.7, 1.25, "FFD23F", "D8324A"); N5 = [bill(None, .9) for _ in range(10)]
A6 = 1200; floor(A6, "FFE9C7"); R6 = Rig(); G6 = Chart(); Q6 = Sign("?", 2.2, 2.4, 2.6, "FFFFFF", "D8324A")
A7 = 1400; floor(A7, "FFF0C9"); G7 = Chart(); P7 = [Shock(0), Shock(3, "3A86FF"), helmet(Shock(4))]; T7 = [torus(.55, .11, (0, -.05, 0), M("FF3B3B"), None)]
ALL = [W0, B0, L0, SH, TR, RG, R1, P1, SP1, M2, D2, SP2, CO, PU, CR, HO, M4, C5, W5, S5, N5, R6, G6, Q6, G7, P7, T7]
GONE = tm(0, 1.72); OIL = tm(1, 2); UNDER = tm(2, .55); SALT = tm(2, 1); HIT = tm(3, .35); WATER = tm(3, 1); SHIP = tm(3, 2); BUT = tm(4, 1); PAY = tm(4, 2); YEN = tm(4, 3); MAPQ = tm(5, 1); UNK = tm(5, 2); ALLP = tm(6, 1); CHK = tm(6, 2); LOOP = END - .3
events(gone=GONE, oil=OIL, under=UNDER, salt=SALT, hit=HIT, water=WATER, ship=SHIP, but=BUT, pay=PAY, yen=YEN, mapq=MAPQ, unk=UNK, allp=ALLP, chk=CHK, loop=LOOP)
def top(d, poly=FULL, bg=("dots", "BFE9FF", "8FD8FF"), z=-.4): return dict(cam=((0, .2, z), (0, -.62 * d, .78 * d)), poly=poly, bg=bg, anc={})
def hook(t):
    if t > GONE: B0.o.location = (0, 0, 0); L0.put((0, -2.9, -.9), t, "sad", 1.35 * (1 - .25 * ease(t, GONE, .5)), sq=bounce(t, GONE, .2), bob=0); tilt(L0); SH[0].put((-2.1, .6, -1.2), t, "sad", .6); tilt(SH[0]); return [top(15.0 + shake(t, GONE, .4))]
    u = ease(t, .2, GONE - .2); W0.put((0, 0, -.5 * u), t, 3.4 + .8 * u); a = -1.45 - 2.1 * t; r = 1.95 - .5 * u; L0.put(W0.on(r, a), t, "shock", 1.5, arm=1, rot=.2 * math.sin(t * 6), bob=0); tilt(L0)
    for i, o in enumerate(SH[:2]): o.put(W0.on(4.1 - 1.3 * u, 1.0 + i * 2.5 - 1.7 * t), t, "shock", .5); tilt(o)
    return [top(15.0)]
def rig1(t, poly=FULL, d=14.2, z=2.9, mode=""):
    g = t > OIL - .05; R1.put((A1 + .7, -.2, .7 + .05 * math.sin(t * 40) * g), t, mode or ("grin" if g else ""), 1.0, arm=.3 + .5 * g); R1.p.location.z = 3.8 - .5 * ((t * 1.4) % 1) * g
    P1.go((A1 - 2.15, -1.5, .05), t, "laugh" if g else "", k=1.15, arm=1 if g else .2)
    for i, w in enumerate(WV): w.location.x = A1 + (-2.6, 2.5, -.6, -2.9, 1.2, -2.0)[i] + .2 * math.sin(t * 2 + i)
    if g: SP1.go(t, OIL, (A1 + .7, -1.8, .2), 4.2, 4.5, .8)
    return shot(A1, d, z + shake(t, OIL, .1), 4.2, poly, ("dots", "CDEFFF", "8FD8FF"))
def mine(t, poly=FULL, d=14.2, z=2.9):
    h = t > HIT; w = t > WATER - .25; D2.put((A2, .2, 5.6 - .9 * ease(t, SALT, .8) - 1.1 * ease(t, HIT - .1, .1) if not w else 20), t) if t > SALT - .2 else None
    for i, (p, x) in enumerate(zip(M2, (-1.95, 2.0, -.1))):
        m = "" if t < SALT + .3 else "shock"; rn = 1 if w else 0; p.go((A2 + x + (-1, 1, 1)[i] * 1.0 * rn * min(1, (t - WATER + .25) * 1.2), -1.4 - .8 * (i == 2), .25 * abs(math.sin(t * 13 + i)) * h), t, m, k=1.12, arm=1 if h else .2, ph=i)
    if h:
        HO.location = (A2, .2, 5.56); u = t - HIT
        for i, c in enumerate(CR): q = (i - 3.5) / 2; c.location = (A2 + q * (.5 + 1.1 * u), -.6 - .5 * (i % 3), max(.25, 5.3 - 1.5 * (i % 2) * u - 7 * u * u)); c.rotation_euler = (u * 5 + i, i, u * 4)
    if w:
        v = cl((t - WATER + .25) / .18); CO.location = (A2, .2, 6 * (1 - v) + .01); CO.scale = (1 + .06 * math.sin(t * 30), 1, 1); q = ease(t, WATER, 1.4); PU.location = (A2, -.6, .12 + .5 * q); PU.scale = (1.4 + 4.5 * q, 1.2 + 3 * q, 1 + 3 * q); SP2.go(t, WATER - .05, (A2, -.9, .4), 5.5, 3.6, .7)
    return shot(A2, d, z + shake(t, HIT, .35), 3.9, poly, ("burst",))
def update(t):
    wipe(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]: return [rig1(t)]
    if t < CUT[3]:
        e = ease(t, UNDER, .35); a, b = split(e, 760)
        if e < .02: return [rig1(t)]
        return [rig1(t, a, 14.2, 2.9 + .6 * e), mine(t, b, 14.2, 1.9)]
    if t < SHIP - .12: return [mine(t)]
    if t < CUT[4]:
        u = t - SHIP + .12; W0.put((0, 0, 0), t, 3.9, 4)
        for i, o in enumerate(SH): r = max(.3, 4.3 - .6 * i - 1.35 * u); o.put(W0.on(r, -1.2 + 2.1 * i - 2.3 * t), t, "shock", .62); tilt(o)
        for i, o in enumerate(TR): r = max(.3, 4.6 - .9 * u); p = W0.on(r, .1 + 2.1 * i - 2.3 * t); o.o.location = p; o.o.scale = (.5,) * 3; o.o.rotation_euler = (.5 * math.sin(t * 5 + i), .6 * math.cos(t * 4 + i), 0)
        return [top(14.2 + shake(t, SHIP, .3))]
    if t < CUT[5]:
        e = ease(t, BUT - .1, .3); a, b = split(e, 800)
        for i, p in enumerate(M4): p.go((A4 + (i - 2) * 1.3, -1.3 - .9 * (i % 2), .35 * abs(math.sin(t * 9 + i))), t, "laugh" if i != 1 else "", k=1.05, arm=1, ph=i)
        ps = [shot(A4, 14.0, 2.6 + .3 * e, 4.0, a, ("burst",))]
        if e > .02:
            f = YEN - .05; d = cl((t - f) / .15); hit = t > f + .15; sq = .2 * d + bounce(t, f + .15, .12); C5.put((A5, -.8, 0), t, "shock" if t > PAY + .4 else "sad", 1.0, arm=.9 if hit else .2, sq=sq)
            S5.put((A5, -2.0, 4.0 + 6 * (1 - d) - .5 * bounce(t, f + .15, .2)), 1.1, .03 * math.sin(t * 9) * hit)
            for i, n in enumerate(N5): u = (t * .8 + i * .37) % 1; n.location = (A5 + (-1 if i % 2 else 1) * (1.5 + 2.0 * u), -2.0, 1.0 + 4.5 * u - 2.5 * u * u) if t > PAY else HIDE; n.rotation_euler = (0, t * 3 + i, t * 2 + i)
            ps.append(shot(A5, 14.0, 1.5 + shake(t, f + .15, .3), 3.6, b, ("gloom",)))
        return ps
    if t < CUT[6]:
        m, k = t > MAPQ - .05, t > UNK - .05; R6.put((A6 - 1.75, -.4, .1), t, "sad" if not m or k else "", .95 * back(t, CUT[5], .25), arm=.3, rot=-.05 * math.sin(t * 8) * (not m)); G6.put((A6 + 1.35, -.9, .6 + .15 * abs(math.sin(t * 9)) * m), .72 * back(t, MAPQ - .1, .25) if m else .001, .05 * math.sin(t * 8)); G6.f.set(t, "sad" if k or m else "")
        if k: Q6.put((A6 + 1.3, -1.2, 4.9), .85 * back(t, UNK - .05, .25), .12 * math.sin(t * 5))
        return [shot(A6, 14.2, 2.9 + shake(t, UNK, .2), 3.9, FULL, ("dots", "FFF0C4", "FFD88A") if not k else ("gloom",))]
    g, k = t > ALLP - .05, t > CHK - .05; G7.put((A7, .5, 2.0 + .06 * math.sin(t * 4)), 1.3 * back(t, CUT[6], .25)); G7.f.set(t, "")
    T7[0].location = (A7 + 1.35 * 1.3, .2, 2.0 + .62 * 1.3 + .06 * math.sin(t * 4)) if g else HIDE; T7[0].scale = (1 + .15 * math.sin(t * 10),) * 3
    for i, (p, x) in enumerate(zip(P7, (-2.1, 0, 2.1))): p.go((A7 + x, -1.7 - .4 * (i == 1), .25 * abs(math.sin(t * 9 + i)) * k), t, "laugh" if k and i != 1 else "", k=1.1, arm=1 if k else .15, ph=i, turn=0)
    return [shot(A7, 14.2, 3.0 + shake(t, CHK, .12), 3.9, FULL, ("dots", "D5FAEF", "8FE0C8") if not k else ("burst",))]
run(update)
