"""左から 農園 → 船 → 検疫ゲート → 室（むろ） → お店 を一直線に並べ、バナナを追いかける"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SH, WOOD, INK = mat("FFFFFF", .4), mat("C98B52", .6), mat("3A2A20", .5)
RED, NAVY, STEEL = mat("FF4D4D", .4, coat=.3), mat("22304F", .4, coat=.3), mat("DDE6EE", .4)
GREEN, YELLOW = srgb("6FBF3A"), srgb("FFD21F")
LAMPR, LAMPG = srgb("FF2A2A"), srgb("22D968")
GX, RXX, SX = 22.6, 29.0, 36.5            # ゲート・室・お店
bg.inputs[1].default_value = .62

# ---------- 背景 ----------
box((140, .2, 90), (18, 44, 20), mat("9ADCFB", .9, emit=.75), bevel=0)
box((140, 70, .3), (18, 10, -.55), mat("2FA8DE", .25, coat=.4), bevel=0)
def cloud(x, y, z, k):
    for dx, dz, r in ((-1.1, 0, .8), (0, .35, 1.1), (1.2, 0, .85)): ball(r * k, (x + dx * k, y, z + dz * k), mat("FFFFFF", .9, emit=.35), None, (1, .6, .8), 18)
for c in ((-3, 30, 15, 1.6), (5, 34, 20, 2), (11, 30, 13, 1.5), (17, 34, 18, 2), (24, 30, 17, 1.6), (31, 34, 21, 2), (38, 30, 16, 1.7)): cloud(*c)
def waves(y, col, amp, z, x1=45):
    n = 240; w = x1 + 20; pts = [(-20, -1.5), (x1, -1.5)] + [(x1 - w * i / n, amp * math.sin(i * w / n * 2.6)) for i in range(n + 1)]
    return prism(pts, .5, (0, y, z), mat(col, .3, coat=.4), None, 0)
WV = [waves(-1.75, "4FC0EE", .13, .05, 19.2), waves(-3.0, "2C9BD2", .15, -.2), waves(2.4, "6CCDF3", .12, .3, 19.2)]

# ---------- 農園の島 ----------
ball(3.6, (-.6, .6, -.5), mat("F4DBA0", .9), None, (1, .85, .2), 40); ball(3.1, (-.8, .8, -.25), mat("7CCB5A", .9), None, (1, .8, .2), 40)
line([(-1.5, 1, 0), (-1.45, 1, 1.5), (-1.3, 1, 3.0), (-1.1, 1, 4.3)], .24, mat("9BB05A", .7))
LEAF = [mat("3FA34D", .5, coat=.2), mat("57B84F", .5, coat=.2)]
for i, a in enumerate((-10, 40, 95, 150, 200, 250, 310)):
    h = empty((-1.1, 1, 4.3)); h.rotation_euler = (0, 0, math.radians(a))
    for j in range(5):
        u = j / 4; ball(.5, (.4 + u * 1.75, 0, .45 * math.sin(u * 2.7) - .55 * u * u), LEAF[i % 2], h, (.75, .75 * math.sin(.55 + u * 2.1), .12), 16).rotation_euler = (0, -.6 + 1.6 * u, 0)
line([(-1.0, .9, 4.2), (-.45, .3, 4.1), (-.1, 0, 3.75)], .07, mat("6E8F3A", .6))

# ---------- バナナ ----------
def banana(k):
    r = empty(); b = empty((0, 0, 0), r); m = mat("FFD21F", .4 + k * .001, coat=.35); m.use_nodes = True
    R0, n, q = 1.25, 22, 18; vs, fs = [], []; mid = .95
    for i in range(n + 1):
        u = i / n; a = math.radians(-44 + 88 * u); cx, cz = R0 * (1 - math.cos(a)) * 1.0, mid + R0 * math.sin(a)
        rad = .34 * (max(0, 1 - abs(2 * u - 1) ** 3.2)) ** .5 + .055
        for j in range(q):
            f = 2 * math.pi * j / q; e = rad * (1 + .035 * math.cos(5 * f))
            vs.append((cx - e * math.cos(f) * math.cos(a), e * math.sin(f), cz + e * math.cos(f) * math.sin(a)))
    for i in range(n):
        for j in range(q): fs.append((i * q + j, i * q + (j + 1) % q, (i + 1) * q + (j + 1) % q, (i + 1) * q + j))
    fs += [tuple(range(q - 1, -1, -1)), tuple(range(n * q, n * q + q))]
    me = bpy.data.meshes.new("bn"); me.from_pydata(vs, [], fs); me.validate(); me.update()
    o = bpy.data.objects.new("bn", me); sc.collection.objects.link(o); fin(o, m, b)
    line([(.34, 0, 1.78), (.47, 0, 1.98), (.52, 0, 2.12)], .075, m, b); ball(.085, (.525, 0, 2.13), INK, b, seg=12)
    ball(.1, (.36, 0, .07), INK, b, seg=12)
    fc = Face(b, .0, -.32, 1.05, .92)
    ft = [ball(.13, (.06 + s * .19, -.05, .07), INK, r, (1, 1.35, .7), 14) for s in (-1, 1)]
    inp = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs
    return dict(r=r, b=b, f=fc, ft=ft, c=inp["Base Color"], e=inp["Emission Color"], es=inp["Emission Strength"])
BN = [banana(i) for i in range(3)]; YB = banana(9)
def color(b, k):
    c = mix(GREEN, YELLOW, k); b["c"].default_value = c; b["e"].default_value = c; b["es"].default_value = .12

# ---------- 船（冷たい部屋が見える） ----------
SHIP = empty(); COLD = mat("BFE6FF", .5, emit=.35)
prism([(-3.0, 1.05), (-2.5, -.6), (2.5, -.6), (3.35, 1.25), (2.6, 1.05)], 2.4, (0, 0, 0), RED, SHIP, .08)
prism([(-2.86, .62), (-2.8, .42), (2.9, .42), (3.02, .62)], 2.44, (0, 0, 0), SH, SHIP, .02)
box((4.0, 2.0, .16), (.55, 0, 1.12), STEEL, SHIP); box((4.0, .14, 2.7), (.55, .95, 2.45), COLD, SHIP)
for x in (-1.45, 2.55): box((.16, 2.0, 2.7), (x, 0, 2.45), STEEL, SHIP)
box((4.3, 2.2, .22), (.55, 0, 3.88), NAVY, SHIP, .06)
box((1.0, 1.7, 3.6), (-2.1, 0, 2.7), SH, SHIP, .1); box((1.2, 1.85, .22), (-2.1, 0, 4.55), RED, SHIP, .06)
for z in (2.3, 3.0, 3.75): cyl(.2, .1, (-2.1, -.86, z), mat("4CB8F0", .2, coat=.6), SHIP, rot=(math.pi / 2, 0, 0), v=24)
cyl(.26, .8, (-2.1, .1, 5.0), NAVY, SHIP)
for i in range(9): ball(.05 + .02 * (i % 3), (-1.2 + i * .44, -.98, 3.7 - .06 * (i % 2)), SH, SHIP, (1, 1, 2.2 + i % 3), 10)
ZZ = [text("Z", .85, (0, 0, 0), mat("3A6BFF", .5, emit=.5)) for _ in range(6)]
FLK = [ball(.045, (0, 0, 0), mat("FFFFFF", .5, emit=.8), None, seg=8) for _ in range(16)]
FLP = [(random.uniform(-1.3, 2.4), random.uniform(-.3, .7), random.random()) for _ in FLK]
SMK = [ball(.28, (0, 0, 0), mat("FFFFFF", .9, emit=.3), None, seg=14) for _ in range(4)]

# ---------- 港とゲート ----------
box((30, 7, 1.2), (34.9, 1.4, -.6), mat("D7DCE0", .8), bevel=.08); box((30, .3, .16), (34.9, -1.95, .0), mat("FFC93A", .5), bevel=.03)
box((30, 1.5, .03), (34.9, -.3, .01), mat("F2F5F7", .7), bevel=0)
prism([(-6, 0), (6, 0), (1.3, 5.6), (-1.3, 5.6)], .5, (31, 20, -.4), mat("6F97D8", .9), None, .1); prism([(-2.5, 0), (2.5, 0), (1.3, 1.62), (-1.3, 1.62)], .55, (31, 19.9, 3.6), SH, None, .1)
for i, (x, h, c) in enumerate(((22, 5, "FFD9C7"), (24.3, 7, "CFE3FF"), (26.6, 4.6, "FFE9A8"), (35, 5.4, "D6F0DC"), (37.6, 7.4, "FFD9C7"), (40, 5, "CFE3FF"))):
    box((2, 1.6, h), (x, 9, h / 2 - .1), mat(c, .8))
    for zz in range(int(h) - 1):
        for xx in (-.5, .5): box((.5, .1, .5), (x + xx, 8.18, .9 + zz), mat("7FB6DA", .3), bevel=.02)
box((1.7, 1.2, 3.3), (GX + .7, 1.35, 1.65), NAVY, bevel=.18); GF = Face(empty((GX + .7, .72, 0)), 0, 0, 2.35, 1.5, WHITE)
for e in GF.eyes: ball(.06, (.01, -.09, 0), EYE, e, seg=12)
box((2.9, .5, .95), (GX + .5, 1.2, 3.95), SH, bevel=.12); text("植物検疫", .62, (GX + .5, .92, 3.95), NAVY)
LM = mat("FF2A2A", .301, emit=1.0); LP = ball(.36, (GX + .7, 1.35, 4.75), LM); LI = next(x for x in LM.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs
DOOR = empty()
for i in range(6): box((.26, 2.1, .3), (GX, -.25, .2 + i * .3), RED if i % 2 == 0 else SH, DOOR, .03)

# ---------- 虫 ----------
FLY = empty(); ball(.2, (0, 0, 0), mat("E08A2E", .4, coat=.4), FLY, (.9, 1, 1), 20); ball(.17, (0, .02, -.2), INK, FLY, (.9, 1, 1), 16)
FF = Face(FLY, 0, -.17, .04, .5, cheeks=False)
WG = [ball(.24, (s * .26, .08, .1), mat("EAF7FF", .2, emit=.3), FLY, (1, .15, .55), 14) for s in (-1, 1)]

# ---------- 室（むろ） ----------
WARM = mat("FFC27A", .7, emit=.2)
box((5.0, .16, 3.4), (RXX, 1.6, 1.7), WARM); box((5.0, 2.6, .14), (RXX, .4, .03), mat("E9A35F", .6))
for x in (-2.5, 2.5): box((.18, 2.6, 3.4), (RXX + x, .4, 1.7), mat("B5653A", .6))
prism([(-3.0, 0), (3.0, 0), (2.3, 1.05), (-2.3, 1.05)], 3.0, (RXX, .4, 3.4), mat("8E4A2C", .6), None, .1)
box((3.3, .14, .8), (RXX, -1.2, 3.95), SH, bevel=.06); text("バナナの部屋", .48, (RXX, -1.3, 3.95), mat("8E4A2C", .6))
GAS = [ball(.17, (0, 0, 0), mat("FFF6D8", .9, emit=.4), None, seg=12) for _ in range(12)]
STAR = [ball(.09, (0, 0, 0), mat("FFF27A", .4, emit=1.2), None, seg=8) for _ in range(24)]

# ---------- お店 ----------
box((4.6, 1.5, 1.0), (SX, .3, .5), WOOD); box((4.8, 1.7, .14), (SX, .3, 1.02), mat("E8B77C", .5)); box((4.6, .14, 4.2), (SX, 1.5, 2.1), mat("FFF1D6", .8))
for x in (-2.2, 2.2): cyl(.08, 3.4, (SX + x, -.75, 1.9 + .2), SH)
for i in range(8): box((.62, 2.7, .12), (SX - 2.17 + i * .62, .2, 4.0), RED if i % 2 == 0 else SH, bevel=.03).rotation_euler = (.32, 0, 0)
box((2.9, .1, .62), (SX, -.62, .52), mat("FFE03A", .5), bevel=.04); text("食べごろ！", .46, (SX, -.7, .52), RED)
MAN = empty(); BOD = empty((0, 0, 0), MAN)
ball(.5, (0, 0, .62), mat("3A86FF", .5), BOD, (1, .85, 1.15), 28); ball(.47, (0, 0, 1.45), mat("FFCF9E", .5), BOD, seg=28)
ball(.5, (0, .07, 1.56), mat("5B3A29", .6), BOD, (1, .97, .92), 28); MF = Face(BOD, 0, -.43, 1.42, 1.05)
for q in (-1, 1): ball(.17, (q * .22, -.05, .1), NAVY, MAN, (1, 1.4, .7), 16)

for x in (0, 9, 20, 30, 39): area((x - 3, -9, 11), (x, 0, 1), 6, 620, (1, .95, .88))

# ---------- 時間割 ----------
C0 = ((GX - .45, .2, 2.05), (GX - 2.3, -10.2, 3.8)); CF = ((GX - .45, 0, 2.0), (GX - 1.4, -9.0, 3.0))
FARM = ((.7, .2, 2.5), (.5, -15.5, 5.6)); FARM2 = ((3.7, .2, 2.4), (3.5, -17.0, 5.8)); DOCK = 16.2; X0 = 5.6
SAIL0, SAIL1 = S[3] - .1, S[4] - .3; ARR = S[4] - .25; TURN = S[4] + D[4] * .74; WAKE = S[4] + D[4] * .32
TOSHOP = S[5] - .15; HOME = S[6] + D[6] * .5; DROP = S[2] + D[2] * .42; LOAD = S[2] + D[2] * .7; OPEN = HOME + .5; SHUT = HOME + 2.05; FLYIN = S[1] + D[1] * .4
json.dump(dict(drop=DROP, load=LOAD, arr=ARR, turn=TURN, wake=WAKE, shop=TOSHOP, home=HOME, fly=FLYIN, shut=SHUT, sail=SAIL0), open(f"{W}/events.json", "w"))
def shipx(t): return X0 + (DOCK - X0) * ease(t, SAIL0, SAIL1 - SAIL0)
def shipz(t): return .1 + .07 * math.sin(t * 3)
def camera(t):
    x = shipx(t); SEA = ((x + .1, 0, 2.3), (x + .3, -15.0, 4.2))
    return cams(t, C0, [(S[1] - .1, .5, CF), (S[2] - .3, .8, FARM), (LOAD - .25, .7, FARM2), (SAIL0, .9, SEA), (ARR + .05, 1.15, ((RXX, 0, 2.0), (RXX, -13.0, 4.0))),
        (TOSHOP, .9, ((SX + .1, 0, 2.05), (SX - .1, -13.2, 4.2))), (S[6] - .1, .6, ((SX + .3, 0, 2.0), (SX + .3, -12.2, 3.9))), (HOME, .85, C0)])
def hops(t, a, d, p, q, n, h, lane=0):
    """pからqへ、n回はねながら移動。laneで壁の手前を回り込む"""
    u = cl((t - a) / d); v = mix(p, q, u); return (v[0], v[1] - lane * min(1, 2.2 * math.sin(math.pi * u)), v[2] + h * abs(math.sin(math.pi * u * n)))

def update(t):
    look(*camera(t))
    for i, w in enumerate(WV): w.location.x = .5 * math.sin(t * 2.4 + i * 2)
    sx, sz = shipx(t), shipz(t); SHIP.location = (sx, 0, sz); SHIP.rotation_euler = (0, .02 * math.sin(t * 2.6), 0)
    late = t > OPEN - .05
    for i, b in enumerate(BN):
        slot = (sx - .75 + i * 1.12, -.25, sz + 1.2); tree = (-1.0 + i * .85, -.2 - .1 * i, 1.75); gnd = (-1.0 + i * .95, -.7, .33)
        room = (RXX - 1.55 + i * 1.4, 0, .1); shop = (SX - 1.45 + i * 1.3, .1, 1.09); g = .12 * i; ph = i * .31
        sleep = False; k = 1; rot = .05 * math.sin(t * 5 + i)
        if late:
            a = OPEN + (2 - i) * .16; p = hops(t, a, 1.35, (GX - 4.6 - .3 * (2 - i), -.35, .02), (GX + 3.6, -.35, .02), 4, .6); k = 0
            if t < a: p = HIDE
        elif t < LOAD + g:
            u = ease(t, DROP + g, .35); p = mix(tree, gnd, u); k = 0; rot = .14 * math.sin(t * 5 + i) * (1 - u); p = (p[0], p[1], p[2] + hop(t, DROP + g + .35, .25, .25))
        elif t < ARR + g * .6:
            p = hops(t, LOAD + g, .5, gnd, slot, 1, 1.5, 1.2); k = 0; sleep = t > S[3] + .15; 
            if sleep: rot = .12 + .05 * math.sin(t * 2 + i); p = (p[0], p[1], p[2])
        elif t < TOSHOP + g * .6:
            p = hops(t, ARR + g * .6, 1.25, slot, room, 4, .8, 1.35); k = ease(t, TURN + g * 1.4, .28); sleep = t < WAKE + g * 1.2
            p = (p[0], p[1], p[2] + hop(t, WAKE + g * 1.2, .35, .35) + hop(t, TURN + g * 1.4, .45, .75))
        else:
            p = hops(t, TOSHOP + g * .6, .85, room, shop, 3, .9, 1.35); u = S[5] + D[5] * .55; p = (p[0], p[1], p[2] + hop(t, u + g, .35, .35) + hop(t, S[6] + .1 + g, .35, .35) + hop(t, S[6] + .95 + g, .35, .3))
        b["r"].location = p; spin = 2 * math.pi * ease(t, TURN + g * 1.4, .45) if not late else 0
        b["b"].rotation_euler = (0, rot, spin); b["r"].scale = (1.02,) * 3; color(b, k); b["f"].set(t, ph=ph)
        hang = t < DROP + g + .1
        for f in b["ft"]: f.hide_render = hang
        if sleep:
            for e in b["f"].eyes: e.scale = (1.15, .5, .14)
    # 黄色いバナナ：ゲートに止められる
    y0 = (GX - 1.35, -.35, .02); bump = .42 * (hop(t, .22, .34, 1) + hop(t, S[0] + D[0] * .68, .36, 1)); yp = (y0[0] + bump, y0[1], y0[2] + hop(t, .02, .3, .0) + .55 * bump)
    if t > S[2] + .4 and t < SHUT - .1: yp = HIDE
    elif t >= SHUT - .1: yp = hops(t, SHUT, .85, (GX - 4.4, -.35, .02), y0, 3, .45)
    YB["r"].location = yp; YB["r"].scale = (1.25,) * 3; color(YB, 1)
    fr = t > FLYIN and t < S[2] + .5
    YB["b"].rotation_euler = (0, .05 * math.sin(t * 28) if FLYIN < t < FLYIN + .6 else .0, 0); YB["f"].set(t, sad=(.35 < t < S[2] + .5), ph=1)
    # ゲート
    op = ease(t, S[4] - .3, .25) * (1 - ease(t, S[5], .3)) + ease(t, OPEN - .05, .25) * (1 - ease(t, SHUT, .25))
    DOOR.location = (.05 * math.sin(t * 60) if .4 < t < .62 or 0 < t - S[0] - D[0] * .68 - .15 < .22 else 0, 0, -1.95 * op)
    c = LAMPG if op > .5 else LAMPR; LI["Base Color"].default_value = c; LI["Emission Color"].default_value = c
    LI["Emission Strength"].default_value = 1.2 if op > .5 or t < .05 or t > END - .3 or int(t * 5) % 2 == 0 else .25
    GF.set(t, sad=op < .5, ph=2)
    # 虫
    if FLYIN < t < S[2] + .5:
        u = ease(t, FLYIN, .3); a = (t - FLYIN) * 4.2
        FLY.location = (y0[0] + .1 + (.7 * math.sin(a)) * u, -.35 - .75 * u + .1 * math.cos(a), 1.6 + 1.35 * u + .22 * math.sin(a * 2)); s = 1.35 * u; FLY.scale = (s, s, s)
    else: FLY.location = HIDE
    for i, w in enumerate(WG): w.rotation_euler = (0, (1 if i else -1) * .6 * math.sin(t * 50), 0)
    FF.set(t)
    # 船の中：Z・冷気・煙
    on = S[3] + .3 < t < ARR
    for i, z in enumerate(ZZ):
        u = (t * .55 + i * .37) % 1; j = i % 3
        z.location = (sx - .55 + j * 1.12 + .35 * u, -1.05, sz + 2.75 + 1.3 * u) if on else HIDE; s = .55 + .7 * u; z.scale = (s, s, s)
    for o, (x, y, p) in zip(FLK, FLP): o.location = (sx + x, y, sz + 3.6 - 2.3 * ((p + t * .3) % 1)) if S[2] < t < ARR + 1 else HIDE
    for i, o in enumerate(SMK):
        u = (t * .7 + i / 4) % 1; o.location = (sx - 2.1 - 1.5 * u, .1, sz + 5.4 + 1.3 * u) if SAIL0 < t < ARR + .6 else HIDE; s = .5 + 1.1 * u; o.scale = (s, s, s)
    # 室：ガスと、変身のきらきら
    for i, o in enumerate(GAS):
        u = (t * .45 + i / 12) % 1; g = ease(t, WAKE - .4, .4) * (1 - ease(t, TURN + .2, .4)); x = RXX - 2.1 + (i * 1.7) % 4.2
        o.location = (x + .2 * math.sin(t * 3 + i), .9, .3 + 2.7 * u) if g > 0 else HIDE; s = g * math.sin(math.pi * u) * 1.3; o.scale = (s, s, s)
    for i, o in enumerate(STAR):
        j = i % 3; u = (t - TURN - j * .168 - .15) / .75; a = i // 3 / 8 * 2 * math.pi
        o.location = (RXX - 1.45 + j * 1.4 + 1.1 * u * math.cos(a), -.7, 1.5 + 1.3 * u * math.sin(a)) if 0 < u < 1 else HIDE; s = 1.4 * math.sin(math.pi * cl(u)) ; o.scale = (s, s, s)
    # お客さん
    a = S[5] + D[5] * .15; p = mix((SX + 5.5, -1.5, .02), (SX + 2.3, -1.5, .02), ease(t, a, .9)); w = 1 if a < t < a + .85 else 0
    MAN.location = p; MAN.scale = (1.05,) * 3
    BOD.location.z = abs(math.sin(t * 11)) * .15 * w + hop(t, S[5] + D[5] * .62) + hop(t, S[6] + .2) + hop(t, S[6] + .95); BOD.rotation_euler = (0, 0, -.75 if t < a + .9 else -.3); MF.set(t, ph=2)

run(update, dict(fly=(GX - 1.3, -.4, 3.3), gate=(GX + .7, 1, 4.8), room=(RXX, -1.2, 4.9), ship=(DOCK, 0, 4), stall=(SX, 0, 4.6)))
