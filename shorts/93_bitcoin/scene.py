"""ビットコイン：1万枚がピザに降る → 2010年の交換 → だれも見向きしない → 上限の壁 → 人が増えて上がる → 減って落ちる → 欲しい人の数"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
P = json.load(open(f"{W}/phrases.json")); at = lambda i, j, k=0: S[i] + P[i][j][0] + k
W_ = M("FFFFFF"); CO = Coin(); PZ = [Pizza(), Pizza()]; HT = Hearts(); PP = [Person(i) for i in range(6)]
N = 300; CS = coins(N); rg = random.Random(7); HP = []
for i in range(N):
    u = i / N; a = rg.uniform(0, 2 * math.pi); r = 3.1 * math.sqrt(rg.random()) ; z = .08 + (1 - r / 3.1) * 5.2 * (.25 + .75 * u) + rg.uniform(0, .12)
    HP.append(((r * math.cos(a), 1.2 + r * math.sin(a) * .8, z), (rg.uniform(-.45, .45), rg.uniform(-.45, .45)), -.95 + 2.6 * u + rg.uniform(0, .15)))
floor(0, "FFE9C7")
A1 = 200; floor(A1, "DDF1FF"); A1B = 260; floor(A1B, "FFE2D0"); box((5.6, 2.2, .9), (A1B, -.6, .45), M("B5622E"), bevel=.08)
A2 = 400; floor(A2, "C9CEE4"); SG = empty(HIDE); cyl(.05, 1.2, (0, 0, .3), M("8A5A34"), SG, v=10); box((1.7, .12, .8), (0, -.05, 1.1), W_, SG, .05)
A3 = 600; floor(A3, "E7F6E9"); box((7.5, 1.5, .55), (A3, 0, .75), M("4A5578"), bevel=.15); [cyl(.3, 1.52, (A3 - 3 + i * 1.2, 0, .72), M("8E9BC4"), rot=(math.pi / 2, 0, 0), v=20) for i in range(6)]
MC = empty((A3 - 1.9, .25, 0)); box((2.3, 2.1, 2.7), (0, 0, 2.3), M("3A86FF"), MC, .12); cyl(.45, .7, (0, 0, 3.9), M("2858B0"), MC); MF = Face(MC, 0, -1.1, 2.6, 1.7); ball(.24, (0, 0, 4.35), M("FF4D4D"), MC)
BD = empty(HIDE); box((.7, 2.4, 4.6), (0, 0, 2.3), M("FF4D4D"), BD, .06); [box((.74, 2.44, .42), (0, 0, z), W_, BD, .03) for z in (.7, 1.9, 3.1, 4.2)]; BDF = Face(BD, 0, -1.24, 2.5, 1.0)
A4 = 800; floor(A4, "FFF3C2"); PL = box((1.9, 1.6, 1), (A4, .6, .5), M("FF7A3D"), bevel=.02); A6 = 1000; floor(A6, "FFE3EA")

CUT = [s - .12 for s in S]; B1 = at(1, 2, -.05); NOW = S[1] + D[1] - .8; WALL = at(3, 1, .05); UP = at(4, 1); DN = at(5, 1); B6 = at(6, 1, .15); H6 = at(6, 2, .05); BREAK = END - .4
json.dump(dict(cut=CUT, b1=B1, now=NOW, wall=WALL, up=UP, dn=DN, b6=B6, h6=H6, brk=BREAK), open(f"{W}/events.json", "w"))
SLOT = [(-2.1, -1.7), (2.1, -1.7), (-2.75, -.2), (2.75, -.2), (-1.0, -2.6), (1.0, -2.6)]
def hook(t):
    for c, (p, r, t0) in zip(CS, HP):
        d = t - t0; z = p[2] + max(0, 10 - 15 * d * d if d > 0 else 99); c.location = (p[0], p[1], z) if z < 13 else HIDE; w = max(0, z - p[2]); c.rotation_euler = (r[0] + w * .8, r[1] + w * .5, 0)
    j = .22 * abs(math.sin(t * 9)); PZ[0].put((-1.35, -2.0, j), t, 1.15, .06 * math.sin(t * 9)); PZ[1].put((1.35, -2.0, .22 * abs(math.cos(t * 9))), t, 1.15, -.06 * math.sin(t * 9))
    return [dict(cam=((0, 0, 2.3), (0, -14.0 + .8 * ease(t, 0, 3), 4.6)), poly=FULL, bg=("burst",), anc=dict(pz=(0, -2, 1.2)))]
def pillar(h): PL.scale.z = h; PL.location.z = h / 2
def update(t):
    for p in PP + PZ + [CO, HT]: p.off()
    for o in CS + [SG, BD]: o.location = HIDE
    if t >= BREAK: return hook(t - END)
    if t < CUT[1]: return hook(t)
    if t < CUT[2]:
        e = ease(t, B1 - .05, .22); u, d = split(e, 930); PP[3].put((A1 - 1.35, -.9, 0), t, 3, hands=[(-.3, -.6, .9), (.75, -.5, .95)], k=1.3)
        for i, c in enumerate(CS[:70]):      # 両手で差し出すコインの山
            p = HP[i][0]; c.location = (A1 + 1.15 + p[0] * .42, -.6 + (p[1] - 1.2) * .35, .1 + p[2] * .5 + .04 * abs(math.sin(t * 12 + i))); c.rotation_euler = (*HP[i][1], 0)
        r = [dict(cam=((A1, 0, 1.55), (A1, -12.2, 3.1)), poly=u, bg=("dots",), anc=dict(me=(A1 - 1.35, -.9, 2.9), pile=(A1 + 1.15, -.6, 2.6)))]
        if e > .02:
            g = back(t, B1, .35); j = .1 * abs(math.sin(t * 9)); PZ[0].put((A1B - 1.18, -1.1, .9 + j + (1 - g) * 4), t, 1.05, .05 * math.sin(t * 8)); PZ[1].put((A1B + 1.18, -1.1, .9 + j + (1 - g) * 5), t, 1.05, -.05 * math.sin(t * 8))
            r.append(dict(cam=((A1B, 0, 1.55), (A1B, -11.5, 2.8)), poly=d, bg=("burst", "FFD08A", "FFB257"), anc=dict(pz=(A1B, -1, 3.2))))
        return r
    if t < CUT[3]:
        q = t - CUT[2]; CO.put((A2 - .5, -1.2, 0), t, 1.15, True, .04 * math.sin(t * 5)); SG.location = (A2 + 1.35, -1.5, 1.0); SG.rotation_euler = (0, .12 + .05 * math.sin(t * 6), 0)
        for i, (x0, v, y) in enumerate(((-4.5, 2.7, 1.3), (4.4, -2.3, 2.5), (-7.5, 2.9, 2.0), (7.6, -2.6, 1.1))): PP[i].put((A2 + x0 + v * q, y, .12 * abs(math.sin(t * 9 + i))), t, i, k=1.25, arm=0, turn=.9 if v > 0 else -.9)
        return [dict(cam=((A2, 0, 1.7), (A2, -12.6 + .9 * ease(t, CUT[2], 2), 3.2)), poly=FULL, bg=("gloom",), anc=dict(co=(A2, -1.2, 2.7), sg=(A2 + 1.48, -1.6, 2.1)))]
    if t < CUT[4]:
        MC.scale = (1 + .03 * math.sin(t * 24),) * 2 + (1 - .04 * math.sin(t * 24),) if t < WALL else (1, 1, 1); MF.set(t, t > WALL); q = t - WALL; tt = min(t, WALL)
        for i, c in enumerate(CS[:8]):
            x = -1.2 + (tt * 2.1 + i * .8) % 6.4; c.location = (A3 + (min(x, 1.55) if x < 2.4 else 30 if t > WALL - .1 else x), -.35, 1.25 + (.5 * abs(math.sin(q * 9 + i)) * math.exp(-q * 3) if q > 0 else 0)); c.scale = (1.7,) * 3; c.rotation_euler = (.45, 0, 0)
        z = 9 * (1 - ease(t, WALL - .16, .16)); BD.location = (A3 + 2.35, -.2, .05 + z) if t > WALL - .16 else HIDE; BD.scale = (1, 1, 1 - squash(q, .2)); BDF.set(t); sh = .14 * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0
        return [dict(cam=((A3 + .05, 0, 2.0 + sh), (A3 + .05, -14.6, 4.1)), poly=FULL, bg=("dots", "C9F2D3", "8EDCA4") if t < WALL else ("burst", "FFB3A8", "FF8B7C"), anc=dict(mc=(A3 - 1.9, -1, 4.6), bd=(A3 + 2.3, -1, 5.0)))]
    if t < CUT[6]:
        for c in CS[:8]: c.scale = (1, 1, 1)
        dn = t >= CUT[5]
        if not dn:
            n = [1 if i == 0 else back(t, UP + .1 + .13 * i, .3) for i in range(6)]; h = .5 + 2.9 * ease(t, UP + .1, max(.8, CUT[5] - UP - .5)); HT.put(t, UP, (A4, 1.9, 2.6), 2.9, 2.8)
            for i, (x, y) in enumerate(SLOT):
                if n[i] > .05: PP[i].put((A4 + x, y, .35 * abs(math.sin(t * 8 + i)) if t > UP else 0), t, i, arm=1 if t > UP else 0, k=1.02 * n[i])
        else:
            g = ease(t, DN, .7); q = t - at(5, 2); h = 3.4 - 3.0 * ease(t, at(5, 2), .28)
            for i, (x, y) in enumerate(SLOT):
                s = 1 if x > 0 else -1; PP[i].put((A4 + x + s * 6 * g * (1 if i else .0), y, .15 * abs(math.sin(t * 12 + i))), t, i, arm=0, k=1.02, turn=1.0 * s * min(1, g * 3) if i else 0, sad=i == 0 and g > .5)
        pillar(h); CO.put((A4, .2, h), t, 1.05, dn and t > DN, .05 * math.sin(t * 6), .4 * abs(math.sin(t * 8)) if not dn and t > UP else 0, arm=1 if not dn and t > UP else 0)
        sh = .14 * math.exp(-(t - at(5, 2) - .25) * 5) * math.sin(t * 60) if dn and t > at(5, 2) + .25 else 0
        return [dict(cam=((A4, 0, 2.5 + sh), (A4, -13.8, 4.3)), poly=FULL, bg=(("burst", "FFF0A0", "FFD94D") if t > UP else ("dots",)) if not dn else (("gloom",) if t > at(5, 2) else ("dots", "D5DBF2", "A9B4DE")), anc=dict(co=(A4, -.2, h + 2.4), pl=(A4, -.3, h * .5), p0=(A4 - 2.1, -1.7, 2.5)))]
    e = ease(t, B6 - .05, .22); u, d = split(e, 800); CO.put((A1, -.8, 0), t, 1.25, t > B6, .05 * math.sin(t * 7), arm=0)
    r = [dict(cam=((A1, 0, 1.6), (A1, -10.6, 2.6)), poly=u, bg=("dots", "FFF0B0", "FFD35C"), anc=dict(co=(A1, -.8, 2.9)))]
    if e > .02:
        for i, (x, y) in enumerate(((-1.9, .3), (0, .5), (1.9, .3), (-2.3, -1.3), (-.1, -1.6), (2.2, -1.3))): PP[i].put((A6 + x, y, .4 * abs(math.sin(t * 8 + i * .9)) if t > H6 else 0), t, i, arm=1 if t > H6 else 0, k=1.12)
        HT.put(t, H6 - .2, (A6, -1.2, 2.0), 2.6, 2.6); r.append(dict(cam=((A6, 0, 1.0), (A6, -13.0, 3.2)), poly=d, bg=("burst", "FFB3C7", "FF8FAB"), anc=dict()))
    return r
run(update)
