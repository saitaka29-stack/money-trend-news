"""夏の夜の川。花火 → 打ち上げ台船 → 商店街（光が空へのぼって花火になる） → 有料席 → ちょうちん10個のうち8個 → また川の花火。
花火は1発=1つの網目で、毎フレーム点の位置だけ書きかえる。時刻は動画の長さで折り返すのでループする"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from emo import *
import numpy as np
s0, s1, s2, s3, s4, s5, s6 = S; TAU = 2 * math.pi
XB, XC, XD = -34, 44, 88          # 台船・商店街・有料席
SEA, wave_ = water("0E2347", rough=.08, bump=.3); GRASS = mat("3E6F58", .95); rr = random.Random(11)

# ---------- 花火 ----------
OV = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], float); OF = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
class Burst:
    def __init__(s, t0, c, R, col, col2=None, n=130, tr=12, life=2.3, ring=False):
        s.t0, s.c, s.R, s.life, s.tr = t0, np.array(c, float), R, life, tr
        i = np.arange(n) + .5; ph = np.arccos(1 - 2 * i / n); th = np.pi * (1 + 5 ** .5) * i
        d = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], 1)
        if ring: a = TAU * i / n; d = np.stack([np.cos(a), .25 * np.sin(a), np.sin(a)], 1)
        s.d = d * (.93 + .07 * np.sin(i * 7.3))[:, None]; s.ws = 1 if not col2 else np.where(np.arange(n) % 2, .62, 1.)[:, None, None]
        me = bpy.data.meshes.new("h"); k = n * tr; me.from_pydata(np.zeros((k * 6, 3)).tolist(), [], [tuple(q + 6 * j for q in f) for j in range(k) for f in OF]); s.me = me
        s.m = [glow(c_, 3 + .001 * t0) for c_ in ((col, col2) if col2 else (col,))]; [me.materials.append(m) for m in s.m]
        if col2: me.polygons.foreach_set("material_index", np.repeat((np.arange(n) % 2), tr * 8).astype(np.int32))
        o = s.o = bpy.data.objects.new("h", me); sc.collection.objects.link(o); o.visible_shadow = o.visible_diffuse = False; s.n = n
        s.r = ball(.16, HIDE, glow("FFE6B0", 3), seg=10); s.r.visible_shadow = s.r.visible_diffuse = False
    def set(s, t):
        a = (t - s.t0 + 1.2) % END - 1.2; s.o.hide_render = not 0 <= a < s.life; s.r.location = HIDE
        if -.95 < a < 0: u = 1 + a / .95; s.r.location = (s.c[0] + .3 * math.sin(a * 9), s.c[1], 1 + (s.c[2] - 1) * (1 - (1 - u) ** 1.8)); s.r.scale = (.8, .8, 3.5 * (1.1 - u) + .6)
        if s.o.hide_render: return 0
        q = np.maximum(0, a - np.arange(s.tr) * .045 * (1 + a)); r = s.R * (1 - np.exp(-3.4 * q)); fall = -.75 * q ** 2 * s.R / 8
        p = s.d[:, None, :] * r[None, :, None] * s.ws; p[..., 2] += fall
        z = .0215 * s.R * np.linspace(1, .3, s.tr) * min(1, a * 9) * (1 if a < 1.0 else max(0, 1 - (a - 1.0) / (s.life - 1.0)) ** .7)
        v = s.c + p[:, :, None, :] + OV[None, None] * z[None, :, None, None]; s.me.vertices.foreach_set("co", v.reshape(-1).astype(np.float32)); s.me.update()
        [strength(m, 5.5 * math.exp(-1.0 * a) + 1.5) for m in s.m]; return math.exp(-2.2 * a) * s.R / 9
G_, P_, B_, W_, R_, V_ = "FFC94A", "FF7FA6", "6FC8FF", "FFF0D0", "FF6A4D", "B78CFF"
FIN = s6 + D[6] * .48                       # 最後の連発
BUR = [Burst(-.45, (0, 42, 17.5), 10.5, G_, R_, 190), Burst(.95, (-6.5, 46, 21), 7.5, B_, W_), Burst(1.75, (6.0, 44, 20), 7.5, P_, G_), Burst(2.6, (-1, 42, 16), 6, V_, B_), Burst(3.2, (4, 48, 21), 7.5, G_),
    Burst(s1 + 2.9, (XB + 1, 34, 22), 9.5, R_, G_, 170),
    Burst(s2 + 2.75, (XC, 30, 21), 10, G_, P_, 180), Burst(s3 + .9, (XC - 5, 34, 23), 6, B_, W_), Burst(s3 + 2.0, (XC + 5, 34, 21), 6.5, P_, G_), Burst(s3 + 3.1, (XC - 1, 34, 25), 6, V_, W_),
    Burst(s4 - .1, (XD + 3, 40, 15), 7.5, G_, B_), Burst(s4 + 1.6, (XD - 4, 44, 16), 6.5, P_, W_), Burst(s4 + 3.0, (XD + 2.5, 44, 17), 7, R_, G_),
    Burst(s6 - .1, (XC + 2, 32, 21), 7.5, G_, W_), Burst(s6 + 1.4, (XC - 3, 32, 22), 7, P_, B_)]
BUR += [Burst(FIN + .55 + k * .3, (x, y, z), r, a, b, 110) for k, (x, y, z, r, a, b) in enumerate(((-6, 46, 21, 7, P_, G_), (6, 46, 24, 7, B_, W_), (0, 44, 27, 7.5, R_, G_), (-5, 46, 14, 5.5, V_, B_), (6.5, 45, 15, 5.5, G_, P_)))]
FLASH = [bulb((x, 6, 13), "FFD9A8", 0, r=3) for x in (0, XB, XC, XD)]

# ---------- 川べりの人たち ----------
def bank(x0):
    box((44, 14, 1.2), (x0, -9.5, .1), GRASS, bevel=.4); box((44, .5, .25), (x0, -2.6, .75), mat("8D93A8", .8))
    for i in range(12): x = x0 - 13 + i * 2.4; h = 1.6 + (i * 7 % 5) * .85; box((2.0, 2, h), (x, 62, h / 2), mat(("26305F", "2E3A6E", "222B57")[i % 3], 1), bevel=0); [box((.3, .05, .4), (x - .55 + k * .55, 60.95, .7 + j * .9), WIN, bevel=0) for k in range(3) for j in range(int(h / .9)) if (i + k * 2 + j) % 3]
    box((60, 5, .7), (x0, 63, .2), mat("1C2748", 1))
for x0 in (0, XD): bank(x0)
CR = []
for i, (x, y, k, c, h, b) in enumerate(((-3.0, -6.0, 1, "5B8DEF", "3A2A22", 0), (-1.6, -6.3, .95, "FF8FA8", "5B3A29", 1), (-2.3, -7.6, .62, "FFD166", "2A211C", 0), (.9, -5.9, 1.02, "7BC29A", "2A211C", 0), (2.2, -6.1, .95, "C6A3F0", "6B4636", 1), (3.6, -6.6, .7, "FF9A6B", "3A2A22", 1), (-4.7, -6.8, .95, "8EA0C8", "E9E6EE", 1), (4.9, -5.6, 1, "4C7FB8", "3A2A22", 0))):
    p = person(c, h, k, bool(b)); p[0].location = (x, y, .7); p[0].rotation_euler.z = math.pi + .15 * math.sin(i * 2); CR.append((p, i))
    box((.98, .8, .16), (0, 0, .72), mat(("F4E7C8", "8A3F5C", "3D5A80")[i % 3], .6), p[1], .06)
    if i % 3 == 1: u = empty((.62, -.1, .75), p[1]); cyl(.27, .03, (0, 0, .35), mat("FFF3DC", .6), u, 0, (math.pi / 2, 0, 0)); cyl(.03, .4, (0, 0, 0), TRUNK, u, v=8)

# ---------- 打ち上げの台船 ----------
BG = empty((XB, 6, 0)); box((11, 7, .9), (0, 0, .25), mat("7A5B49", .8), BG, .12); [box((11.1, .12, .06), (0, -3.4 + i * 1.13, .72), mat("5C4436", .8), BG, 0) for i in range(7)]
def shell(col, k=1, par=None):
    q = empty((0, 0, 0), par); q.scale = (k,) * 3; ball(.72, (0, 0, .72), mat(col, .5, coat=.2), q, seg=32)
    for a in (0, math.pi / 2): bpy.ops.mesh.primitive_torus_add(major_radius=.715, minor_radius=.05, location=(0, 0, .72), rotation=(math.pi / 2, 0, a)); fin(bpy.context.object, mat("FFF3DC", .6), q)
    cyl(.09, .3, (0, 0, 1.55), mat("E8B860", .4), q, v=12); return q, Face(q, 0, -.7, .68, 1.25)
TUBE = []
for i, x in enumerate((-3.6, -1.9, 0, 1.9, 3.6)): cyl(.5, 1.7, (x, 1.7, 1.5), mat("3E4657", .4, .4), BG, .03); cyl(.42, .05, (x, 1.7, 2.36), EYE, BG, 0); cyl(.53, .14, (x, 1.7, 2.2), mat("E8B860", .3, .5), BG)
SH = [shell(c, k) for c, k in (("E4574C", 1.25), ("4C7FB8", .8), ("E0A040", .85))]; FUSE = ball(.13, HIDE, glow("FFF0B0", 6), seg=12)
GRD = person("2F4A7D", "24304F", 1.05); GRD[0].location = (XB + 2.5, 4.1, .72); cyl(.5, .2, (0, 0, 1.98), mat("24304F", .5), GRD[1]); box((.55, .4, .06), (0, -.45, 1.9), mat("1A2440", .4), GRD[1]); [box((.12, .06, .95), (s_ * .22, -.43, .7), glow("E8FF6A", 1), GRD[1], .02) for s_ in (-1, 1)]
WAND = empty((-.6, -.25, .85), GRD[1]); cyl(.075, .85, (0, 0, .5), glow("FF5A4A", 3), WAND, v=14)
COINM = mat("F2B632", .25, .4, emit=.8)
def coin(): q = empty(); cyl(.36, .09, (0, 0, 0), COINM, q, .02, (math.pi / 2, 0, 0)); text("¥", .46, (0, -.055, 0), mat("8A5A10", .5), q); return q
COINS = [coin() for _ in range(16)]

# ---------- 商店街 ----------
box((46, 22, .8), (XC, 8, .1), mat("5D5A72", .9), bevel=.2); box((46, 5.5, .06), (XC, .2, .52), mat("77728C", .85), bevel=0)
SHOP = []; NM = ("さくら屋", "みなと商店", "そら堂")
for i, (x, wc, a1) in enumerate(((-4.0, "F6E0C4", "E4574C"), (0, "E6EDF7", "3F78B8"), (4.0, "F9E3E6", "4E9C78"))):
    q = empty((XC + x, 5, .5)); box((3.7, 3, 3.9), (0, 0, 1.95), mat(wc, .7), q, .12); box((3.9, 3.2, .35), (0, 0, 4.0), mat("8A6A5C", .7), q)
    for k in range(6): box((.62, 1.3, .1), (-1.55 + k * .62, -1.95, 2.28), (mat(a1, .6), mat("FFFFFF", .6))[k % 2], q, .03).rotation_euler.x = .42
    sm = glow(("FFE2A0", "FFE2A1", "FFE2A2")[i], 1); box((3.1, .16, .78), (0, -1.55, 3.3), sm, q, .06); text(NM[i], .56 if i != 1 else .52, (0, -1.65, 3.3), mat("5A2E22", .7), q)
    box((2.9, .06, .62), (0, -1.52, .5), mat("A06E50", .7), q); f = Face(q, 0, -1.56, 1.45, 2.0); SHOP.append((q, f, sm)); [cyl(.26, .3, (s_ * 1.5, -1.9, .2), (mat("FF8E8E", .5), mat("FFD166", .5))[s_ > 0], q, .06) for s_ in (-1, 1)]
    LT = bulb((XC + x, 1.6, 2.6), "FFC98A", 0, r=.6); SHOP[-1] += (LT,)
for i, u in enumerate((-9.5, 9.5)): house(XC + u, 6, .5, 2.4, roof=("5B6FA8", "A86B7C")[i])
for u in (-11, -8.6, 8.6, 11, -5, 5, 0): tree(XC + u, 11 + abs(u) * .1, .5, 2)
def lantern(m, k=1):
    q = empty(); q.scale = (k,) * 3; ball(.34, (0, 0, 0), m, q, (1, 1, 1.15), 24); [cyl(.2, .08, (0, 0, z), EYE, q, .01) for z in (-.38, .38)]; return q
LM = glow("FF9A4A", 2.0); STR = []
for z, y, n in ((5.7, 2.6, 9),):
    for i in range(n): u = -6.4 + i * 1.6; q = lantern(LM); q.location = (XC + u, y, z - .8 * math.cos(u / 6.4 * math.pi / 2)); STR.append((q, i))
    line([(XC - 6.4 + i * .4, y, z + .45 - .8 * math.cos((-6.4 + i * .4) / 6.4 * math.pi / 2)) for i in range(33)], .025, EYE)
GR = dots(110, .13, glow("FFD36B", 4)); GRP = [(rr.uniform(0, 1), rr.randrange(3), rr.uniform(-1.2, 1.2), rr.uniform(0, 6)) for _ in GR]
FK = [person(c, h, k, b) for c, h, k, b in (("5B8DEF", "3A2A22", .85, False), ("FF8FA8", "5B3A29", .82, True), ("FFD166", "2A211C", .6, False), ("7BC29A", "3A2A22", .86, False), ("C6A3F0", "6B4636", .82, True), ("FF9A6B", "2A211C", .6, True))]

# ---------- 有料席 ----------
CH = []; cm = mat("E4574C", .5, coat=.2); box((9.6, 6.4, .06), (XD, -6.4, .74), mat("A33B4A", .9), bevel=0)
for r in range(2):
    for i in range(4):
        q = empty((XD - 3.3 + i * 2.2, -5.0 - r * 2.3, .77)); box((1.15, 1.05, .2), (0, 0, .62), cm, q, .08); b = box((1.15, .2, 1.15), (0, -.5, 1.25), cm, q, .1); [cyl(.06, .6, (u, v, .3), mat("E8B860", .3, .5), q, v=10) for u in (-.45, .45) for v in (-.4, .4)]
        CH.append((q, Face(q, 0, -.6, 1.3, .95), i, r))
for i in range(5): x = XD - 4.8 + i * 2.4; cyl(.09, 1.3, (x, -9.7, 1.4), mat("E8B860", .3, .6)); ball(.15, (x, -9.7, 2.1), mat("E8B860", .3, .6)); (line([(x + 2.4 * k / 12, -9.7, 1.85 - .45 * math.sin(math.pi * k / 12)) for k in range(13)], .06, cm) if i < 4 else None)
SG = empty((XD, -3.3, 1.2)); cyl(.07, 2.6, (0, .1, 1.3), TRUNK, SG); box((2.5, .16, 1.0), (0, 0, 2.7), glow("FFE9B8", .75), SG, .08); text("有料席", .68, (0, -.1, 2.7), mat("A32E3C", .6), SG)
# 10個のちょうちん
OFFM = mat("5A6188", .7); TEN = []
for i in range(10):
    m = glow("FFB04A", 1.9 + .001 * i) if i < 8 else OFFM; q = lantern(m, 2.15); TEN.append((q, m, Face(q, 0, -.335, .02, .72), i))
FFLY = dots(30, .045, glow("FFE9A8", 3)); FP = [(rr.uniform(-6, 6), rr.uniform(-7, 5), rr.uniform(1, 9), rr.uniform(0, 6)) for _ in FFLY]

LAU = s1 + 1.95; TENT = s5 - .35
json.dump(dict(b=[b.t0 for b in BUR], laun=LAU, ten=TENT, fin=FIN), open(f"{W}/events.json", "w"))
def V(*a): return (a[:3], a[3:])
RIV = lambda dx, dz: V(0 + dx * .3, 20, 11.2, dx, -19.5 + dz, 3.4)
def camera(t):
    u = lambda a, b: cl((t - a) / (b - a)); L_ = u(LAU, s2 - .3)
    shots = [(-1, RIV(-1.2 + 2.0 * u(0, s1), 1.8 * u(0, s1))),
        (s1 - .5, V(XB + .2, 5, 2.9 + 11 * L_ ** 1.5, XB - 2.2 + 2.6 * u(s1 - .5, s2), -11.5 - 4 * L_, 3.7)),
        (s2 - .5, V(XC, 5, 3.9 + 3.4 * ease(t, s2 + 1.6, 1.8), XC - 2.4 + 2.6 * u(s2 - .5, s3), -21, 3.4)),
        (s3 - .4, V(XC + .2, 5, 5.2, XC + .8 - 3.2 * u(s3 - .4, s4), -22 + 1.5 * u(s3, s4), 4.4)),
        (s4 - .5, V(XD + .2, 0, 3.0, XD + 2.6 - 3.0 * u(s4 - .5, s5), -22.0 + 1.4 * u(s4, s5), 5.4)),
        (s5 - .45, V(XD, 0, 10.6, XD - .8 + 1.6 * u(s5, s6), -17.5, 8.4)),
        (s6 - .55, V(XC, 5, 6.2 + 1.5 * u(s6, FIN), XC + 2.0 - 2.4 * u(s6, FIN), -19.5, 3.0))]
    v = shots[0][1]
    for a, w in shots[1:]: k = ease(t, a, .95); v = (mix(v[0], w[0], k), mix(v[1], w[1], k))
    k = ease(t, FIN - .1, 1.0); w = RIV(-1.2, -1.6 * (1 - ease(t, FIN, END - FIN))); return mix(v[0], w[0], k), mix(v[1], w[1], k)

def update(t):
    tg, ps = camera(t); look(tg, ps); sky(t, [(0, "night", 0)]); wave_(t if t < FIN + .4 else t - END); c = cam.location.x
    fl = [0, 0, 0, 0]
    for b in BUR: v = b.set(t); i = min(range(4), key=lambda k: abs((0, XB, XC, XD)[k] - b.c[0])); fl[i] += v
    for l, v in zip(FLASH, fl): l.data.energy = 2600 * min(1.8, v)
    fill_l.energy = .75; sun_l.energy = 1.2
    for p, i in CR: walk(p, t, 0, i); p[1].location.z = .05 * abs(math.sin(TAU * 11 * t / END + i)) + (hop(t, FIN + .9 + .1 * i, .4, .25)); p[1].rotation_euler.x = .1; p[1].rotation_euler.y = .04 * math.sin(TAU * 6 * t / END + i * 2)
    # 台船
    BG.location.z = .08 * math.sin(t * 1.8); gone = t > LAU + .32
    for i, (q, f) in enumerate(SH):
        q.location = ((XB - .2, XB - 2.7, XB - 4.1)[i], (3.6, 3.9, 4.4)[i], .72 + hop(t, s1 + .3 + i * .15, .4, .3) + hop(t, s1 + 1.0 + i * .15, .4, .25)); f.set(t, ph=i)
        if i == 0: k = ease(t, LAU - .55, .5); z = 1.9 * math.sin(math.pi * k * .72); q.location = Vector((XB - .2 + .2 * k, 3.6 + 4.1 * k, .72 + z * 1.4 + BG.location.z)) if not gone else Vector(HIDE); q.scale = (1.25 - .7 * k,) * 3
    a = t - LAU; FUSE.location = (XB, 7.7, 2.4 + 26 * a * (1.2 - .3 * a)) if .1 < a < .95 else HIDE; FUSE.scale = (1.5, 1.5, 5)
    walk(GRD, t, .25, 1); WAND.rotation_euler = (0, -.5 + .75 * math.sin(t * 6), 0)
    for i, q in enumerate(COINS):
        k = ((t - s1) * .5 + i / 16) % 1; on = s1 - .2 < t < s2 - .1; q.location = (XB + 4.4 * math.sin(i * 2.4), 6.6 + 1.5 * math.cos(i * 1.7), 2.2 + 8.5 * k) if on and t > s1 + D[1] * .42 - .3 * (i % 3) else HIDE; q.rotation_euler.z = t * 3 + i; q.scale = (1.25 * min(1, 5 * k, 4 * (1 - k)) + .01,) * 3
    # 商店街
    for i, (q, f, m, lt) in enumerate(SHOP):
        v = .12 + ease(t, s2 - .1 + i * .28, .3); n = 1 + .5 * (ease(t, s3 + .2 + i * .25, .2) - ease(t, s3 + .5 + i * .25, .4)); strength(m, .6 * v * n); lt.data.energy = 120 * v; f.set(t, ph=i)
        s_ = 1 + .05 * math.sin(TAU * t / .9 + i * 2); q.scale = (1 + (1 - s_) * .5, 1, s_); q.location.z = .5 + hop(t, s2 + i * .28, .4, .35) + hop(t, s3 + .2 + i * .25, .4, .3)
    strength(LM, 2.0 * (.15 + ease(t, s2 + .5, .5)))
    for q, i in STR: q.rotation_euler.y = .12 * math.sin(t * 2 + i)
    BC = (XC, 30, 21)
    for i, (o, (d, k, x, h)) in enumerate(zip(GR, GRP)):       # 店の光が空にのぼって花火になる
        up = s2 + .85 + d * .95; e = ease(t, up, .95); A_ = (XC + (-4.3, 0, 4.3)[k] + x, 3.0, 2.0 + 1.6 * abs(math.sin(h))); on = up < t < up + .95
        if s6 - .2 < t < FIN: up = s6 + d * 1.6; e = ((t - up) / 1.6) % 1; on = t > up
        p = mix(A_, BC, e); o.location = (p[0] + .8 * math.sin(e * 5 + h) * (1 - e), p[1], p[2] + 2 * math.sin(math.pi * e)) if on else HIDE; o.scale = (.8 + 1.0 * e,) * 3
    for i, f in enumerate(FK):
        q = f[0]; dr = 1 if i % 2 else -1; go = cl((t - s3 + .5) / 2.6); x1 = (-4.9, -3.2, -.6, 1.0, 3.4, 4.8)[i]; k = 1 - (1 - go) ** 2; vis = s3 - .5 < t < s4 + .5 or s6 - .7 < t < FIN + .8
        if t > s6 - .7: k = 1
        q.location = (XC + x1 - dr * 9 * (1 - k), .8 + (i % 3) * .5 - 1.4, .55) if vis else HIDE; walk(f, t * 1.2, cl(3 * (1 - k)), i); q.rotation_euler.z = (dr * 1.1) * (1 - ease(k, .75, .25)) + (math.pi * .97 if t > s6 - .7 else .15 * dr) * ease(k, .75, .25)
        f[1].location.z += hop(t, s3 + 2.7 + i * .12, .4, .25)
    # 有料席
    for q, f, i, r in CH: k = back(t, s4 - .25 + (i + r * 2) * .12, .4); q.scale = (max(.01, k),) * 3; f.set(t, ph=i + r); q.location.z = .77 + hop(t, s4 + 2.0 + i * .12 + r * .1, .4, .3)
    SG.scale = (max(.01, 1.75 * back(t, s4 + D[4] * .5, .35) * (1 - ease(t, s5 - .45, .35))),) * 3
    for q, m, f, i in TEN:
        x, z = (i % 2 - .5) * 3.0, 15.9 - (i // 2) * 1.9; e = back(t, TENT + i * .05, .5); on = TENT < t < s6 - .1; q.location = (XD + x, -1, z - 3 * (1 - e) + .1 * math.sin(t * 2 + i)) if on else HIDE; q.rotation_euler.y = .06 * math.sin(t * 2.4 + i); f.set(t, ph=i % 3, sad=i > 7)
        if i < 8: strength(m, .1 + 1.5 * ease(t, s5 + .5 + i * .14, .15))
    for o, (x, y, z, h) in zip(FFLY, FP): bx = min((0, XB, XC, XD), key=lambda k: abs(k - c)); o.location = (bx + x + .5 * math.sin(TAU * 3 * t / END + h), y, z + .4 * math.sin(TAU * 4 * t / END + h * 2)); o.scale = (max(0, math.sin(TAU * 7 * t / END + h * 3)) + .01,) * 3
run(update, dict(sh0=(XC - 4.3, 3, 4.8)))
