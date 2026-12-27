"""値段が動かないホットドッグ。床の下では、会員カードのキャラたちがお店を支えている"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

RED, BLUE, CREAM = mat("E5383B", .35, coat=.4), mat("2F6BE6", .35, coat=.4), mat("FFF6E3", .5)
STEEL, GOLD, DARK = mat("B9C2D0", .35, .6), mat("FFBE1A", .22, .85), mat("33405E", .6)
BUN, SAU, MUS = mat("E9A14E", .5, coat=.2), mat("C4472B", .25, coat=.7), mat("FFD21F", .3, coat=.6)
FACEINK = EYE

def cap(r, w, loc, m, p):                              # 横長のカプセル
    cyl(r, w, loc, m, p, bevel=0, rot=(0, math.pi / 2, 0))
    for q in (-1, 1): ball(r, (loc[0] + q * w / 2, loc[1], loc[2]), m, p)
def hotdog():
    r = empty()
    cap(.42, 1.35, (0, .2, .46), BUN, r); cap(.40, 1.35, (0, -.26, .42), BUN, r); cap(.29, 1.75, (0, -.02, .82), SAU, r)
    line([(-.95 + i * .1, -.05 + .13 * math.sin(i * 1.3), 1.1) for i in range(20)], .055, MUS, r)
    return r, Face(r, 0, -.63, .5, 1.25)
def cup():
    r = empty(); w = mat("FFFFFF", .35, coat=.3)
    bpy.ops.mesh.primitive_cone_add(radius1=.36, radius2=.5, depth=1.25, location=(0, 0, .63), vertices=40); fin(bpy.context.object, RED, r, .03)
    cyl(.54, .1, (0, 0, 1.28), w, r); cyl(.05, .7, (.12, 0, 1.6), w, r, .01, (0, .15, 0))
    return r, Face(r, 0, -.44, .72, 1.05)
def burger():
    r = empty(); ball(.62, (0, 0, .62), BUN, r, (1, 1, .7)); cyl(.64, .16, (0, 0, .5), mat("6B3A22", .6), r, .06)
    cyl(.68, .07, (0, 0, .62), mat("6CC644", .5), r, .03); cyl(.6, .3, (0, 0, .24), BUN, r, .1)
    return r, Face(r, 0, -.56, .78, 1)
def coffee():
    r = empty(); cyl(.42, 1.1, (0, 0, .55), CREAM, r, .06); cyl(.46, .14, (0, 0, 1.15), mat("5B3A29", .5), r); cyl(.435, .36, (0, 0, .3), mat("8A5A3B", .6), r, .02)
    return r, Face(r, 0, -.43, .75, .95)
def ice():
    r = empty()
    bpy.ops.mesh.primitive_cone_add(radius1=.1, radius2=.42, depth=.9, location=(0, 0, .45), vertices=32); fin(bpy.context.object, BUN, r, .02)
    ball(.5, (0, 0, 1.1), mat("FFB3C7", .5), r); ball(.36, (0, 0, 1.55), CREAM, r); ball(.12, (0, 0, 1.95), RED, r)
    return r, Face(r, 0, -.48, 1.1, .95)
def pizza():
    r = empty(); prism([(-.6, 1.2), (.6, 1.2), (.0, 0)], .16, (0, 0, .1), mat("FFC845", .45), r, .06); cap(.13, 1.15, (0, 0, 1.33), BUN, r)
    for x, z in ((-.28, 1.05), (.27, .98), (0, .42)): cyl(.12, .05, (x, -.09, z), SAU, r, .01, (math.pi / 2, 0, 0))
    return r, Face(r, 0, -.12, .82, .8)

# 背景・床・地下
box((90, .2, 40), (0, 9, 8), mat("9BD7F5", .9), bevel=0)
box((7.0, 7.5, .55), (0, 1.55, -.28), STEEL, bevel=.08); box((7.02, .12, .2), (0, -2.2, -.28), mat("FFBE1A", .4, emit=.2))
for i in range(-3, 4): box((.03, 7.3, .02), (i, 1.55, .005), mat("8A95A8", .5), bevel=0)
box((7.0, .2, 3.4), (0, 1.6, -2.2), mat("41507A", .7)); box((8.5, 9, .4), (0, 1.5, -3.95), DARK, bevel=.08)
for x in (-3.42, 3.42): box((.18, 3.8, 3.4), (x, -.3, -2.2), STEEL)
for x in (-3.3, 3.3): box((.35, .35, 6.4), (x, 4.6, 3.0), STEEL)                        # 倉庫の柱と棚
for z in (2.6, 5.9): box((7.0, 1.0, .16), (0, 4.8, z), mat("FF8A1F", .5))
for z in (0, 2.7):
    for i in range(6):
        h = .9 + .5 * ((i * 7 + int(z)) % 3) / 2; box((.95, .8, h), (-2.7 + i * 1.08, 4.8, z + h / 2 + .02), mat(("D9A066", "C98B4E", "E3B57F")[i % 3], .8), bevel=.03)
DOOR = [box((3.5, .12, 3.2), (q * 1.75, -2.1, -2.2), mat("2B4C9B", .5), bevel=.05) for q in (-1, 1)]

# ホットドッグと台
box((2.7, 1.5, 1.2), (0, -.1, .6), RED, bevel=.12); box((2.8, 1.6, .14), (0, -.1, 1.22), WHITE, bevel=.05)
HD, HF = hotdog(); HD.scale = (1.15,) * 3
TAG = empty((0, -.95, .62)); box((1.75, .08, .8), (0, 0, 0), WHITE, TAG, .08); text("$1.50", .58, (0, -.06, -.01), RED, TAG)
for q in (-1, 1): cyl(.05, .04, (q * .76, -.05, .27), GOLD, TAG, .01, (math.pi / 2, 0, 0))
CUP, CF = cup()
# まわりの商品：値札が風船のように上がっていく
OTH = []
for k, (fn, x, y, h) in enumerate(((burger, -2.05, 1.7, .7), (coffee, 2.05, 1.7, .7), (pizza, -1.15, 3.1, 1.7), (ice, 1.15, 3.1, 1.5))):
    box((1.35, 1.2, h), (x, y, h / 2), mat(("FFB400", "2EC4B6", "8338EC", "FF8FAB")[k], .45), bevel=.08)
    o, f = fn(); o.location = (x, y, h)
    tg = empty(); box((.95, .08, .62), (0, 0, 0), WHITE, tg, .07); tg.scale = (1.35,) * 3; text("$", .46, (-.2, -.06, 0), DARK, tg)
    prism([(.03, -.16), (.37, -.16), (.2, .18)], .06, (0, -.06, 0), RED, tg, .02)
    pole = cyl(.035, 1, (0, .05, 0), DARK, None, 0, v=12)
    OTH.append((o, f, tg, pole, x, y, h))

# 会員カード（社名は入れない）
def card(col):
    r = empty(); m = mat(col, .35, coat=.5); box((1.25, .12, 1.55), (0, 0, .95), m, r, .1); box((1.27, .125, .2), (0, 0, 1.45), mat("22304F", .4), r, .01)
    box((.34, .03, .26), (-.36, -.07, 1.1 - .62), GOLD, r, .03); [box((.4, .03, .05), (.25, -.07, .5 - j * .11), WHITE, r, .01) for j in range(2)]
    arms = [line([(q * .6, 0, 1.0), (q * .8, -.02, 1.35), (q * .62, 0, 2.0)], .075, m, r) for q in (-1, 1)]
    legs = [ball(.15, (q * .3, -.05, .1), DARK, r, (1, 1.3, .7)) for q in (-1, 1)]
    return r, Face(r, 0, -.09, 1.0, 1.2), arms
CD = [(card(c), x, y) for c, x, y in (("FF7F11", 0, -1.25), ("3A86FF", -2.1, -1.05), ("2EC4B6", 2.1, -1.05), ("FF8FAB", -1.05, .3), ("7BC950", 1.05, .3))]

# 2億セット：ホットドッグの大群（別の場所に作る）
def pack(r):
    c = bpy.data.collections.new("k")
    for o in [r, *r.children_recursive]: sc.collection.objects.unlink(o) if o.name in sc.collection.objects else None; c.objects.link(o)
    return c
def inst(c, loc):
    o = empty(loc); o.instance_type = "COLLECTION"; o.instance_collection = c; return o
r_, f_ = hotdog(); f_.set(1); ARMY = pack(r_); box((40, 60, .3), (60, 10, -.15), mat("FFC94D", .8), bevel=0)
MANY = [(inst(ARMY, (60 + (i - 2.5) * 2.3 + (j % 2) * 1.15, j * 1.45 - 4, 0)), i, j) for i in range(6) for j in range(16)]

# 利益と会費のコイン（別の場所に作る）
X6 = -60
box((40, 40, .4), (X6, 8, -.2), mat("2EA86B", .7), bevel=0); box((40, .2, 40), (X6, 6, 5), mat("FFD66B", .9), bevel=0); box((6.4, 3, .3), (X6, 0, .1), WHITE, bevel=.1)
COIN = {0: [], 1: []}
for s, (n, x) in enumerate(((10, -1.35), (5, 1.35))):
    for i in range(n):
        e = empty((X6 + x, 0, .45 + i * .42)); cyl(.82, .36, (0, 0, 0), GOLD, e, .06); cyl(.7, .38, (0, 0, 0), mat("FFD75A", .3, .7), e, .02); COIN[s].append(e)
CK, CKF, _ = card("FF7F11")

area((-4, -8, 12), (0, 0, 2), 4, 1100, (1, .95, .88)); area((6, -9, 4), (0, 0, 1), 5, 560, (.86, .93, 1)); area((0, -6, -1.2), (0, 0, -2), 3, 130, (1, .92, .8))
area((56, -8, 14), (60, 4, 0), 6, 2200, (1, .95, .88)); area((X6 - 4, -8, 11), (X6, 0, 2), 4, 1000, (1, .95, .88)); area((X6 + 6, -8, 5), (X6, 0, 2), 5, 500, (.88, .94, 1))

C0 = ((0, 0, 1.95), (0, -11.4, 3.2)); C1 = ((.35, 0, 1.75), (.35, -8.6, 2.9)); W1 = ((0, 0, .3), (0, -15.4, 2.4)); W2 = ((0, 0, -1.6), (0, -12.6, -.6))
DR = S[4] + .15; PUSH = S[6] + .2; HOME = S[6] + D[6] * .52; CUPIN = S[1] + .1; GROW = S[5] - .15; HALF = S[5] + D[5] * .45
json.dump(dict(door=DR, push=PUSH, home=HOME, cup=CUPIN, grow=GROW, half=HALF), open(f"{W}/events.json", "w"))
MV = [(S[1] - .15, .5, C1), (S[3] - .1, .01, W1), (S[4] - .1, .8, W2), (S[5] - .1, .01, W2), (S[6] - .1, .01, W1), (HOME, 1.0, C0)]

def update(t):
    if S[2] - .1 <= t < S[3] - .1:                     # 大群
        u = cl((t - S[2] + .1) / (D[2] + .3)); look((60, 1.5 + 2 * u, .3), (60, -7.5 + u * 1.5, 8.5 + 7 * u))
    elif S[5] - .1 <= t < S[6] - .1: u = cl((t - S[5]) / D[5]); look((X6, 0, 2.3), (X6 - 1 + 2 * u, -12.2, 4.0))
    else: look(*cams(t, C0, MV))
    q = t < S[4]
    HD.location = (0, -.1, 1.29 + hop(t, S[0] + 1.6, .4, .3) + hop(t, S[3] + .15, .4, .25) + hop(t, HOME + .9, .4, .3) + .03 * math.sin(t * 6)); HD.rotation_euler = (0, .05 * math.sin(t * 5) * (1 - ease(t, S[6], .3) * (1 - ease(t, HOME, .5)) * .6), 0)
    HF.set(t, sad=S[3] - .1 < t < S[4] + .3)
    TAG.rotation_euler = (0, .06 * math.sin(t * 16) * (1 if t < S[1] else 0), 0)                           # 引っぱられても動かない値札
    k = back(t, CUPIN, .45); CUP.location = (1.42, -.75, 1.29 + hop(t, CUPIN + .5, .35, .2) if 0 else 0) if t > CUPIN else HIDE
    CUP.scale = (max(.01, k) * 1.25,) * 3; CUP.location.z += hop(t, CUPIN + .5, .35, .3) if t > CUPIN else 0; CF.set(t, ph=1)
    if t > HOME + .6: CUP.location = HIDE
    lift = ease(t, S[6], .3) * .0 + hop(t, PUSH, .4, .2) + hop(t, PUSH + .7, .4, .2)
    for i, (o, f, tg, pole, x, y, h) in enumerate(OTH):
        f.set(t, sad=False, ph=i); o.location.z = h + .04 * math.sin(t * 5 + i)
        a = min(1, t / S[1] * (.8 - i * .1) + i * .13)                                                        # 何度も値上げ
        z = h + 1.75 + (.35 + a * (2.6 - .4 * (i > 1)) if t < S[1] else 2.2) + (hop(t, HOME, 1.5, .5) if t > HOME else 0)
        if t > END - .6: z += (h + 1.75 + .35 + (i * .13) * 2.6 - z) * ease(t, END - .6, .6)
        tg.location = (x * (1.0 if i < 2 else 1), y - .5, z); tg.rotation_euler = (0, .08 * math.sin(t * 6 + i), 0)
        top = z - .3; pole.location = (x, y - .45, (h + top) / 2 + .2); pole.scale = (1, 1, max(.01, top - h - .2))
    o = ease(t, DR, .6) * (1 - ease(t, HOME + .1, .8))
    for q, d in zip((-1, 1), DOOR): d.location.x = q * (1.75 + 3.6 * o); d.location.y = -2.1 - .15 * o
    for i, ((r, f, arms), x, y) in enumerate(CD):
        r.location = (x, y, -3.72 + (.09 * abs(math.sin(t * 5 + i * .9)))); r.scale = (1.45 if i == 0 else 1.4,) * 3; r.rotation_euler = (0, .05 * math.sin(t * 5 + i * 1.7), 0); f.set(t, ph=i)
    for o, i, j in MANY:
        a = S[2] - .1 + math.hypot(i - 2.5, j - 3) * .09; o.scale = (max(.01, back(t, a, .3)),) * 3
        o.location.z = .28 * abs(math.sin(t * 6 - j * .5 + i * .3)); o.rotation_euler = (0, 0, .15 * math.sin(t * 5 + i + j))
    for s, a, dt in ((0, GROW, .11), (1, HALF - 1.0, .16)):
        for i, e in enumerate(COIN[s]):
            u = cl((t - a - i * dt) / .25); e.location.z = .45 + i * .42 + 4 * (1 - u) ** 2 if u > 0 else -60
    b = HALF - 1.0 + 5 * .16 + .2
    CK.location = (X6 + 1.35, 0, .45 + 5 * .42 - .2 + hop(t, b + .3, .35, .3) + hop(t, b + .8, .35, .3)) if t > b - .1 else HIDE
    CK.scale = (max(.01, back(t, b - .1, .35)) * 1.05,) * 3; CKF.set(t)

run(update, dict(tag=(0, -1, .62), cup=(1.42, -.75, 1.0), card=(0, -1.4, -2.0), profit=(X6 - 1.35, -.8, 4.95), fee=(X6 + 1.35, -.8, .8)))
