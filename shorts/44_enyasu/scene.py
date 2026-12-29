"""円安はなぜ：円が坂をころがり落ちる → 荷物をしょって引っ越し → 銀行の金利くらべ → 育つ木に人が集まる → 両替機 → 円が縮み輸入品が高くなる → お金の木とさびしい日本 → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_money import *
floor(0, "BFD0F2"); HILL = [(-2.5, 5.3), (-1.2, 3.8), (-.6, 4.5), (.8, 2.5), (1.3, 3.1), (2.35, 1.5)]
for i, (a, b) in enumerate(zip(HILL, HILL[1:])): L_ = math.dist(a, b); o = box((L_ + .34, .7, .42), ((a[0] + b[0]) / 2, 1.0, (a[1] + b[1]) / 2 - .2), M("FF3B3B"), None, .1); o.rotation_euler = (0, -math.atan2(b[1] - a[1], b[0] - a[0]), 0)
AR = prism([(0, -.9), (-.85, .45), (.85, .45)], .7, (2.5, 1.0, 1.1), M("FF3B3B"), None, .06); AR.rotation_euler = (0, -.55, 0); Y0 = yen(); ME = Shock(1)
wall(200, "A8E0A0", None); H = empty((200, 2.4, 0)); box((3.2, 1.8, 2.3), (-2.0, 0, 1.15), M("FFF6E0"), H, .05); prism([(-2.05, 0), (2.05, 0), (0, 1.5)], 2.2, (-2.0, 0, 2.3), M("3A6FD8"), H, .06); box((.8, .1, 1.4), (-2.0, -.92, .7), M("9A6236"), H, .03); FM = SFace(H, -2.0, -1.15, 2.95, 1.2); MOV = [yen(True) for _ in range(4)]; SUIT = []
wall(400, "D6E8FF"); BJ, BU = Bank("FFFFFF", "FF6B6B"), Bank("FFFFFF", "3A6FD8"); G1, G2 = [[cyl(.62, .24, (x, -1.6, .13 + .26 * i), M("FFD23F" if i % 2 else "FFB400"), None, .04) for i in range(n)] for x, n in ((398.75, 3), (402.75, 8))]
wall(600, "BFE3A8"); T1, T2 = Tree(2), Tree(9); GO = [Shock(i) for i in (0, 2, 4)] + [yen(), yen()]
wall(800, "E9DCFF"); MC = empty((800, .8, 0)); box((3.0, 2.0, 4.3), (0, 0, 2.2), M("8338EC"), MC, .18); box((2.3, .3, 1.3), (0, -.95, 3.1), M("DFF4FF"), MC, .08); FMC = SFace(MC, 0, -1.15, 3.15, 1.7); [box((.35, .5, 1.2), (q * 1.5, -.6, 1.5), M("FFD23F"), MC, .08) for q in (-1, 1)]; Y4 = [yen() for _ in range(3)]; D4 = [dollar() for _ in range(3)]
wall(1000, "8E9BC9"); Y5 = yen(); wall(1200, "FFE0A8"); SH = Shock(4)
def goods():
    b = empty(); ball(.8, (0, 0, .6), M("E9A94F"), b, (1.25, .8, .8)); [box((.12, .9, .1), (q * .4, -.1, 1.17), M("C97F2E"), b, .03) for q in (-1, 0, 1)]
    c = empty(); cyl(.75, 1.7, (0, 0, .85), M("3A4260"), c, .06); [cyl(.8, .12, (0, 0, z), M("FF7A00"), c, .02) for z in (.3, 1.4)]; ball(.26, (0, -.72, .75), M("FFD23F"), c, (1, .4, 1)); cone(.24, .01, .4, (0, -.72, 1.05), M("FFD23F"), c, 16, 0)
    d = empty(); cyl(.62, 1.4, (0, 0, .7), M("FFFFFF"), d, .06); cyl(.68, .18, (0, 0, 1.45), M("6B4226"), d, .04); cyl(.65, .5, (0, 0, .7), M("C98B4E"), d, .02); return [b, c, d]
GD = goods(); GF = [SFace(GD[0], 0, -.68, .72, 1.0), SFace(GD[2], 0, -.68, .75, .9)]; UP = [prism([(0, .8), (.6, .1), (.27, .1), (.27, -.7), (-.27, -.7), (-.27, .1), (-.6, .1)], .3, HIDE, M("FF3B3B"), None, .04) for _ in range(3)]
wall(1400, "BFE3A8"); TB = Tree(9); CO = [yen(), dollar(), yen(), dollar()]; RN = Rain(14); wall(1600, "8E9BC9"); LON = Shock(1); TS = Tree(1)
FALL = .2; MOVE = tm(1, 1.0, .5); JP = tm(2, 1.0, .5); US = tm(2, 3.0, 1.0); GRO = tm(3, 1.0, .5); COL = tm(3, 2.0, 1.0); SEL = tm(4, 1.0, 1.0); BUYD = tm(4, 2.0, 1.55); CHE = tm(5, .3, .5); IMP = tm(5, 1.0, 1.0); PRI = tm(5, 2.0, 1.6); TR = tm(6, 1.0, .4); MV = tm(6, 2.0, .7); DROP = END - .3
events(fall=FALL, move=MOVE, jp=JP, us=US, gro=GRO, col=COL, sel=SEL, buyd=BUYD, che=CHE, imp=IMP, pri=PRI, tr=TR, mv=MV, drop=DROP)
ALL = [Y0, ME, MOV, BJ, BU, T1, T2, GO, Y4, D4, Y5, SH, GD, UP, TB, CO, RN, LON, TS]
def hook(t):
    d = t >= DROP; q = 0 if d or t < FALL else (t - FALL); n = length(HILL); s = .35 + min(n - .5, q * n / max(1.2, CUT[1] - FALL - .55)); x, z = along(HILL, s); end = s >= n - .55
    Y0.put((x, -.1, z + .0 + (0 if q == 0 else .5 * abs(math.sin(q * 9)))), t, "shock" if q else "", .8, arm=1 if q else 0, rot=0 if not q else (.35 + .3 * math.sin(q * 14)), run=1 if q else 0)
    ME.go((-2.0, -1.8, 0), t, "shock" if q > .3 else "", k=1.15, arm=1 if q > .3 else 0); return [shot(0, 14.2, 3.3 + (0 if d else shake(t, FALL, .14)), 4.0, bg=("burst", "8FB6FF", "5F8DF0"), y=(x, 0, z + 2.6), m=(-2.1, -1.8, 3.0))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        g = t > MOVE; FM.set(t, "shock" if g else "sad"); u = t - CUT[1]
        for i, m in enumerate(MOV): x = 197.6 + 2.6 * u - 2.0 * i; m.put((x if x > 197.6 else 0, -.9 - .5 * (i % 2), 0 if x > 197.6 else -60), t, "", 1.05, run=1, rot=.08, ph=i, turn=.25)
        return [shot(200, 13.6, 2.7 + shake(t, MOVE, .12), 3.6, bg=("speed",) if g else ("dots",), hs=(198.0, 1, 5.0))]
    if t < CUT[3]:
        a, b = t > JP, t > US; BJ.put((398.0, .4, 0), t, "sad" if b else "", .85); e = back(t, US, .3) if b else 0; BU.put((401.1, .8, 0), t, "", .85 + .4 * e, sq=bounce(t, US, .2))
        for G_, n0, t0 in ((G1, 3, JP), (G2, 8, US)):
            for i, o in enumerate(G_): v = (t - t0 - .07 * i) / .18; o.location.z = (.13 + .26 * i + max(0, 1 - v) * 3) if v > 0 else -60
        return [shot(400, 13.8, 2.9 + shake(t, US, .15), 4.2, bg=("dots",) if not b else ("burst",), j=(398.0, 0, 4.0), u=(401.1, 0, 4.1 + 1.4 * e))]
    if t < CUT[4]:
        e = ease(t, GRO - .7, .8); T1.put((597.75, .6, 0), t, .5, 1.05); T2.put((601.4, .8, 0), t, .4 + .7 * e, 1.1)
        r = ease(t, COL - .25, .7)
        for i, p in enumerate(GO):
            x = 598.9 + .5 * i + (1.5 + .05 * i) * r; k = (x, -1.6 - .45 * (i % 2), 0)
            if i < 3: p.go(k, t, "laugh" if r > .9 else "", k=.8, arm=1 if r > .3 else 0, ph=i, rot=.1 * (0 < r < 1))
            else: p.put(k, t, "", .62, arm=1 if r > .3 else 0, run=1 if 0 < r < 1 else 0, ph=i)
        return [shot(600, 13.8, 2.8, 4.0, bg=("dots",) if t < COL else ("burst", "D9FFB0", "9BE06A"), a=(597.9, 0, 3.6), b=(601.4, 0, 6.3))]
    if t < CUT[5]:
        FMC.set(t, "" if t < BUYD else "grin"); MC.scale = (1 + .02 * math.sin(t * 30), 1, 1 - .03 * math.sin(t * 30))
        for i in range(3):
            v = (t - SEL + .25 - .45 * i) / .6
            if v < 1: Y4[i].put((797.7 + 1.3 * max(0, v) - 1.5 * i * (v < 0), -1.2 + 1.3 * max(0, v), 0 + 1.6 * math.sin(math.pi * max(0, v))), t, "sad", .85 * (1 - .75 * max(0, v)), run=1, ph=i)
            v = (t - BUYD - .3 * i) / .5
            if v > 0: D4[i].put((801.2 + (1.1 - .5 * i) * min(1, v), -1.3 - .65 * i, 1.7 * math.sin(math.pi * min(1, v)) + 0), t, "", .4 + .5 * min(1, v), arm=1, ph=i)
        return [shot(800, 13.6, 2.7 + shake(t, BUYD, .14), 3.8, bg=("dots", "E9DCFF", "C3A4F5") if t < BUYD else ("burst", "BFFFD6", "7FE3A6"), l=(797.7, -1, 3.0), r=(802.2, -1, 3.0), m=(800, -.6, 4.9))]
    if t < CUT[6]:
        e = ease(t, IMP - .1, .22); u, p = split(e, 900); k = 1.55 - .85 * ease(t, CHE - .1, .5); Y5.put((1000, 0, 1.0 if e else .3), t, "sad", k, sq=.03 * math.sin(t * 22)); o = [shot(1000, 12.6, 2.9 - .6 * e, 3.4, poly=u if e > 0 else FULL, bg=("gloom",), y=(1000, 0, 3.4))]
        if e > 0:
            g = t > PRI
            for i, x in enumerate((-2.1, 0, 2.1)): GD[i].location = (1200 + x, -.2, 2.0 + (0 if not g else .25 * abs(math.sin(t * 10 + i)))); GD[i].scale = (1.05 + (.16 if g else 0),) * 3
            for f in GF: f.set(t, "" if not g else "grin")
            if g:
                for i, a in enumerate(UP): a.location = (1200 + (-2.1, 0, 2.1)[i], .5, 4.55 + .25 * math.sin(t * 9 + i)); a.scale = (1.0 * max(.01, back(t, PRI + .08 * i, .2)),) * 3
            o.append(shot(1200, 13.0, 2.4 + shake(t, PRI, .15), 4.0, poly=p, bg=("dots", "FFF1C9", "FFD98A") if not g else ("burst",), s=(1200, 0, 3.6)))
        return o
    TB.put((1400, .8, 0), t, .5 + .7 * ease(t, TR - .5, .8), 1.05)
    for i, c in enumerate(CO): v = ease(t, MV - .5 + .1 * i, .5); s = -1 if i < 2 else 1; c.put((1400 + s * ((4.6 if i in (0, 3) else 5.8) - (2.4 if i in (0, 3) else 4.6) * v), -1.4 - .5 * (i in (1, 2)), 0), t, "", .85, arm=1 if v > .9 else 0, run=1 if 0 < v < 1 else 0, ph=i)
    if t > MV: RN.fall(1400, t, MV - .1)
    return [shot(1400, 13.8, 2.9 + shake(t, MV, .1), 4.0, bg=("burst", "D9FFB0", "9BE06A") if t > TR else ("dots",))]
if __name__ == "__main__": run(update)
