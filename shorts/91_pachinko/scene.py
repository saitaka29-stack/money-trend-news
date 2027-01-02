"""パチンコ屋：ガラガラの店 → 眠る台が並ぶ → 店が次々消える → 18軒が6.5軒に → 3軒のうち2軒 → おばけは見えない → 成功者の後ろに大勢"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_road import *
WC = [("FFD9E6", "E0487A"), ("D9E8FF", "3A6BE0"), ("FFF0C2", "E88A1A"), ("DDF5E0", "2E9E6B")]
def hall(i=0, sign="パチンコ", size=.68): w, a = WC[i % 4]; return Shop(w, a, sign, "FF3D7F" if i % 2 == 0 else "3A4BD8", "FFFFFF", size)
def bulbs(s):
    r = []
    for i in range(7):
        for z in (4.28, 3.02): r.append(ball(.1, (-1.5 + .5 * i, -.72, z), M("FFF3A0"), s.b, seg=10))
    return r
# 0
floor(0, "D5DAF0"); S0 = hall(0); U0 = bulbs(S0); P0 = Emo(1); LF = [ball(.16, HIDE, M("D98A3D"), None, (1.5, .5, .8), 12) for _ in range(5)]
# 1
A1 = 200; floor(A1, "B8446A"); box((18, .3, 12), (A1, 3.2, 4), M("F4C6D6"), None, 0); M1 = [Machine(CC[i % 6]) for i in range(8)]; P1 = Emo(1); B1 = 260; floor(B1, "FFE9B8"); S1 = hall(1); CL_ = [cloud() for _ in (0, 1)]
# 2
A2 = 400; floor(A2, "8E9BC9"); S2 = [hall(i) for i in range(6)]; PF = [puff("FFFFFF") for _ in range(6)]
# 3
A3 = 600; box((26, 26, .3), (A3, 4, -.15), M("FFF0C9"), None, 0); S3 = [hall(i, None) for i in range(18)]; Q3 = [puff("FFFFFF") for _ in range(12)]
# 4
A4 = 800; floor(A4, "D5E0FF"); S4 = [hall(i, None) for i in range(3)]; G4 = [Ghost(), Ghost()]
# 5
A5 = 1000; floor(A5, "4B5488"); G5 = [Ghost() for _ in range(4)]; B5 = 1060; floor(B5, "FFE9B8"); S5 = hall(0); P5 = Shock(4)
# 6
A6 = 1200; box((26, 30, .3), (A6, 8, -.15), M("D5DAF0"), None, 0); PD = cyl(1.3, 1.0, (A6, -1.2, .5), M("FFD23F"), None, .06); P6 = Emo(3); crown(P6.b, (0, .05, 2.05), .9); R6 = Rain(10); K6 = [Person(i) for i in range(6)]; C6 = Crowd(48)
def off(): gone(S0, P0, LF, M1, P1, S1, CL_, S2, PF, S3, Q3, S4, G4, G5, S5, P5, P6, R6, K6); C6.put([], 0)
AGO = tm(3, 1); NOW = tm(3, 2); LEFT = tm(3, 3); EVER = tm(1, 1); BUT = tm(2, 1); THREE = tm(4, .1); GONE = tm(4, 1.15); SEE = tm(5, 1); WIN = CUT[6] + .15; REAL = tm(6, 1); LOOP = END - .3
events(ago=AGO, now=NOW, left=LEFT, ever=EVER, but=BUT, three=THREE, gone=GONE, see=SEE, win=WIN, real=REAL, loop=LOOP)
def blow(t, a): u = (t - a) / .35; return 0 if u >= 1 else 1 if u <= 0 else 1 - u
def smoke(o, p, t, a, k=1): u = (t - a) / .5; put(o, p if 0 < u < 1 else HIDE, k * (.5 + 1.3 * u) * (1 - max(0, u) ** 3) if 0 < u < 1 else .001)
def hook(t):
    S0.put((.35, .6, 0), t, "sad" if t > tm(0, 1) + .2 else "", 1.45, sq=.03 * abs(math.sin(t * 6)))
    for i, o in enumerate(U0): o.hide_render = (i + int(t * 8)) % 3 == 0
    P0.go((-2.15, -3.0, 0), t, "flat", k=.72)
    for i, o in enumerate(LF): u = (t * .5 + i / 5) % 1; o.location = (-4 + 8 * u, -3.2 - .3 * (i % 3), .3 + .5 * abs(math.sin(t * 6 + i * 2))); o.rotation_euler = (0, t * 9 + i, 0)
    return [shot(0, 14.3 - .6 * ease(t, 0, CUT[1]), 2.55, 3.9, FULL, ("burst",), p=(-2.15, -3.0, 1.8))]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        e = ease(t, EVER - .1, .22); u, d = split(e, 940)
        for i, m in enumerate(M1): r_, c = divmod(i, 4); m.put((A1 - 2.55 + 1.7 * c, 1.6 - .1 * r_, 3.15 * (1 - r_) ), t, "sad" if i != 6 else "", .88, ph=i * .6)
        P1.go((A1 + .85, -1.2, 0), t, "flat", k=.85, turn=0); r = [shot(A1, 14.0, 3.0 - .1 * e, 3.6, u, ("dots", "FFE3EA", "FFB9CC"))]
        if e > .02:
            S1.put((B1, .4, 0), t, "grin", .9, sq=.05 * abs(math.sin(t * 8))); [c.__setattr__("location", (B1 + q * 2.9 + .3 * math.sin(t), 2, 4.6)) for q, c in zip((-1, 1), CL_)]; r.append(shot(B1, 14.4, 1.05, 3.4, d, ("burst",)))
        return r
    if t < CUT[3]:
        for i, s in enumerate(S2):
            r_, c = divmod(i, 2); x, y, z = A2 - 1.65 + 3.3 * c, 2.4 - 1.6 * r_, 4.9 - 2.35 * r_; a = BUT - .25 + .24 * (i * 5 % 6); k = blow(t, a) if i != 3 else 1; w = t > a - .25
            s.put((x, y, z) if k > 0 else HIDE, t, "shock" if w and i != 3 else "", .62 * max(.05, k), sq=-.3 * (1 - k), rot=.1 * math.sin(t * 40) * w * (i != 3))
            if i != 3: smoke(PF[i], (x, y - 1.6, z + 1.1), t, a + .12, 1.9)
        return [shot(A2, 14.2, 3.2 + shake(t, BUT, .1), 3.6, FULL, ("gloom",) if t < BUT else ("burst", "FFB3C7", "FF8FAE"))]
    if t < CUT[4]:
        n = 0; order = [7, 2, 11, 15, 4, 9, 0, 13, 17, 5, 10, 6]
        for i, s in enumerate(S3):
            r_, c = divmod(i, 3); a0 = CUT[3] + .1 + .075 * i; x, y, z = A3 - 2.1 + 2.1 * c, 1.5 - .5 * r_, 6.35 - 1.24 * r_; u = back(t, a0, .2) if t > a0 else 0; k = 1; m = ""
            if i in order: j = order.index(i); a = NOW + .1 + .1 * j; k = blow(t, a); m = "shock" if t > a - .25 else ""; smoke(Q3[j], (x, y - 1.2, z + .5), t, a + .1, 1.3)
            s.put((x, y, z) if k * u > 0 else HIDE, t, m, .385 * max(.02, k * u), sq=.04 * abs(math.sin(t * 8 + i)))
        return [shot(A3, 14.2, 3.75, 3.9, FULL, ("dots", "DDF5FF", "9FD8F5") if t < NOW else ("burst", "FFB3C7", "FF8FAE"))]
    if t < CUT[5]:
        for i, s in enumerate(S4):
            u = back(t, CUT[4] + .05 + .12 * i, .22) if t > CUT[4] + .05 + .12 * i else 0; a = GONE + .3 * (i // 2); k = blow(t, a) if i != 1 else 1; x = A4 - 2.25 + 2.25 * i
            s.put((x, .3 if i != 1 else -.3, 0) if k * u > 0 else HIDE, t, ("shock" if t > a - .2 else "") if i != 1 else ("sad" if t > GONE else ""), .6 * max(.02, k * u) * (1.12 if i == 1 and t > GONE + .5 else 1))
            if i != 1 and t > a + .1: q = t - a - .1; G4[i // 2].put((x + .15 * math.sin(t * 4 + i), 0, .5 + 2.3 * (1 - math.exp(-q * 1.4))), t, "sad", .8 * back(t, a + .1, .3), arm=.6)
        return [shot(A4, 14.4, 2.5, 3.5, FULL, ("dots", "D5E6FF", "9CC3F7") if t < GONE else ("gloom",), **{f"g{i // 2}": (A4 - 2.25 + 2.25 * i + .15 * math.sin(t * 4 + i), -.7, .5 + 2.3 * (1 - math.exp(-(t - GONE - .3 * (i // 2) - .1) * 1.4)) + .8 * 1.17) for i in (0, 2) if t > GONE + .3 * (i // 2) + .4})]
    if t < CUT[6]:
        e = ease(t, SEE - .1, .22); u, d = split(e, 900)
        for i, g in enumerate(G5): g.put((A5 - 2.3 + 1.55 * i + .2 * math.sin(t * 2 + i), .4 * (i % 2), 1.0 + 1.6 * (i % 2) + .3 * math.sin(t * 3 + i)), t, "sad", .78, arm=1, ph=i)
        r = [shot(A5, 14.2, 2.9 - .1 * e, 3.3, u, ("gloom",), **{f"g{i}": (A5 - 2.3 + 1.55 * i + .2 * math.sin(t * 2 + i), .4 * (i % 2) - .7, 1.0 + 1.6 * (i % 2) + .3 * math.sin(t * 3 + i) + .78 * 1.17) for i in range(4)})]
        if e > .02: S5.put((B5 + 1.3, .6, 0), t, "grin", .95, sq=.05 * abs(math.sin(t * 8))); P5.go((B5 - 2.1, -1.5, 0), t, "", k=1.05, arm=1); r.append(shot(B5, 14.4, 1.25, 3.4, d, ("burst",), p=(B5 - 2.1, -1.5, 3.0)))
        return r
    z = ease(t, REAL - .15, .6); PD.location = (A6, -1.2, .5); P6.go((A6, -1.2, 1.0), t, "laugh", k=1.15, arm=1); R6.fall(A6, t + 3, 0, 8)
    if t > REAL - .2:
        pos = [(A6 - 6.3 + 1.8 * (i % 8) + .9 * (i // 8 % 2), 1.6 + 2.2 * (i // 8)) for i in range(48)]; C6.put(pos, t, 1.5, .05, 2)
        for i, p in enumerate(K6): p.put((A6 + (-3.5, -2.45, -3.0, 2.45, 3.5, 3.0)[i], (-.9, -2.2, -3.6, -2.2, -.9, -3.6)[i], 0), t, i, sad=True, k=.85)
    return [dict(cam=((A6, 0, 2.9 - 1.0 * z), (A6, -12.6 - 2.2 * z, 3.6 + 6.0 * z)), poly=FULL, bg=("burst",) if t < REAL else ("gloom",), anc={"p": (A6, -1.2, 3.9)})]
run(update)
