"""空に浮かぶ島のダンジョン。入口でつるはしを売るスライムが、勇者の行列で金貨の山をためていく"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
import kit

def cone(r, h, loc, m, parent=None, rot=(0, 0, 0), v=32, r2=0, bevel=0): return tube(r, r2, h, loc, m, parent, bevel, rot, v)
def crystal(x, y, z, h, m, tilt=0, parent=None):
    o = empty((x, y, z), parent); o.rotation_euler = (0, tilt, 0)
    cyl(h * .2, h * .7, (0, 0, h * .35), m, o, .01, v=6); cone(h * .2, h * .35, (0, 0, h * .875), m, o, v=6); return o
GOLD, WOOD, DWOOD = mat("FFC21A", .28, .25, coat=.5), mat("B9713C", .6), mat("7A4526", .6)
STEEL, PURP, DPUR = mat("C9D3E6", .25, .5), mat("8A63D2", .6), mat("4B2E83", .7)
CY, MG = mat("5CF0FF", .2, emit=.55), mat("FF6BD6", .2, emit=.5)
SKIN = [mat(c, .5) for c in ("FFCF9E", "C98A5A", "9BE07A", "FFE0C2", "8C5A3C", "A9C8FF")]
TUN = [mat(c, .5) for c in ("E63946", "3A86FF", "FFB400", "2EC4B6", "8338EC", "FF7F11")]

# 空：カメラから見えるところだけグラデーションにする
nt = wd.node_tree; nd, lk = nt.nodes, nt.links
tc, sp, rp, b2, lp, mx = (nd.new("ShaderNode" + n) for n in ("TexCoord", "SeparateXYZ", "ValToRGB", "Background", "LightPath", "MixShader"))
mr = nd.new("ShaderNodeMapRange"); mr.inputs[1].default_value = -.75; mr.inputs[2].default_value = .55
lk.new(tc.outputs["Generated"], sp.inputs[0]); lk.new(sp.outputs[2], mr.inputs[0]); lk.new(mr.outputs[0], rp.inputs[0]); lk.new(rp.outputs[0], b2.inputs[0])
wo = next(n for n in nd if n.type == "OUTPUT_WORLD")
lk.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); lk.new(bg.outputs[0], mx.inputs[1]); lk.new(b2.outputs[0], mx.inputs[2]); lk.new(mx.outputs[0], wo.inputs[0])
for _ in range(2): rp.color_ramp.elements.new(.5)
def sky(cs):
    for e, p, c in zip(rp.color_ramp.elements, (0, .42, .62, 1), cs): e.position = p; e.color = srgb(c)
SKY = {"isle": ("8F7BE8", "FFA9CF", "FFD9A8", "5B4BD6"), "cave": ("2A1650",) * 4, "west": ("E9A15A", "FFC98A", "FFE3B0", "6FB7D9")}

# ---------- 島 ----------
cyl(6.7, .6, (-.6, 3.6, -.3), mat("63D6A0", .8), bevel=.22, v=64)
cone(6.4, 5.5, (-.6, 3.6, -3.3), PURP, rot=(math.pi, 0, 0), r2=1.2, v=14)
CL = mat("FFF3FA", .9, emit=.18)
for x, y, z, s in ((-6, 0, -4, 1.7), (5, -1, -4.6, 1.9), (0, -3, -6, 2.2), (-7, 14, 0, 2.2), (6.5, 15, 1.2, 2.4), (-3, 20, 6.5, 1.8), (5, 22, 8.5, 1.5), (-5, -4, -7.5, 1.8), (4.4, -4.5, -7.5, 1.6)):
    for q, k in ((-1, .7), (0, 1), (1, .75)): ball(s * k, (x + q * s * .95, y, z), CL, scale=(1.1, .8, .62))
for x, y, z, k in ((-5.6, 13, 5.2, 1.1), (5.4, 12, 4.4, 1.3)):     # 小さな浮島
    cyl(k, .3, (x, y, z), mat("63D6A0", .8), bevel=.1); cone(k * .95, k * 1.5, (x, y, z - .15 - k * .75), PURP, rot=(math.pi, 0, 0), v=9); crystal(x, y, z + .1, k * 1.5, CY, .15)
ball(1.5, (3.6, 26, 12), mat("FFF1B8", .8, emit=.7))
# ダンジョン（大きな口の山）
DX = -.6
ball(2.5, (DX, 8.8, 1.2), PURP, scale=(1.12, .9, 1.2), seg=40)
for x, y, z, r in ((-2.9, 8.6, .5, 1.3), (1.8, 8.8, .4, 1.4), (-1.7, 9.2, 3, 1.3), (.7, 9.3, 3.1, 1.25)): ball(r, (x, y, z), PURP)
ball(1.25, (DX, 6.85, .95), DPUR, scale=(1.06, .3, 1.06), seg=40); ball(1.1, (DX, 6.72, .92), mat("2A0E4A", .9), scale=(1, .3, 1), seg=40)
ball(.75, (DX, 6.62, .62), mat("FFB13D", .9, emit=.75), scale=(1, .3, .8))
for i in range(5): cone(.17, .42, (DX + (i - 2) * .36, 6.36, 1.78 - abs(i - 2) * .14), WHITE, rot=(math.pi, 0, 0), v=16)
DF = Face(empty(), DX, 6.5, 2.95, 2.5)
for q in (-1, 1): cone(.33, 1.1, (DX + q * 1.25, 8.2, 4.35), mat("FFE8C2", .5), rot=(0, q * .4, 0))
for x, y, h, m, tl in ((-3.9, 7.4, 1.9, CY, -.2), (-3.3, 7.0, 1.2, MG, .15), (2.4, 7.3, 1.8, MG, .2), (3.1, 6.9, 1.2, CY, -.1), (4.6, 5.2, 1.1, CY, .2), (-5.6, 5.6, 1.0, MG, -.15)): crystal(x, y, -.05, h, m, tl)
for x, y, k, c in ((4.4, 3.2, 1.0, "FF5A7A"), (5.0, 2.2, .65, "FFB400"), (-5.6, 1.6, .75, "FF5A7A"), (-3.0, -1.4, .6, "FFB400"), (3.4, -.9, .6, "FF5A7A")):   # きのこ
    cyl(.18 * k, .8 * k, (x, y, .4 * k), mat("FFF6E5", .6)); ball(.6 * k, (x, y, .8 * k), mat(c, .4, coat=.4), scale=(1, 1, .62))
    for a in (0, 1.3, 2.6): ball(.1 * k, (x + .42 * k * math.sin(a - 1.3), y - .42 * k * math.cos(a - 1.3), .98 * k), WHITE)

ROUTE = [(-5.6, 4.2), (-4.2, 2.2), (-2.4, .9), (-.75, .9), (-.7, 3.2), (-.6, 6.9)]
SB = length(ROUTE[:4]); LR = length(ROUTE); GAP = 1.05
for i in range(int(LR / .55)):
    x, y = along(ROUTE, .3 + i * .55); cyl(.36, .06, (x + random.uniform(-.08, .08), y, .012 + (i % 3) * .008), mat("FFE6B8", .8), v=9, bevel=.02)

# ---------- 人 ----------
def pick(parent, loc, rot=(0, 0, 0), k=1):
    o = empty(loc, parent); o.rotation_euler = rot; o.scale = (k,) * 3
    cyl(.045, 1.0, (0, 0, .5), WOOD, o, .01, v=12)
    pts = [(x, .98 - .32 * x * x * 2.2) for x in (-.42, -.28, -.14, 0, .14, .28, .42)]
    prism(pts + [(x, z + .15 * (1 - (abs(x) / .45) ** 2) + .015) for x, z in reversed(pts)], .1, (0, 0, 0), STEEL, o, .015); return o
class Man:
    def __init__(s, i, kind):
        s.r = empty(); s.b = empty((0, 0, 0), s.r); b = s.b; tn = TUN[i % 6]; sk = SKIN[(i * 5 + 1) % 6] if kind != "miner" else SKIN[(0, 1, 3, 4)[i % 4]]
        ball(.36, (0, 0, .5), tn, b, (1, .85, 1.1)); ball(.4, (0, 0, 1.14), sk, b)
        cyl(.355, .09, (0, 0, .42), DWOOD, b, .02); s.f = Face(b, 0, -.365, 1.1, .9)
        s.feet = [ball(.13, (q * .17, -.04, .08), DWOOD, s.r, (1, 1.4, .7)) for q in (-1, 1)]
        s.hand = [ball(.11, (q * .4, -.1, .58), sk, b) for q in (-1, 1)]
        if kind == "miner":
            h = mat(("8B5A34", "5F6B7A", "A9793F")[i % 3], .7); cyl(.62, .06, (0, 0, 1.36), h, b); cyl(.33, .3, (0, .02, 1.52), h, b, .08)
        else:
            ball(.36, (0, .2, .55), TUN[(i + 3) % 6], b, (1.05, .5, 1.25))
            k = i % 3
            if k == 1:
                h = TUN[(i + 4) % 6]; cyl(.58, .05, (0, .03, 1.34), h, b); cone(.4, .85, (0, .06, 1.75), h, b, (-.18, 0, 0)); ball(.09, (0, -.33, 1.45), GOLD, b)
            else:
                ball(.43, (0, .06, 1.24), STEEL if k == 0 else GOLD, b, (1, .97, .92)); cyl(.425, .07, (0, .03, 1.34), GOLD if k == 0 else STEEL, b)
                if k == 0: ball(.13, (0, .1, 1.72), TUN[i % 6], b, (.5, 1.8, 1.1))
                else: [cone(.1, .42, (q * .45, .05, 1.52), WHITE, b, (0, q * .5, 0), 16) for q in (-1, 1)]
        s.pk = pick(b, (.44, -.16, .28), (.1, .12, 0), .95)
    def put(s, x, y, z=0, ang=0, k=1, walk=0, ph=0, t=0, sad=False, pk=False, gone=False):
        s.r.location = HIDE if gone or k < .03 else (x, y, z); s.r.scale = (max(k, .03),) * 3; s.r.rotation_euler = (0, 0, ang)
        s.b.location.z = abs(math.sin(t * 11 + ph)) * .12 * walk; s.b.rotation_euler = (.22 if sad else 0, .06 * math.sin(t * 11 + ph) * walk, 0)
        for i, f in enumerate(s.feet): f.location.z = .08 + .13 * max(0, math.sin(t * 11 + ph + i * math.pi)) * walk
        s.pk.scale = (.95 if pk else .001,) * 3; s.f.set(t, sad, ph)
M, K = 12, 6
MEN = [Man(i, "hero") for i in range(M)]
# ボロボロの印（先頭の勇者だけ）
RAG = empty((0, 0, 0), MEN[0].b)
for z, a in ((.0, .5), (.0, -.5)): box((.3, .03, .08), (.2, -.385, 1.36), mat("FFF6E5", .8), RAG, .01).rotation_euler = (0, a, 0)
ball(.13, (-.24, -.12, 1.68), mat("FF6B6B", .5), RAG); ball(.07, (-.24, -.17, 1.79), mat("FF9A9A", .5), RAG)
box((.2, .04, .2), (-.12, -.33, .5), mat("8D99AE", .8), RAG, .01).rotation_euler = (0, .3, 0)
STARS = [cone(.1, .1, (0, 0, 0), GOLD, RAG, v=5) for _ in range(3)]

# ---------- 店とスライム ----------
SX, SY = 1.45, 1.9
SHOP = empty((SX, SY, 0))
for q in (-1, 1): cyl(.09, 3.5, (q * 1.42, .3, 1.75), WOOD, SHOP)
box((2.9, .1, 2.5), (0, .95, 1.3), DWOOD, SHOP)
for i in range(6): box((.55, 1.7, .1), (-1.37 + i * .55, .25, 3.45), mat("FF4D6D", .5) if i % 2 else WHITE, SHOP, .03).rotation_euler = (.22, 0, 0)
box((2.5, .12, .62), (0, -.62, 3.45), WOOD, SHOP, .06); text("つるはし屋", .42, (0, -.7, 3.45), WHITE, SHOP)
for q in (-1, 1):
    for j in range(2): pick(SHOP, (q * (1.02 + .22 * j) + .0, .75, 1.55 - j * .9), (0, q * .15, 0), 1.0)
box((1.0, .8, .3), (0, 0, .15), WOOD, SHOP)
COIN = []     # 枚数が多いので形は1つを使い回す
def coin(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), k=1):
    if not COIN: COIN.append(cyl(.17, .055, HIDE, GOLD, None, .012, v=20))
    o = bpy.data.objects.new("coin", COIN[0].data); sc.collection.objects.link(o); d = o.modifiers.new("b", "BEVEL"); d.width = .012; d.segments = 2; d.limit_method = "ANGLE"
    o.parent = parent; o.location = loc; o.rotation_euler = rot; o.scale = (k,) * 3; return o
def pile(parent, h=1.5):
    o = empty((0, 0, 0), parent); ball(1, (0, 0, 0), GOLD, o, (1.18, .82, h * .96), 32); rn = random.Random(3)
    for i in range(150):
        a, u = rn.uniform(-math.pi, math.pi), rn.random() ** .8; c = math.sqrt(1 - u * u)
        coin(o, (1.2 * c * math.sin(a), -.84 * c * math.cos(a), h * u), (rn.uniform(-.6, .6) + .6 * c * math.cos(a), rn.uniform(-.6, .6) + .5 * c * math.sin(a), 0), 1.05)
    for i in range(16): coin(o, (rn.uniform(-1.45, 1.45), rn.uniform(-1.1, -.8), .03), (rn.uniform(-.15, .15), rn.uniform(-.15, .15), 0))
    return o
PILE = pile(SHOP); PH = 1.42
SL = empty((0, 0, 0), SHOP); JE = mat("35DDA0", .12, coat=1)
ball(.68, (0, 0, .5), JE, SL, (1, .88, .9), 40); ball(.76, (0, 0, .2), JE, SL, (1.06, .92, .38), 40)
ball(.1, (-.34, -.42, .84), WHITE, SL, (1.3, .5, .8)); SF = Face(SL, 0, -.6, .55, 1.5)
HAT = empty((.12, 0, 1.03), SL); HAT.rotation_euler = (0, .2, 0); cyl(.42, .05, (0, 0, 0), DPUR, HAT); cyl(.27, .38, (0, 0, .2), DPUR, HAT, .04); cyl(.28, .09, (0, 0, .08), GOLD, HAT)
FLY = [coin(k=1.3) for _ in range(3)]; PKF = pick(None, (0, 0, 0))

# ---------- 宝箱の部屋 ----------
CX = 60
box((14, 16, .3), (CX, 3, -.15), mat("6A4BB0", .8)); box((14, .3, 9), (CX, 8.3, 4), DPUR)
for i in range(26):
    q = random.choice((-1, 1)); crystal(CX + q * random.uniform(3.4, 5.2), random.uniform(-3, 7.5), 0, random.uniform(.7, 1.9), random.choice((CY, MG)), random.uniform(-.25, .25))
for i in range(9): crystal(CX - 4 + i, 7.6, 0, random.uniform(1, 2.2), (CY, MG)[i % 2], random.uniform(-.25, .25))
RED = mat("D9643A", .5)
class Chest:
    def __init__(s, x, y):
        s.r = empty((x, y, 0)); box((.95, .66, .5), (0, 0, .25), RED, s.r, .05); box((.82, .54, .04), (0, 0, .5), EYE, s.r, .01)
        for q in (-.36, .36): box((.1, .69, .52), (q, 0, .25), GOLD, s.r, .02)
        s.l = empty((0, .33, .5), s.r); l = cyl(.33, .95, (0, -.33, 0), RED, s.l, .04, (0, math.pi / 2, 0)); l.scale = (.75, 1, 1)
        for q in (-.36, .36): cyl(.345, .1, (q, -.33, 0), GOLD, s.l, .01, (0, math.pi / 2, 0)).scale = (.75, 1, 1)
        s.f = Face(s.r, 0, -.34, .3, .75)
GRID = [(CX + (c - 1) * 2.15, 4.6 - r * 2.35) for r in range(3) for c in range(3)]
BOX = [Chest(x + .42, y - .1) for x, y in GRID]; WIN = (4, 6)
OPEN = {}; n = 0
for i in range(9):
    if i in WIN: OPEN[i] = S[2] + D[2] * .66 + (.22 if i == 6 else 0)
    else: OPEN[i] = S[2] + .35 + n * .24; n += 1
GEM = []
for i in WIN:
    g = empty(); cone(.26, .3, (0, 0, -.15), CY, g, (math.pi, 0, 0), 8); cone(.26, .13, (0, 0, .065), CY, g, v=8, r2=.15); GEM.append(g)

# ---------- 昔のアメリカ ----------
WX = -60
box((40, 40, .3), (WX, 8, -.15), mat("EDBE7C", .9))
for x, y, r, c in ((-7, 20, 5, "D98E4A"), (3, 24, 7, "C97B3C"), (10, 19, 4, "D98E4A")): ball(r, (WX + x, y, -.8), mat(c, .9), scale=(1.3, .7, .8))
SHW = empty((WX + SX, SY, 0))
box((3.1, .2, 3.6), (0, 1.0, 1.8), WOOD, SHW)
for i in range(7): box((3.1, .03, .03), (0, .88, .3 + i * .5), DWOOD, SHW, 0)
box((3.4, 1.5, .1), (0, .35, 3.15), DWOOD, SHW).rotation_euler = (.15, 0, 0); box((2.4, .12, .66), (0, -.42, 3.55), mat("FFF0CF", .7), SHW, .04); text("道具屋", .48, (0, -.5, 3.55), DWOOD, SHW)
for q in (-1, 1): cyl(.08, 3.1, (q * 1.55, -.25, 1.55), DWOOD, SHW)
def shovel(parent, loc, rot):
    o = empty(loc, parent); o.rotation_euler = rot; cyl(.045, 1.1, (0, 0, .75), WOOD, o, .01, v=12); ball(.2, (0, 0, .14), STEEL, o, (1, .25, 1.3)); return o
for x, r in ((-1.25, .12), (1.3, -.12)): shovel(SHW, (x, .75, .5), (0, r, 0)); 
pick(SHW, (-.95, .8, .9), (0, -.1, 0)); pick(SHW, (.95, .8, .9), (0, .1, 0))
for x, z in ((-1.1, 2.35), (1.1, 2.35)): cyl(.32, .07, (x, .82, z), STEEL, SHW, .03, (math.pi / 2, 0, 0)); 
PW = pile(SHW)
for x, y, h in ((-3.0, 6.5, 2.2), (3.9, 6, 1.6)):
    g = mat("5DA35A", .7); o = empty((WX + x, y, 0)); cyl(.24, h, (0, 0, h / 2), g, o, .2)
    for q, z in ((-1, .45), (1, .6)): cyl(.15, .6, (q * .4, 0, h * z), g, o, .08, (0, math.pi / 2, 0)); cyl(.15, .6, (q * .62, 0, h * z + .25), g, o, .12)
MER = Man(1, "miner"); HR = mat("8A5A36", .7)
for q in (-1, 1): ball(.15, (q * .13, -.4, .98), HR, MER.b, (1.25, .5, .55)).rotation_euler = (0, q * .3, 0)
MIN = [Man(i + 2, "miner") for i in range(6)]
RW = [(WX - 5.2, 4.6), (WX - 3.6, 2.6), (WX - 2.2, 1.1), (WX - .7, .9), (WX - .9, 3.2), (WX - 3.6, 8)]; LW = length(RW)

for x in (0, WX):
    area((x - 6, -7, 12), (x, 3, 0), 5, 1350, (1, .93, .84)); area((x + 7, -2, 8), (x, 3, 1), 4, 480, (.8, .84, 1))
area((CX - 4, -5, 11), (CX, 2, 0), 5, 900, (1, .92, .95)); area((CX + 5, 1, 7), (CX, 3, 0), 4, 350, (.6, .8, 1))
area((SX - .6, -2.2, 3.0), (SX, SY, 1.6), 1.5, 45, (1, .95, .85)); area((DX, 3.6, 5.5), (DX, 7.5, 2), 2, 140, (1, .8, .95))

# ---------- 流れ ----------
C0 = ((.5, 1.7, 1.95), (.15, -7.8, 3.0)); WIDE = ((-.75, 3.9, .3), (-.75, -12.2, 12.4)); C3 = ((.7, 1.7, 1.75), (-.1, -6.6, 3.6)); C4 = ((-.35, 2.9, .7), (-.35, -10.8, 9.2)); C0B = ((.5, 1.6, 1.8), (.25, -6.9, 2.8))
CAVE = ((CX, 2.35, .3), (CX, -8.0, 11.6)); CAVE2 = ((CX, 2.2, .3), (CX, -6.8, 10.2)); WEST = ((WX + .5, 1.7, 1.95), (WX - .5, -9.2, 3.6)); WEST2 = ((WX + .55, 1.7, 1.9), (WX + .5, -7.6, 3.0))
OUTT = S[1] - .28; BUY = S[3] + D[3] * .55; CLOSE = S[6] + 1.62; LINE = S[6] + 3.38; HOME = END - 1.75
ST4 = [S[4] + .2 + k * .47 for k in range(8)]; ST6 = [S[6] + .1 + k * (END - .55 - S[6]) / 10 for k in range(10)]
json.dump(dict(out=OUTT, buy=BUY, close=CLOSE, line=LINE, home=HOME, st4=ST4, st6=ST6, open=[OPEN[i] for i in range(9)], win=list(WIN)), open(f"{W}/events.json", "w"))
def step(t, st, d=.3): return sum(ease(t, a, d) for a in st)

def update(t):
    cave, west = S[2] - .1 <= t < S[3] - .1, S[5] - .1 <= t < S[6] - .1
    if cave: sky(SKY["cave"]); e = ease(t, S[2] + .2, D[2]); look(mix(CAVE[0], CAVE2[0], e), mix(CAVE[1], CAVE2[1], e))
    elif west: sky(SKY["west"]); e = ease(t, S[5], D[5]); look(mix(WEST[0], WEST2[0], e), mix(WEST[1], WEST2[1], e))
    else:
        sky(SKY["isle"])
        if t < S[3] - .1: look(*cams(t, C0, [(.2, OUTT - .3, C0B), (OUTT, .9, WIDE)]))
        elif t < S[6] - .1: look(*cams(t, C4, [(S[3] - .3, .8, C3), (S[4] - .1, .8, C4)]))
        else: look(*cams(t, WIDE, [(CLOSE, .7, C3), (LINE, .75, C4), (HOME, 1.0, C0)]))
    # 行列の進みぐあい p（先頭がお店に着いた人数）
    if t < S[2]: p = max(0, t - OUTT - .1) * 2.7; g = 1 - ease(t, OUTT, .35); sh = 1 - ease(t, OUTT + .1, .4)
    elif t < S[6] - .1: p = step(t, ST4); sh = back(t, S[3] + .1, .45); g = .16 + .06 * ease(t, BUY + .35, .2) + .62 * step(t - .3, ST4) / 8
    else: p = 2 + step(t, ST6); sh = 1; g = .8 + .2 * (p - 2) / 10
    buyers = t < OUTT or t >= S[3] - .1
    bruise = t < OUTT or t > HOME - .2
    for i, m in enumerate(MEN):
        if cave:
            if i >= 9: m.put(0, 0, gone=True); continue
            x, y = GRID[i]; o = OPEN[i]; w = i in WIN
            jump = hop(t, o + .1, .4, .5) + (.35 * abs(math.sin((t - o) * 7)) if t > o + .5 else 0) if w else hop(t, o - .12, .25, .15)
            m.put(x - .5, y, jump, .25, 1.0, 0, i, t, not w and t > o + .15); continue
        r = ((i - p + K) % M) - K; s = SB - GAP * r
        a, b = along(ROUTE, s - .3), along(ROUTE, s + .3); x, y = along(ROUTE, s)
        ang = math.atan2(b[0] - a[0], a[1] - b[1]); v = (t >= OUTT + .1 and t < S[2]) or p % 1 > .02
        if s < SB + .2: ang *= .55
        if t > S[3] - .1: ang += (.7 - ang) * cl(1 - abs(r) / .3)     # お店の前では、顔が見える向きで止まる
        k = .95 * cl(s / .5) * cl((LR - s) / .7)
        idle = 0 if v else hop((t + i * .37) % 2.4, .3, .35, .12)
        if i == 0 and (t < OUTT or t > HOME + .3) and abs(r) < .5: ang = .3; idle = 0
        has = buyers and (r < -.12 or (r < .12 and ((S[3] < t < S[4] + .3 and t > BUY + .5 and i == 0))))
        m.put(x, y, idle, ang, k, 1 if v else 0, i * 1.3, t, i == 0 and bruise, has, gone=west)
    RAG.scale = (1 if bruise and not cave else .001,) * 3
    for i, o in enumerate(STARS): a = t * 5 + i * 2.1; o.location = (.48 * math.cos(a), .48 * math.sin(a), 1.98); o.rotation_euler = (1.57, 0, a)
    # スライム
    SHOP.scale = (max(sh, .001),) * 3; PILE.scale = (.55 + .45 * g, .55 + .45 * g, max(g, .02))
    beat = abs(math.sin(t * math.pi / .5)); sold = sum(hop(t, a + .42, .3, .28) for a in ST4 + ST6) + hop(t, BUY + .35, .4, .4) + hop(t, S[0] + D[0] * .72, .45, .4)
    top = max(.3, PH * g); SL.location = (0, -.05, top + sold); q = .05 * beat + .25 * sold; SL.scale = (1.05 - q * .4, 1.05 - q * .4, 1 + q)
    SL.rotation_euler = (0, .05 * math.sin(t * 6), -.12); SF.set(t); DF.set(t, ph=2)
    for o in DF.m: o.hide_render = True
    # 金貨とつるはしの受け渡し
    for o in FLY: o.location = HIDE
    if not (cave or west):
        for j, a in enumerate([BUY] + [a + .22 for a in ST4 + ST6]):
            e = (t - a) / .36
            if 0 < e < 1:
                o = FLY[j % 3]; o.location = Vector((-.45, .75, 1.0)).lerp(Vector((SX - .35, SY - .85, max(.25, top - .2))), e) + Vector((0, 0, 1.1 * math.sin(math.pi * e))); o.rotation_euler = (1.57 + e * 9, .3, 0)
    if t < OUTT:                 # 冒頭：スライムが金貨をぽんぽん投げて遊ぶ
        for j, o in enumerate(FLY):
            e = ((t - .15 - j * .33) % 1.0) / .8
            if 0 < e < 1 and t > .15 + j * .33 and t < OUTT - .5 + j * .1: o.location = (SX + (-.85, .85, 1.0)[j] * (.8 + .4 * e), SY - .75, top + .1 + 1.15 * math.sin(math.pi * e) - .5 * e); o.rotation_euler = (1.57 + e * 9, j, 0)
    e = (t - BUY - .12) / .42; PKF.location = Vector((SX - .9, SY + .5, 1.6)).lerp(Vector((-.35, .75, .3)), e) + Vector((0, 0, .9 * math.sin(math.pi * e))) if 0 < e < 1 else HIDE; PKF.rotation_euler = (0, -6.28 * e, 0)
    # 宝箱
    for i, c in enumerate(BOX):
        o = OPEN[i]; c.l.rotation_euler = (-1.75 * back(t, o, .3), 0, 0); c.r.scale = (1, 1, 1 + .25 * hop(t, o - .2, .3, 1)); c.f.set(t, t > o and i not in WIN, i)
    for j, i in enumerate(WIN):
        o = OPEN[i]; e = back(t, o + .05, .4); x, y = GRID[i]
        GEM[j].location = (x + .42, y - .15, .4 + .95 * e) if o < t < S[3] else HIDE; GEM[j].rotation_euler = (0, 0, t * 4); GEM[j].scale = (1.35,) * 3
    # 昔のアメリカ
    gw = .22 + .58 * ease(t, S[5] + D[5] * .5, D[5] * .4); PW.scale = (.55 + .45 * gw, .55 + .45 * gw, gw)
    MER.put(WX + SX, SY - .05, PH * gw - .05 + hop(t, S[5] + D[5] * .86, .4, .3), -.12, 1.15, 0, 1, t)
    for i, m in enumerate(MIN):
        s = 2.5 + (t - S[5]) * 1.7 - i * 1.5 + 4.2
        a, b = along(RW, s - .3), along(RW, s + .3); x, y = along(RW, s); ang = math.atan2(b[0] - a[0], a[1] - b[1]) if s < LW - .3 else 2.5
        if ang < 0: ang += 2 * math.pi
        if s < length(RW[:4]): ang *= .6
        m.put(x, y, 0, ang, .95 * cl(s / .5) * cl((LW - s) / .7), 1, i, t, False, s > length(RW[:4]), gone=not west)

A_ = {f"b{i}": (GRID[i][0] + .4, GRID[i][1], 1.0) for i in range(9)}
run(update, dict(hero=(-.75, .9, 2.35), slime=(SX, SY, 3.0), slime0=(SX, SY - .4, .8), cave=(DX, 6.5, 4.4), shop=(SX, SY - .8, 4.0), buy=(-.75, .8, 2.1), mer=(WX + SX, SY, 4.2), **A_))
