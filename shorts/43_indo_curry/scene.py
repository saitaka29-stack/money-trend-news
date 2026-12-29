"""インドカレー屋：ガラガラの店 → 前の店の厨房を引き継ぐ → 工事の重りが飛ぶ → 家族 → そっくりメニュー → 潰れる店と浮く店 → 重りが全部外れて浮上"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_shop import *

# ---------- 0 ガラガラの店 ----------
floor(0, "FFE7C2"); S0 = Shop(); N0 = Naan(); CH = [(chair(-2.3, -1.5), table(-2.3, -2.3, .85, .5)), (chair(2.35, -1.5), table(2.35, -2.3, .85, .5))]
# ---------- 1 看板が裏返る／厨房 ----------
A1 = 200; floor(A1, "E9E2D2"); FL = Flip("ラーメン", "カレー", .74, 3.2, 1.05, "C2261C", "FFD23F", "FFFFFF", "C2261C"); S1 = Shop("F3E3C8", "D8324A", FL)
B1 = 260; floor(B1, "DCEBF5"); box((9, .3, 8), (B1, 2.2, 3.5), M("F4FAFF"), bevel=0); KT = empty((B1 + .6, .4, 0)); box((3.4, 1.7, 1.75), (0, 0, .9), M("AEB9CC"), KT, .1); box((3.5, 1.8, .14), (0, 0, 1.82), M("5B6780"), KT, .03); KF = SFace(KT, 0, -.88, 1.0, 1.9)
POT = empty((0, 0, 1.9), KT); cyl(.75, .8, (-.75, 0, .4), M("FF7A1A"), POT, .06); cyl(.68, .05, (-.75, 0, .81), M("C9781E"), POT, 0); cyl(.55, .55, (.9, 0, .28), M("8E99AB"), POT, .05); box((3.6, 1.4, .8), (0, .5, 4.6), M("8E99AB"), KT, .1)
CK = Shock(4); hat(CK)
# ---------- 2 工事の重り ----------
A2 = 400; floor(A2, "FFF0C9"); S2 = Shop(); W2 = Weight()
# ---------- 3 家族 ----------
A3 = 600; floor(A3, "FFE3EA"); S3 = Shop(); FA = [Shock(4), Shock(1), Shock(2)]; [hat(p) for p in FA]; W3 = Weight("7A3B5E"); PL = []
for i in range(3): e = empty(); cyl(.42, .07, (0, 0, 0), M("FFFFFF"), e); ball(.28, (0, 0, .05), M("D9822B"), e, (1, 1, .45), 18); PL.append(e)
# ---------- 4 そっくりメニュー ----------
A4 = 800; floor(A4, "E3F0FF"); TR = []
for i in range(3):
    e = empty(); box((1.9, .16, 2.5), (0, 0, 1.45), M("8A4B2A"), e, .08); box((1.66, .2, 2.24), (0, -.02, 1.45), M("FFF8E6"), e, .04)
    for x, c in ((-.42, "D9822B"), (.42, "4E9B47")): cyl(.33, .1, (x, -.16, 2.02), M("AEB9CC"), e, .02, (math.pi / 2, 0, 0), 24); cyl(.27, .13, (x, -.17, 2.02), M(c), e, .02, (math.pi / 2, 0, 0), 24)
    ball(.5, (0, -.14, 1.15), M("F2C26B"), e, (1.15, .2, .72), 24); f = SFace(e, 0, -.27, 1.18, .95); TR.append((e, f))
CO = Shock(2); hat(CO)
# ---------- 5 閉店する店／軽い店 ----------
A5 = 1000; floor(A5, "A9B2CF"); S5 = Shop("C9C4D8", "7C7796", "閉店", "3A3550", "FFFFFF", 1.0); B5 = 1060; floor(B5, "CDEFD9"); S6 = Shop(); CU = [Shock(0), Shock(3)]
BL = []
for i, c in enumerate(("FF5A5F", "3A86FF", "FFD23F", "2EC4B6", "FF7BAC")): e = empty(); ball(.55, (0, 0, 0), M(c), e, (1, 1, 1.2), 24); BL.append(e)
# ---------- 6 重りが外れて浮く ----------
A6 = 1200; floor(A6, "FFE7C2"); S7 = Shop(); WS = [Weight(c) for c in ("4A4660", "7A3B5E", "35566B")]; N6 = Naan(); RA = Rain(12)

gone(S1, S2, S3, S5, S6, S7, W2, W3, WS, FA, CK, CO, CU, PL, BL)
DROP = .3; Q0 = tm(0, 1); FLIP = tm(1, 1.0); KIT = tm(1, 1.5); K2 = tm(2, 1.0); K3 = tm(3, 2.0); C4 = tm(4, 1.0); L5 = tm(5, 1.0); L5b = tm(5, 2.0); K6 = [tm(6, 1.0), tm(6, 2.05), tm(6, 2.35)]; UP = tm(6, 2.6); LOOP = END - .3
events(drop=DROP, q0=Q0, flip=FLIP, kit=KIT, k2=K2, k3=K3, c4=C4, l5=L5, l5b=L5b, k6=K6, up=UP, loop=LOOP)

def hook(t):
    h = 2.8 * (1 - cl(t / DROP) ** 2); z = .75 * ease(t, Q0, .35); S0.put((0, 1.3, 0), t, "sad", 1.15, sq=bounce(t, DROP, .1))
    N0.put((0, -2.4, h), t, "shock" if DROP < t else "", 1.0, arm=1 if t < Q0 else .4 + .6 * abs(math.sin(t * 6)), sq=bounce(t, DROP, .3), rot=.06 * math.sin(t * 8))
    return [shot(0, 14.6 - 1.6 * z, 2.2 + shake(t, DROP, .16), 3.8, FULL, ("burst", "FFD27A", "FFB347"), n=(0, -2.4, 3.3), s=(0, 0, 5.4), e=(2.3, -2.3, 1.8))]
def update(t):
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else DROP * .97 * (1 - (END - t) / .3))
    if t < CUT[2]:
        e = ease(t, KIT - .05, .22); u, d = split(e, 960); fl = ease(t, FLIP - .1, .4); S1.put((A1, 0, 0), t, "sad" if fl < .5 else "", 1.12, sq=bounce(t, FLIP + .3, .14)); FL.put((0, -.6, 3.65), fl)
        r = [shot(A1, 13.2 - .8 * ease(t, CUT[1], 1.5), 2.2 + .5 * e, 3.4, u, ("gloom", "B9C3E6", "8B97C6") if fl < .5 else ("burst",), s=(A1, -.6, 4.9), k=(A1, -.6, 3.9))]
        if e > .02:
            j = abs(math.sin((t - KIT) * 7)); POT.scale = (1 + .05 * j, 1, 1 - .07 * j); KF.set(t, "grin"); CK.go((B1 - 2.0, -.7, 0), t, "", arm=1, k=1.15)
            r.append(shot(B1 - .15, 12.6, .75, 2.6, d, ("dots",), p=(B1 + .6, -.9, 2.7), c=(B1 - 2.1, -.7, 2.8)))
        return r
    if t < CUT[3]:
        p, a = fly(t, K2, (A2, -.3, 4.35), (6.5, 0, 9), 14, 5); up = ease(t, K2, .3); S2.put((A2, 0, .5 * abs(math.sin((t - K2) * 6)) * up), t, "sad" if t < K2 else "", 1.12, sq=(.22 + .02 * math.sin(t * 30)) * (1 - up) + bounce(t, K2, .16) * up)
        S2.s.o.location.z = 3.65; h = 5 * (1 - cl((t - CUT[2]) / .22) ** 2); W2.put((p[0], p[1], p[2] + h), t, "grin" if t < K2 else "shock", 1.0, a)
        return [shot(A2, 14.4, 2.75 + shake(t, CUT[2] + .22, .14), 3.8, FULL, ("dots", "FFE3A6", "FFC861") if t < K2 else ("burst",), w=(p[0], p[1] - .6, p[2] + .7), s=(A2, -1.3, 2.4))]
    if t < CUT[4]:
        up = ease(t, K3, .35); p, a = fly(t, K3, (A3 + 1.9, .2, 4.1), (6, 0, 8), 14, 6); S3.put((A3, 1.2, .75 * up + .1 * math.sin(t * 5) * up), t, "" if up > .3 else "sad" if t < tm(3, 1) else "", 1.12, rot=.05 * (1 - up)); W3.put((A3 + 1.7 + p[0] - A3 - 1.9, -.0, p[2]), t, "grin" if t < K3 else "shock", .72, a)
        for i, (f, q) in enumerate(zip(FA, PL)):
            e = back(t, tm(3, 1.0) + i * .16, .35); z = -4 + 4 * min(1.1, e); x = A3 + (i - 1) * 2.05; k = (1.15, 1.1, .85)[i]; f.go((x, -2.5, z), t, "", ph=i, arm=1, k=k); q.location = (x + .66 * k, -2.75, z + (2.05 + .1 * math.sin(t * 22 + 1)) * k)
        return [shot(A3, 14.9, 2.6, 3.9, FULL, ("burst", "FFC2D1", "FF9DB5"), w=(p[0], -.6, p[2] + .5), f=(A3, -2.5, 3.0))]
    if t < CUT[5]:
        for i, (o, f) in enumerate(TR):
            t0 = CUT[4] + .05 if i == 0 else C4 + .25 + .3 * (i - 1); e = back(t, t0, .3); o.location = (A4 + (0, -2.12, 2.12)[i], -.4, .55 + .07 * math.sin(t * 6 + i)); o.scale = (max(.001, e * 1.02),) * 3; o.rotation_euler = (0, .05 * math.sin(t * 5 + i), 0); f.set(t, "", i)
        CO.go((A4 - .1, -2.6, 0), t, "shock" if t < C4 else "", arm=0 if t < C4 else 1, k=.72)
        return [shot(A4, 15.2, 2.0, 3.6, FULL, ("dots", "BFE0FF", "7FBCF5") if t < C4 else ("burst", "A5DCFF", "7CC6F7"), a=(A4, -.5, 3.4), b=(A4 - 2.1, -.5, 3.4), c=(A4 + 2.1, -.5, 3.4))]
    if t < CUT[6]:
        if t < L5 - .05:
            g = ease(t, CUT[5] + .7, .9); S5.put((A5, 0, 0), t, "sad", 1.15, sq=.16 * g, rot=.09 * g + .012 * math.sin(t * 40) * g); return [shot(A5, 13.6, 2.3, 3.5, FULL, ("gloom",), s=(A5, -1.3, 3.0))]
        z = .9 + .16 * math.sin(t * 3.2); S6.put((B5, .5, z), t, "", .98, rot=.03 * math.sin(t * 2.4))
        for i, b in enumerate(BL): b.location = (B5 - 2.0 + i * 1.0, .9, z + 5.1 + .35 * (i % 2) + .1 * math.sin(t * 4 + i))
        for i, c in enumerate(CU): e = back(t, L5b + .25 * i, .35); c.go((B5 + (-1.75, 1.75)[i], -2.5, -4 + 4 * min(1.1, e)), t, "", ph=i, arm=1, k=1.0)
        return [shot(B5, 14.8, 2.75, 3.9, FULL, ("dots", "D5F7FF", "8FDDF0"), s=(B5, -1, z + 3.6), c=(B5, -2.5, 2.7))]
    up = ease(t, UP - .1, .5); n = sum(t > k for k in K6); S7.put((A6, .9, 1.5 * up + .12 * math.sin(t * 5) * up), t, "sad" if n < 2 else "", 1.12, sq=.16 * (1 - n / 3) + bounce(t, K6[-1], .1)); an = {}
    for i, (w, k) in enumerate(zip(WS, K6)):
        x = A6 + (-1.35, 1.35, 0)[i]; p, a = fly(t, k, (x, -.5, (3.0, 3.0, 4.35)[i]), ((-6, 6.5, 1.5)[i], -1, (7, 7, 13)[i]), 14, (-6, 6, 3)[i]); w.put(p, t, "grin" if t < k else "shock", .74, a); an[f"w{i}"] = (p[0], p[1] - .5, p[2] + .5)
    N6.put((A6 - 1.9, -2.5, .5 * abs(math.sin(t * 6)) * up), t, "" if n else "shock", .72, arm=1 if up > .3 else .2); RA.fall(A6, t, UP, 9, 1.0) if t > UP else RA.off()
    return [shot(A6, 14.6, 2.75, 3.9, FULL, ("burst",) if up > .2 else ("dots", "FFE3A6", "FFC861"), s=(A6, -1, 4), **an)]
run(update)
