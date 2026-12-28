"""噴水のコイン。水の中 → 噴水の掃除 → 数字 → 慈善団体 → 食べ物 → みんなの小さなお金 → 水の中"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from world import *
P = dict(q=.62, n0=.45, n1=.86, sec=.47, back=.53) if EN else dict(q=.45, n0=.28, n1=.58, sec=.43, back=.43)
XA, XB, XC, XD, XE, XF = range(0, 360, 60)
AQ, AQ2, WAT = mat("3DB7D8", .5, coat=.3), mat("2A9CC4", .5), mat("6FD8F2", .15, coat=1, emit=.25)
# ---------- A: 水の中 ----------
RA = empty(); box((40, 24, .3), (0, 4, -.15), AQ, RA, 0); box((40, .3, 14), (0, 5.5, 6), AQ, RA, 0)
for i in range(-6, 7): box((.05, 24, .02), (i * 1.1, 4, .005), AQ2, RA, 0); box((.05, .02, 14), (i * 1.1, 5.33, 6), AQ2, RA, 0)
for j in range(12): box((30, .05, .02), (0, j * 1.1 - 6, .005), AQ2, RA, 0); box((30, .02, .05), (0, 5.33, j * 1.1), AQ2, RA, 0)
box((40, 30, .1), (0, 4, 6.6), mat("C9F6FF", .3, emit=.9), RA, 0)
for i in range(70):
    c = scoin(RA); a = random.uniform(0, 6.28); q = random.uniform(1.0, 3.6); c.location = (q * math.cos(a), .4 + q * .9 * math.sin(a), .06 + random.uniform(0, .05)); c.rotation_euler = (random.uniform(-.25, .25), random.uniform(-.25, .25), 0); c.scale = (random.uniform(.8, 1.1),) * 3
FR = [((-1.45, .5, .56), .5, .25), ((1.4, .75, .6), .54, -.25), ((-.75, 1.9, .58), .5, .1), ((.8, 2.2, .55), .48, -.1), ((-1.75, -1.35, .42), .38, .3), ((1.7, -1.2, .4), .36, -.3)]
FC = [coin(r, RA) for _, r, _ in FR]; HERO, HF = coin(.72, RA)
QS = [text("?", .62, HIDE, mat("FFE03A", .4, emit=.8), RA) for _ in range(5)]
BUB = [ball(random.uniform(.05, .15), HIDE, mat("E8FBFF", .1, coat=1, emit=.4), RA, seg=14) for _ in range(26)]; BP = [(random.uniform(-2.4, 2.4), random.uniform(-1.5, 3.5), random.random(), random.choice((1, 2, 3))) for _ in BUB]
RIP = [torus(1, .035, HIDE, mat("FFFFFF", .3, emit=1), RA) for _ in range(3)]
# ---------- B: 噴水 ----------
RB = room(XB, "F0D9B5", "8CCBFF", 14, "F7E8CC", .2); STO, STO2 = mat("EDE6DA", .6), mat("D8CDBB", .6)
FN = empty((0, 1.9, 0), RB); cyl(2.45, .75, (0, 0, .375), STO, FN, .08, v=48); cyl(2.55, .16, (0, 0, .78), STO2, FN, .05, v=48); cyl(2.15, .06, (0, 0, .85), WAT, FN, .01, v=48)
cyl(.32, 2.0, (0, 0, 1.5), STO2, FN, .05); ball(.95, (0, 0, 2.3), STO, FN, (1, 1, .32), 32); cyl(.78, .06, (0, 0, 2.52), WAT, FN, .01); cyl(.16, .8, (0, 0, 2.8), STO2, FN, .04); ball(.26, (0, 0, 3.25), STO, FN)
FNF = Face(FN, 0, -2.5, .42, 1.25)
JET = [ball(.085, HIDE, WAT, FN, seg=10) for _ in range(100)]
SUNK = [scoin(FN) for _ in range(30)]; SP = [(random.uniform(.6, 1.95), math.pi * random.uniform(1.02, 1.98)) for _ in SUNK]
HP = [(.75, .1, .95), (.6, -.5, 1.7), (.1, -1.0, 2.05), (-.6, -1.35, 2.1), (-1.2, -1.45, 1.8), (-1.45, -1.5, 1.35)]
def curve(k): k = cl(k) * (len(HP) - 1); i = min(int(k), len(HP) - 2); f = k - i; g = lambda j: HP[max(0, min(len(HP) - 1, j))]; return tuple(.5 * (2 * b + (c - a) * f + (2 * a - 5 * b + 4 * c - d) * f * f + (3 * b - a - 3 * c + d) * f ** 3) for a, b, c, d in zip(g(i - 1), g(i), g(i + 1), g(i + 2)))
HOSE = mat("FF7F11", .4, coat=.3); line([curve(i / 30) for i in range(31)], .13, HOSE, RB); BLG = [ball(.24, HIDE, HOSE, RB, seg=16) for _ in range(5)]
BK = empty((-1.5, -1.5, 0), RB); cone(.52, .68, .95, (0, 0, .5), mat("3F9BFF", .4, coat=.3), BK); torus(.68, .06, (0, 0, .97), PAPER, BK); BCO = [scoin(BK) for _ in range(26)]
WK, WKF = person("2EA86B", parent=RB); cyl(.44, .13, (0, .04, 1.6), mat("FFB400", .4), WK, .05); cyl(.6, .05, (0, -.12, 1.55), mat("FFB400", .4), WK, .02)
# ---------- C: 数字 ----------
RC = room(XC, "BFD9FF", "93BDF5", 11); STK = []
for j, n in enumerate((6, 9, 15, 11, 8)):
    for i in range(n): STK.append((dup(scoin(RC), RC), ((j - 2) * .98, .25 * abs(j - 2) * -1, .1 + i * .185), (i + .35 * j) / 16))
for o, *_ in STK: o.scale = (1.8,) * 3
TOP, TOPF = coin(.55, RC)
# ---------- D: 慈善団体 ----------
RD = room(XD, "F6B8A6", "FFD9B8", 12, "FFD5C6"); HS, HSF = house(RD, "FFF6E6", "FF7F8F", None, 1.8)
HEART = [(.0, -.62)] + [(.055 * 16 * math.sin(a) ** 3 * .8, .055 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * .8) for a in [math.pi - i * 2 * math.pi / 40 for i in range(1, 40)]]
HT = prism(HEART, .35, (0, -.6, 3.75), mat("FF3D5F", .35, coat=.6, emit=.1), HS, .08); V1, V1F = person("FF7F11", "2B2B2B", RD); V2, V2F = person("27B36A", "C98A4B", RD)
GO = [coin(.42, RD) for _ in range(4)]
# ---------- E: 食べ物 ----------
RE_ = room(XE, "CDEBC5", "A8DDB0", 10); box((4.6, 1.2, 1.1), (0, 0, .55), WOOD, RE_, .08); box((4.9, 1.4, .14), (0, 0, 1.15), mat("D99A62", .5), RE_, .05)
for q in (-2.3, 2.3): cyl(.07, 3.2, (q, 1.75, 2.4), PAPER, RE_)
for i in range(9): box((.56, 1.3, .12), ((i - 4) * .55, 1.75, 4.1), mat("27B36A", .4, coat=.3) if i % 2 == 0 else PAPER, RE_, .05).rotation_euler = (.35, 0, 0)
def bread(): r = empty(parent=RE_); m = mat("E0A050", .6); box((.95, .6, .5), (0, 0, .28), m, r, .14); [ball(.3, (q * .28, 0, .55), m, r, (1, 1, .8)) for q in (-1, 0, 1)]; return r, Face(r, 0, -.32, .34, .8)
def milk(): r = empty(parent=RE_); b = mat("3A86FF", .35, coat=.4); box((.62, .55, .8), (0, 0, .4), PAPER, r, .05); box((.635, .565, .2), (0, 0, .12), b, r, .04); prism([(-.31, 0), (.31, 0), (.08, .28), (-.08, .28)], .55, (0, 0, .8), b, r, .03); return r, Face(r, 0, -.29, .55, .8)
def apple(): r = empty(parent=RE_); ball(.42, (0, 0, .4), mat("F0384A", .25, coat=1), r, (1, 1, .93), 32); cyl(.035, .25, (0, 0, .85), WOOD, r); ball(.13, (.13, 0, .9), mat("4CC05A", .5), r, (1.4, .6, .5)); return r, Face(r, 0, -.4, .42, .85)
FOOD = [bread(), milk(), apple()]; FCO = [coin(.42, RE_) for _ in range(3)]; EAT = [person(*a, RE_) for a in (("8338EC", "5B3A29"), ("FF5A5F", "2B2B2B"), ("3A86FF", "C98A4B"))]
STAR = [ball(.07, HIDE, mat("FFF3A0", .4, emit=1), RE_, seg=10) for _ in range(30)]
# ---------- F: みんなの小さなお金 ----------
RF = room(XF, "D9C8FF", "BFA8F5", 13, "E7DBFF"); CR = []
for i in range(14):
    a = math.pi * (-.12 + 1.24 * i / 13); q = person(("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "7BC950")[i % 7], ("5B3A29", "2B2B2B", "C98A4B", "E8C06A")[i % 4], RF, ("FFCF9E", "C98B5E", "8D5A3B", "FFE0BD")[(i * 3) % 4]); p = (2.35 * math.cos(a), 1.1 + 2.5 * math.sin(a), 0); q[0].location = p; q[0].scale = (.8,) * 3; CR.append((*q, p))
BIG, BIGF = coin(1.15, RF); MINI = [scoin(RF) for _ in range(42)]

QT, BACK, SEC = at(0, P["q"]), at(6, P["back"]), at(5, P["sec"]); N0, N1 = at(2, P["n0"]), at(2, P["n1"]); LAND = .95
GOT = [at(3, .3) + i * .33 for i in range(4)]; TURN = [at(4, .42) + i * .42 for i in range(3)]; HIT = S[6] + .35
json.dump(dict(q=QT, back=BACK, sec=SEC, r0=N0, r1=N1, land=LAND, got=GOT, turn=TURN, hit=HIT), open(f"{W}/events.json", "w"))
c = .12; CAM0 = ((0, .3, 1.75), (0, -8.6, 3.0)); CAM1 = ((0, .3, 1.55), (0, -7.4, 2.5))
SHOTS = [(0, S[1] - c, XA, CAM0, CAM1), (S[1] - c, S[2] - c, XB, ((0, .4, 1.6), (.4, -11.6, 6.2)), ((0, .4, 1.6), (-.3, -10.6, 5.4))), (S[2] - c, S[3] - c, XC, ((0, 0, 1.6), (0, -10.6, 3.4)), ((0, 0, 2.1), (0, -12.0, 3.8))),
    (S[3] - c, S[4] - c, XD, ((0, 1, 1.8), (0, -11.6, 5.0)), ((0, 1, 1.8), (0, -10.8, 4.2))), (S[4] - c, S[5] - c, XE, ((0, 0, 2.0), (0, -11.2, 4.4)), ((0, 0, 1.9), (0, -10.2, 3.8))),
    (S[5] - c, BACK - .08, XF, ((0, 1.1, 1.3), (0, -10.2, 8.4)), ((0, .9, 1.3), (0, -10.0, 6.6))), (BACK - .08, END + 1, XA, CAM1, CAM0)]
SEA = ((.45, .78, 1), .7, 860, (1, .95, .82), 320, (.4, .8, 1)); LOOKS = {XA: SEA, **{x: DAY for x in (XB, XC, XD, XE, XF)}}
def body(t, i, x):
    if x == XA:
        first = i == 0; ask = first and t > QT
        k = cl(t / LAND); z = 4.4 - 3.72 * k ** 1.15 + (hop(t, LAND, .4, .3) + hop(t, QT, .4, .4)); HERO.location = (.35 * math.sin(t * 5) * (1 - k) + 0, -.75, z) if first else HIDE
        HERO.rotation_euler = (0, .35 * math.sin(t * 5.5) * (1 - k), 1.0 * math.sin(t * 4) * (1 - k)); HF.set(t, sad=ask, ph=1); wide(HF)
        for j, ((r, f), (p, _, y)) in enumerate(zip(FC, FR)):
            q = LAND + .05 + j * .05; u = math.sin(2 * math.pi * (t / END * round(END / 1.6) + j * .3)); r.location = (p[0], p[1], p[2] + ((hop(t, q, .4, .35) + hop(t, QT + .1 + j * .06, .35, .25)) if first else 0) + .03 * u); r.rotation_euler = (-.12 * (first and t > .2 and t < LAND), .05 * u, y); f.set(t, ph=j)
        for j, o in enumerate(QS): p = ((0, -.75, 1.9),) + tuple((a[0], a[1], a[2] + .85) for a, _, _ in FR[:4]); o.location = (p[j][0], p[j][1], p[j][2] + .08 * math.sin(t * 7 + j)) if ask else HIDE; o.rotation_euler = (1.4, .2 * math.sin(t * 6 + j), 0); o.scale = (max(.01, back(t, QT + j * .06, .3)) * (1.35 if j == 0 else 1),) * 3
        for o, (bx, by, ph, sp) in zip(BUB, BP): u = (t / END * sp * 5 + ph) % 1; o.location = (bx + .12 * math.sin(u * 14 + ph * 9), by, .1 + 6.2 * u)
        for j, o in enumerate(RIP): u = (t + .05) * 1.1 - j * .25; o.location = (0, -.4, 6.5) if first and 0 < u < 2 else HIDE; o.scale = (max(.01, u * 1.6),) * 2 + (1,)
    if x == XB:
        FNF.set(t); FN.scale = (1, 1, 1 + .012 * math.sin(t * 16)); u = (t - S[1]) / (S[2] - S[1])
        for j, o in enumerate(JET):
            w = j % 2; a = (j // 2 % 10) * math.pi / 5 + w * .3; f = (t * 1.25 + (j // 20) / 5 + (j % 7) * .02) % 1; o.location = ((.15 + 1.35 * f) * math.cos(a), (.15 + 1.35 * f) * math.sin(a), 3.2 + 1.9 * f - 4.15 * f * f)
        for j, (o, (r, a)) in enumerate(zip(SUNK, SP)):
            g = cl((u * 1.25 - j / 30 - .05) * 5); q = V3((r * math.cos(a), r * math.sin(a), .9)); o.location = q.lerp(V3((.75, -1.8, .95)), g * g) if g < 1 else HIDE; o.rotation_euler = (g * 6, 0, 0)
        for j, o in enumerate(BLG): k = (t * .95 + j / 5) % 1; o.location = curve(k)
        for j, o in enumerate(BCO): a = j * 2.4; o.location = (.42 * math.sqrt((j * .37) % 1) * math.cos(a), .42 * math.sqrt((j * .37) % 1) * math.sin(a), .55 + .4 * (j / 26) + .15) if u * 1.1 > j / 26 + .08 else HIDE; o.rotation_euler = (.3 * math.sin(j), .3 * math.cos(j * 2), 0)
        BK.scale = (1 + .04 * math.sin(t * 20),) * 2 + (1 - .03 * math.sin(t * 20),); WK.location = (1.75, -1.3, .1 * abs(math.sin(t * 7))); WK.rotation_euler = (0, 0, -.45); WK.scale = (1.05,) * 3; WKF.set(t, ph=2)
    if x == XC:
        for o, p, v in STK: t1 = S[2] + .05 + (N1 - S[2] - .25) * v; e = cl((t - t1 + .3) / .3); o.location = (p[0], p[1], p[2] + 5 * (1 - e * e)) if e > 0 else HIDE; o.scale = tuple(1.8 * a for a in ((1, 1, 1 - .3 * max(0, wob(t, t1, 18, 9))) if e >= 1 else (1, 1, 1)))
        e = cl((t - N1 + .35) / .35); TOP.location = (0, 0, .1 + 15 * .185 + .5 + 5 * (1 - e * e) + (.35 * abs(math.sin((t - N1) * 7)) if e >= 1 else 0)) if e > 0 else HIDE; TOPF.set(t)
    if x == XD:
        q = sum(wob(t, g + .05) for g in GOT) * .06; HS.scale = (1 + q, 1 + q, 1 - q); HSF.set(t); u = 1 + .12 * max(0, math.sin(t * 9)); HT.scale = (u, 1, u)
        for j, ((r, f), g) in enumerate(zip(GO, GOT)): st = (-1.9 + j * .5, -2.0 - .25 * (j % 2), .45); e = ease(t, g - .55, .55); r.location = arc((st[0], st[1], st[2] + .1 * abs(math.sin(t * 9 + j))), (0, .6, .55), e, 1.4) if t < g else HIDE; r.scale = (1 - .45 * e,) * 3; r.rotation_euler = (0, 0, 2 * math.pi * e); f.set(t, ph=j)
        for j, (v, f, q) in enumerate(((V1, V1F, -1), (V2, V2F, 1))): v.location = (q * 1.95, .1, .16 * abs(math.sin(t * 6 + j))); v.rotation_euler = (0, .06 * math.sin(t * 6 + j), -.3 * q); f.set(t, ph=j)
    if x == XE:
        for j, ((r, f), (co, cf), g, (e, ef)) in enumerate(zip(FOOD, FCO, TURN, EAT)):
            px = (j - 1) * 1.45; s = max(0, 1 - abs(t - g) / .22); k = ease(t, S[4] - .05 + j * .12, .4)
            co.location = (px, -.1, 1.66 + 3 * (1 - k)) if t < g else HIDE; co.rotation_euler = (0, 0, 9 * ease(t, g - .5, .5)); co.scale = (max(.02, 1 - .8 * s),) * 3; cf.set(t, ph=j)
            b = back(t, g, .35); r.location = (px, -.1, 1.23 + hop(t, g + .05, .45, .5) + (.1 * abs(math.sin((t - g) * 6)) if t > g + .5 else 0)) if t >= g else HIDE; r.scale = (max(.02, 1.15 * b),) * 3; f.set(t, ph=j)
            e.location = (px, 1.1, .8 + (.22 * abs(math.sin(t * 7 + j)) if t > g else 0)); e.scale = (1.15,) * 3; ef.set(t, sad=t < g, ph=j)
        for j, o in enumerate(STAR): g = TURN[j % 3]; u = (t - g) / .5; a = j * 2.4; o.location = (((j % 3) - 1) * 1.45 + 1.0 * u * math.cos(a), -.5, 1.8 + 1.0 * u * math.sin(a)) if 0 < u < 1 else HIDE; o.scale = (max(.01, 1 - u),) * 3
    if x == XF:
        a0, a1 = S[5] + .1, SEC + .3; n = 0
        for j, o in enumerate(MINI): g = a0 + (a1 - a0) * j / 42; p = CR[(j * 5) % 14][2]; e = ease(t, g, .5); n += e >= 1; o.location = arc((p[0], p[1] - .3, 1.2), (0, .8, 1.3), e, 1.2) if 0 < e < 1 else HIDE; o.rotation_euler = (7 * e, 3 * e, 0)
        g = .35 + .75 * n / 42; h = hop(t, S[6] - .05, .4, 1.1) if t < HIT + .1 else .12 * abs(math.sin((t - HIT) * 7)); q = .1 * wob(t, HIT); BIG.scale = (g * (1 + q), g, g * (1 - q)); BIG.location = (0, .8, 1.15 * g + .05 + h); BIG.rotation_euler = (0, .05 * math.sin(t * 5), 0); BIGF.set(t)
        for j, (r, f, p) in enumerate(CR): r.location = (p[0], p[1], .12 * abs(math.sin(t * 6 + j)) + hop(t, HIT + .02 + .02 * j, .45, .6)); f.set(t, ph=j)
stage(SHOTS, LOOKS, body, dict(don=(XF - 1.4, 1, 3), sub=(XF + 1.4, 1, 3)))
