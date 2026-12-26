"""手紙が、夕焼けの海 → 夜の山道 → 夜明けの船 → 光の橋 → 150年前 → 島の家 → また夕焼けの海、と旅する。
右(+x)へずっと進むひとつづきの世界。最後の海は最初の海と同じ形なので、ループする"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from emo import *

X1, X2, X3, X4, X5, X6 = 34, 68, 104, 142, 176, 212     # 山道・船・光の橋・150年前・島・最後の海
SEA, wave_ = water()
GRASS, SAND, ROAD = mat("4E8F6A", .9), mat("E9CFA0", .9), mat("59607A", .8)
PAPER, RED = mat("FFF6E4", .55, emit=.22), mat("E4504C", .5)

def letter(k=1, face=True):
    q = empty(); q.scale = (k,) * 3
    box((1.3, .14, .88), (0, 0, 0), PAPER, q, .05)
    line([(-.62, -.08, .4), (0, -.08, .02), (.62, -.08, .4)], .012, mat("D9B98C", .7), q)
    box((.24, .03, .29), (.46, -.08, .22), mat("FF7A6B", .5), q, .01); text("110", .1, (.46, -.105, .22), WHITE, q)
    f = Face(q, -.02, -.08, .0, .95) if face else None; wg = []
    for s in (-1, 1):
        h = empty((s * .62, .04, .1), q); w = ball(.3, (s * .27, 0, .06), mat("FFFFFF", .5, emit=.15), h, (1.05, .22, .6)); wg.append((h, s))
    return q, f, wg
LET, LF, LW = letter()

# 島（最初と最後に同じものを置く）
def island(x, y, k=1):
    hill(4 * k, (x, y, -.3), GRASS, (1.5, 1, .55)); hill(5 * k, (x, y, -.4), SAND, (1.5, 1, .14))
    for i, (u, v, z) in enumerate(((-2.4, -2.9, 1.0), (.2, -3.2, 1.0), (2.6, -2.8, 1.0))): house(x + u * k, y + v * k, z * k * .75, .75 * k, roof=("C65B4B", "4C7FB8", "E0A040")[i])
    for u, v in ((-4, -1.8), (-1.2, -2.5), (1.5, -2.5), (4, -1.6)): tree(x + u * k, y + v * k, .9 * k, k)
for bx in (0, X6): island(bx + 5.5, 34); hill(9, (bx - 13, 70, -.5), mat("7A6BA8", 1), (1.6, 1, .5)); hill(8, (bx + 15, 78, -.5), mat("8E78B0", 1), (1.7, 1, .6))
SUN = ball(4.2, HIDE, glow("FFE2A8", 2.6), seg=40); SUN.visible_diffuse = False

# 山道とトラック
box((27, 34, .6), (X1, 12, -.02), GRASS, bevel=.25); box((27.2, 2.6, .06), (X1, -.4, .3), ROAD, bevel=0)
for i in range(14): box((.9, .12, .03), (X1 - 12.6 + i * 1.95, -.4, .34), mat("F4E7C8", .7), bevel=0)
for i, (u, v, r, c) in enumerate(((-9, 15, 7, "3E5F8A"), (0, 19, 9, "35527E"), (9, 15, 7.5, "426894"), (-4, 11, 4.6, "3E7A6C"), (5, 11, 4.8, "356E63"))): cone(r, r * 1.5, (X1 + u, v, r * .72), mat(c, .9), v=9, r2=r * .06)
for i in range(16):
    x = X1 - 12.4 + i * 1.65; tree(x + random.uniform(-.3, .3), random.uniform(1.8, 3.6), .25, random.uniform(.8, 1.25))
for u, v in ((-5.5, 5.2), (2.4, 5.4), (8.6, 5.0)): house(X1 + u, v, .25, 1.15)
TRK = empty(); TB = empty((0, 0, 0), TRK); TR = mat("FF6B5E", .35, coat=.5)
box((2.3, 1.35, .3), (-.35, 0, .55), mat("FFF1DA", .5), TB); box((2.3, .1, .5), (-.35, .63, .9), mat("FFF1DA", .5), TB); box((2.3, .1, .34), (-.35, -.63, .82), mat("FFF1DA", .5), TB)
box((1.05, 1.35, 1.35), (1.35, 0, 1.05), TR, TB, .2); box((.62, .03, .42), (1.45, -.68, 1.42), mat("BFE3FF", .1, emit=.4), TB); TF = Face(TB, 1.4, -.69, .9, .85)
WH = [cyl(.33, .26, (x, y, .33), EYE, TRK, .05, (math.pi / 2, 0, 0)) for x in (-.9, 1.25) for y in (-.6, .6)]; [cyl(.15, .3, (x, -.62, .33), WHITE, TRK, .02, (math.pi / 2, 0, 0)) for x in (-.9, 1.25)]
ball(.13, (1.9, -.42, .8), glow("FFF0B0", 6), TB); HL = bulb((3.0, -.6, .9), "FFE2A0", 260, TRK, .1)
for i in range(4): box((.8, .12, .55), (-1.1 + i * .5, .15 * (i % 2), .98), (PAPER, mat("BFE3FF", .5), mat("FFD5DC", .5), PAPER)[i], TB, .03).rotation_euler = (0, .15 * (-1) ** i, .1)

# 船
SHP = empty(); SB = empty((0, 0, 0), SHP)
prism([(-2.6, 1.2), (2.9, 1.35), (2.1, -.25), (-2.1, -.25)], 1.9, (0, 0, 0), mat("F7F3EA", .4, coat=.3), SB, .15); prism([(-2.35, .35), (2.44, .35), (2.12, -.28), (-2.12, -.28)], 1.96, (0, 0, 0), mat("3A6FB0", .4, coat=.3), SB, .1)
box((2.2, 1.3, 1.0), (-.6, 0, 1.75), mat("FFFFFF", .4), SB, .12); box((1.3, 1.1, .7), (-.7, 0, 2.55), mat("FFFFFF", .4), SB, .12); cyl(.3, .9, (-1.0, 0, 3.2), TR, SB); cyl(.31, .2, (-1.0, 0, 3.45), WHITE, SB)
SF = Face(SB, 1.35, -.98, .82, 1.3); [cyl(.15, .06, (x, -.66, 1.8), WIN, SB, .02, (math.pi / 2, 0, 0)) for x in (-1.25, -.65, -.05)]
SMK = [ball(.3, HIDE, mat("FFFFFF", .9, emit=.25), seg=16) for _ in range(11)]
hill(7, (X2 - 6, 62, -.4), mat("A79BD0", 1), (1.7, 1, .5)); hill(9, (X2 + 14, 74, -.4), mat("B9ACD8", 1), (1.7, 1, .45))
GULL = []
for i in range(4):
    g = empty(); GULL.append((g, [(empty((0, 0, 0), g), s) for s in (-1, 1)]))
    for h, s in GULL[-1][1]: ball(.28, (s * .26, 0, 0), WHITE, h, (1, .32, .12), 14)
    ball(.12, (0, 0, 0), WHITE, g, (.9, 1.7, .8), 14)

# 光の橋：手前が町、奥が遠い島
box((18, 11, .5), (X3, 1.6, 0), GRASS, bevel=.3); box((18.6, 11.6, .3), (X3, 1.6, -.02), SAND, bevel=.12)
TOWN = [(-3.6, 1.0, 1.05, "4C7FB8"), (-1.1, -.6, 1.0, "C65B4B"), (1.6, -.5, 1.05, "E0A040"), (3.9, 1.1, 1.0, "5B9A78"), (-2.6, 4.2, 1.1, "C65B4B"), (2.8, 4.3, 1.1, "8A6BB8")]
for u, v, k, r in TOWN: house(X3 + u, v, .22, k, roof=r)
for u, v in ((-5, 3.4), (5.2, 3.5), (-4.9, -1.4), (5.0, -1.6), (.3, 1.9), (0, 5.6)): tree(X3 + u, v, .22, 1)
BI = (X3 + 6.5, 31); hill(4.4, (*BI, -.3), GRASS, (1.3, 1, .5)); hill(5.4, (*BI, -.4), SAND, (1.3, 1, .14)); house(BI[0], BI[1] - 3.6, .75, 1.5); tree(BI[0] - 2.6, BI[1] - 2.9, .7, 1.4); tree(BI[0] + 2.6, BI[1] - 2.9, .7, 1.4)
BA, BB = (X3, 5.4, 1.3), (BI[0], BI[1] - 4.4, 1.6); GOLD = glow("FFD36B", 4)
NB = 240; BR = dots(NB, .1, GOLD)
JOB = [(i, j) for i, j in ((0, 1), (1, 2), (2, 3), (4, 0), (3, 5), (5, 4), (1, 4), (2, 5), (0, 4), (3, 2))]
HOP = []
for n, (i, j) in enumerate(JOB):
    q = empty(); c = ("FFF6E4", "FFD5DC", "CDEBFF", "FFF0B8", "D9F2D0")[n % 5]; box((.62, .08, .42), (0, 0, 0), mat(c, .5, emit=.2), q, .03); line([(-.3, -.05, .19), (0, -.05, .0), (.3, -.05, .19)], .012, mat("C99B70", .7), q)
    HOP.append((q, Face(q, 0, -.05, -.02, .42, cheeks=False), n, i, j))
SPK = dots(40, .085, GOLD)

# 150年前
box((30, 26, .6), (X4, 9, -.02), mat("7B6A55", .95), bevel=.25); box((30.2, 3, .05), (X4, -.4, .3), mat("B79E78", .95), bevel=0)
for i, u in enumerate((-10, -4.4, 1.6, 7.6)):
    q = empty((X4 + u, 4.4, .28)); box((4.4, 2.2, 1.7), (0, 0, .85), mat("6A4A38", .9), q); prism([(-2.7, 0), (2.7, 0), (1.9, .95), (-1.9, .95)], 2.9, (0, 0, 1.7), mat("3C3A48", .8), q, .06)
    for k in range(4): box((.85, .05, 1.0), (-1.5 + k, -1.12, .75), WIN if (i + k) % 3 else mat("E8D5B0", .8), q, .01); [box((.035, .07, 1.0), (-1.5 + k + w, -1.14, .75), TRUNK, q, 0) for w in (-.2, 0, .2)]
for u in (-12.6, -7.2, -1.4, 4.7, 10.6): cyl(.12, 2.6, (X4 + u, 2.4, 1.5), TRUNK, v=10); [ball(.75 - j * .12, (X4 + u + (-1) ** j * .3, 2.4, 2.4 + j * .55), TREES[2], None, (1.3, .9, .5), 16) for j in range(3)]
MOON = ball(1.7, (X4 + 7.5, 40, 13), glow("FFE9C0", 1.7), seg=40)
RUN = person("32508C", "2A211C", 1.12); cone(.72, .42, (0, .03, 1.95), mat("D8B878", .8), RUN[1], 28)
RP = empty((.0, -.35, 1.05), RUN[1]); line([(-1.0, 0, .05), (1.0, 0, .05)], .045, TRUNK, RP); box((.62, .5, .62), (-.85, 0, -.28), mat("24232B", .5), RP, .05); text("郵便", .2, (-.85, -.265, -.28), WHITE, RP)
LAN = empty((.9, 0, 0), RP); ball(.26, (0, 0, -.38), glow("FFB65C", 3.2), LAN, (1, 1, 1.25)); LB = bulb((.1, -.5, -.3), "FFB060", 130, LAN)

# 島の家とおばあちゃん
hill(9, (X5, 5.6, -.5), GRASS, (1.5, 1, .17)); hill(10.6, (X5, 5.2, -.55), SAND, (1.45, 1, .1))
hq = house(X5 + 1.9, 5.6, .85, 2.0, "FFF1DA", "4C7FB8"); [tree(X5 + u, v, .8, k) for u, v, k in ((-3.6, 7, 1.7), (5.4, 6.5, 1.5), (-5.6, 5.2, 1.3), (-1.6, 9, 1.8))]
cyl(.36, 1.5, (X5 - 2.0, 1.9, 1.6), RED, bevel=.08); ball(.4, (X5 - 2.0, 1.9, 2.36), RED, scale=(1.1, 1.1, .5)); box((.42, .06, .09), (X5 - 2.0, 1.53, 2.02), EYE); PF = Face(empty(), X5 - 2.0, 1.52, 1.72, .75)
GMA = person("9A6BB8", "E9E6EE", 1.15, True); GMA[0].location = (X5 + .35, .6, .8); GMA[0].rotation_euler.z = -.12
for s in (-1, 1): bpy.ops.mesh.primitive_torus_add(major_radius=.14, minor_radius=.014, location=(s * .22, -.53, 1.42), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, mat("5A4A6A", .4), GMA[1])
bulb((X5 + .9, 3.2, 2.4), "FFC27A", 170, r=.5)
HEART = []
for i in range(5):
    q = empty(); [ball(.13, (s * .085, 0, .05), glow("FF7D8E", 1.4), q, seg=14) for s in (-1, 1)]; cone(.185, .25, (0, 0, -.1), glow("FF7D8E", 1.4), q).rotation_euler.x = math.pi; q.children[-1].scale.y = .6; HEART.append(q)
MOTE = dots(46, .032, glow("FFE9B8", 3)); rr = random.Random(3); MP = [(rr.uniform(-6, 6), rr.uniform(-3, 9), rr.uniform(.8, 9), rr.uniform(0, 6)) for _ in MOTE]

s0, s1, s2, s3, s4, s5, s6 = S; END_ = END
FLY = s6 + D[6] * .5                       # 島を飛び立つ
KEYS = [(0, (0, 0, 3.0)), (s1 - .75, (3.2, 0, 3.2)), (s1 + .25, (X1 - 4.2, -.1, 1.98)), (s2 - .55, (X1 + 4.8, -.1, 1.98)), (s2 + .4, (X2 - 1.6, -.35, 2.9)), (s3 - .75, (X2 + 3.4, -.35, 2.9)),
        (s3 + .35, (X3, -3.2, 3.0)), (s4 + .5, (X3, -2.6, 3.4)), (s4 + 1.1, (X3, 5.2, 2.6)), (s5 - .55, None), (s5 + .4, (X4 - 3.0, -1.0, 3.9)), (s6 - .55, (X4 + 3.2, -1.0, 3.9)), (s6 + .45, (X5 + .35, -.6, 1.62)), (FLY, (X5 + .35, -.6, 1.62)), (END_ - .001, (X6, 0, 3.0))]
def lpos(t):
    if t > FLY: e = ease(t, FLY, END - FLY - .02); p = mix((X5 + .35, -.6, 1.62), (X6, 0, 3.0), e); return (p[0], p[1], p[2] + 1.6 * math.sin(math.pi * e))
    if s4 + 1.1 <= t < s5 - .5: return tuple(a + b for a, b in zip(bez(BA, BB, 5.2, ease(t, s4 + 1.1, D[4] - 1.2) * .97), (0, 0, .55)))
    if t >= s5 - .5 and t < s5 + .4: e = ease(t, s5 - .5, .9); return mix((X3 + 8, 4, 9), (X4 - 3.0, -1.0, 3.9), e)
    k = [q for q in KEYS if q[1]]; return keyed(t, k)
def V(x, y, z, a, b, c): return ((x, y, z), (a, b, c))
# (注視点, カメラ)。1つの場面の中でもゆっくり動かし続ける
def camera(t):
    e = lambda a, b: ease(t, a, b - a); lx = lpos(t)[0]; u = lambda a, b: cl((t - a) / (b - a))
    shots = [(-1, V(lx + .3, 0, 3.35, lx - 1.2 + 1.6 * u(0, s1), -8.6, 2.5)),
        (s1 - .7, V(lx + .4, 0, 2.7, lx + 2.4 - 1.8 * u(s1, s2), -10.5, 3.0)),
        (s2 - .5, V(X2 + .5 + 1.2 * u(s2, s3), 0, 2.9, X2 + 4.2 - 3.4 * u(s2, s3), -14.5, 3.6)),
        (s3 - .7, V(X3 + .4, 8, 2.2, X3 - 4.5 - 2.5 * u(s3, s4), -16 + 1.0 * u(s3, s4), 9.5)),
        (s4 + .1, V(X3 + 1.2 - .6 * u(s4, s5), 14, 3.6, X3 - 10 - 2 * u(s4, s5), -13 + 4 * u(s4, s5), 9.5 + 1.0 * u(s4, s5))),
        (s5 - .5, V(X4 - 1.6 + 4.2 * u(s5, s6), 0, 3.1, X4 - .2 + 2.6 * u(s5, s6), -12.0, 2.5)),
        (s6 - .5, V(X5 + .1, .5, 2.55, X5 - 1.9 + 1.6 * u(s6, FLY), -9.2, 3.0))]
    v = shots[0][1]
    for a, w in shots[1:]: k = ease(t, a, .95); v = (mix(v[0], w[0], k), mix(v[1], w[1], k))
    k = ease(t, FLY + .1, END - FLY - .15); w = V(X6 + .3, 0, 3.35, X6 - 1.2, -8.6, 2.5); return mix(v[0], w[0], k), mix(v[1], w[1], k)
SK = [(0, "sunset", 0), (s1 - .7, "night", .9), (s2 - .5, "dawn", 1.0), (s3 - .7, "dusk", .9), (s5 - .5, "sepia", .8), (s6 - .5, "sunset", .8)]
json.dump(dict(fly=FLY), open(f"{W}/events.json", "w"))

def update(t):
    tg, ps = camera(t); look(tg, ps); sky(t, SK); w = t if t < s5 else t - END; wave_(w, 0 if t < s5 else X6)
    cx = cam.location.x; dawn = s2 - .1 < t < s3 - .2
    SUN.location = ((cx if t < s6 else X6 - 1.2) - (20 if not dawn else -14) + (0 if t < s6 - .2 else 0), 150, 8 if not dawn else 12)
    if s1 - .1 < t < s2 - .1 or s3 - .3 < t < s6 - .1: SUN.location = HIDE
    # 手紙
    p = lpos(t); q = lpos(min(t + .04, END - .001)); vx = (q[0] - p[0]) / .04 if t < END - .05 else 0; k = .85
    air = 1 - .9 * (ease(t, s1, .3) - ease(t, s2 - .5, .3))
    LET.location = (p[0], p[1], p[2] + .13 * math.sin(t * 2 * math.pi * 11 / END) * air); LET.scale = ((k if not s4 + .5 < t < s5 - .5 else 1.35),) * 3
    if s3 + .1 < t < s4 + 1: LET.scale = (1.15,) * 3
    LET.rotation_euler = (0, .1 * math.sin(t * 2 * math.pi * 7 / END) + min(.3, max(0, vx) * .012), -.08); LF.set(t)
    for h, s in LW: h.rotation_euler.y = -s * (.35 + .5 * math.sin(t * 2 * math.pi * round(3.2 * END) / END) * air * (1 if not s6 + .4 < t < FLY else .3))
    # トラック
    tx = p[0] + .35 if s1 + .1 < t < s2 - .45 else keyed(t, [(s1 - .7, (X1 - 7.0,)), (s1 + .25, (X1 - 3.85,))])[0] if t < s1 + .3 else X1 + 5.15 + (t - s2 + .45) * 2
    b = .05 * abs(math.sin(t * 13)); TRK.location = (tx, -.4, .33); TB.location.z = b; TB.rotation_euler.y = .015 * math.sin(t * 9); TF.set(t, ph=2)
    # 船
    sx = X2 + 1.0 * (t - s2 - D[2] / 2) * .5 + .6; SHP.location = (sx, .6, .1); SB.rotation_euler = (.03 * math.sin(t * 1.7), .06 * math.sin(t * 2.1), 0); SB.location.z = .12 * math.sin(t * 2.1 + 1); SF.set(t, ph=1)
    for i, o in enumerate(SMK): a = (t * .5 + i / 11) % 1; o.location = (sx - 1.0 - 2.6 * a + .18 * math.sin(i * 2.1), .6, 3.85 + 1.9 * a + .15 * math.sin(i * 3.7)); o.scale = ((.55 + 1.3 * a) * (1 - a ** 3) + .01,) * 3
    for i, (g, hs) in enumerate(GULL):
        g.location = (X2 - 2.4 + i * 1.6 + (t - s2) * .5, 2 + i * 1.3, 6.2 + .5 * math.sin(t * 1.5 + i * 2) + (i % 2)); g.rotation_euler.z = -.3; g.scale = (1.5,) * 3
        for h, s in hs: h.rotation_euler.y = -s * (.1 + .5 * math.sin(t * 8 + i * 2))
    # 町の手紙。家から家へ飛ぶたび、橋の光が増える
    on = s3 - .3 < t < s5
    grow = ease(t, s3 + .7, s4 + .9 - s3 - .7) if on else 0
    for q_, f, n, i, j in HOP:
        A_, B_ = TOWN[i], TOWN[j]; a = ((t - s3) * .62 + n * .37) % 1; e = ease(a, .05, .9); f.set(t, ph=n)
        q_.location = bez((X3 + A_[0], A_[1] - .5, 2.0), (X3 + B_[0], B_[1] - .5, 2.0), 1.7, e) if on else HIDE; q_.rotation_euler = (0, .25 * math.sin(t * 5 + n), 0); q_.scale = (min(1, 8 * a, 8 * (1 - a)) + .001,) * 3
    for i, o in enumerate(BR):
        s = (i + .5) / NB; o.location = bez(BA, BB, 5.2, s) if grow > s else HIDE
        j = i % 3 - 1; o.location.x += .55 * j; o.location.z -= .25 * abs(j); u = .7 + .5 * math.sin(t * 4 - i * .22); o.scale = (u * (1 + s * .8),) * 3
    for i, o in enumerate(SPK):
        A_ = TOWN[i % 6]; a = ((t - s3) * .55 + i * .173) % 1; o.location = bez((X3 + A_[0], A_[1], 2.2), BA, 2.0, a) if on and t > s3 + .4 else HIDE
    # 150年前
    RUN[0].location = (X4 - 3.4 + 6.4 * cl((t - s5 + .3) / (s6 - s5 + .1)), -.6, .33); walk(RUN, t * 1.35); RUN[0].rotation_euler.z = .35; LAN.rotation_euler.y = .3 * math.sin(t * 9)
    # おばあちゃん
    walk(GMA, t, 0); hp = hop(t, s6 + .5, .4, .2) + hop(t, s6 + .95, .4, .15); GMA[1].location.z = hp + .02 * math.sin(t * 3); GMA[1].rotation_euler = (0, .05 * math.sin(t * 2.2), .5 * ease(t, FLY + .1, .5)); PF.set(t, ph=1)
    for i, o in enumerate(HEART):
        a = (t - s6 - .55 - i * .22) / 1.5; o.location = (X5 + .5 + .5 * math.sin(i * 2.3), -.3, 3.1 + 1.9 * a) if 0 < a < 1 else HIDE; o.scale = (1.4 * math.sin(math.pi * cl(a)) + .01,) * 3; o.rotation_euler.z = 0
    for o, (x, y, z, h) in zip(MOTE, MP):
        o.location = (cx + ((x - (cx if t < s5 else cx - X6) * .55) % 12 - 6), y - 2, z + .4 * math.sin(2 * math.pi * 5 * t / END + h)); o.scale = (.7 + .5 * math.sin(2 * math.pi * 12 * t / END + h),) * 3
run(update, dict(town=(X3, -1, 1.0), isle=(BI[0], BI[1] - 4, 4.6)))
