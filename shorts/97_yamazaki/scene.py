"""山崎：高い値札のびん → 作れば？ムリ！ → 樽が12年ねむる → 毎年2%へる → 天使が飲む → 今仕込んで12年後 → 人気に間に合わず値段が上がる → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_brand import *
floor(0, "F2DCC0"); B0 = Whisky(); T0 = Price("高", "FFD23F", .85); T0b = Price("高", "FF9A4D", .85)
A1 = 200; floor(A1, "E4F0FF"); C1 = [Shock(0), Shock(2), Shock(5)]; K1 = Cask(); X1 = mark(False)
A2 = 400; floor(A2, "D9C2A0"); K2 = [Cask() for _ in range(3)]; B2 = Whisky(); L2 = leaves(24); SN = copies(lambda: [ball(.13, (0, 0, 0), M("FFFFFF"), seg=12)], 24); PT = copies(lambda: [ball(.13, (0, 0, 0), M("FF9CC4"), None, (1.3, .5, .8), 12)], 24)
A3 = 600; floor(A3, "CDB894"); K3 = Cask(win=True); PF = [puff("FFF0C4") for _ in range(7)]
A4 = 800; floor(A4, "FFE9B8"); N4 = [angel(1), angel(3)]; K4 = Cask(); G4 = [glass_(1.5), glass_(1.5)]; CL = [cloud() for _ in range(2)]
A5 = 1000; floor(A5, "E8D9C0"); P5 = Shock(3, "2FA3A0"); O5 = oldman(3); K5 = Cask(); B5 = Whisky(); Y5 = [Sign(s, .8, 3.0, 1.15, "FFFFFF", c) for s, c in (("2027年", "2F7FD8"), ("2039年", "D8324A"))]; F5 = [puff("FFFFFF") for _ in range(7)]
A6 = 1200; floor(A6, "F2DCC0"); B6 = Whisky(); T6 = Price("高", "FFD23F", .85); K6 = cyl(1.35, 1, (0, 0, 0), M("E0483C"), None, .03); C6 = Crowd(18)
ALL = [B0, T0, T0b, C1, K1, X1, K2, B2, L2, SN, PT, K3, PF, N4, K4, G4, CL, P5, O5, K5, B5, Y5, F5, B6, T6, K6, C6.i]
WHY = tm(0, 1); MAKE = tm(1, 1); NO = tm(1, 3); Y12 = tm(2, 1); ONLY = tm(2, 2, .5); PCT = tm(3, 2, .2); ANG = tm(4, 1); TOD = tm(5, 0); AFT = tm(5, 2); Y39 = tm(5, 3); LATE = tm(6, 1); UP = tm(6, 3, .2); LOOP = END - .3
events(why=WHY, make=MAKE, no=NO, y12=Y12, only=ONLY, pct=PCT, ang=ANG, aft=AFT, y39=Y39, late=LATE, up=UP, loop=LOOP)
def hook(t):
    g = t > WHY - .05; B0.put((0, -1.5, .25 * abs(math.sin(t * 7)) * (not g)), t, "shock" if g else "grin", 1.5, arm=1, sq=bounce(t, WHY, .12))
    for o, q in ((T0, -1), (T0b, 1)): o.put((q * 2.15, .2, .2 * abs(math.sin(t * 8 + q))), t, "grin", .85 * (1.12 if g else 1), arm=1, rot=.07 * q * math.sin(t * 7))
    return [shot(0, 14.0 - .7 * ease(t, 0, WHY), 2.75 + shake(t, WHY, .15), 3.9, FULL, ("burst",) if not g else ("burst", "FFC27A", "FF9F43"))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        g = t > tm(1, 2) - .05
        if not g:
            for i, p in enumerate(C1): p.go((A1 + (i - 1) * 2.05, -1.6 - .5 * (i == 1), .3 * abs(math.sin(t * 8 + i * 2))), t, "laugh", k=1.25, arm=1, ph=i, sq=.08 * abs(math.sin(t * 8 + i)))
            return [shot(A1, 14.0, 2.4, 3.6, FULL, ("dots", "FFF0C4", "FFD05A"))]
        K1.put((A1, -1.2, 0), t, "shock", k=1.75, arm=1, sq=bounce(t, NO, .12)); X1.put((A1 + 1.9, -2.9, 1.2), 1.1 * back(t, NO - .05, .22) if t > NO - .05 else .001, .07 * math.sin(t * 9))
        return [shot(A1, 14.0, 2.75 + shake(t, NO, .2), 3.8, FULL, ("burst", "FFB3A6", "FF8A78"))]
    if t < CUT[3]:
        g = t > Y12 - .05; o = t > ONLY - .1; br = .03 * math.sin(t * 3)
        for i, k in enumerate(K2): k.put((A2 + (i - 1) * 2.15, -.6 - 1.0 * (i == 1), 0), t, "sleep", k=.95 + .2 * (i == 1), bob=0, sq=br + .02 * i, arm=.05)
        yr = cl((t - Y12 + .05) / (ONLY - Y12 + .6)) * 3; s_ = int(yr * 2.66) % 4 if g else -1; bgs = {-1: ("gloom", "E9D3AE", "C9A878"), 0: ("dots", "FFE3EE", "FFB3D0"), 1: ("dots", "BFE9FF", "6CC3F5"), 2: ("dots", "FFE3B0", "F0A95A"), 3: ("dots", "E4ECFF", "A9BCEB")}[s_]
        if s_ == 0: leafrain(PT, A2, t, Y12 - 3, 7, 8.5, 1.2)
        elif s_ == 2: leafrain(L2, A2, t, Y12 - 3, 7, 8.5)
        elif s_ == 3: leafrain(SN, A2, t, Y12 - 3, 7, 8.5, 1.2)
        return [shot(A2, 14.0, 2.75, 3.8, FULL, bgs, zz=(A2 + .9, -1.6, 4.2))]
    if t < CUT[4]:
        a = 1 - .62 * ease(t, PCT, 1.6); K3.put((A3, -1.2, 0), t, "sleep" if t < PCT else "shock", k=1.75, arm=0 if t < PCT else .9, bob=0, sq=.02 * math.sin(t * 3)); K3.level(a)
        for i, p in enumerate(PF):
            u = (t - CUT[3]) * .6 - i * .13
            if u > 0: u %= 1; put(p, (A3 + ((i * .618) % 1 - .5) * 3.2 + .3 * math.sin(t * 3 + i), -.6, 5.2 + 3.0 * u), .95 * math.sin(math.pi * u))
        return [shot(A3, 14.0, 2.9 + shake(t, PCT, .1), 3.9, FULL, ("gloom", "E9D3AE", "C9A878") if t < PCT else ("burst", "FFE0B0", "FFC47A"), wn=(A3 + .9, -3.3, 1.6))]
    if t < CUT[5]:
        g = t > ANG - .05; K4.put((A4, -.9, 0), t, "sleep" if not g else "shock", k=1.25, arm=.1 if not g else .8, bob=0)
        for i, (p, gl) in enumerate(zip(N4, G4)):
            q = (-1, 1)[i]; u = back(t, CUT[4] + .1 * i, .35); p.go((A4 + q * 1.9, -1.4, 3.0 + 4 * (1 - min(1, u)) + .2 * math.sin(t * 5 + i * 2)), t, "laugh" if g else "", k=1.15, arm=.4, ph=i, rot=.08 * math.sin(t * 5 + i)); put(gl, (A4 + q * 1.0, -2.4, 4.2 + .2 * math.sin(t * 5 + i * 2)), 1.45, -q * (.15 + .5 * abs(math.sin(t * 6))) * g)
        for i, c in enumerate(CL): put(c, (A4 + (-1.9, 1.9)[i], -.2, 2.75 + .1 * math.sin(t * 4 + i)), 1.1)
        return [shot(A4, 14.2, 2.85, 3.9, FULL, ("dots", "FFF6D8", "FFDC85") if not g else ("burst", "FFF3B8", "FFE07A"))]
    if t < CUT[6]:
        g = t > AFT - .05; n = t > Y39 - .05
        if not g: P5.go((A5 - 1.55, -1.4, .2 * abs(math.sin(t * 12))), t, "hold", k=1.35, arm=1 if int(t * 8) % 2 else .5, ph=0); K5.put((A5 + 1.35, -1.0, 0), t, "", k=1.3, bob=0, sq=.05 * abs(math.sin(t * 12)))
        else: O5.go((A5 - 1.55, -1.4, 0), t, "shock" if n else "flat", k=1.35, arm=1 if n else .2, sq=bounce(t, Y39, .1)); B5.put((A5 + 1.35, -1.2, 0), t, "", k=1.15 * back(t, AFT, .3) if t > AFT else .01, arm=1)
        Y5[1 if g else 0].put((A5, -2.2, 5.4), 1.1 * back(t, AFT - .05 if g else CUT[5], .25), .04 * math.sin(t * 6))
        for i, p in enumerate(F5):
            v = (t - AFT + .2) / .6
            if 0 < v < 1: put(p, (A5 + (i - 3) * 1.0, -2.6, .8 + 1.3 * (i % 3) + v), 2.2 * math.sin(math.pi * v))
        return [shot(A5, 14.0, 2.8 + shake(t, Y39, .15), 3.8, FULL, ("speed", "BFE9FF", "FFFFFF", "8FD0F5") if not g else ("dots", "FFE3B0", "F0A95A"))]
    g = ease(t, UP - .15, .5); l = t > LATE - .05; h = .7 + 1.9 * g; K6.location = (A6, .2, h / 2); K6.scale = (1, 1, h); B6.put((A6, .1, h), t, "shock" if l else "", 1.1, arm=.2 + .8 * l); T6.put((A6 + 2.0, -.2, h + .6 + .2 * math.sin(t * 6)), t, "grin", .72, arm=1, rot=.08 * math.sin(t * 7)) if t > UP - .15 else None
    C6.put([(A6 + (i % 6 - 2.5) * 1.15 + .3 * (i // 6 % 2), -1.6 - .75 * (i // 6)) for i in range(18)], t, 1.15, .45 if l else .2, 9)
    return [shot(A6, 14.4, 2.9 + shake(t, UP, .15), 3.9, FULL, ("dots", "FFE9C7", "F5C78A") if t < UP - .15 else ("burst",))]
run(update)
