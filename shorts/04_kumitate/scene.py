"""自分で組み立てた箱だけが、目を開いて特別になる。トントンという打つ瞬間は、BGMの拍（END/128）にそろえる。日英共用"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
E8 = END / 128
q = lambda t: round(t / E8) * E8

WOOD, WOOD2, LID = mat("F0B36B", .5, coat=.2), mat("C98542", .6), mat("FF6B57", .4, coat=.4)
STEEL, GOLD = mat("D5DCE4", .25, metal=.6), mat("FFC928", .3, coat=.6, emit=.12)
RIM, SKIN = mat("FFA81F", .35, coat=.4, emit=.15), mat("FFCF9E", .5)

# ---------- 工房 ----------
box((40, 30, .3), (0, 5, -.15), mat("F6DDB4", .7), bevel=0)
for i in range(-9, 10): box((.03, 16, .02), (i * 1.1, -2, .005), mat("E3C290", .8), bevel=0)
box((40, .3, 24), (0, 4.6, 11), mat("58B9B2", .85), bevel=0)
box((40, .1, .5), (0, 4.4, .25), mat("FFF6E6", .6))
box((5.6, .12, 2.9), (0, 4.4, 5.4), mat("FFE7BF", .8), bevel=.12)
for i in range(11):
    for j in range(5): cyl(.045, .04, (-2.5 + i * .5, 4.32, 4.4 + j * .5), mat("D9B27A", .8), rot=(math.pi / 2, 0, 0), v=10, bevel=0)
def tool_saw(x, z):
    prism([(-.9, 0), (.5, -.12), (.5, .38), (-.9, .16)], .06, (x, 4.24, z), STEEL); box((.42, .14, .52), (x + .68, 4.22, z + .12), LID, bevel=.12)
def tool_wrench(x, z):
    box((.16, .1, 1.1), (x, 4.24, z), STEEL); prism([(-.3, 0), (-.1, -.2), (.1, -.2), (.3, 0), (.3, .32), (.12, .32), (.12, .1), (-.12, .1), (-.12, .32), (-.3, .32)], .1, (x, 4.24, z + .6), STEEL)
def tool_driver(x, z, c):
    box((.26, .2, .6), (x, 4.22, z + .5), mat(c, .4, coat=.4), bevel=.1); cyl(.05, .8, (x, 4.24, z - .15), STEEL, v=12)
tool_saw(-1.35, 5.6); tool_wrench(.35, 5.3); tool_driver(1.15, 5.3, "3A86FF"); tool_driver(1.85, 5.3, "FFB400")
for x, c in ((-4.0, "FF8FAB"), (4.0, "FFB400")):       # 植木と絵の具
    cyl(.55, .9, (x, 3.6, .45), mat(c, .5, coat=.3), bevel=.08)
    for k in range(5): ball(.5, (x + .45 * math.cos(k * 1.26), 3.6 + .3 * math.sin(k * 1.26), 1.35 + .3 * (k % 2)), mat("3FA35B", .7))
for k, c in enumerate(("FF5A5F", "FFE03A", "8338EC", "7BC950", "FF7F11", "3A86FF", "FF8FAB", "FFB400", "FFFFFF")):   # 三角の旗
    x = -4 + k; prism([(-.38, 0), (.38, 0), (0, -.7)], .04, (x, 4.3, 8.1 + .045 * x * x), mat(c, .6), bevel=.01)

# ---------- 箱（6つの部品） ----------
BW, BD, BH, TH = 1.7, 1.25, 1.2, .12
HOME = [((0, 0, TH / 2), (0, 0, 0)), ((0, BD / 2 - TH / 2, BH / 2 + .05), (0, 0, 0)), ((-BW / 2 + TH / 2, 0, BH / 2 + .05), (0, 0, 0)),
        ((BW / 2 - TH / 2, 0, BH / 2 + .05), (0, 0, 0)), ((0, -BD / 2 + TH / 2, BH / 2 + .05), (0, 0, 0)), ((0, 0, BH + .1), (0, .045, 0))]
FLY = [HOME[0], ((.85, 1.7, 2.75), (0, -.2, 0)), ((-1.45, 0, .75), (0, -.3, .3)), ((1.45, 0, .75), (0, .3, -.3)), ((0, -1.05, .72), (.12, .06, 0)), ((-.95, .1, 1.75), (.1, -.35, 0))]
FLOOR = [HOME[0], ((.95, -1.75, .08), (math.pi / 2, 0, .2)), ((-1.75, .1, .08), (0, math.pi / 2, .2)), ((1.8, .1, .08), (0, math.pi / 2, -.25)), ((-.95, -1.7, .08), (-math.pi / 2, 0, -.15)), ((1.75, -.55, .75), (0, 1.15, .1))]
FALL = {3: ((1.75, -.2, .08), (0, math.pi / 2, -.3)), 5: ((-1.62, -.35, .62), (0, -1.05, .1))}
def mkbox():
    r = empty(); P = [empty((0, 0, 0), r) for _ in range(6)]
    box((BW, BD, TH), (0, 0, 0), WOOD2, P[0], .03)
    for i, w in ((1, (BW, TH, BH)), (4, (BW, TH, BH)), (2, (TH, BD - .02, BH)), (3, (TH, BD - .02, BH))):
        box(w, (0, 0, 0), WOOD, P[i], .035)
        for z in (-.3, .3):
            box((w[0] + (.012 if i in (2, 3) else -.06), w[1] + (.012 if i in (1, 4) else -.06), .025), (0, 0, z * BH / 1.2 * 1.25), WOOD2, P[i], 0)
    for x in (-1, 1):
        for z in (-1, 1): cyl(.05, .04, (x * (BW / 2 - .13), -TH / 2 - .01, z * (BH / 2 - .13)), STEEL, P[4], rot=(math.pi / 2, 0, 0), v=14, bevel=.01)
    box((BW + .16, BD + .16, .15), (0, 0, 0), LID, P[5], .05); ball(.13, (0, 0, .15), GOLD, P[5])
    return r, P, Face(P[4], 0, -TH / 2 - .02, .06, 1.35)

def person(shirt, hair, cap=None):
    r = empty(); s = mat(shirt, .5)
    ball(.5, (0, 0, .62), s, r, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), SKIN, r, seg=32)
    ball(.5, (0, .09, 1.58), mat(hair, .6), r, (1, .95, .9), 32)
    if cap: ball(.52, (0, .03, 1.68), mat(cap, .5), r, (1, 1, .72), 32); box((.75, .5, .07), (0, -.45, 1.72), mat(cap, .5), r, .03)
    else: cyl(.1, .3, (.5, -.02, 1.55), mat("FFE03A", .5), r, rot=(.9, 0, 0), v=8, bevel=.01)   # 耳の鉛筆
    r.scale = (1.42,) * 3
    return r, Face(r, 0, -.43, 1.42, 1.05), [ball(.16, (0, 0, 0), SKIN) for _ in range(2)]

G = [empty(), empty()]                       # 0=自分の組、1=他の人の組
BX = [mkbox(), mkbox()]; PE = [person("3A86FF", "5B3A29"), person("8A93A6", "2B2B33", "6B7486")]
for g, b, p in zip(G, BX, PE):
    b[0].parent = p[0].parent = g; p[0].location = (0, 1.0, 0)
    for h in p[2]: h.parent = g
HAM = empty(parent=G[0]); cyl(.055, 1.0, (-.5, 0, 0), mat("8A5A34", .6), HAM, rot=(0, math.pi / 2, 0), v=16)
box((.24, .24, .56), (-.98, 0, 0), STEEL, HAM, .05); box((.3, .3, .14), (-.98, 0, -.25), mat("46505C", .3, metal=.4), HAM, .03)

# ---------- コイン・ハート・紙ふぶき ----------
def coin():
    r = empty(); cyl(1.34, .19, (0, 0, 0), RIM, r, bevel=.06, v=56); cyl(1.18, .2, (0, 0, 0), GOLD, r, bevel=.02, v=56); return r
CH = .2; NC = (8, 4); COIN = [[coin() for _ in range(n)] for n in NC]
hp = [(.5 * math.sin(a) ** 3 * 1.1, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) * .034) for a in [2 * math.pi * i / 36 for i in range(36)]]
HEART = [prism(hp, .2, (0, 0, 0), mat("FF3D7F", .3, coat=.6, emit=.25), bevel=.06) for _ in range(8)]
CONF = [(box((.16, .03, .1), (0, 0, 0), mat(c, .5, emit=.2), bevel=0), random.uniform(-1, 1), random.uniform(-.6, .9), random.uniform(3.2, 6.2), random.uniform(3, 9))
        for c in ("FF5A5F", "FFE03A", "3A86FF", "7BC950", "FF8FAB", "FFFFFF") * 7]

# ---------- できごとの時刻 ----------
s, d = S, D
H0 = [E8, 2 * E8, 3 * E8]                                                   # 冒頭：トン・トン・トン！
h1 = q(s[1] + d[1] * .3); H1 = [h1 + k * 2 * E8 for k in range(5)]             # 実験：5つの部品
OPEN1 = H1[-1]
IN = s[2] - .05; c0 = q(s[2] + d[2] * .28); CM = [c0 + k * E8 for k in range(NC[0])]; CO = [c0 + k * E8 for k in range(NC[1])]
SAME = q(s[3] + d[3] * .12); EFF = [q(s[3] + d[3] * .55) + k * 2 * E8 for k in range(3)]
OUT = s[4] - .15; DROP = q(s[4] + d[4] * .28); DR2 = DROP + E8 * 2; DRAIN = s[4] + d[4] * .6
f0 = q(s[5] + d[5] * .52); H5 = [f0, f0 + 2 * E8, f0 + 4 * E8]; DONE = H5[-1]
LOVE = s[6] + .1; BURST = END - .5
json.dump(dict(h0=H0, h1=H1, cm=CM, co=CO, inn=IN, same=SAME, eff=EFF, out=OUT, drop=DROP, dr2=DR2, drain=DRAIN, h5=H5, done=DONE, love=LOVE, burst=BURST), open(f"{W}/events.json", "w"))

def keys(i):
    """部品iの行き先： (始まり, かかる時間, 位置, 山の高さ)"""
    k = [(-1, .1, FLY[i], 0)]; A = .17
    if i == 0: return [(-1, .1, HOME[0], 0)]
    k.append((H0[{1: 0, 2: 0, 3: 0, 4: 1, 5: 2}[i]] - A, A, HOME[i], 0))
    k.append((s[1] - .12, .45, FLOOR[i], .7))
    k.append((H1[{1: 0, 2: 1, 3: 2, 4: 3, 5: 4}[i]] - .3, .3, HOME[i], .6))
    if i in FALL:
        k.append((DROP if i == 5 else DR2, .35, FALL[i], .5))
        k.append((H5[0 if i == 3 else 1] - .3, .3, HOME[i], .7))
    k.append((BURST, .4, FLY[i], 0))
    return k
KEY = [keys(i) for i in range(6)]
def pose(i, t):
    p, r = KEY[i][0][2]
    for a, dur, (p2, r2), h in KEY[i][1:]:
        if t <= a: break
        e = ease(t, a, dur) if h or a == BURST else cl((t - a) / dur) ** 2
        p, r = mix(p, p2, e), mix(r, r2, e); p = (p[0], p[1], p[2] + h * math.sin(math.pi * e))
    return p, r
HITS = H0 + H1 + EFF + H5
def hammer(t):
    """0=打った瞬間、1=ふりかぶり"""
    v = 1.
    for h in HITS: v = min(v, cl((h - t) / .16) if t < h else cl((t - h - .03) / .2))
    return v

C0 = ((0, 0, 1.5), (0, -7.7, 3.3)); C1 = ((0, -.45, 1.15), (0, -8.8, 6.1)); C2 = ((0, 0, 2.0), (0, -12.2, 4.4)); C3 = ((0, 0, 2.3), (0, -11.4, 3.5))
C4 = ((0, 0, 2.0), (-1.6, -9.8, 4.0)); C5 = ((0, 0, 1.5), (2.0, -8.4, 3.3))
MOVES = [(s[1] - .15, .6, C1), (IN - .1, .7, C2), (s[3] - .1, .8, C3), (OUT, .8, C4), (s[5] - .1, .9, C5), (s[6] - .2, 1.0, C0)]
area((-5, -7, 10), (0, 0, 1), 4, 900, (1, .95, .87)); area((6, -4, 8), (0, 0, 1), 5, 420, (.86, .93, 1)); area((0, 1, 11), (0, 4.4, 4), 4, 380, (1, .93, .8))
LI = [(l, l.energy) for l in bpy.data.lights]

def update(t):
    look(*cams(t, C0, MOVES))
    dim = ease(t, DROP, .5) * (1 - ease(t, H5[0] - .3, .5))
    for l, e in LI: l.energy = e * (1 - .55 * dim)
    bg.inputs[1].default_value = .5 - .24 * dim
    # コインの高さ
    dr = cl((t - DRAIN) / (NC[0] * .08))
    zm = sum(back(t, u, .2) for u in CM) * CH * (1 - dr); go = ease(t, OUT, .5)
    zo = sum(back(t, u, .2) for u in CO) * CH
    side = ease(t, IN, .45) - ease(t, OUT + .1, .55)
    jump = hop(t, SAME, .35, .35)
    G[0].location = (-1.36 * side, 0, max(0, zm))
    G[1].location = (1.36 + 5.5 * (1 - ease(t, IN, .45)) + 6 * go, 0, max(0, zo)) if IN - .1 < t < OUT + .6 else HIDE
    for g, us in enumerate((CM, CO)):
        n = len(us); left = n * (1 - (dr if g == 0 else 0))
        for i, c in enumerate(COIN[g]):
            e = t > us[i]     # 下から差し込まれて積み上がる
            x = G[g].location.x; z = G[g].location.z - CH * (i + .5)
            c.location = (x, .3, z) if e and i < left and z > -.12 and IN < t < DRAIN + 1 else HIDE
            c.rotation_euler = (0, 0, i * .7)
    # 箱
    whole = any(a <= t < b for a, b in ((H0[2], s[1] - .1), (OPEN1, DROP), (DONE, BURST + .05)))
    last = max([h for h in HITS if h <= t], default=-9); sq = 0 if t - last > .2 or t > BURST else math.sin(math.pi * (t - last) / .2) * .07
    for g, (r, P, f) in enumerate(BX):
        for i, o in enumerate(P):
            p, a = pose(i, t) if g == 0 else HOME[i]
            o.location, o.rotation_euler = p, a
        r.location.z = jump + (g == 0) * (hop(t, OPEN1 + .1, .35, .25) + hop(t, H0[2] + .12, .3, .2) + hop(t, DONE + .1, .4, .5) + sum(hop(t, LOVE + .5 + k * 4 * E8, .35, .22) for k in range(6) if LOVE + .9 + k * 4 * E8 < BURST))
        r.scale = (1 + sq, 1 + sq, 1 - sq) if g == 0 else (1, 1, 1)
        f.set(t, sad=g == 0 and DROP < t < DONE, ph=g)
        if g == 1 or not (whole or DROP < t < DONE):
            for e in f.eyes: e.scale = (1, .4, .13)
        BX[g][2].m[0].hide_render = (g == 1 or not whole); BX[g][2].m[1].hide_render = not (g == 0 and DROP < t < DONE)
    # 人
    hug = ease(t, LOVE + .2, .4) * (1 - ease(t, BURST - .25, .35)); ha = hammer(t)
    for g, (r, f, hd) in enumerate(PE):
        r.location = (0, 1.0 - .12 * hug * (g == 0), jump * .5 + (g == 0) * (hop(t, DONE + .15, .4, .45) + .05 * (1 - ha)))
        r.rotation_euler = (0, (g == 0) * (.1 * hug * math.sin(t * 5) + .05 * (1 - ha)), 0)
        f.set(t, sad=(g == 0 and DROP < t < H5[0]), ph=1.5 + g)
        dn = -.45 * dim if g == 0 else 0
        hd[0].location = (-.92 + .1 * hug, .3 - .45 * hug, 1.22 + dn + r.location.z); hd[1].location = (.92 + .38 * (g == 0) * (1 - hug), .3 - .45 * hug, 1.25 + dn + r.location.z)
    show = t < LOVE or t > BURST - .1
    HAM.location = (1.3, .2, 1.42 - .45 * dim + PE[0][0].location.z); HAM.rotation_euler = (0, .05 + 1.45 * ha - 1.5 * dim * ha, .1); HAM.scale = (1,) * 3 if show else (0.001,) * 3
    # ハート
    for i, o in enumerate(HEART):
        o.location = HIDE
        for a, b in ((H0[2] + .1, s[1] - .1), (EFF[0], OUT), (LOVE, BURST)):
            u = t - a - i * .28
            if u > 0 and t < b:
                v = (u % 1.9) / 1.9; sd = 1 if i % 2 else -1; gx, gz = G[0].location.x, G[0].location.z
                o.location = (gx + sd * (.95 + .25 * math.sin(i * 2.1) + .12 * math.sin(u * 4)), -.5 - .1 * i, gz + .9 + 2.3 * v)
                k = .5 * min(1, v * 6) * min(1, (1 - v) * 5); o.scale = (k,) * 3; o.rotation_euler = (0, .25 * math.sin(u * 3 + i), 0)
    for o, x, y, vz, w in CONF:
        u = t - DONE; o.location = (x * (1 + 1.5 * u), y - .6, 1.3 + vz * u - 3.6 * u * u) if 0 < u < 2.2 else HIDE
        o.rotation_euler = (u * w, u * w * .7, x)

run(update, dict(mine=(-1.36, -.7, 0), other=(1.36, -.7, 0), box=(0, -.7, .6)))
