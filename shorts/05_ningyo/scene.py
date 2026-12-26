"""上が陸、下が海の底。縦長の画面を断面図のように使い、カメが真珠とリンゴを運ぶ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

def cone(r, h, loc, m, parent=None, rot=(0, 0, 0), v=32, r2=0, bevel=0): return tube(r, r2, h, loc, m, parent, bevel, rot, v)
GOLD, WOOD, DWOOD = mat("FFC21A", .28, .25, coat=.5), mat("B9713C", .6), mat("7A4526", .6)
PEARL, ROCK, SAND = mat("FFD9E6", .12, coat=1), mat("7F8AA3", .8), mat("EBC98C", .9)
RED, LEAF, GRASS, STONE = mat("F0353F", .2, coat=.8), mat("3FAE5A", .6), mat("63D6A0", .8), mat("FFF3E2", .7)
FZ = -7.0      # 海の底の高さ（水面は0）

# 空と海の色
nt = wd.node_tree; nd, lk = nt.nodes, nt.links
tc, sp, rp, b2, lp, mx = (nd.new("ShaderNode" + n) for n in ("TexCoord", "SeparateXYZ", "ValToRGB", "Background", "LightPath", "MixShader"))
mr = nd.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -.1; mr.inputs[2].default_value = .5
for a, b in ((tc.outputs["Generated"], sp.inputs[0]), (sp.outputs[2], mr.inputs[0]), (mr.outputs[0], rp.inputs[0]), (rp.outputs[0], b2.inputs[0]), (lp.outputs["Is Camera Ray"], mx.inputs[0]), (bg.outputs[0], mx.inputs[1]), (b2.outputs[0], mx.inputs[2])): lk.new(a, b)
lk.new(mx.outputs[0], next(n for n in nd if n.type == "OUTPUT_WORLD").inputs[0])
rp.color_ramp.elements.new(.45)
for e, p, c in zip(rp.color_ramp.elements, (0, .45, 1), ("FFE0B8", "FFB3CF", "8C7BEA")): e.position = p; e.color = srgb(c)
wm = bpy.data.materials.new("sea"); wm.use_nodes = True; n2, l2 = wm.node_tree.nodes, wm.node_tree.links; n2.clear()
t2, s2, r2, e2, o2 = (n2.new("ShaderNode" + n) for n in ("TexCoord", "SeparateXYZ", "ValToRGB", "Emission", "OutputMaterial"))
for a, b in ((t2.outputs["Generated"], s2.inputs[0]), (s2.outputs[2], r2.inputs[0]), (r2.outputs[0], e2.inputs[0]), (e2.outputs[0], o2.inputs[0])): l2.new(a, b)
for e, c in zip(r2.color_ramp.elements, ("1B4FA8", "4FD6EE")): e.color = srgb(c)
box((60, .3, 11), (0, 9, -5.6), wm, bevel=0)
SURF = mat("7FE6F2", .15, emit=.25, coat=1)
box((60, 50, .22), (0, 22.4, -.12), SURF, bevel=.05)
WAVE = [ball(.42, (-7 + i * .72, -2.6, -.1), SURF, scale=(1.1, .5, .42)) for i in range(21)]

# ---------- 海の底 ----------
box((40, 16, 3), (0, 2, FZ - 1.5), SAND, bevel=.3)
rn = random.Random(8)
for x, y, s in ((-4.5, 4, 1.5), (4.6, 4.4, 1.8), (-2.2, 6.3, 1.2), (2.0, 6.6, 1.5)): ball(s, (x, y, FZ), mat("5B7FC7", .8), scale=(1.1, .8, 1.0))
def coral(x, y, k, c):
    o = empty((x, y, FZ)); o.scale = (k,) * 3; m = mat(c, .5, coat=.3)
    for a, h, b in ((0, 1.5, 0), (.5, 1.1, .3), (-.5, 1.2, -.3), (.9, .7, .5), (-.95, .75, -.45)):
        cyl(.11, h, (math.sin(a) * h / 2, 0, math.cos(a) * h / 2), m, o, .03, (0, a, 0), 14); ball(.17, (math.sin(a) * h, 0, math.cos(a) * h), m, o)
for x, y, k, c in ((-3.2, 2.2, 1.2, "FF6F91"), (3.2, 2.0, 1.35, "FF8E53"), (-3.6, -.6, .7, "FFC145"), (3.5, -.5, .75, "C77DFF"), (.3, 5.2, 1.3, "FF6F91"), (-1.9, 4.3, .8, "C77DFF")): coral(x, y, k, c)
WEED = []
for x, y, h in ((-2.5, 3.2, 2.6), (-2.2, 3.4, 1.9), (2.5, 3.3, 2.9), (2.9, 3.6, 2.1), (-4.0, 1.5, 2.2), (4.1, 1.6, 2.4), (1.0, 5.4, 2.4)):
    o = empty((x, y, FZ)); line([(.16 * math.sin(k * .9), 0, h * k / 12) for k in range(13)], .085, mat("2FBF8A", .6), o); WEED.append(o)
def pearl(r, loc, parent=None): return ball(r, loc, PEARL, parent)
for i in range(46):      # 真珠と石ころが、同じようにころがっている
    x, y = rn.uniform(-4, 4), rn.uniform(-3.6, 4.5)
    if abs(x) < 1.75 and -1.9 < y < 1.0: continue
    r = rn.uniform(.12, .22)
    if i % 2: pearl(r, (x, y, FZ + r * .8))
    else: ball(r * 1.15, (x, y, FZ + r * .6), ROCK, scale=(1.15, 1, .8), seg=10)
BUB = [ball(rn.uniform(.05, .13), HIDE, mat("DDF8FF", .1, emit=.35, coat=1), seg=14) for _ in range(20)]
BP = [(rn.uniform(-4, 4), rn.uniform(0, 5), rn.random(), rn.choice((2, 3, 4)) * 6.5 / END) for _ in BUB]
def fish(c):
    o = empty(); m = mat(c, .4, coat=.4); ball(.24, (0, 0, 0), m, o, (1.4, .6, 1)); cone(.2, .3, (-.42, 0, 0), m, o, (0, math.pi / 2, 0), 16)
    ball(.05, (.2, -.13, .05), EYE, o); return o
FISH = [fish(c) for c in ("FFB400", "FF6F91", "FFE66D", "FF8E53")]
BX = empty((1.12, .25, FZ)); 
box((1.35, .1, .9), (0, -.5, .48), WOOD, BX); box((1.35, .1, .9), (0, .5, .48), WOOD, BX)
for q in (-1, 1): box((.1, 1.05, .9), (q * .64, 0, .48), WOOD, BX)
box((1.2, .95, .1), (0, 0, .55), DWOOD, BX); text("ゴミ", .46, (0, -.565, .48), WHITE, BX)
for i in range(16): r = rn.uniform(.16, .23); pearl(r, (rn.uniform(-.42, .42), rn.uniform(-.3, .3), .72 + rn.uniform(0, .3)), BX)

# ---------- 陸 ----------
IX, IY = 1.6, 1.4
cyl(3.6, .5, (IX, IY, .05), GRASS, bevel=.16, v=64); cyl(3.75, .2, (IX, IY, -.08), SAND, bevel=.08, v=64)
cone(3.5, 2.4, (IX, IY, -1.4), mat("A98BC4", .9), rot=(math.pi, 0, 0), r2=.9, v=13)
G0 = .3
def tower(x, y, r, h, c):
    cyl(r, h, (x, y, G0 + h / 2), STONE, bevel=.04); cone(r * 1.35, r * 2, (x, y, G0 + h + r), mat(c, .5)); cyl(.02, .5, (x, y, G0 + h + r * 2 + .2), DWOOD)
    box((.32, .03, .2), (x + .17, y, G0 + h + r * 2 + .35), mat("FFC21A", .5), bevel=.01); box((r * .45, .1, r * .75), (x, y - r, G0 + h * .72), mat("6B5BD6", .5), bevel=.03)
box((2.4, 1.0, 1.7), (2.3, 3.3, G0 + .85), STONE, bevel=.06)
for i in range(5): box((.3, 1.05, .28), (1.34 + i * .48, 3.3, G0 + 1.8), STONE, bevel=.04)
cyl(.42, .3, (2.3, 2.75, G0 + .55), DWOOD, rot=(math.pi / 2, 0, 0)); box((.84, .3, .6), (2.3, 2.75, G0 + .28), DWOOD, bevel=.02)
tower(1.1, 3.2, .5, 2.5, "FF6F91"); tower(3.5, 3.2, .5, 2.5, "FF6F91"); tower(2.3, 3.9, .6, 3.3, "8C7BEA")
def apple(r, loc, parent=None):
    o = empty(loc, parent); ball(r, (0, 0, 0), RED, o, (1.06, 1, .95)); cyl(r * .08, r * .5, (0, 0, r * 1.05), DWOOD, o, 0, (0, .2, 0), 10); ball(r * .3, (r * .28, 0, r * 1.15), LEAF, o, (1.3, .5, .4)); return o
for x, y, k in ((-.75, 2.6, 1.0), (4.55, 1.6, .9)):
    cyl(.16 * k, 1.3 * k, (x, y, G0 + .65 * k), DWOOD); f = [ball(s * k, (x + a * k, y + b * k, G0 + c * k), LEAF) for a, b, c, s in ((0, 0, 1.85, .8), (-.5, .05, 1.5, .55), (.5, 0, 1.55, .58))]
    for a, c in ((-.55, 1.45), (.05, 1.75), (.55, 1.6), (-.25, 2.2), (.35, 2.2), (0, 1.3)): apple(.15 * k, (x + a * k, y - .62 * k, G0 + c * k))
for x, y in ((-1.2, 1.3), (-.35, 1.7), (-.85, 1.0), (.1, 2.1), (4.3, .7), (3.9, 1.3)): apple(.16, (x, y, G0 + .15))
CL = mat("FFF6FA", .9, emit=.2)
for x, y, z, s in ((-4.5, 14, 4.5, 1.3), (5.5, 16, 6.8, 1.5), (-2.4, 20, 8.6, 1.4)):
    for q, k in ((-1, .7), (0, 1), (1, .75)): ball(s * k, (x + q * s * .95, y, z), CL, scale=(1.1, .8, .62))

# ---------- キャラクター ----------
SK = [mat(c, .5) for c in ("FFD3AE", "B97A50", "FFE3C8", "8C5A3C", "A8E6CF", "E9B08A")]
HC = [mat(c, .45, coat=.3) for c in ("FF6FA5", "7A4FE0", "FFB400", "2F8FE0", "F0563F", "3E2A63")]
TC = [mat(c, .3, coat=.6) for c in ("22C7B8", "FF8E53", "8C7BEA", "FF6F91", "FFC145", "35B5FF")]
class Mermaid:
    def __init__(s, i):
        s.r = empty(); b = s.b = empty((0, 0, 0), s.r); tl, hr, sk = TC[i], HC[i], SK[i]; q = 1 if i % 2 else -1
        ball(.34, (0, 0, .5), tl, b, (1, .85, 1.1)); ball(.4, (0, 0, 1.14), sk, b)
        ball(.45, (0, .08, 1.23), hr, b, (1.02, .95, .95)); ball(.36, (0, .24, .72), hr, b, (1.15, .55, 1.35))
        for p in (-1, 1): ball(.13, (p * .4, -.02, .86), hr, b, (.8, .9, 2.0))
        for k in range(5): a = k * 2 * math.pi / 5; ball(.06, (.27 + .07 * math.cos(a), -.27, 1.5 + .07 * math.sin(a)), WHITE, b, (1, .5, 1), 12)
        ball(.045, (.27, -.32, 1.5), GOLD, b, seg=12); s.f = Face(b, 0, -.365, 1.1, .9)
        s.t = empty((0, 0, .3), b)
        for x, z, r in ((.02, 0, .3), (.1, -.2, .26), (.22, -.36, .2), (.38, -.47, .15), (.53, -.48, .11)): ball(r, (q * x, .06, z), tl, s.t)
        for a in (.55, -.75): o = ball(.24, (q * .76, .06, -.45 + .16 * (1 if a > 0 else -1)), tl, s.t, (1.15, .3, .55)); o.rotation_euler = (0, -q * a, 0)
        s.h = [ball(.11, (p * .4, -.12, .58), sk, b) for p in (-1, 1)]; s.i = i
    def put(s, t, x, y, z, ang=0, up=0, sad=False, wave=0):
        s.r.location = (x, y, z + .1 * math.sin(t * 2.6 + s.i * 1.7)); s.r.rotation_euler = (0, 0, ang); s.t.rotation_euler = (0, .16 * math.sin(t * 5 + s.i), 0)
        for p, o in zip((-1, 1), s.h):
            w = max(up if p > 0 else 0, wave); o.location = (p * (.4 + .06 * w), -.12 - .1 * w, .58 + .6 * w)
        s.f.set(t, sad, s.i)
MER = [Mermaid(i) for i in range(6)]
def charm(o, k): return Face(o, 0, -k * .97, .02, k * 1.5)
PR = empty(); ball(.3, (0, 0, 0), PEARL, PR, seg=32); PF = charm(PR, .3)
AP = apple(.32, HIDE); AF = charm(AP, .33)
RK = empty((-.72, -.95, FZ + .24)); ball(.32, (0, 0, 0), ROCK, RK, (1.08, 1, .9), 12); RF = charm(RK, .32)
TOSS = [pearl(.17, HIDE) for _ in range(3)]

TU = empty(); TB = empty((0, 0, 0), TU); TG, SG = mat("8ED968", .5), mat("2E9E6B", .35, coat=.5)
ball(.62, (0, .1, .34), SG, TB, (.95, 1.05, .62), 32); ball(.63, (0, .1, .22), mat("FFE3A3", .6), TB, (1.0, 1.08, .3), 32)
for a, b in ((0, .1), (-.3, -.12), (.3, -.12), (-.3, .36), (.3, .36), (0, -.36), (0, .55)):
    z = .34 + .385 * math.sqrt(max(0, 1 - (a / .59) ** 2 - ((b - .1) / .65) ** 2)); ball(.13, (a, b, z - .02), mat("7BD08B", .4), TB, (1, 1, .35), 12)
ball(.34, (0, -.78, .48), TG, TB, seg=32); TF = Face(TB, 0, -1.09, .5, .85)
FL = [(empty((q * .5, y, .2), TB), q) for q in (-1, 1) for y in (-.25, .5)]
for o, q in FL: ball(.24, (q * .22, 0, 0), TG, o, (1.3, .7, .35))

KG = empty(); KB = empty((0, 0, 0), KG); KS = SK[0]
ball(.44, (0, 0, .5), mat("E63946", .5), KB, (1, .85, 1.1)); ball(.42, (0, 0, 1.22), KS, KB); ball(.46, (0, .22, .55), mat("7A2FC0", .5), KB, (1.15, .5, 1.25))
ball(.3, (0, -.16, .93), mat("A8622E", .6), KB, (1.15, .8, .9)); KF = Face(KB, 0, -.39, 1.22, .92)
for o in KF.m: o.location = (0, -.03, .0)
cyl(.31, .2, (0, 0, 1.66), GOLD, KB, .02)
for k in range(6): a = k * math.pi / 3 + .52; cone(.1, .24, (.26 * math.cos(a), .26 * math.sin(a), 1.83), GOLD, KB, v=12); ball(.05, (.27 * math.cos(a), .27 * math.sin(a), 1.96), RED, KB, seg=10)
KH = [ball(.12, (q * .46, -.15, .62), KS, KB) for q in (-1, 1)]
for q in (-1, 1): ball(.14, (q * .18, -.05, .08), DWOOD, KG, (1, 1.4, .7))
COIN = []
def coin(parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    if not COIN: COIN.append(cyl(.16, .05, HIDE, GOLD, None, .012, v=20))
    o = bpy.data.objects.new("coin", COIN[0].data); sc.collection.objects.link(o); d = o.modifiers.new("b", "BEVEL"); d.width = .012; d.segments = 2; d.limit_method = "ANGLE"
    o.parent = parent; o.location = loc; o.rotation_euler = rot; return o
PILE = empty((3.0, .35, G0 - .02)); ball(1, (0, 0, 0), GOLD, PILE, (.86, .7, 1.4), 32)
for i in range(130):
    a, u = rn.uniform(-math.pi, math.pi), rn.random() ** .8; c = math.sqrt(1 - u * u)
    coin(PILE, (.88 * c * math.sin(a), -.72 * c * math.cos(a), 1.45 * u), (rn.uniform(-.6, .6) + .6 * c * math.cos(a), rn.uniform(-.6, .6) + .5 * c * math.sin(a), 0))
RAIN = [coin(None, HIDE) for _ in range(10)]
DROP = [ball(.08, HIDE, WHITE, seg=10) for _ in range(9)]

area((-4, -9, -1.2), (0, 0, FZ + .8), 5, 600, (.9, .97, 1)); area((4.5, -5, -2.0), (0, .5, FZ + .8), 3, 260, (.75, .88, 1))
area((-5, -8, 11), (1, 1, 0), 5, 1050, (1, .93, .84)); area((7, -3, 7), (1.5, 1, 1), 4, 360, (.85, .85, 1))

# ---------- 流れ ----------
C0 = ((.05, .1, -5.75), (.05, -8.3, -4.7)); C0B = ((.05, .1, -5.85), (.05, -7.5, -4.8)); C1 = ((-.2, -.6, -6.05), (-.2, -8.0, -4.9)); C2 = ((.1, -.4, -5.95), (.1, -8.6, -4.6))
WIDE = ((0, 1, -3.0), (0, -18.9, .2)); LAND = ((1.35, .4, 1.55), (1.05, -8.6, 3.3)); C4 = ((0, .1, -5.75), (0, -10.2, -4.1))
a2, d2, a3, d3, a4, d4, a5, d5, a6, d6 = S[2], D[2], S[3], D[3], S[4], D[4], S[5], D[5], S[6], D[6]
PICK = a2 + d2 * .5; UP = a2 + d2 * .66; ARR = a3 + .35; GIVE = a3 + .45; GOLDT = a3 + d3 * .58; APT = a3 + d3 * .86; DOWN = a4 - .15; SEA = a4 + d4 * .52
HOME = END - 1.65; R1 = a5 + d5 * .72
MOVES = [(.2, S[1] - .5, C0B), (S[1] - .2, .7, C1), (a2 - .15, .7, C2), (UP - .1, .8, WIDE), (a3 - .15, .75, LAND), (a4 - .2, .75, WIDE), (a4 + d4 * .45, .7, C4), (a5 - .15, .85, WIDE), (HOME, 1.1, C0)]
TP = [(a2 - .1, (4.6, -1.2, FZ + .15)), (a2 + d2 * .38, (1.15, -1.05, FZ + .08)), (UP - .05, (1.15, -1.05, FZ + .08)), (UP + .55, (-1.5, -2.4, -4.0)), (UP + .95, (-2.7, -2.7, -.7)), (UP + 1.25, (-1.9, -1.3, .25)), (max(ARR, UP + 1.5), (-.1, -.85, G0)),
      (DOWN, (-.1, -.85, G0)), (DOWN + .35, (-2.1, -1.8, .3)), (DOWN + .6, (-2.7, -2.7, -.8)), (DOWN + 1.05, (-1.6, -2.4, -4.2)), (SEA, (.9, -1.5, FZ + .08)), (a5 - .1, (1.2, -1.7, FZ + .08)), (a5 + .8, (-2.6, -2.6, -3.4)), (a6 + .4, (-2.6, -2.6, -3.4)),
      (a6 + 1.2, (-2.7, -2.7, -.6)), (a6 + 1.7, (-1.4, -1.2, G0)), (a6 + 2.2, (-1.4, -1.2, G0)), (a6 + 2.7, (-2.7, -2.7, -.8)), (a6 + 3.5, (-1.7, -2.6, -4.6)), (a6 + 4.0, (-1.7, -2.6, -4.6)), (a6 + 5.2, (-2.9, -2.7, -.6))]
SPL = [UP + 1.0, DOWN + .5, a6 + 1.35, a6 + 2.5]
json.dump(dict(pick=PICK, up=UP, arr=ARR, give=GIVE, gold=GOLDT, apt=APT, down=DOWN, sea=SEA, home=HOME, spl=SPL, toss=.5), open(f"{W}/events.json", "w"))
HA = [(-1.1, .15, .15), (-2.7, 2.4, .5), (2.7, 2.3, .6), (-.35, 3.9, .7), (-3.6, 4.6, 1.8), (3.4, 4.8, 2.0)]
HB = [(-1.25, -.35, .15), (1.3, -.3, .15), (-.62, .75, .5), (.72, .8, .5), (-2.35, .6, .5), (2.4, .7, .5)]
def back_of(p, ang): return Vector(p) + Vector((-.1 * math.sin(ang), .1 * math.cos(ang), 1.0))

def update(t):
    look(*cams(t, C0, MOVES))
    for i, o in enumerate(WAVE): o.location.z = -.1 + .07 * math.sin(t * 2.5 + i * 1.1)
    for i, o in enumerate(WEED): o.rotation_euler = (0, .1 * math.sin(t * 1.8 + i), 0)
    for o, (x, y, p, v) in zip(BUB, BP): o.location = (x + .1 * math.sin(t * 3 + p * 9), y, FZ + ((p * 6.5 + t * v) % 6.5))
    for i, o in enumerate(FISH):
        q = 1 if i % 2 else -1; o.location = (q * (((t * 22 / END + i * 2.7) % 11) - 5.5), 3.2 + i * .5, -2.6 - i * .75 + .15 * math.sin(t * 2 + i)); o.rotation_euler = (0, 0, .15 * math.sin(t * 9)) ; o.scale = (q, 1, 1)
    # 人魚：ふだんは真珠を捨てる → リンゴが来ると集まる → また捨てる
    g = ease(t, a4 + d4 * .42, .9) - ease(t, HOME, .8); toss = t < S[1] + .15 or t > HOME + .3; ph = ((t if t < END / 2 else t - END) / .5) % 1
    fan = SEA < t < HOME
    for i, m in enumerate(MER):
        x, y, z = mix(HA[i], HB[i], g); j = hop(t, SEA + .15 + i * .11, .4, .4) + (hop((t + i * .19) % .8, 0, .4, .22) if fan and t < a5 else 0)
        no = S[1] + D[1] * .58 < t < a2 and i == 0
        ang = (.7 if i == 0 else 0) * (1 - g) + g * (-x * .35) if not no else -.5 + .3 * math.sin(t * 13)
        m.put(t, x, y, FZ + .62 + z + j, ang, math.sin(math.pi * cl(ph * 1.6)) if i == 0 and toss else 0, no, 1 if fan else 0)
    BX.scale = (max(.001, 1 - ease(t, a3, .3) + back(t, HOME - .1, .4) * (t > HOME - .1)),) * 3
    for k, o in enumerate(TOSS):
        e = ph + k * 0 if k == 0 else ph + .0; o.location = HIDE
        if toss and k == 0 and .12 < ph < 1: e = (ph - .12) / .88; o.location = Vector((-.62, -.15, FZ + 1.9)).lerp(Vector((1.12, .2, FZ + .95)), e) + Vector((0, 0, .85 * math.sin(math.pi * e)))
    BX.rotation_euler = (0, .05 * math.sin(math.pi * cl((ph if ph < .3 else 0) / .3)) if toss else 0, 0)
    # カメ
    p, q = keyed(t, TP), keyed(t + .1, TP); dx = q[0] - p[0]; v = math.dist(p, q) / .1
    want = 0
    for k in range(-3, 4):       # 向きは前後の動きをならして決める
        u = t + k * .07; want += max(-1, min(1, (keyed(u + .05, TP)[0] - keyed(u - .05, TP)[0]) * 8)) / 7
    ang = want * .95 + (.75 if GIVE - .2 < t < DOWN - .1 else 0) + (-.35 if a2 + d2 * .3 < t < UP - .1 else 0); hh = hop(t, PICK + .3, .3, .2) + hop(t, GIVE + .5, .35, .3) + hop(t, SEA + .4, .35, .25)
    vis = a2 - .1 < t < HOME + 1.2; pz = p[2] + hh + (.08 * math.sin(t * 5) if v > .3 else 0)
    TU.location = (p[0], p[1], pz) if vis else HIDE; TU.rotation_euler = (max(-.35, min(.35, -(q[2] - p[2]) * 1.2)), 0, ang); TF.set(t, ph=1)
    for k, (o, s) in enumerate(FL): o.rotation_euler = (0, s * (.1 + .5 * math.sin(t * 13 + (k % 2) * 2.5) * cl(v)), 0)
    bk = back_of((p[0], p[1], pz), ang)
    # 真珠
    floor = Vector((.18, -1.0, FZ + .27)); king = Vector((1.5, -1.12, G0 + .95 + hop(t, a3 + d3 * .22, .4, .45) + hop(t, a3 + d3 * .32, .4, .45) + hop(t, GOLDT + .35, .4, .4)))
    e = ease(t, PICK, .4); f = ease(t, GIVE, .45); x = floor.lerp(bk, e).lerp(king, f) + Vector((0, 0, 1.0 * math.sin(math.pi * e) + .8 * math.sin(math.pi * f)))
    x.z -= .22 * ease(t, a5, .5)
    x.z += hop(t, S[1] + D[1] * .3, .35, .2) if t < PICK else 0
    if t > HOME + .1: x = floor
    PR.location = x; PR.scale = (1 + (.15 * f + .3 * ease(t, a5, .5)) * (t < HOME + .1),) * 3; PR.rotation_euler = (0, 6.28 * e + 6.28 * f, ang * .5 * e * (1 - f)); PF.set(t, t < PICK or t > HOME + .1, 4)
    RK.location.z = FZ + .24 + hop(t, S[1] + D[1] * .4, .35, .2); RF.set(t, True, 2)
    RK.location.x = -3.1 if a4 < t < HOME else -.72
    # 王様と金貨
    joy = max(0, hop(t, a3 + d3 * .22, .4, .45), hop(t, a3 + d3 * .32, .4, .45), hop(t, GOLDT + .35, .4, .4))
    KG.location = (1.5, -.35, G0 + joy); KG.rotation_euler = (0, 0, -.25 if t < GIVE + .4 else .06 * math.sin(t * 5)); KF.set(t, ph=5); w = f if t < HOME else 0
    for s, o in zip((-1, 1), KH): o.location = (s * (.46 - .1 * w), -.15 - .42 * w, .62 + .16 * w)
    gg = back(t, GOLDT, .8); PILE.scale = (max(.001, gg),) * 3
    for i, o in enumerate(RAIN):
        e = (t - GOLDT + .1 - i * .06) / .5; o.location = (3.0 + .6 * math.sin(i * 2.4), .1 + .4 * math.cos(i * 1.7), G0 + 4.2 - 3.4 * e * e) if 0 < e < 1 else HIDE; o.rotation_euler = (e * 8 + i, i, 0)
    # リンゴ
    tree = Vector((-.75, 1.9, G0 + 1.6)); e = ease(t, APT, .45); bed = Vector((0, -.95, FZ + .62 + .3 * ease(t, a5, .5) + .08 * math.sin(t * 3))); f = ease(t, SEA + .05, .5)
    x = tree.lerp(bk, e).lerp(bed, f) + Vector((0, 0, .9 * math.sin(math.pi * e) + 1.1 * math.sin(math.pi * f)))
    AP.location = x if APT - .3 < t < HOME + .15 else HIDE; AP.scale = (1 + .25 * f + .55 * ease(t, a5, .5),) * 3; AP.rotation_euler = (0, 6.28 * f, 0); AF.set(t, ph=3)
    # 最後の往復で運ぶ荷物
    if a6 + .4 < t < HOME + 1.2:
        TOSS[1].location = bk if t < a6 + 1.9 or t > a6 + 3.8 else HIDE; TOSS[1].scale = (1.6,) * 3
        CAR.location = bk if a6 + 1.9 <= t <= a6 + 3.8 else HIDE
    else: CAR.location = HIDE
    for k, o in enumerate(DROP):
        o.location = HIDE
        for a in SPL:
            e = (t - a) / .55
            if 0 < e < 1: o.location = (-2.5 + (k - 4) * .22 * (.4 + e), -2.6, .1 + (1.0 + .5 * (k % 3)) * 4 * e * (1 - e) * .6)
CAR = apple(.27, HIDE)
A_ = {}
run(update, dict(box=(1.12, -.3, FZ + 1.5), pearl=(.18, -1.0, FZ + .75), rock=(-.72, -.95, FZ + .7), kpearl=(1.5, -1.1, G0 + 2.7), pile=(3.0, .3, G0 + 1.9), apple=(0, -.95, FZ + 1.35), m1=(-1.25, -.35, FZ + 2.6), m2=(1.3, -.3, FZ + 2.6), m3=(0, .75, FZ + 3.2), tree=(-.75, 2, G0 + 2.9), flo=(-2.4, -2.6, FZ + .5), sea=(0, -1, FZ)))
