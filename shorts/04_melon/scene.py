"""580万円のメロン。競り台 → 味の比べっこ → 取材が殺到 → テレビの壁 → お店 → 広告の看板"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

GOLD, WOOD, SH = mat("FFC21A", .25, metal=.55, coat=.5), mat("C98B55", .55, coat=.2), mat("FFFFFF", .4)
RED, DARK = mat("E63950", .45, coat=.3), mat("2B2A3A", .4, coat=.4)
COL = [mat(c, .45, coat=.3) for c in ("FF5A5F", "3A86FF", "2EC4B6", "FFB400", "8338EC", "FF8FAB")]

def netted():
    """メロンの網目"""
    m = bpy.data.materials.new("net"); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    b = next(n for n in N if n.type == "BSDF_PRINCIPLED"); b.inputs["Roughness"].default_value = .5; b.inputs["Coat Weight"].default_value = .25
    c = N.new("ShaderNodeTexCoord"); v = N.new("ShaderNodeTexVoronoi"); v.feature = "DISTANCE_TO_EDGE"; v.inputs["Scale"].default_value = 5.5
    r = N.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .035; r.color_ramp.elements[0].color = srgb("EFEBC4")
    r.color_ramp.elements[1].position = .075; r.color_ramp.elements[1].color = srgb("7FB85A")
    L.new(c.outputs["Object"], v.inputs["Vector"]); L.new(v.outputs["Distance"], r.inputs["Fac"]); L.new(r.outputs["Color"], b.inputs["Base Color"])
    return m
NET, STEM = netted(), mat("6B8E4E", .6)
def crown(p, z, k=1):
    o = empty((0, 0, z), p); o.scale = (k,) * 3; cyl(.36, .16, (0, 0, .08), GOLD, o)
    for i in range(6):
        a = i * math.pi / 3; x, y = .31 * math.cos(a), .31 * math.sin(a)
        bpy.ops.mesh.primitive_cone_add(radius1=.13, depth=.34, location=(x, y, .3)); fin(bpy.context.object, GOLD, o)
        ball(.055, (x, y, .49), RED, o, seg=12)
    return o
def melon(royal=True):
    r = empty(); ball(.9, (0, 0, .88), NET, r, seg=48)
    cyl(.06, .3, (0, 0, 1.86), STEM, r, v=14); cyl(.05, .62, (0, 0, 2.0), STEM, r, rot=(0, math.pi / 2, 0), v=14)
    if royal: crown(r, 2.0, 1)
    return r, Face(r, 0, -.87, .92, 1.25)

# 市場
box((70, 40, .3), (7, 6, -1.75), mat("8FB8C9", .85), bevel=0); box((70, .3, 26), (7, 11, 9), mat("FFE1A8", .85), bevel=0)
for i in range(-9, 16): box((1.3, .05, 26), (i * 2.6, 10.82, 9), mat("FFD48A", .85), bevel=0)
TAB = box((9.4, 3.8, 1.5), (0, .2, -.8), WOOD, bevel=.1); box((9.6, 4, .16), (0, .2, -.08), mat("E8B27C", .5, coat=.2), bevel=.05)
CUSH = box((4.1, 2, .2), (0, -.1, .08), RED, bevel=.09)
M = [melon(), melon()]

# 競りの人たち
BID = [person(c, cap, k=1.25) for c, cap in (("3A86FF", "FFFFFF"), ("FF7F11", "2EC4B6"), ("2EC4B6", "FFB400"), ("8338EC", "FF5A5F"), ("FF5A5F", "3A86FF"), ("FFB400", "8338EC"))]
BP = [(-3.4, 3.6), (3.4, 3.6), (-2.5, 5.0), (2.5, 5.0), (-4.3, 5.4), (4.3, 5.4)]
AUC = person("2B2A3A", None, "2B2A3A", 1.35); PODB = box((2.2, 1.1, 2.6), (0, 3.3, -.3), WOOD, bevel=.08)
MAL = empty((.95, 2.95, 1.1)); cyl(.09, 1.1, (0, 0, .55), WOOD, MAL, v=16); cyl(.27, .8, (0, 0, 1.1), mat("8A4B2A", .4, coat=.4), MAL, rot=(0, math.pi / 2, 0), v=24)

# 味くらべ
XB = 15
box((8, 4, 1.5), (XB, .2, -.8), mat("BFE3D0", .6), bevel=.12)
PL, RO = melon(False), melon()
COINS = [cyl(.85, .2, HIDE, GOLD, v=36, bevel=.05) for _ in range(26)]

# 取材陣
def camera(c):
    r = empty(); box((1.15, .75, .85), (0, 0, .5), c, r, .12); cyl(.33, .4, (0, -.5, .45), DARK, r, rot=(math.pi / 2, 0, 0)); cyl(.24, .06, (0, -.72, .45), mat("7FD4FF", .1, emit=.4, coat=1), r, rot=(math.pi / 2, 0, 0))
    box((.4, .4, .22), (0, 0, 1.02), DARK, r, .05); f = ball(.3, (.38, -.35, 1.05), mat("FFFFFF", .3, emit=7), r, seg=16)
    for q in (-1, 1): ball(.09, (q * .3, -.4, .84), EYE, r, (1, .5, 1.2), 14)
    return r, f
CP = [(-3.3, -1.1, 0, -.95), (3.3, -1.1, 0, .95), (-3.0, .7, 0, -.7), (3.0, .7, 0, .7), (-2.2, -2.5, -.5, -1.6), (2.2, -2.5, -.5, 1.6)]
CAMS = [camera(COL[i]) for i in range(6)]
MIC = []
for i, x in enumerate((-1.5, -.5, .5, 1.5)):
    r = empty(); cyl(.07, 1.6, (0, 0, -.7), DARK, r, v=14); ball(.24, (0, 0, .2), COL[i], r, seg=18); box((.3, .3, .2), (0, 0, -.12), SH, r, .04); MIC.append((r, x))

# テレビの壁
def tv(i):
    r = empty(); box((2.7, .4, 2.1), (0, 0, 0), COL[i % 6], r, .15); box((2.3, .06, 1.7), (0, -.2, 0), mat("CFF0FF" if i % 2 else "FFF0B8", .5, emit=.35), r, .05)
    for q in (-1, 1): line([(0, 0, 1.0), (q * .4, 0, 1.45)], .035, DARK, r)
    if i % 3 == 1:
        prism([(-.6, -.6), (.6, -.6), (.6, .25), (-.6, .25)], .1, (0, -.25, 0), SH, r, .03); f = Face(r, 0, -.33, -.12, .8)
        for j in range(5): box((.27, .14, .32), (-.54 + j * .27, -.29, .38), RED if j % 2 == 0 else SH, r, .03)
    else: ball(.62, (0, -.25, -.08), NET, r, (1, .2, 1)); crown(r, .5, .62).location.y = -.28; f = Face(r, 0, -.4, -.05, .85)
    return r, f
TVS = [(tv(i), ((i % 3 - 1) * 3.0, 4.2, 1.6 + (i // 3) * 2.65)) for i in range(15)]

# お店とメガホン
SHOP = empty(); box((2.3, 1.6, 1.9), (0, 0, .95), mat("FFF3DC", .6), SHOP, .08); SF = Face(SHOP, 0, -.86, .85, 1.3)
for j in range(6): box((.42, .75, .5), (-1.05 + j * .42, -.75, 1.75), RED if j % 2 == 0 else SH, SHOP, .08).rotation_euler = (.5, 0, 0)
box((2.0, .2, .55), (0, -.5, 2.35), mat("3A86FF", .4, coat=.3), SHOP, .08); text("SHOP", .5, (0, -.63, 2.35), WHITE, SHOP)
MEG = empty(); bpy.ops.mesh.primitive_cone_add(radius1=.62, radius2=.14, depth=1.1, location=(0, 0, 0), vertices=36, end_fill_type="NOTHING")
o = fin(bpy.context.object, mat("FF5A5F", .4, coat=.4), MEG); o.rotation_euler = (0, -math.pi / 2, 0); d = o.modifiers.new("s", "SOLIDIFY"); d.thickness = .05
cyl(.2, .3, (-.62, 0, 0), SH, MEG, rot=(0, math.pi / 2, 0)); box((.12, .12, .4), (-.25, 0, -.4), DARK, MEG, .04)
RING = []
for i in range(4):
    bpy.ops.mesh.primitive_torus_add(major_radius=.5, minor_radius=.05, major_segments=36, minor_segments=8); RING.append(fin(bpy.context.object, mat("FFC21A", .4, emit=.8)))
CUST = [person(c, None, h, .95) for c, h in (("2EC4B6", "5B3A29"), ("FF8FAB", "2B2A3A"), ("FFB400", "8A4B2A"))]

# 看板と切ったメロン
BB = empty(); box((7.2, .3, 4.4), (0, 0, 0), GOLD, BB, .15); box((6.6, .1, 3.8), (0, -.16, 0), mat("FF4F87", .5, emit=.15), BB, .05); text("AD", 2.5, (0, -.26, .55), WHITE, BB)
for q in (-2.2, 2.2): box((.3, .25, 5), (q, .15, -4.4), DARK, BB, .04)
BULB = [ball(.13, (x, -.2, z), mat("FFF3A0", .3, emit=2.2), BB, seg=12) for x, z in [(-3.4 + i * .85, s * 2.05) for i in range(9) for s in (-1, 1)] + [(s * 3.45, -1.2 + i * .8) for i in range(4) for s in (-1, 1)]]
def wedge():
    r = empty(); n = 14; arc = lambda R: [(R * math.cos(math.pi + math.pi * i / n), .75 + R * math.sin(math.pi + math.pi * i / n)) for i in range(n + 1)]
    prism(arc(.85), .5, (0, 0, .1), mat("6FA84C", .5), r, .03); prism(arc(.76), .56, (0, 0, .12), mat("FF9A3D", .35, coat=.6), r, .03); return r, Face(r, 0, -.31, .56, .85)
WED = [wedge(), wedge()]

area((-6, -8, 12), (0, 0, 0), 5, 1350, (1, .95, .88)); area((8, -5, 9), (0, 2, 1), 5, 750, (.88, .94, 1)); area((-2, 5, 12), (0, 9, 5), 6, 700, (1, .95, .9))
area((XB - 4, -8, 11), (XB, 0, 2), 5, 1100, (1, .95, .88)); area((XB + 6, -5, 9), (XB, 0, 3), 5, 600, (.88, .94, 1))

C0 = ((0, 0, .75), (0, -9.6, 2.5)); WIDE = ((0, 1.2, .7), (0, -14.2, 5.6)); TASTE = ((XB, 0, 1.4), (XB, -13.5, 3.2)); TASTE2 = ((XB, 0, 2.5), (XB, -17.5, 3.6))
PRESS = ((0, -.3, .5), (0, -14.5, 5)); WALL = ((0, 3, 3.9), (0, -20, 4.8)); STORE = ((.35, 0, .7), (.35, -16.4, 4.4)); SIGN = ((0, 0, 1.3), (0, -15, 2.8))
HIT1, HIT2 = S[1] + D[1] * .72, S[3] + D[3] * .3; UP = S[2] + D[2] * .25
HALF = S[6] + D[6] * .53; HOME = S[6] + D[6] * .93
MOVES = [(S[1] - .35, .8, WIDE), (S[2] - .25, .5, TASTE), (UP, 1.2, TASTE2), (S[3] - .25, .5, WIDE), (HIT2, .5, PRESS), (S[4] - .2, .9, WALL), (S[5] - .2, .8, STORE), (S[6] - .2, .7, SIGN), (HOME, 1.0, C0)]
json.dump(dict(hit1=HIT1, hit2=HIT2, up=UP, half=HALF, home=HOME), open(f"{W}/events.json", "w"))
inout = lambda t, a, b, d=.4: back(t, a, d) * (1 - ease(t, b, .35))

def update(t):
    look(*cams(t, C0, MOVES))
    # メロン2玉
    for i, (r, f) in enumerate(M):
        x = -1.0 + 2 * i; k = 1; z = .16 + hop(t, 1.25 + i * .08, .4, .4) + hop(t, HIT1 + .1, .45, .5) + hop(t, HIT2 + .05, .45, .5)
        if S[3] + 1.2 < t < HOME: z += .13 * abs(math.sin(t * 6 + i * 1.3))
        s = ease(t, S[5] - .3, .5) * (1 - ease(t, S[6] - .3, .5)); r.location = (x - 1.35 * s + (.0), -.1, z)
        r.rotation_euler = (0, .05 * math.sin(t * 2 * math.pi * 14 / END + i * 2), .06 * math.sin(t * 2 * math.pi * 7 / END + i)); f.set(t, ph=i)
    CUSH.location.x = -1.35 * ease(t, S[5] - .3, .5) * (1 - ease(t, S[6] - .3, .5))
    # 競り
    on = S[1] - .5 < t < S[4] + .4; dn = 6 * ease(t, S[4] - .1, .45)
    for i, (r, b, f, ft, h) in enumerate(BID):
        r.location = (*BP[i], -1.6 - dn) if on else HIDE; w = S[1] + .1 < t < HIT1; b.location.z = .18 * abs(math.sin(t * 7 + i * 1.1)) if w or t > HIT1 else 0
        h[i % 2].location = ((-1) ** (i % 2 + 1) * .62, -.15, 1.9 + .2 * math.sin(t * 13 + i)) if w and math.sin(t * 5 + i * 2.1) > -.5 else ((-1) ** (i % 2 + 1) * .55, -.15, .75); f.set(t, ph=i)
    r, b, f, ft, h = AUC; r.location = (0, 4.4, .1 - dn) if on else HIDE; f.set(t); PODB.location.z = -.3 - dn if on else -60
    a = max([1 - abs(t - q + .0) / .16 if 0 <= q - t < .16 else 0 for q in (HIT1, HIT2)]); near = min(abs(t - HIT1), abs(t - HIT2)); up = max(ease(t, q - .55, .3) * (1 if t < q - .1 else max(0, (q - t) / .1)) for q in (HIT1, HIT2))
    MAL.location = (1.0, 2.75, 1.15 - dn) if on else HIDE; MAL.rotation_euler = (1.45 * (1 - up) * .0 + (1.35 - 1.5 * up), 0, 0)
    # 味は同じくらい、値段だけが積み上がる
    show = S[2] - .5 < t < S[3] + .4; n = 25 * ease(t, UP, 1.3)
    PL[0].location = (XB - 1.65, 0, .15 + hop(t, S[2] + .3, .4, .3)) if show else HIDE; PL[1].set(t, sad=t > UP + .7)
    RO[0].location = (XB + 1.65, 0, .15 + .2 * n + hop(t, S[2] + .45, .4, .3)) if show else HIDE; RO[1].set(t, ph=1); RO[0].rotation_euler = (0, .04 * math.sin(t * 9) * (n > 1), 0)
    COINS[0].location = (XB - 1.65, 0, .05) if show else HIDE
    for i, o in enumerate(COINS[1:]): o.location = (XB + 1.65 + .05 * math.sin(i * 2.3), .04 * math.cos(i * 3.1), .05 + .2 * i) if show and (i <= n) else HIDE
    # 取材
    late = t > S[5] + .5; q0, q1 = (S[6] - .1, HALF - .15) if late else (HIT2 + .1, S[5] - .4)
    for i, (r, f) in enumerate(CAMS):
        x, y, z, a = CP[i]; g = back(t, q0 + i * .07, .5); out = ease(t, q1, .5); s = 1 if x > 0 else -1
        r.location = (x + s * (6 * (1 - g) + 7 * out), y, z + .14 * abs(math.sin(t * 8 + i))) if q0 < t < q1 + .6 else HIDE
        r.rotation_euler = (0, 0, a); f.scale = (1,) * 3 if int(t * 12 + i * 5) % 7 == 0 and (t < S[4] + .5 or late) else (.35,) * 3
    for i, (r, x) in enumerate(MIC):
        g = back(t, q0 + .2 + i * .08, .4) * (1 - ease(t, q1, .4)); r.location = (x, -2.5, -2.4 + 2.35 * g) if g > .01 else HIDE; r.rotation_euler = (-.35, -x * .12, .06 * math.sin(t * 9 + i))
    # テレビ
    for i, ((r, f), p) in enumerate(TVS):
        g = inout(t, S[4] + .05 + (i * 7 % 15) * .075, S[5] - .35); r.location = p if g > .02 else HIDE; r.scale = (max(.01, g),) * 3; r.rotation_euler = (0, .04 * math.sin(t * 6 + i), 0); f.set(t, ph=i)
    # お店
    g = inout(t, S[5] - .05, S[6] - .3); SHOP.location = (2.5, .7, .02 + hop(t, S[5] + D[5] * .5, .4, .4)) if g > .02 else HIDE; SHOP.scale = (max(.01, g) * 1.2,) * 3; SF.set(t, ph=1)
    g = inout(t, S[5] + .25, S[6] - .3); m = Vector((-.35, -1.4, 1.9)); MEG.location = m if g > .02 else HIDE; MEG.scale = (max(.01, g) * (1 + .06 * math.sin(t * 20)),) * 3; MEG.rotation_euler = (0, -.05, 0)
    for i, o in enumerate(RING):
        u = (t * 1.5 + i / 4) % 1; o.location = m + Vector((.6 + 1.7 * u, 0, .08 * u)) if S[5] + .5 < t < S[6] - .3 else HIDE; o.scale = (.7 + 1.1 * u,) * 3; o.rotation_euler = (0, math.pi / 2, 0)
    for i, (r, b, f, ft, h) in enumerate(CUST):
        g = ease(t, S[5] + .7 + i * .22, .8); r.scale = (.62,) * 3; r.location = (6.5 - (5.0 - i * 1.0) * g, -1.45, 0 + .22 * abs(math.sin(t * 9 + i))) if S[5] + .6 < t < S[6] - .05 else HIDE; f.set(t, ph=i)
    # 看板
    g = back(t, HALF - .1, .5) * (1 - ease(t, HOME - .05, .55)); BB.location = (0, 2.6, -3.4 + 7.3 * g) if g > .01 else HIDE
    for i, o in enumerate(BULB): o.scale = (1.25,) * 3 if (i + int(t * 6)) % 2 else (.7,) * 3
    for i, (r, f) in enumerate(WED):
        g = back(t, HALF + .25 + i * .15, .4) * (1 - ease(t, HOME - .1, .35)); r.location = ((-1.15, 1.15)[i], -1.75, .0 + .12 * abs(math.sin(t * 7 + i))) if g > .02 else HIDE; r.scale = (max(.01, g),) * 3; f.set(t, ph=i)

run(update, dict(plain=(XB - 1.65, 0, 2.75), royal=(XB + 1.65, 0, 3.4), shop=(2.7, 0, 3.2), top=(0, 0, 3)))
