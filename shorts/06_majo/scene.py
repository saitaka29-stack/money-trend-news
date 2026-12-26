"""魔女の森の夜。切り株の上で1人でがんばる大魔女と、下で流れ作業をする見習い10人の対決"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

def cone(r, h, loc, m, parent=None, rot=(0, 0, 0), v=32, r2=0, bevel=0): return tube(r, r2, h, loc, m, parent, bevel, rot, v)
GOLD, WOOD, DWOOD = mat("FFC21A", .28, .25, coat=.5), mat("C07A42", .6), mat("7A4526", .6)
STRAW, STEEL, SPARK = mat("FFCF5A", .7), mat("D5DDEA", .22, .5), mat("FFF27A", .3, emit=1.6)
GRASS, SOFT = mat("3E9C86", .85), mat("FFF3E2", .7)
SKIN = [mat(c, .5) for c in ("FFD3AE", "B97A50", "FFE3C8", "8C5A3C", "E9B08A", "FFCF9E")]
HAIR = [mat(c, .5) for c in ("F0563F", "3E2A63", "FFB400", "5B3A29", "FF8FB5")]
CUT, TIE, MAG = mat("2EC4B6", .5), mat("FF8E3C", .5), mat("FF5FA8", .5)

# 夜空
nt = wd.node_tree; nd, lk = nt.nodes, nt.links
tc, sp, rp, b2, lp, mx = (nd.new("ShaderNode" + n) for n in ("TexCoord", "SeparateXYZ", "ValToRGB", "Background", "LightPath", "MixShader"))
mr = nd.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -.35; mr.inputs[2].default_value = .4
for a, b in ((tc.outputs["Generated"], sp.inputs[0]), (sp.outputs[2], mr.inputs[0]), (mr.outputs[0], rp.inputs[0]), (rp.outputs[0], b2.inputs[0]), (lp.outputs["Is Camera Ray"], mx.inputs[0]), (bg.outputs[0], mx.inputs[1]), (b2.outputs[0], mx.inputs[2])): lk.new(a, b)
lk.new(mx.outputs[0], next(n for n in nd if n.type == "OUTPUT_WORLD").inputs[0]); rp.color_ramp.elements.new(.5)
def sky(cs):
    for e, p, c in zip(rp.color_ramp.elements, (0, .5, 1), cs): e.position = p; e.color = srgb(c)
NIGHT, OLD, DARK = ("F08BB4", "7C5BD0", "2A2C78"), ("C99B6B",) * 3, ("4A4358",) * 3

# ---------- 森 ----------
box((60, 44, .4), (0, 14, -.2), GRASS, bevel=0)
cyl(4.6, .06, (0, -.6, .02), mat("63B898", .85), bevel=.02, v=64)
rn = random.Random(5)
def tree(x, y, k):
    cyl(.3 * k, 3 * k, (x, y, 1.5 * k), DWOOD, v=14)
    for z, r, c in ((2.6, 1.5, "2F6F78"), (3.7, 1.2, "3A8488"), (4.7, .85, "46999A")): cone(r * k, 1.7 * k, (x, y, z * k), mat(c, .8), v=12)
for x, y, k in ((-4.4, 6.5, 1.25), (4.5, 7, 1.35), (-6.2, 10, 1.7), (6.4, 11, 1.7), (-3.9, 14, 1.8), (4.0, 15, 1.9), (-5.2, 2.6, .8), (5.3, 2.8, .85)): tree(x, y, k)
ball(2.3, (.2, 21, 5.0), mat("FFF1B0", .8, emit=.9))
for i in range(46): ball(rn.uniform(.05, .11), (rn.uniform(-13, 13), 32, rn.uniform(5, 26)), mat("FFFBE0", .5, emit=2), seg=8)
def pumpkin(x, y, k):
    o = empty((x, y, 0)); o.scale = (k,) * 3; m = mat("FF8A2A", .45, coat=.4)
    for i in range(6): a = i * math.pi / 3; ball(.36, (.24 * math.cos(a), .24 * math.sin(a), .36), m, o, (1, 1, 1.0))
    cyl(.06, .25, (0, 0, .78), mat("3A7D44", .6), o, v=10); return Face(o, 0, -.6, .42, 1.2)
PUM = [pumpkin(*a) for a in ((-3.6, .5, 1.0), (3.75, -.4, 1.15), (3.4, 3.3, .8), (-3.4, 3.6, .85))]
for x, y, k, c in ((-3.3, -2.6, .7, "FF5FA8"), (3.3, -2.9, .6, "5CE1E6"), (-4.2, -1.4, 1.0, "5CE1E6"), (4.4, -2, .9, "FF5FA8")):
    cyl(.15 * k, .8 * k, (x, y, .4 * k), SOFT); ball(.55 * k, (x, y, .78 * k), mat(c, .4, emit=.35, coat=.4), scale=(1, 1, .62))
FFLY = [ball(.05, HIDE, SPARK, seg=8) for _ in range(16)]; FP = [(rn.uniform(-4, 4), rn.uniform(-1, 7), rn.uniform(1.2, 5), rn.uniform(0, 6)) for _ in FFLY]
# 大魔女の切り株
SY, SZ = 6.0, 3.0
cyl(2.45, SZ, (0, SY, SZ / 2), mat("8A5530", .8), bevel=.12, v=48); cyl(2.25, .06, (0, SY, SZ + .02), mat("EBC48C", .8), v=48)
for r in (.7, 1.3, 1.85): cyl(r, .012, (0, SY, SZ + .056 + (2 - r) * .006), mat("EBC48C" if r != 1.3 else "D9AC70", .8), v=48, bevel=0)
for a in (-1.0, -.35, .3, .95): ball(.5, (2.5 * math.sin(a), SY - 2.5 * math.cos(a), .1), mat("8A5530", .8), scale=(.8, 1.1, 1.1))
def table(x0, x1, y, z, m=WOOD, w=.7):
    box((x1 - x0, w, .12), ((x0 + x1) / 2, y, z + .62), m, bevel=.04)
    for x in (x0 + .15, x1 - .15): box((.12, w * .8, .6), (x, y, z + .3), DWOOD)
table(-1.7, 1.7, SY - 1.1, SZ)

# ---------- ほうき ----------
def broom(parent=None):
    """枝・穂・ひも・魔法の星を別々に出し入れできる"""
    o = empty((0, 0, 0), parent); o2 = empty((0, 0, 0), o)
    cyl(.045, 1.05, (.2, 0, 0), WOOD, o, .01, (0, math.pi / 2, 0), 12)
    cone(.21, .5, (-.42, 0, 0), STRAW, o2, (0, math.pi / 2, 0), 16, .07); cyl(.1, .1, (-.2, 0, 0), mat("E63946", .5), o2, .01, (0, math.pi / 2, 0), 16)
    st = empty((0, 0, 0), o)
    for x, z in ((-.5, .3), (.1, .26), (.6, .22)): s = tube(.085, .0, .05, (x, -.1, z), SPARK, st, 0, (math.pi / 2, 0, 0), 5)
    return o, o2, st
PX, PY = .75, -2.95
SLOT = []
for l in range(6):
    for c in range(2):
        for j in range(7 - l): SLOT.append((PX - .62 + c * 1.24 + rn.uniform(-.1, .1), PY + (j - (6 - l) / 2) * .27, .16 + l * .235, rn.uniform(-.14, .14), rn.uniform(-.07, .07), c))
PILE = []; _o = broom()
for _s in list(_o[2].children): bpy.data.objects.remove(_s)
BM = bake(_o[0])
for x, y, z, a, b, c in SLOT:
    PILE.append(inst(BM, (x, y, z), (0, b, a + (math.pi if c else 0))))
NP = len(PILE)

# ---------- 人 ----------
class Person:
    def __init__(s, dress, hat, sk, hr, big=False, kind="witch"):
        s.r = empty(); b = s.b = empty((0, 0, 0), s.r)
        cone(.42, .72, (0, 0, .42), dress, b, r2=.2, bevel=.05); ball(.26, (0, 0, .7), dress, b); ball(.4, (0, 0, 1.14), sk, b)
        ball(.425, (0, .07, 1.2), hr, b, (1.02, .96, .96))
        if big: ball(.4, (0, .26, .72), hr, b, (1.1, .5, 1.5))
        for q in (-1, 1): ball(.13, (q * .37, .0, .92), hr, b, (.75, .9, 2.4 if big else 1.4))
        if kind == "witch":
            h = s.hat = empty((0, .06, 1.4), b); h.rotation_euler = (-.12, 0, 0); cyl(.62, .05, (0, 0, 0), hat, h, .02); cone(.4, .55, (0, 0, .28), hat, h, r2=.2)
            cone(.2, .42, (.07, 0, .74), hat, h, (0, .35, 0)); ball(.045, (.16, 0, .95), hat, h); cyl(.405, .1, (0, 0, .08), GOLD, h, .01)
        else:
            ball(.42, (0, .02, 1.33), hat, b, (1.05, 1.05, .6)); cyl(.3, .05, (0, -.3, 1.28), hat, b, .02)
        s.f = Face(b, 0, -.365, 1.1, .9); s.h = [ball(.11, (q * .38, -.2, .66), sk, b) for q in (-1, 1)]
        for q in (-1, 1): ball(.12, (q * .16, -.08, .07), DWOOD, s.r, (1, 1.4, .7))
    def put(s, t, x, y, z=0, ang=0, k=1, up=0, work=0, sad=False, ph=0, lean=0):
        s.r.location = (x, y, z); s.r.scale = (k,) * 3; s.r.rotation_euler = (0, 0, ang); s.b.rotation_euler = (lean, .04 * math.sin(t * 9 + ph) * (work > 0), 0)
        for i, (q, o) in enumerate(zip((-1, 1), s.h)):
            w = work * abs(math.sin(t * 9 + ph + i * 1.57)); o.location = (q * (.38 + .06 * up - .12 * work), -.2 - .2 * work, .66 + .75 * up + .22 * w)
        s.f.set(t, sad, ph)
SILV = mat("D9D2F2", .4, coat=.3); WIT = Person(mat("6A3FC4", .5), mat("43258F", .5), SKIN[2], SILV, True); WK = 1.35
STARS = [tube(.1, 0, .06, HIDE, GOLD, WIT.b, 0, (1.57, 0, 0), 5) for _ in range(3)]
SWEAT = [ball(.07, HIDE, mat("9BE8FF", .1, emit=.4, coat=1), seg=12, scale=(.8, .8, 1.25)) for _ in range(4)]
KID, KP = [], []
for i in range(10):
    c = CUT if i < 3 else TIE if i < 7 else MAG
    KID.append(Person(c, c, SKIN[(i * 5 + 1) % 6], HAIR[(i * 3) % 5])); KP.append((-2.1 + 1.05 * i, 2.15) if i < 5 else (2.1 - 1.05 * (i - 5), -.45))
KS = .88

# 流れ作業の台
BELT = [(-2.75, 1.45), (2.8, 1.45), (2.8, -1.15), (-2.45, -1.15)]; BL = length(BELT); BZ = .74
for y in (1.45, -1.15): table(-2.75, 3.1, y, 0, mat("A8683A", .6), .72)
box((.70, 1.95, .1), (2.74, .15, .60), mat("A8683A", .6))
N = 12; GAP = BL / N; IT = [broom() for _ in range(N)]; HOPB = [broom() for _ in range(2)]
WB = broom(); WD = [broom() for _ in range(3)]

# ---------- 昔のピン工場 ----------
FX = -60; SX = -90
def pin(parent, loc, rot, k=1):
    o = empty(loc, parent); o.rotation_euler = rot; o.scale = (k,) * 3; cyl(.03, .8, (0, 0, 0), STEEL, o, 0, v=10); ball(.075, (0, 0, .42), STEEL, o, seg=12); cone(.03, .12, (0, 0, -.46), STEEL, o, (math.pi, 0, 0), 10); return o
for cx, wall, fl in ((FX, "C98F62", "A8714A"), (SX, "8E7B86", "6F5F6B")):
    box((16, 24, .3), (cx, -4, -.15), mat(fl, .8), bevel=0); box((16, .3, 9), (cx, 4.2, 4.4), mat(wall, .9), bevel=0)
    for i in range(9):
        for j in range(8): box((1.0, .04, .34), (cx - 5 + i * 1.25 + (j % 2) * .6, 4.04, .5 + j * .8), mat("B87D52" if cx == FX else "7E6C78", .9), bevel=.02)
    box((1.7, .1, 1.9), (cx, 4.0, 4.3), DWOOD); box((1.45, .12, 1.65), (cx, 3.97, 4.3), mat("FFE9A8", .5, emit=.9 if cx == FX else .25)); box((.08, .14, 1.7), (cx, 3.94, 4.3), DWOOD); box((1.5, .14, .08), (cx, 3.94, 4.3), DWOOD)
table(FX - 2.7, FX + 2.7, .6, 0); table(SX - 1.1, SX + 1.1, .6, 0)
WCOL = ["4F6D8F", "A34A3E", "5E7F4E", "8A5AA0", "C08A2E"]
WRK = [Person(mat(WCOL[i], .6), mat(("5B4636", "6E5A48")[i % 2], .8), SKIN[i], HAIR[(1, 3)[i % 2]], kind="cap") for i in range(5)]
SOLO = Person(mat("5F6B7A", .6), mat("4A3B30", .8), SKIN[0], HAIR[3], kind="cap")
PM = bake(pin(None, (0, 0, 0), (0, 0, 0)))
FPIN = [pin(None, HIDE, (0, 0, 0), .8) for _ in range(6)]; PPIN = []
for i in range(230):
    a, u = rn.uniform(-math.pi, math.pi), rn.random() ** .75; c = math.sqrt(1 - u * u)
    PPIN.append(inst(PM, (FX + 2.0 * c * math.sin(a), -1.5 - .9 * c * math.cos(a), .08 + 1.15 * u), (rn.uniform(1.1, 2.0), rn.uniform(-.5, .5), rn.uniform(0, 6.28)), 1.35))
PPIN.sort(key=lambda o: o.location.z); PLOC = [tuple(o.location) for o in PPIN]
CORE = ball(1, (FX, -1.55, 0), mat("9FB0C8", .5, .3), scale=(1.75, .72, .9))
SP = [pin(None, (SX - .5 + i * .28, .4, .72), (1.57, 0, .3 + i * .5), .8) for i in range(3)]

area((-6, -8, 12), (0, 0, .5), 5, 1500, (1, .93, .86)); area((6, -5, 9), (0, 3, 1), 5, 700, (.8, .82, 1)); area((-1.5, -.5, 9.5), (0, SY, SZ), 2.5, 420, (1, .88, .95))
area((FX - 4, -8, 8), (FX, 0, .8), 4, 1150, (1, .9, .74)); area((SX - 2.5, -5, 6), (SX, .5, .8), 2, 430, (.85, .88, 1))

# ---------- 流れ ----------
C0 = ((-.05, -1.9, 1.35), (-.05, -11.2, 4.6)); C0B = ((-.05, -1.9, 1.3), (-.05, -10.5, 4.4)); WIDE = ((0, 1.7, 1.6), (0, -14.2, 9.4)); CW = ((0, SY - .6, SZ + .95), (0, -4.0, SZ + 3.4))
CK = ((.1, .1, .55), (.1, -8.9, 7.9)); K1 = ((-.95, 1.6, .75), (-.6, -5.6, 5.4)); K2 = ((1.55, .7, .6), (1.0, -6.6, 5.6)); K3 = ((-.95, -.8, .75), (-.7, -7.9, 4.9)); CP = ((.2, -1.6, .9), (.2, -11.0, 6.2)); CF = ((FX, -.3, 1.35), (FX, -10.4, 5.6)); CF2 = ((FX, -.4, 1.3), (FX, -9.8, 5.5)); CS = ((SX, .6, 1.35), (SX, -6.2, 3.1)); CS2 = ((SX, .6, 1.3), (SX, -5.4, 2.9))
s1, d1, s2, d2, s3, d3, s4, d4, s5, d5, s6, d6 = S[1], D[1], S[2], D[2], S[3], D[3], S[4], D[4], S[5], D[5], S[6], D[6]
OUTT = s1 - .25; SOLOT = s1 + d1 * .5; HOME = END - 1.7; JOIN = s6 + d6 * .02
MOVES = [(.2, OUTT - .4, C0B), (OUTT, .85, WIDE), (SOLOT - .1, .75, CW), (s2 - .25, .8, K1), (s2 + d2 * .38, .5, K2), (s2 + d2 * .62, .55, K3), (s3 - .1, .7, WIDE), (s3 + d3 * .5, .8, CP)]
V = 1.9                       # 流れる速さ
START = OUTT + .7
json.dump(dict(out=OUTT, solo=SOLOT, home=HOME, start=START, np=NP), open(f"{W}/events.json", "w"))
def cnt(t):                    # 見習いが作った本数（山の本数）
    if t < OUTT: return NP
    if t < s3 - .2: return 0
    if t < s4: return min(NP, int(NP * cl((t - s3 + .2) / (d3 * .95)) ** 1.15))
    return NP
def update(t):
    fac, solo = s4 - .12 <= t < s5 - .12, s5 - .12 <= t < s6 - .12
    if fac: sky(OLD); e = ease(t, s4, d4); look(mix(CF[0], CF2[0], e), mix(CF[1], CF2[1], e))
    elif solo: sky(DARK); e = ease(t, s5, d5); look(mix(CS[0], CS2[0], e), mix(CS[1], CS2[1], e))
    else: sky(NIGHT); look(*(cams(t, C0, MOVES) if t < s4 else cams(t, CK, [(s6 + d6 * .5, .9, WIDE), (HOME, 1.1, C0)])))
    for o, (x, y, z, p) in zip(FFLY, FP): o.location = (x + .5 * math.sin(t * .9 + p), y, z + .35 * math.sin(t * 1.4 + p * 2))
    for i, f in enumerate(PUM): f.set(t, ph=i)
    # 大魔女
    front = t < OUTT + .12 or t > HOME - .1
    beat = abs(math.sin(t * math.pi / .5))
    if front:
        WIT.put(t, -1.28, -3.35, 0, .28, WK * .98, 0, 0, True, 0, .16 + .05 * math.sin(t * 5))
        for i, o in enumerate(STARS): a = t * 4.5 + i * 2.1; o.location = (.55 * math.cos(a), .5 * math.sin(a), 1.75); o.scale = (1,) * 3
    else:
        fast = 1.0 if t < s2 else .7; u = (t - OUTT) * 1.55 * fast; k = int(u) % 4; e = ease(u % 1, .55, .45); xs = (-1.25, 0, 1.25, 0); x = xs[k] + (xs[(k + 1) % 4] - xs[k]) * e
        WIT.put(t, x, SY - .25, SZ + .3 * math.sin(math.pi * e), 0, WK, 0, 1, True, 0, .1)
        for o in STARS: o.scale = (.001,) * 3
    for i, o in enumerate(SWEAT):
        e = (t * 1.6 + i * .25) % 1; x, y, z = WIT.r.location; q = (-1, 1)[i % 2]
        o.location = (x + q * (.5 + .55 * e), y - .35, z + 1.95 + .5 * e - 1.3 * e * e)
    # 魔女のほうき：作業の段階が1つずつ進む
    o, br, st = WB; c = ((t - OUTT) * 1.55 / 3) % 1
    o.location = (-1.25 + 2.5 * min(1, c * 1.15), SY - 1.15, SZ + .86) if not front else HIDE; br.scale = (1 if c > .4 else .001,) * 3; st.scale = (1 if c > .85 else .001,) * 3
    for i, (o, br, st) in enumerate(WD):
        have = t < OUTT or t > (SOLOT + .9, s3 + d3 * .4, s6)[i]
        o.location = (-2.0 + i * .28, SY - 1.75, SZ + .6) if have else HIDE; o.rotation_euler = (0, 1.35, 0); st.scale = (.001,) * 3
    # 見習いと流れ作業
    run_ = t > START and t < HOME or False; vt = max(0, t - START) * V
    for i, k in enumerate(KID):
        x, y = KP[i]; joy = t < OUTT + .2 or t > HOME + .2
        if joy: k.put(t, x, y, hop((t if t < END / 2 else t - END) % .5 + (.0), 0, .5, .3 if i % 2 else .22), 0, KS, 1, 0, False, i)
        elif t < START: k.put(t, x, y, 0, 0, KS, 0, 0, False, i)
        else:
            g = 0 if i < 3 else 1 if i < 7 else 2; a = s2 + d2 * (.2, .43, .66)[g]
            k.put(t, x, y, hop(t, a, .45, .45), 0, KS, 0, 1, False, i * .9)
    for j, (o, br, st) in enumerate(IT):
        s = (j * GAP + vt) % BL if t > START else (j * GAP) % BL; lap = j * GAP + vt >= s + BL - .01
        x, y = along(BELT, s); mg = cl((s - 9.6) / 1.2); vis = START < t < HOME + .3 and (lap or s <= vt + .01 or t > s3 - .3) or t > s4
        grow = cl(s / .3); o.location = (x, y - .05, BZ + .06 + mg * (.12 + .05 * math.sin(t * 6 + j))) if vis else HIDE; o.scale = (max(.001, grow * .82),) * 3
        o.rotation_euler = (0, 0, (0 if s < 5.5 else -1.57 * ease(s, 5.4, .5) - 1.57 * ease(s, 7.9, .5)))
        br.scale = (max(.001, back(s, 4.0, .5)) if s > 4.0 else .001,) * 3; st.scale = (max(.001, mg),) * 3; st.rotation_euler = (0, 0, 0 if s < 5.5 else 3.14); 
    # 完成したほうきが山へ飛ぶ
    n = cnt(t)
    for i, o in enumerate(PILE): o.scale = ((1 if t < OUTT + .05 or t > s4 else 1) if i < n else .001,) * 3; o.location = SLOT[i][:3] if i < n else HIDE
    if OUTT < t < OUTT + .35:
        q = 1 - ease(t, OUTT, .35)
        for i, o in enumerate(PILE): o.location = SLOT[i][:3]; o.scale = (max(q, .001),) * 3
    for j, (o, br, st) in enumerate(HOPB):
        o.location = HIDE; ok = s3 - .3 < t < s4 or s6 < t < HOME
        e = ((t + j * .16) % .48) / .48
        if ok: o.location = Vector((-2.5, -1.15, 1.1)).lerp(Vector((PX - .3, PY, 1.55)), e) + Vector((0, 0, 1.3 * math.sin(math.pi * e))); o.rotation_euler = (0, -6.28 * e, .4)
    # 昔のピン工場
    if fac:
        for i, p in enumerate(WRK): p.put(t, FX - 2.1 + i * 1.05, 1.35, hop(t, s4 + .2 + i * .12, .35, .2), 0, 1.12, 0, 1, False, i * .9)
        for j, o in enumerate(FPIN): e = ((t - s4) * .55 + j / 6) % 1; o.location = (FX - 2.5 + 5 * e, .42, .78); o.rotation_euler = (1.57, 0, 1.2)
        g = cl((t - s4 - d4 * .38) / (d4 * .5))
        for i, o in enumerate(PPIN): o.location = PLOC[i] if i < 230 * g else HIDE
        CORE.scale = (1.6 * max(.01, g), .66 * max(.01, g), max(.01, 1.0 * g))
    SOLO.put(t, SX, 1.3, 0, 0, 1.05, 0, .6, True, 0, .14)
    for i, o in enumerate(SP): o.location = (SX - .55 + i * .45, .4, .74) if t > s5 + d5 * (.1, .35, .6)[i] else HIDE

run(update, dict(witch=(0, SY - .3, SZ + 3.0), witch0=(-1.28, -3.35, 2.75), pile=(PX, PY, 1.9), cut=(-1.05, 2.1, 2.0), tie=(2.1, 1.0, 2.0), mag=(-1.05, -.45, 1.95), kids=(0, 2.1, 2.2), solo=(SX, 1.3, 2.3), stump=(0, SY - 2.4, 1.6)))
