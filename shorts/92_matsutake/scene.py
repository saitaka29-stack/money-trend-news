"""松茸：1本だけ → 昔は250倍の大群 → 1941年と2024年 → 人が山を去る → 昔の薪集め → コンロと落ち葉 → 植木鉢では育たない → 値札が上がる → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_food import *
def old(i):
    """手ぬぐいとかごの人"""
    p = Emo(i); cyl(.56, .16, (0, .06, 1.78), M("FFFFFF"), p.b, .05); basket(p); return p
# 0
floor(0, "D9E8B8"); hills(0); M0 = Matsu(); T0 = Price("¥¥¥" if JA else "$$$", "FFD23F", .62); N0 = minimatsu(48)
# 1
A1 = 200; floor(A1, "D9E8B8"); hills(A1); M1 = Matsu(); N1 = minimatsu(60); Y1 = [Sign(s, .9, 3.0, 1.15, "FFFFFF", c) for s, c in (("1941", "2E7D46"), ("2024", "D8324A"))]; PF = [puff("FFFFFF") for _ in range(7)]
# 2
A2 = 400; floor(A2, "CFE2A6"); hills(A2); PN2 = [Pine(.95), Pine(1.1)]; M2 = Matsu(); P2 = Emo(3); G2 = Sign("下山" if JA else "BYE!", .6, 1.7, .9, "FFFFFF", "1A1420")
# 3
A3 = 600; floor(A3, "E8D9A0"); hills(A3, ("D8C27A", "C7AF66")); PN3 = [Pine(1.05, "7FA04C"), Pine(.95, "7FA04C")]; Q3 = [old(0), old(2)]; M3 = [Matsu() for _ in range(3)]; S3 = [stick() for _ in range(6)]
# 4
A4 = 800; floor(A4, "DCEBF5"); V4 = Stove(); W4 = Emo(5); B4 = 860; floor(B4, "C7A56A"); hills(B4, ("B98E4A", "A87C3E")); M4 = Matsu(); D4 = Mound(); L4 = leaves(30)
# 5
A5 = 1000; floor(A5, "E4F0FF"); T5 = Pot(); P5 = Shock(3, "2FA3A0"); M5 = Matsu(); X5 = mark(False); tb = box((6.2, 2.0, .25), (A5, -1.0, 1.0), M("B5713A"), None, .05); [box((.3, .3, .95), (A5 + q * 2.6, -1.0, .45), M("8A4B2A"), None, .03) for q in (-1, 1)]
# 6
A6 = 1200; floor(A6, "D9E8B8"); hills(A6, ("B7C48A", "A3B277")); M6 = Matsu(); T6 = Price("¥¥¥" if JA else "$$$", "FFD23F", .62); K6 = cyl(1.35, 1, (0, 0, 0), M("E0483C"), None, .03); C6 = [Shock(0), Shock(1), Shock(5)]; L6 = leaves(24)
ALL = [M0, T0, N0, M1, N1, Y1, PF, PN2, M2, P2, G2, PN3, Q3, M3, S3, V4, W4, M4, D4, L4, T5, P5, M5, X5, M6, T6, K6, C6, L6]
OLD = tm(0, 2.5, 1.2) if JA else tm(0, 1, 1.1); Y24 = tm(1, 2); FEW = tm(1, 3); OFF = tm(2, 1); PICK = tm(3, 1, .5); MTN = tm(4, 1); HATE = tm(4, 2); YET = tm(5, 2, .5); UP = tm(6, 1, .35); US = tm(6, 3, .62); LOOP = END - .3
events(old=OLD, y24=Y24, few=FEW, off=OFF, pick=PICK, mtn=MTN, hate=HATE, yet=YET, up=UP, us=US, loop=LOOP)
def spot(i, n, x0, w=6.6):
    """大群の並び方（奥の列ほど高い段）"""
    r = i // 8; j = i % 8; return x0 + (j - 3.5) * w / 8 + (.4 if r % 2 else 0), 2.4 - r * .55
def hook(t):
    g = t > OLD - .05; M0.put((-.65, -1.6, .25 * abs(math.sin(t * 7)) * (not g)), t, "shock" if g else "", 1.35, arm=1 if g else .2, sq=bounce(t, OLD, .12)); T0.put((1.85, -2.2, 0), t, "shock" if g else "grin", .82, rot=.05 * math.sin(t * 7), arm=1)
    for i, o in enumerate(N0):
        x, y = spot(i, 48, 0); a = OLD - .05 + .012 * i; r = i // 8
        if t > a: u = back(t, a, .3); o.location = (x, y, (5 - r) * .62 * u + .2 * abs(math.sin(t * 9 + i)) - .9 * (1 - u)); o.scale = (1.25,) * 3
    return [shot(0, 14.0 - .6 * ease(t, 0, OLD), 2.7 + shake(t, OLD, .2), 3.9, FULL, ("burst",) if not g else ("burst", "BFE88A", "8FCB5C"))]
def update(t):
    gone(*ALL); D4.put((0, 0, 0), 0)
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        b = t >= Y24 - .05; f = t >= FEW - .1
        for i, o in enumerate(N1):
            x, y = spot(i, 60, A1); r = i // 8; a = CUT[1] + .01 * i; u = cl((t - a) / .2)
            if not b: o.location = (x, y - .3, (7 - r) * .66 * u + .28 * abs(math.sin(t * 9 + i))); o.scale = (1.3,) * 3
            elif t < Y24 + .35: v = (t - Y24 + .05) / .4; o.location = (x, y - .3, (7 - r) * .66); o.scale = (1.3 * max(.01, 1 - v * 1.6),) * 3
        for i, p in enumerate(PF):
            v = (t - Y24) / .6
            if 0 < v < 1: put(p, (A1 + (i - 3) * 1.0, -1.5, 1.2 + 1.7 * (i % 3) + v), 2.0 * math.sin(math.pi * v))
        if f: M1.put((A1, -1.5, 0), t, "shock" if t < FEW + .6 else "sad", 1.1 * back(t, FEW - .1, .25), arm=.3)
        Y1[1 if b else 0].put((A1, -2.4, 5.35), 1.1 * back(t, Y24 - .05 if b else CUT[1], .25), .04 * math.sin(t * 6))
        return [shot(A1, 14.4, 2.8 + shake(t, CUT[1] + .2, .12), 3.9, FULL, ("burst", "BFE88A", "8FCB5C") if not b else ("gloom",))]
    if t < CUT[3]:
        g = t > OFF - .1; [put(p.o, (A2 + q * 2.6, 1.2, 0), (.95, 1.1)[i]) for i, (p, q) in enumerate(zip(PN2, (-1, 1)))]; M2.put((A2 - 1.15, -1.5, 0), t, "shock" if g and t < OFF + .5 else "sad" if g else "", 1.05, arm=.9 if g else .1)
        u = max(0, t - OFF); x = A2 + 1.1 + 1.7 * u; P2.go((x, -1.8, .15 * abs(math.sin(t * 12)) * g), t, "", k=1.15, arm=.2, rot=.06 * g, turn=.5 if g else 0); G2.put((x, -2.3, 3.35), 1.0 if g else .001, .06 * math.sin(t * 9))
        return [shot(A2, 14.2, 2.75, 3.8, FULL, ("dots", "DDF5FF", "9FD8F5") if not g else ("gloom",), m=(A2 - 1.15, -1.5, 3.2))]
    if t < CUT[4]:
        [put(p.o, (A3 + q * 2.75, 1.2, 0), (1.05, .95)[i]) for i, (p, q) in enumerate(zip(PN3, (-1, 1)))]; g = t > PICK - .1
        for i, p in enumerate(Q3): q = (-1, 1)[i]; s = abs(math.sin(t * 5 + i)); p.go((A3 + q * (1.75 + .15 * math.sin(t * 2)), -.9, 0), t, "", k=1.45, rot=.22 * q * -1 * s * (not g), arm=1 if g else .1, turn=-.5 * q)
        for i, m in enumerate(M3): m.put((A3 + (i - 1) * 1.75, -3.1 - .25 * (i == 1), .3 * abs(math.sin(t * 8 + i * 2)) * g), t, "", .5 + .06 * (i == 1), arm=1 if g else .2, ph=i)
        for i, k in enumerate(S3): u = ((t - CUT[3]) * 1.3 + i / 6) % 1; q = (-1, 1)[i % 2]; put(k, mix((A3 + q * .3, -1.3, .3), (A3 + q * 1.9, .1, 2.6), u)[0:2] + (.3 + 2.2 * u + 1.3 * math.sin(math.pi * u),), .9, t * 5 + i)
        return [shot(A3, 14.2, 2.75, 3.8, FULL, ("dots", "FFF0C4", "EBCB84") if not g else ("burst", "FFE9A8", "FFD05A"))]
    if t < CUT[5]:
        e = ease(t, MTN - .1, .25); u, d = split(e, 800); V4.put((A4 - .75, -1.2, 0), t, "", 1.1 - .1 * e, arm=.9); W4.go((A4 + 2.0, -.8, 0), t, "", k=1.2 - .1 * e, arm=1); r = [shot(A4, 14.0, 2.5 - .6 * e, 3.7, u, ("dots", "D8F1FF", "93D0F2"))]
        if e > .02:
            h = ease(t, MTN + .1, 1.6); M4.put((B4, -.2, 0), t, "shock" if t > HATE + .1 else "sad", 1.15, arm=1 if t > HATE else .2, rot=.05 * math.sin(t * 20) * (t > HATE)); D4.put((B4, -.9, -.05), 1.75 * h); leafrain(L4, B4, t, MTN - .6, 7.5, 7)
            r.append(shot(B4, 13.6, .95, 2.9, d, ("gloom", "D9B98A", "9A6B3A"), m=(B4, -.2, 3.1)))
        return r
    if t < CUT[6]:
        y = t > YET - .05; P5.go((A5 + 1.55, .9, .55), t, "shock" if y else "", k=1.3, arm=1 if y else .2, sq=bounce(t, YET, .12)); T5.put((A5 - 1.05, -1.2, 1.12), t, "sad" if y else "", 1.05, arm=.2); g = ease(t, CUT[5] + .1, .7)
        if not y: M5.put((A5 - 1.05, -1.15, 1.12 + 1.85 - 1.5 * (1 - g)), t, "", .55 * g + .01, arm=1)
        else: o, r = fly(t, YET, (A5 - 1.05, -1.15, 2.97), (-1.0, -1, 6.5), 11, 7); M5.put(o, t, "shock", .55, arm=1, rot=r); X5.put((A5 - 1.05, -1.9, 4.5), 1.1 * back(t, YET, .22), .06 * math.sin(t * 8))
        return [shot(A5, 14.0, 2.85 + shake(t, YET, .15), 3.9, FULL, ("dots",) if not y else ("burst", "C9D4FF", "9FB0F0"))]
    g = ease(t, UP - .1, US - UP); us = t > US - .05; h = .25 + 2.0 * g; K6.location = (A6, -.6, h / 2); K6.scale = (1, 1, h); M6.put((A6 - .1, -.6, h), t, "sad" if not us else "shock", .95, arm=.3 + .7 * us); T6.put((A6 + 1.75, -1.0, h + .3 + .15 * math.sin(t * 6)), t, "grin", .7, rot=.08 * math.sin(t * 7), arm=1)
    for i, p in enumerate(C6): u = back(t, US - .05 + .07 * i, .25) if t > US - .05 + .07 * i else 0; p.go((A6 + (-1.95, 0, 1.95)[i], -2.7, -2.6 * (1 - u) - .15), t, "shock", k=.95, arm=1, ph=i)
    if t > UP - .1: leafrain(L6, A6, t, UP - .8, 7.5, 9)
    return [shot(A6, 14.6, 2.9 + shake(t, US, .12), 3.9, FULL, ("dots", "FBE6C4", "E8BE84") if not us else ("burst",), c=(A6, -2.7, 2.2))]
run(update)
