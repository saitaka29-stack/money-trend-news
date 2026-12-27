"""港。小さなコンテナが、手作業の積み込みを「箱ごとポン」に変える。日本語版と英語版で同じ映像を使うので、画面に言葉は入れない"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

GOLD, COPPER, STEEL = mat("FFBE1A", .25, .8), mat("D9773A", .3, .7), mat("AEB7C4", .35, .6)
WOOD, SACK, DARK = mat("B9793F", .7), mat("E9CFA0", .85), mat("2B3550", .5)
SKIN, ORG = mat("FFCF9E", .5), mat("FF8A1F", .4, coat=.3)
Z = Vector(HIDE)

# 空・海・岸壁
SKY = bpy.data.materials.new("sky"); SKY.use_nodes = True
SKB = next(n for n in SKY.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs; SKB["Base Color"].default_value = (0, 0, 0, 1); SKB["Emission Strength"].default_value = 1; SKB["Specular IOR Level"].default_value = 0
box((120, .2, 90), (0, 40, 10), SKY, bevel=0)
SUN = ball(2.6, HIDE, mat("FFF0A0", .5, emit=1.3), seg=32)
CLOUD = []
for x, y, z, k in ((-7, 36, 14, 1.5), (7.5, 36, 19, 1.8), (-2, 37, 25, 1.4)):
    e = empty((x, y, z)); CLOUD.append(e)
    for q, r in ((-1.3, .8), (0, 1.2), (1.3, .9)): ball(r * k, (q * k, 0, r * .4 * k), mat("FFFFFF", .8, emit=.5), e, (1, .5, .8))
box((120, 60, .3), (0, 31.4, -.75), mat("1E9BD7", .25, coat=.5), bevel=0)
WAVE = [box((random.uniform(1, 2.6), .1, .06), (random.uniform(-14, 14), random.uniform(2.2, 30), -.58), mat("8FDCF7", .4, emit=.2)) for _ in range(46)]
box((60, 22, 1.2), (0, -9.6, -.6), mat("D9D3C7", .85), bevel=.05)
box((60, .5, .14), (0, 1.15, .04), mat("FFC233", .6), bevel=.03)
for x in (-5.4, 5.4): cyl(.28, .6, (x, .7, .3), DARK, bevel=.1)
RAILS = empty()
for y in (-.55, .25): box((60, .09, .1), (0, y, .05), STEEL, RAILS, 0)
for i in range(40): box((.22, 1.3, .05), (-14 + i * .72, -.15, .02), WOOD, RAILS, 0)

# 船（原点=船底の真ん中、甲板 z=2.4）
SHIP = empty(); HULL, RED, WHT = mat("2563C9", .35, coat=.5), mat("E5383B", .4, coat=.3), mat("FFFFFF", .4)
prism([(-3.75, 2.4), (-3.35, .65), (3.45, .65), (4.35, 2.95), (3.5, 2.75), (3.1, 2.4)], 2.2, (0, 0, 0), HULL, SHIP, .1)
prism([(-3.35, .65), (-3.1, 0), (3.1, 0), (3.45, .65)], 2.2, (0, 0, 0), RED, SHIP, .08)
box((6.8, .06, .12), (-.2, -1.1, 2.2), WHT, SHIP, .02)
box((1.5, 1.7, 1.5), (-2.75, 0, 3.1), WHT, SHIP, .1); box((1.9, 1.9, .75), (-2.75, 0, 4.1), WHT, SHIP, .1)
box((1.6, .06, .36), (-2.75, -.95, 4.15), DARK, SHIP, .02)
for x in (-3.1, -2.4): cyl(.17, .08, (x, -.87, 3.2), DARK, SHIP, rot=(math.pi / 2, 0, 0))
cyl(.33, .9, (-2.9, .2, 4.9), RED, SHIP); cyl(.34, .2, (-2.9, .2, 5.15), WHT, SHIP)
SF = Face(SHIP, 1.0, -1.14, 1.55, 2.0)

# コンテナ（幅2.0 奥行1.0 高さ1.05、原点=底の真ん中）
def container(col, dark):
    r = empty(); m = mat(col, .4, coat=.4); d = mat(dark, .45)
    box((1.94, .94, .98), (0, 0, .525), m, r, .03)
    for q in (-1, 1):
        for z in (.05, 1.0): box((2.0, .1, .1), (0, q * .46, z), d, r, .02)
        for x in (-.96, .96): box((.1, .1, 1.05), (x, q * .46, .525), d, r, .02)
    for x in (-.96, .96):
        for z in (.05, 1.0): box((.1, .95, .1), (x, 0, z), d, r, .02)
    for i in range(9):
        x = -.8 + i * .2; box((.07, .04, .8), (x, -.475, .525), d if 0 else m, r, .015); box((.07, .8, .03), (x, 0, 1.02), m, r, .01)
    box((1.12, .05, .5), (0, -.49, .56), m, r, .1)
    return r, Face(r, 0, -.52, .6, 1.12)
HERO, HF = container("FF4F45", "C22F2A")
BOX = [container(*c) for c in (("FFB400", "D18B00"), ("19B5A5", "0E857A"), ("8B5CF6", "6334CC"), ("3FBF5F", "278A41"), ("FF7DAE", "D24F83"), ("3A9BFF", "1F6FC7"), ("FF8A1F", "CC6408"))]
HOLE = box((.02, .8, .84), (-.985, 0, .52), mat("1A1420", .9), HERO, 0)
DOOR = empty((-1.0, .44, .52), HERO); box((.05, .88, .92), (0, -.44, 0), mat("C22F2A", .45), DOOR, .02); box((.05, .04, .8), (-.04, -.6, 0), STEEL, DOOR, .01)
ARMS = [empty((q * .72, 0, .95), HERO) for q in (-1, 1)]
for a in ARMS: cyl(.09, .42, (0, 0, .2), mat("C22F2A", .45), a); ball(.17, (0, 0, .45), WHITE, a)

# 昔の荷物
def sack():
    r = empty(); ball(.42, (0, 0, .33), SACK, r, (1, .75, .8)); ball(.13, (.0, 0, .72), SACK, r); cyl(.1, .06, (0, 0, .64), RED, r); return r
def barrel():
    r = empty(); cyl(.33, .74, (0, 0, .37), WOOD, r, .1); [cyl(.345, .07, (0, 0, z), STEEL, r, .01) for z in (.16, .58)]; return r
def crate():
    r = empty(); box((.66, .6, .6), (0, 0, .3), mat("D99A55", .7), r, .03)
    for z in (.08, .52): box((.7, .64, .1), (0, 0, z), WOOD, r, .02)
    return r
MK = (sack, crate, barrel)
PILE = [MK[i % 3]() for i in range(8)]
PP = [(-2.75, -1.5, 0), (-1.95, -1.6, 0), (-3.3, -2.3, 0), (-2.45, -2.4, 0), (-1.6, -2.45, 0), (-2.35, -1.5, .62), (-2.9, -2.3, .66), (-2.0, -2.4, .62)]
CARRY = [MK[(i + 1) % 3]() for i in range(4)]
DECK = [MK[i % 3]() for i in range(6)]

# 人（働く人4人と社長）
def man(shirt, cap, k=1):
    r = empty(); b = empty((0, 0, 0), r)
    ball(.42, (0, 0, .58), mat(shirt, .5), b, (1, .85, 1.1)); ball(.4, (0, 0, 1.3), SKIN, b)
    if cap: ball(.42, (0, .03, 1.42), mat(cap, .5), b, (1, 1, .8)); box((.5, .3, .06), (0, -.4, 1.47), mat(cap, .5), b, .02)
    f = Face(b, 0, -.37, 1.25, .9)
    ft = [ball(.15, (q * .2, -.05, .1), DARK, r, (1, 1.4, .7)) for q in (-1, 1)]
    return r, b, f, ft
MEN = [man(s, c) for s, c in (("3A86FF", "22304F"), ("7BC950", "8A5A2B"), ("FFB400", "22304F"), ("FF8FAB", "8A5A2B"))]
BOSS = man("33415F", None); bb = BOSS[1]
cyl(.6, .06, (0, 0, 1.55), WOOD, bb); cyl(.36, .36, (0, 0, 1.73), WOOD, bb, .08); cyl(.375, .09, (0, 0, 1.62), RED, bb, .01)
box((.12, .06, .4), (0, -.36, .68), RED, bb, .02)
BULB = empty(); ball(.3, (0, 0, .35), mat("FFE84A", .3, emit=1.6), BULB); cyl(.15, .2, (0, 0, .02), STEEL, BULB)
RAYS = [box((.07, .07, .24), (.55 * math.sin(a), 0, .35 + .55 * math.cos(a)), mat("FFE84A", .3, emit=1.6), BULB) for a in (-1.6, -.8, 0, .8, 1.6)]
for o, a in zip(RAYS, (-1.6, -.8, 0, .8, 1.6)): o.rotation_euler = (0, a, 0)

# 渡し板
pa, pb = Vector((3.7, 1.2, .05)), Vector((1.3, 3.05, 1.8))
RAMP = box((.9, (pb - pa).length, .09), (pa + pb) / 2, WOOD); RAMP.rotation_euler = (pb - pa).to_track_quat("Y", "Z").to_euler(); RAMP0 = RAMP.location.copy()

# お金（6枚の大きなドルと、16枚の小さなセント）
def coin(r, h, m, s):
    e = empty(); cyl(r, h, (0, 0, 0), m, e, h * .2); cyl(r * .8, h * 1.06, (0, 0, 0), m, e, .01)
    text(s, r * 1.7, (0, 0, h * .56), mat('7A4300', .6), e, (0, 0, 0)); return e
BIG = [coin(.78, .24, GOLD, "$") for _ in range(6)]; CENT = [coin(.21, .08, COPPER, "¢") for _ in range(16)]

# クレーン・列車・トラック
CR = empty(); 
for x in (-4.35, 4.35):
    for y in (6.0, 1.75): box((.34, .34, 9.0), (x, y, 4.5), ORG, CR, .05)
    box((.3, 4.4, .3), (x, 3.9, 8.8), ORG, CR, .05)
box((9.2, .5, .6), (0, 6.0, 9.0), ORG, CR, .06); box((9.2, .5, .6), (0, 1.75, 9.0), ORG, CR, .06)
for x in (.35, 1.45): box((.24, 10.5, .4), (x, 2.4, 9.4), ORG, CR, .05)
TRO = empty(); box((1.5, 1.0, .35), (0, 0, 9.05), DARK, TRO, .06)
ROPE = [cyl(.035, 1, HIDE, DARK, v=8, bevel=0) for _ in range(2)]; SPR = box((1.7, .8, .14), HIDE, mat("FFC233", .4), bevel=.03)
def wheels(p, xs, r, y):
    w = []
    for x in xs:
        for q in (-1, 1):
            e = empty((x, q * y, r), p); w.append(e); cyl(r, .2, (0, 0, 0), DARK, e, rot=(math.pi / 2, 0, 0)); cyl(r * .5, .23, (0, 0, 0), STEEL, e, rot=(math.pi / 2, 0, 0)); box((r * .9, .25, .05), (0, 0, 0), WHT, e, 0)
    return w
TRAIN = empty(); g = mat("1FA971", .35, coat=.4)
box((2.2, .9, .2), (1.5, 0, .5), DARK, TRAIN); box((1.7, 1.0, 1.0), (-.95, 0, .95), g, TRAIN, .15); box((.9, 1.02, .5), (-.6, 0, 1.6), g, TRAIN, .1)
box((.5, .06, .3), (-.6, -.51, 1.6), mat("BFE9FF", .3, emit=.3), TRAIN); cyl(.13, .4, (-1.45, 0, 1.6), DARK, TRAIN); box((.5, .3, .1), (.2, 0, .5), DARK, TRAIN)
TF = Face(TRAIN, -1.0, -.52, 1.02, 1.1); TW = wheels(TRAIN, (-1.45, -.5, .8, 2.2), .27, .42)
TRUCK = empty(); y_ = mat("FFC21A", .35, coat=.4)
box((3.6, .8, .16), (.6, 0, .52), DARK, TRUCK); box((1.0, 1.05, 1.35), (-1.35, 0, 1.05), y_, TRUCK, .14); box((.5, 1.06, .45), (-1.45, 0, 1.4), mat("BFE9FF", .3, emit=.3), TRUCK, .04)
KF = Face(TRUCK, -1.35, -.55, .9, .85); KW = wheels(TRUCK, (-1.35, .9, 1.9), .33, .42)

area((-6, -10, 15), (0, 1, 1), 6, 2100, (1, .95, .87)); area((8, -9, 10), (0, 1, 2), 6, 900, (.87, .93, 1)); area((0, 14, 17), (0, 3, 2), 7, 900, (1, .9, .8))

# ---------- 段取り ----------
at = lambda i, k: S[i] + D[i] * k
HS = 1.3; HANDZ = HS * 1.58
SEA = (0, 4.0, -.85); UP = (0, -1.4, HANDZ)              # 船の置き場所：海 / コンテナの頭の上
DROP = at(0, .84); DUSK = at(1, .62)
C0 = ((0, 0, 3.7), (0, -19.5, 5.6)); C1 = ((.1, 1, 1.3), (.1, -18.0, 7.4)); C2 = ((-.5, -2.0, .9), (-.5, -14.4, 6.2))
C3 = ((.4, -1.2, 1.2), (.4, -19.0, 6.4)); C4 = ((0, 1.6, 3.3), (0, -19.5, 7.8)); C5 = ((.1, -2.2, .7), (.1, -11.6, 5.4)); C6 = ((0, -.6, 1.2), (0, -16.4, 10.6))
MOVES = [(DROP, .9, C1), (S[2] - .2, .8, C2), (S[3] - .2, .8, C3), (S[4] - .25, .7, C4), (at(4, .5), .7, C5), (S[5] - .25, .9, C6), (at(6, .5), 1.1, C0)]
COIN = [at(2, .3) + i * .24 for i in range(6)]
IDEA, FALL, CLOSE = at(3, .22), at(3, .5), at(3, .97)
LOAD = [FALL + .4 + i * .15 for i in range(8)]
LIFT, OVER, DOWN, SET = S[4] - .05, S[4] + .55, S[4] + 1.1, S[4] + 1.65
SWAP = at(4, .62)
RIDE = [at(5, .4), at(5, .57), at(5, .74)]               # 船・列車・トラック
STACK = [S[6] + .05 + i * .2 for i in range(4)]
OFF, RISE = at(6, .5), at(6, .62)
SLOT = [(-.45, 0, 2.4), (1.6, 0, 2.4), (-.45, 0, 3.46), (1.6, 0, 3.46), (-.45, 0, 4.52), (1.6, 0, 4.52)]
json.dump(dict(drop=DROP, coin=COIN, idea=IDEA, fall=FALL, load=LOAD, close=CLOSE, lift=LIFT, set=SET, swap=SWAP, ride=RIDE, stack=STACK, off=OFF, rise=RISE), open(f"{W}/events.json", "w"))
UPR = [(-1.7, -1.0, 0), (3.2, -.5, 0), (3.75, 1.2, 0), (1.3, 3.1, 1.6), (-.4, 3.5, 1.6)]; LR = length(UPR)
BLUE, PEACH, DUSKC = (.36, .74, 1), (1, .72, .55), (1, .47, .2)
SKYS = [(DUSK - 1.6, BLUE), (DUSK - 1.0, (.8, .85, .95)), (DUSK - .5, PEACH), (DUSK + .5, DUSKC), (S[3] - .3, DUSKC), (S[3] - .05, PEACH), (S[3] + .1, (.8, .85, .95)), (S[3] + .35, BLUE)]
SQ = lambda t, a: 1 + .16 * math.sin(math.pi * cl((t - a) / .22))   # 着地のつぶれ
LO = lambda p: Vector(p)

def update(t):
    look(*cams(t, C0, MOVES)); w2 = 2 * math.pi / END
    SKB["Emission Color"].default_value = (*keyed(t, SKYS), 1)
    u = cl((t - S[1] + .5) / (S[3] - S[1] + .3)); SUN.location = (8 - 15 * u, 38, 25 - 24 * u ** 1.6) if DROP < t < S[3] else HIDE
    for i, o in enumerate(CLOUD): o.location.x = (-7, 7.5, -2)[i] + .8 * math.sin(w2 * t + i * 2)
    for i, o in enumerate(WAVE): o.scale.x = 1 + .3 * math.sin(round(20 + i % 5) * w2 * t + i)
    # 船
    d = ease(t, DROP, .7); up = ease(t, RISE, .8); h = max(1 - d, up); bob = .09 * math.sin(math.pi * 2 * 16 * t / END)
    p = LO(SEA).lerp(LO(UP), h); arc = math.sin(math.pi * h) * 1.6
    SHIP.location = p + Vector((0, 0, arc + bob * (.6 + .9 * h))); SHIP.rotation_euler = (0, .035 * math.sin(math.pi * 2 * 8 * t / END) * (1 + h), 0); SF.set(t, ph=2)
    SHIP.scale = (1, 1, 1 / SQ(t, SET))
    dk = lambda q: SHIP.matrix_basis @ LO(q)
    # 主役のコンテナ
    HERO.scale = (HS,) * 3; HERO.rotation_euler = (0, 0, 0)
    gz = lambda e: (1, 1, 1 / SQ(t, e))
    base = Vector((.95, -1.2, 0)); arms = 0
    if t < S[1] + .1:
        q = ease(t, DROP + .1, .8); HERO.location = (-9 * q, -1.4, abs(math.sin(q * 9)) * .8 * (q < 1)); arms = 1; HERO.scale = (HS, HS, HS * (1 + .03 * math.sin(math.pi * 2 * 16 * t / END)))
        if q >= 1: HERO.location = Z
    elif t < FALL - .3: HERO.location = Z
    elif t < LIFT:
        q = cl((t - FALL + .3) / .3); HERO.location = base + Vector((0, 0, 11 * (1 - q * q))); s = 1 / SQ(t, FALL)
        b = 1 + sum(.05 * math.sin(math.pi * cl((t - a - .3) / .15)) for a in LOAD); HERO.scale = (HS * b, HS * b, HS * b * s)
    else:
        a, b, c = ease(t, LIFT, .6), ease(t, OVER, .6), ease(t, DOWN, .55); k = HS + (1 - HS) * b
        tgt = dk(SLOT[0]); top = 6.6
        v = Vector((base.x + (tgt.x - base.x) * b, base.y + (tgt.y - base.y) * b, top * a + (tgt.z - top) * c)); HERO.location = v; HERO.scale = (k, k, k)
        if t > SET: HERO.location = tgt + Vector((0, 0, hop(t, RIDE[0], .4, .5))); HERO.scale = gz(SET)
        if t > OFF:
            q = ease(t, OFF, .7); HERO.location = dk(SLOT[0]).lerp(LO((0, -1.4, 0)), q) + Vector((0, 0, 3.4 * math.sin(math.pi * q))); HERO.location.y -= 1.8 * math.sin(math.pi * ease(t, OFF, .55)); k = 1 + (HS - 1) * q; HERO.scale = (k, k, k * (1 + .03 * math.sin(math.pi * 2 * 16 * t / END) * cl((t - RISE) * 2))); arms = ease(t, OFF + .55, .25)
            HERO.rotation_euler = (0, 2 * math.pi * ease(t, OFF + .2, .5), 0)
    HF.set(t, ph=1)
    for a in ARMS: a.scale = (max(.001, arms),) * 3
    DOOR.rotation_euler = (0, 0, -2.0 * ease(t, FALL + .1, .25) * (1 - ease(t, CLOSE - .12, .2)))
    # 荷物の山 → 箱の中へ
    for i, o in enumerate(PILE):
        o.location = LO(PP[i]) + Vector((0, 0, hop(t, IDEA + .1 + i * .02, .3, .2))); k = 1
        j = 7 - i; q = ease(t, LOAD[j], .4)
        if q: o.location = LO(PP[i]).lerp(Vector((-.25, -1.2, .25)), q) + Vector((0, 0, 1.4 * math.sin(math.pi * q))); k = 1 - .5 * q
        if q >= 1 or t < DROP + .3: o.location = Z
        o.scale = (k * back(t, DROP + .3 + i * .05, .3) if t < S[2] else k,) * 3
    # 一人ずつ運ぶ人たち
    lift_in = DROP + .55; v = 3.0
    for i, (r, b, f, ft) in enumerate(MEN):
        s = (t - lift_in) * v + 5.4 - i * 2.9; c = CARRY[i]; c.location = Z; tired = t > DUSK
        if lift_in - .1 < t < S[2] + .1:
            s = max(s, 0) % (2 * LR); go = s < LR; x = s if go else 2 * LR - s; p = LO(along(UPR, x)); q = LO(along(UPR, x + (.1 if go else -.1)))
            r.location = p + Vector((0, 0 if go else -.55, 0)); b.location.z = abs(math.sin(t * 11 + i)) * .12; dx = q.x - p.x
            b.rotation_euler = (0, .08 * math.sin(t * 11 + i), max(-.8, min(.8, dx * 9))); f.set(t, tired, i)
            for n, o in enumerate(ft): o.location.z = .1 + .14 * max(0, math.sin(t * 11 + i + n * math.pi))
            if go: c.location = r.location + Vector((0, -.05, 1.68 + b.location.z)); c.scale = (.95,) * 3
        elif S[2] <= t < S[3] + .15 and i < 1:                        # へとへと
            r.location = ((-.55, 3.3)[i], (-1.3, -1.1)[i], -.18 - .05 * math.sin(t * 5 + i)); b.location.z = 0; b.rotation_euler = (.12, (.16, -.16)[i] + .04 * math.sin(t * 5), 0); f.set(t, True, i)
        else: r.location = Z
    for i, o in enumerate(DECK):
        a = lift_in + .5 + i * .45; k = back(t, a, .25) if a < t < LIFT + .2 else 0; o.location = dk((-1.5 + (i % 3) * .75, -.3 + .1 * (i % 2), 2.4 + (.62 if i > 2 else 0))) if k else Z; o.scale = (max(.01, k),) * 3
    RAMP.location = RAMP0 if DROP + .5 < t < S[3] + .2 else Z
    # ドル6枚 → セント16枚
    for i, o in enumerate(BIG):
        z = .13 + i * .25; o.rotation_euler = (0, 0, i * .5 - .9 if i < 5 else .1); o.location = Z
        if COIN[i] - .3 < t < S[3] - .05: q = cl((t - COIN[i] + .3) / .3); o.location = (1.45, -2.6, z + 7 * (1 - q * q))
        a = at(4, .5)
        if a - .1 < t < S[5]:
            k = back(t, a - .1, .2); q = cl((t - SWAP - i * .03) / .5); ang = i * 1.05 + .3
            o.location = (0 + 7 * q * math.cos(ang), -2.6 + 1.5 * q, z + 9 * q * abs(math.sin(ang)) + 5 * q); o.rotation_euler.x = 8 * q; o.scale = (max(.01, k),) * 3
            if q >= 1: o.location = Z
        else: o.scale = (1, 1, 1)
    for i, o in enumerate(CENT):
        a = SWAP + .3 + i * .035; q = cl((t - a) / .22); c = i % 4
        o.location = (-.78 + c * .52, -2.75 - .12 * (c % 2), .05 + (i // 4) * .085 + 3 * (1 - q * q)) if a < t < S[5] + .1 else Z; o.rotation_euler = (0, 0, .3 * math.sin(i))
    # 社長
    r, b, f, ft = BOSS; q = ease(t, S[3] - .1, .5); out = ease(t, S[4] + .7, .4)
    r.location = (3.15 + 5 * (1 - q) + 5 * out, -2.2, hop(t, IDEA, .4, .5) + hop(t, FALL + .05, .35, .35) + hop(t, SET, .4, .4)) if S[3] - .1 < t < S[4] + 1.1 else Z
    r.scale = (1.15,) * 3; b.rotation_euler = (0, .06 * math.sin(t * 8), -.35); f.set(t, ph=4)
    k = back(t, IDEA, .25) * (1 - ease(t, S[4] - .3, .25)); BULB.location = r.location + Vector((0, 0, 2.6)) if k > .01 else Z; BULB.scale = (max(.01, k) * (1 + .06 * math.sin(t * 16)),) * 3
    # クレーン
    k = ease(t, S[4] - .45, .4) * (1 - ease(t, at(5, .1) - .4, .4)); CR.location = (0, 0, -11 * (1 - k)) if k else Z
    on = LIFT - .1 < t < SET + .3; TRO.location = (HERO.location.x, HERO.location.y, 0) if on else (Z if k == 0 else (.5, 4, -11 * (1 - k)))
    top = HERO.location.z + 1.06 * HERO.scale.z + .07; up_ = 6 * ease(t, SET, .3)
    SPR.location = (HERO.location.x, HERO.location.y, min(8.6, top + up_)) if on else Z; SPR.scale = (HERO.scale.x,) * 3
    for i, o in enumerate(ROPE):
        z = SPR.location.z; o.location = (HERO.location.x + (-.6, .6)[i], HERO.location.y, (z + 9) / 2) if on else Z; o.scale = (1, 1, max(.01, 9 - z))
    # 列車とトラック
    gone = ease(t, at(6, .42), .7) ** 1.5
    for o, y, a, ws, f in ((TRAIN, -1.35, S[5] - .1, TW, TF), (TRUCK, -4.1, S[5] + .15, KW, KF)):
        q = ease(t, a, 1.0); o.location = (-.45 + 10 * (1 - q) - 13 * gone, y, .04) if a < t < at(6, .42) + .75 else Z
        for w in ws: w.rotation_euler = (0, o.location.x / .3 if q else 0, 0)
        f.set(t, ph=3)
    RAILS.location = (0, -1.2, 0 if S[4] + 2 < t < OFF + .15 else -.2 if t < OFF + .3 else -9)
    # ほかのコンテナ：最初と最後は船の上、途中は列車とトラックに乗る
    for i, (o, f) in enumerate(BOX):
        f.set(t, ph=i * .6); o.location = Z; o.scale = (1, 1, 1); o.rotation_euler = (0, 0, 0)
        if i < 5 and t < DROP + .75:
            k = 1 - ease(t, DROP + .15 + i * .05, .3); o.location = dk(SLOT[i + 1]) + Vector((0, 0, 6 * (1 - k) ** 2 - (1.06 if i in (1, 3) else 0))); o.scale = (max(.01, k),) * 3
        elif i < 5 and t > S[5] - 1:
            a = RIDE[0] + .12 if i == 0 else STACK[i - 1] + .25; q = cl((t - a + .3) / .3)
            if q: o.location = dk(SLOT[i + 1]) + Vector((0, 0, 9 * (1 - q * q) - (1.06 * cl((t - OFF - .3) / .25) ** 2 if i in (1, 3) else 0))); o.scale = gz(a)
        elif i > 4:
            v = (TRAIN, TRUCK)[i - 5]; a = RIDE[i - 4]; q = cl((t - a + .3) / .3)
            if q and v.location.z > -5: o.location = v.location + Vector(((1.5, .8)[i - 5], 0, .6 + 8 * (1 - q * q))); o.scale = gz(a)

run(update, dict(ship=(1, 2.8, 5.6), train=(1.05, -1.8, 1.75), truck=(.35, -4.6, 1.7), big=(1.45, -2.6, 2.2), mid=(0, -2.6, 2.2), cent=(0, -2.8, .9), boss=(3, -2.2, 3.6)))
