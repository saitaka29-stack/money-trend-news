"""ミニチュアの街。目的地はすぐ左なのに、右折だけで回るトラックと、左折待ちで止まるトラック（右側通行）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

ROAD, LINE, WALK, GRASS = mat("5C6378", .8), mat("FFFFFF", .6, emit=.2), mat("E9E4DA", .7), mat("8FD18A", .9)
RUB, GLASS, SHIRO = mat("22242E", .6), mat("BFE3FF", .15, emit=.25, coat=1), mat("FFFFFF", .35, coat=.4)
box((80, 80, .3), (0, 0, -.17), ROAD, bevel=0)
# 道路にはさまれた区画（南北の道 x=-5,0,5 / 東西の道 y=-5.5,0）
XS, YS = [(-16, -6), (-4, -1.65), (1.65, 4), (6, 16)], [(-18, -6.5), (-4.5, -1), (1, 9), (11, 24)]
for a, b in XS:
    for c, d in YS:
        box((b - a, d - c, .12), ((a + b) / 2, (c + d) / 2, .02), WALK, bevel=.05); box((b - a - .35, d - c - .35, .1), ((a + b) / 2, (c + d) / 2, .06), GRASS, bevel=.04)
def dash(x0, y0, x1, y1):
    n = int(math.dist((x0, y0), (x1, y1)) / .8)
    for i in range(n):
        k = (i + .5) / n; x, y = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
        box((.07 if x0 == x1 else .42, .42 if x0 == x1 else .07, .02), (x, y, -.012), LINE, bevel=0)
for a, b in ((-16, -6.7), (-4.3, -1.2), (1.2, 9), (11, 22)):
    for x in (-.8, .8, -5, 5): dash(x, a, x, b)
    for x in (-.04, .04): box((.03, b - a, .02), (x * 1.3, (a + b) / 2, -.012), mat("FFC93C", .5, emit=.3), bevel=0)
for a, b in ((-16, -6.2), (-3.8, -1.8), (1.8, 3.8), (6.2, 16)):
    for y in (0, -5.5): dash(a, y, b, y)
for q in range(7): box((.24, .5, .02), (-1.35 + q * .45, -1.35 + .12, -.011), LINE, bevel=0)

# 建物と木
PAL = ["FFB4A2", "FFD166", "A0C4FF", "CDB4DB", "F4F1DE", "9BE7D8", "FF9F6B"]
def bld(x, y, w, d, h, c):
    box((w, d, h), (x, y, .1 + h / 2), mat(c, .6), bevel=.07); box((w * .82, d * .82, .08), (x, y, .14 + h), SHIRO, bevel=.03)
    n = max(2, int(w / .45))
    for r in range(int(h / .55)):
        for i in range(n): box((.22, .03, .26), (x - w / 2 + (i + .5) * w / n, y - d / 2 - .005, .5 + r * .55), GLASS, bevel=.01)
def tree(x, y, k=1):
    cyl(.07 * k, .4 * k, (x, y, .3 * k), mat("8A5A3B", .8), v=10); ball(.33 * k, (x, y, .72 * k), mat("3FA76A", .8), seg=16); ball(.24 * k, (x + .1, y - .06, .98 * k), mat("56BF7E", .8), seg=16)
for i, (x, y, w, d, h) in enumerate([(2.8, 4.6, 1.7, 1.5, 2.3), (2.8, 7.2, 1.7, 1.7, 3.1), (-2.8, 3.4, 1.7, 1.6, 1.6), (-2.8, 6.6, 1.6, 1.8, 3.0), (7.3, 2.6, 1.9, 1.8, 1.9), (7.4, 6, 1.9, 2, 3),
        (-7.3, 2.6, 1.8, 1.8, 1.7), (-7.4, 6.2, 1.9, 2.2, 3.1), (7.4, -2.8, 1.9, 1.9, 1.3), (-7.4, -2.6, 1.9, 1.7, 1.2), (2.8, -2.8, 1.3, 1.2, .75), (2.9, 13.5, 2, 2, 3.4), (-3, 13.5, 2, 2, 3.8), (7.6, 14, 2, 2, 4),
        (-7.6, 14, 2, 2, 3.4), (10.4, 3, 2, 2, 2.6), (-10.4, 3, 2, 2, 2.6), (10.4, -3, 2, 2, 1.4), (-10.4, -3, 2, 2, 1.6)]): bld(x, y, w, d, h, PAL[i % 7])
for x, y in [(1.95, -1.4), (3.7, -1.4), (3.7, -4.1), (1.95, -4.1), (-3.6, 1.5), (-2.1, 1.5), (2.1, 1.6), (3.5, 2.2), (6.4, -1.5), (6.4, -4.1), (-6.4, -4.2), (-6.4, 1.4), (-3.7, 5), (6.4, 4.2), (2.4, -7.2), (3.6, -7.6), (-2.4, -7.3), (-3.5, -7.7), (7, -7.4), (-7, -7.4), (-1.95, 5), (1.95, 3.1)]: tree(x, y, random.uniform(.85, 1.15))

# 目的地の家
HOUSE = empty((-2.75, -2.7, .1)); box((1.5, 1.2, 1.1), (0, 0, .55), mat("FFF3DC", .5), HOUSE)
prism([(-.98, 0), (.98, 0), (.12, .75), (-.12, .75)], 1.5, (0, 0, 1.08), mat("FF5A5F", .5, coat=.3), HOUSE, .06); HF = Face(HOUSE, 0, -.62, .68, 1.25)
PIN = empty(); PM = mat("FF2D6F", .3, emit=.5, coat=1); ball(.36, (0, 0, .75), PM, PIN); ball(.15, (0, -.29, .8), SHIRO, PIN)
bpy.ops.mesh.primitive_cone_add(radius1=.0, radius2=.31, depth=.7, location=(0, 0, .3)); fin(bpy.context.object, PM, PIN)

# トラック（+y が前）
def truck(col, dark):
    r = empty(); b = empty((0, 0, 0), r); m = mat(col, .35, coat=.6)
    box((.86, 1.25, .92), (0, -.25, .72), m, b, .09); box((.88, 1.27, .13), (0, -.25, .45), SHIRO, b, .03)
    box((.8, .55, .68), (0, .68, .57), mat(dark, .35, coat=.6), b, .11); box((.66, .06, .26), (0, .95, .7), GLASS, b, .03)
    for q in (-1, 1):
        box((.03, .3, .24), (q * .4, .7, .7), GLASS, b, .01)
        box((.02, .8, .12), (q * .435, -.25, .86), SHIRO, b, .005); box((.02, .5, .08), (q * .435, -.1, .7), SHIRO, b, .005)
        for y in (-.6, .62): cyl(.2, .16, (q * .4, y, .2), RUB, r, .04, (0, math.pi / 2, 0), 20)
    back_ = Face(b, 0, -.89, .82, .95); f = empty((0, 0, 0), b); f.rotation_euler = (0, 0, math.pi); fr = Face(f, 0, -.97, .5, .7)
    lamp = [box((.13, .05, .13), (q * .33, -.89, .42), mat("FF9F1C", .3, emit=3), b, .02) for q in (-1, 1)]
    return r, b, [back_, fr], lamp
HERO, HB, HFC, HL = truck("FF8A1F", "FFB347"); BLUE, BB, BFC, BL = truck("3A86FF", "7FB2FF")
BOX = empty((0, 0, 0)); box((.56, .5, .46), (0, 0, .23), mat("D9A066", .7), BOX, .04); box((.12, .51, .465), (0, 0, .232), mat("F3DDB3", .6), BOX, .02); BXF = Face(BOX, 0, -.26, .27, .62)

def car(c):
    r = empty(); m = mat(c, .3, coat=.8)
    box((.74, 1.25, .4), (0, 0, .38), m, r, .12); box((.62, .7, .34), (0, .08, .7), GLASS, r, .1); box((.56, .6, .06), (0, .08, .88), m, r, .02)
    for q in (-1, 1):
        for y in (-.4, .4): cyl(.17, .14, (q * .33, y, .17), RUB, r, .03, (0, math.pi / 2, 0), 18)
    return r, Face(r, 0, -.63, .42, .72)
CARS = [car(c) for c in ("FF5A5F", "2EC4B6", "FFD23F", "8338EC", "FF8FAB", "7BC950", "F4F1DE")]
PUFF = [ball(1, HIDE, mat("9AA0AE", .9), seg=14) for _ in range(9)]

# 右折だけの道順（角は丸める）
def rnd(pts, r=.75, n=8):
    o = [pts[0]]
    for a, b, c in zip(pts, pts[1:], pts[2:]):
        p, q = mix(b, a, r / math.dist(a, b)), mix(b, c, r / math.dist(b, c))
        for i in range(n + 1): k = i / n; o.append(mix(mix(p, b, k), mix(b, q, k), k))
    return o + [pts[-1]]
RAW = [(1.2, -4.2), (1.2, -.5), (4.5, -.5), (4.5, -5.0), (-4.5, -5.0), (-4.5, -2.5)]
R1 = rnd(RAW); R0 = rnd([(8.5, -5.0), (1.2, -5.0), (1.2, -4.2)], .7); RL = rnd([(.42, -2.2), (.42, .5), (-12, .5)], .9); L1 = length(R1); L0 = length(R0)
GO = [mat("19D36B", .4, emit=1.3), mat("FFE03A", .4, emit=1.0)]
DG = [cyl(.12, .04, HIDE, GO[0], v=16, bevel=.01) for _ in range(int(L1 / .45))]
DY = [cyl(.12, .04, HIDE, GO[1], v=16, bevel=.01) for _ in range(9)]

area((-7, -8, 15), (0, -1, 0), 6, 1900, (1, .95, .87)); area((9, -4, 12), (0, 0, 0), 6, 900, (.87, .93, 1))

C0 = ((-.55, -1.9, .55), (.5, -12.6, 8.4)); WIDE = ((0, -2.6, 0), (0, -18.0, 18.7)); C2 = ((-.1, -.2, .5), (2.2, -10.2, 9.2)); C3 = ((.0, -1.3, .8), (2.7, -8.0, 5.4))
TURN = S[0] + D[0] * .62; LAP0, LAP1 = S[4] + .1, S[5] + D[5] * .60
MOVES = [(TURN + .55, 1.0, WIDE), (S[2] - .35, .8, C2), (S[3] - .1, .8, C3), (S[4] - .3, .9, WIDE), (S[6] + D[6] * .22, 1.2, C0)]
NEAR = S[3] + D[3] * .66
V = 5.2
def lapt(t): return keyed(t, [(0, (0,)), (1.35, (1.9,)), (TURN - .45, (1.95,)), (TURN - .449, (1.95,))])[0] if t < TURN - .45 else 1.95 + max(0, 5.0 * (t - TURN + .45) - 5.0 * .35 * (1 - math.exp(-(t - TURN + .45) / .35)))
def lap2(t):
    k = cl((t - LAP0) / (LAP1 - LAP0)); e = .06; k = (k * k / (2 * e) if k < e else k - e / 2 if k < 1 - e else 1 - e - (1 - k) ** 2 / (2 * e)) / (1 - e); return 1.2 + (L1 - 1.2) * k
CROSS = next(LAP0 + i / 100 for i in range(900) if along(R1, lap2(LAP0 + i / 100))[0] < -1.1 and lap2(LAP0 + i / 100) > 9)     # 対向車の列を横切る時刻
CT = [c for c in (S[2] - 1.2 + .74 * i for i in range(40)) if c < S[6] - .35 and not (CROSS - .95 < c + 5 / V < CROSS + .95)]
def pose(pts, s):
    p, a, b = along(pts, s), along(pts, max(0, s - .25)), along(pts, s + .25); return p, math.atan2(-(b[0] - a[0]), b[1] - a[1])

POS = dict(hero=Vector(HIDE), blue=Vector(HIDE))
def update(t):
    look(*cams(t, C0, MOVES))
    out = S[6] + 1.7; hs = 1.15
    # 主役：右折で回る
    if t < S[2] + .3: s = lapt(t); p, h = pose(R1, min(s, L1)); mv = 1 if t < 1.2 or t > TURN - .4 else 0
    elif t < LAP0 - .3: p, h, mv = HIDE, 0, 0
    elif t < S[6] + .1: s = lap2(t); p, h = pose(R1, s); mv = 1 if LAP0 < t < LAP1 else 0
    elif t < out: p, h, mv = (-4.5, -2.5 + 9 * (t - S[6] - .1) ** 1.6, 0), 0, 1
    else: s = L0 * (1 - (1 - cl((t - out) / (END - out))) ** 1.35); p, h = pose(R0, s); mv = 1
    HERO.location = (p[0], p[1], p[2] if len(p) > 2 else -.02); HERO.rotation_euler = (0, 0, h); HERO.scale = (hs,) * 3
    look_l = ease(t, .9, .3) * (1 - ease(t, TURN - .7, .25))
    j = hop(t, LAP1 + .05, .45, .5) + hop(t, LAP1 + .55, .4, .35)
    HB.location.z = .035 * abs(math.sin(t * 16)) * mv + j; HB.rotation_euler = (0, 0, .1 * look_l)
    for f in HFC: f.set(t)
    on = t % .5 < .3
    HL[0].hide_render = True; HL[1].hide_render = not (on and (TURN - .9 < t < S[2] or LAP0 < t < LAP1 or t > out))
    jp = hop(t, TURN - .75, .4, .35)
    BOX.location = (p[0], p[1], -60 if p == HIDE else (1.18 + HB.location.z) * hs + jp + .5 * j); BOX.scale = (1.25,) * 3
    BOX.rotation_euler = (0, .12 * math.sin(t * 8) * mv, -.75 * look_l); BXF.set(t, ph=1)
    # 左折待ちのトラック
    b0 = S[1] + 1.7; bt = S[6] + .05
    if t < b0 or t > bt + 2.6: q, bh = HIDE, 0
    elif t < bt: e = 1 - (1 - cl((t - b0) / 1.9)) ** 2; q, bh = (.42, -12 + 9.8 * e + .5 * ease(t, NEAR - .35, .25) - .5 * ease(t, NEAR + .02, .15)), .12 * ease(t, b0 + 1.6, .4)
    else: q, bh = pose(RL, .5 * 8 * (t - bt) ** 2)
    BLUE.location = (q[0], q[1], q[2] if len(q) > 2 else -.02); BLUE.rotation_euler = (0, 0, bh); BLUE.scale = (hs,) * 3
    idle = 1 if S[2] < t < bt else 0
    BB.location.z = .03 * abs(math.sin(t * 22)) * idle + hop(t, NEAR + .05, .3, .3); BB.rotation_euler = (.05 * hop(t, NEAR, .3, 1), .02 * math.sin(t * 30) * idle, 0)
    for f in BFC: f.set(t, sad=S[2] + D[2] * .55 < t < bt, ph=2)
    BL[1].hide_render = True; BL[0].hide_render = not on
    POS["hero"], POS["blue"] = Vector(HERO.location) + Vector((0, 0, 2.2)), Vector(BLUE.location) + Vector((0, 0, 1.5))
    # 排気
    for i, o in enumerate(PUFF):
        c = 1.35; u = ((t + i * c / 9) % c) / c
        if S[2] + .4 < t < bt + .2: o.location = (.42 + .42 + .45 * u + .12 * math.sin(i * 4), -3.2 - .5 * u + .1 * math.cos(i * 7), .3 + 1.0 * u); o.scale = ((.09 + .2 * u) * (1 - u ** 4),) * 3
        else: o.location = HIDE
    # 対向車
    for c in CARS: c[0].location = HIDE
    for i, c in enumerate(CT):
        y = -(t - c) * V
        if -14 < y < 13: r, f = CARS[i % 7]; r.location = (-1.15, y, -.02 + .03 * abs(math.sin(t * 15 + i))); r.scale = (1.12,) * 3; f.set(t, ph=i)
    # 家と目印
    HOUSE.scale = (1, 1, 1 + .04 * math.sin(t * 2 * math.pi / END * 14) + .15 * hop(t, LAP1 + .1, .4, 1)); HF.set(t, ph=3)
    PIN.location = (-2.75, -2.7, 2.05 + .16 * abs(math.sin(t * math.pi / END * 34))); PIN.rotation_euler = (0, 0, .4 * math.sin(t * 2 * math.pi / END * 9)); PIN.scale = (1.05,) * 3
    # 道しるべ：緑=右折だけの道、黄=曲がりたい左
    n = len(DG); sh = LAP0 < t < S[6] + 1.0; sn = lap2(t)
    for i, o in enumerate(DG): u = 1.2 + (i + .5) * (L1 - 1.2) / n; x, y = along(R1, u); o.location = (x, y, .01) if sh and u < sn - .9 else HIDE
    for i, o in enumerate(DY):
        x, y = along(RL, 1.5 + i * .47); o.location = (x, y, .01) if S[2] + D[2] * .3 + i * .05 < t < S[4] - .2 else HIDE
        u = 1 + .45 * max(0, math.sin(t * 7 - i * .7)); o.scale = (u, u, 1)

# 4回の右折の時刻
CORNER = [next(LAP0 + i / 100 for i in range(900) if lap2(LAP0 + i / 100) >= min((math.dist(along(R1, u / 20), c), u / 20) for u in range(int(L1 * 20)))[1]) for c in RAW[1:5]]
json.dump(dict(turn=TURN, lap0=LAP0, lap1=LAP1, near=NEAR, corner=CORNER, cross=CT, out=TURN + .55, home=S[6] + D[6] * .22), open(f"{W}/events.json", "w"))
run(update, dict(hero=lambda: POS["hero"], blue=lambda: POS["blue"], pin=(-2.75, -2.7, 3.7), onc=(-1.1, 1.6, 1.4), **{f"c{i}": (x, y, .1) for i, (x, y) in enumerate(((1.2, -.5), (4.5, -.5), (4.5, -5.0), (-4.5, -5.0)))}))
