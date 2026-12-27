"""夕暮れの道ばた。空き地に自販機が降りてきて、100円玉が運営会社と土地の持ち主に分かれる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

STEEL, NAVY, DARK, GOLD = mat("B9C2D0", .35, .6), mat("22304F", .5), mat("1A2138", .6), mat("FFBE1A", .22, .85)
SILV, SKIN, GLOW, YEL = mat("E3E7EE", .3, .5), mat("FFD9B3", .5), mat("FFF6D8", .4, emit=1.1), mat("FFE03A", .4, emit=1.6)
CC = ["FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "7BC950", "FF7F11"]
def can(p, loc, i, k=1):
    m = mat(CC[i % 8], .3, coat=.6); cyl(.12 * k, .34 * k, loc, m, p, .02, v=16); cyl(.105 * k, .37 * k, loc, SILV, p, .01, v=16)
def machine(col, full=True):
    """自動販売機。戻り値=(本体, 扉, 顔, 中の缶)"""
    r = empty(); m = mat(col, .3, coat=.5)
    for x in (-1.12, 1.12): box((.16, 1.4, 4.1), (x, 0, 2.15), m, r, .05)
    box((2.4, .16, 4.1), (0, .66, 2.15), m, r, .03); box((2.4, 1.42, .2), (0, 0, 4.2), m, r, .06); box((2.4, 1.42, .3), (0, 0, .2), NAVY, r, .05)
    box((2.1, .1, 3.8), (0, .52, 2.2), mat("DDE8F7", .5), r)
    stock = []
    if full:
        for j in range(4):
            box((2.08, .8, .06), (0, .1, .75 + j * .85), STEEL, r, .01)
            for i in range(6):
                e = empty((0, 0, 0), r); can(e, (-.82 + i * .33, -.05, 1.02 + j * .85), i * 3 + j, 1.25); stock.append(e)
    d = empty((-1.2, -.72, 0), r)                       # 扉（左が軸）
    box((2.4, .16, 4.1), (1.2, 0, 2.15), m, d, .06); box((2.05, .06, 1.95), (1.2, -.08, 3.02), GLOW, d, .05)
    for j in range(2):
        box((2.0, .12, .05), (1.2, -.14, 2.16 + j * .95), WHITE, d, .01)
        for i in range(6): can(d, (.42 + i * .312, -.2, 2.42 + j * .95), i * 5 + j * 3 + 1, 1.25); box((.2, .05, .07), (.42 + i * .312, -.2, 2.1 + j * .95), YEL if (i + j) % 3 else mat("FF4D4D", .4, emit=1), d, .01)
    box((1.3, .08, .42), (.95, -.08, .62), DARK, d, .06); box((.34, .06, .5), (2.05, -.09, 1.4), SILV, d, .04); box((.05, .04, .22), (2.05, -.13, 1.45), DARK, d, .01)
    return r, d, Face(d, 1.05, -.1, 1.45, 1.55), stock
def person(shirt, hat, straw=False):
    r = empty(); b = empty((0, 0, 0), r); ball(.5, (0, 0, .6), mat(shirt, .5), b, (1, .85, 1.2), 32); ball(.46, (0, 0, 1.42), SKIN, b, seg=32)
    ball(.47, (0, .05, 1.6), mat(hat, .6), b, (1, .97, .72), 32)
    if straw: cyl(.72, .06, (0, .02, 1.68), mat(hat, .7), b, .02)
    else: box((.6, .26, .07), (0, -.43, 1.62), mat(hat, .5), b, .03)
    hands = [ball(.14, (q * .56, -.12, .75), SKIN, b) for q in (-1, 1)]
    for q in (-1, 1): ball(.17, (q * .22, -.06, .1), NAVY, r, (1, 1.4, .7))
    return r, Face(b, 0, -.42, 1.34, 1.0), hands
def pack(r):
    c = bpy.data.collections.new("k")
    for o in [r, *r.children_recursive]: sc.collection.objects.unlink(o); c.objects.link(o)
    return c
def inst(c, loc):
    o = empty(loc); o.instance_type = "COLLECTION"; o.instance_collection = c; return o

# ---- 道ばた ----
box((70, .2, 50), (0, 16, 10), mat("5A6FC0", .9, emit=.55), bevel=0)
box((70, .1, 9), (0, 15.8, 1), mat("FF9E7A", .9, emit=.55), bevel=0)
box((60, 40, .3), (0, 6, -.17), mat("6BAF7B", .9), bevel=0); box((60, 3.6, .3), (0, -2.9, -.12), mat("C9CEDB", .8), bevel=0)
box((60, 9, .3), (0, -9.2, -.155), mat("4A5168", .8), bevel=0)
for i in range(-6, 7): box((1.1, .2, .02), (i * 2.4, -7, .0), WHITE, bevel=0)
for x, h, c in ((-4.3, 4.4, "F2D3B3"), (4.6, 5.4, "BFD3EE"), (.3, 3.2, "EBC2C2")):                      # 家なみ
    y = 9 if x < 1 and x > 0 else 6.5; box((3.6, 3, h), (x, y, h / 2), mat(c, .8), bevel=.05)
    prism([(-2.1, 0), (2.1, 0), (0, 1.5)], 3.4, (x, y, h), mat("8C4A5E", .7), bevel=.05)
    for q in (-1, 1): box((.75, .1, .85), (x + q * .8, y - 1.52, h - 1.4), YEL, bevel=.04)
LOT = box((3.1, 2.5, .12), (0, 0, .0), mat("D8C3A0", .8), bevel=.04)
RIM = [box(s, l, YEL, bevel=.02) for s, l in (((3.2, .12, .1), (0, -1.3, .1)), ((3.2, .12, .1), (0, 1.3, .1)), ((.12, 2.6, .1), (-1.6, 0, .1)), ((.12, 2.6, .1), (1.6, 0, .1)))]
VM, VD, VF, STOCK = machine("E5383B")
ROPE = [line([(q * .9, 0, 4.3), (0, 0, 6.2), (0, 0, 24)], .04, DARK, VM) for q in (-1, 1)]
cyl(.09, 6.2, (3.0, 2.2, 3.1), NAVY); LAMP = ball(.32, (3.0, 2.2, 6.3), YEL)
OW, OF, OH = person("2EA86B", "E9BE5B", True); CO, CF, CH = person("2F6BE6", "1E4FC2")
# コンセントとコード
POST = box((.62, .4, 1.3), (2.35, -.6, .65), SILV, bevel=.06); box((.36, .06, .36), (2.35, -.81, .9), DARK, bevel=.03)
CORD = line([(1.1, -.3, .3), (1.35, -.6, .1), (1.6, -.95, .1), (2.0, -1.15, .12), (2.3, -1.05, .45), (2.35, -.85, .9)], .07, DARK)
BOLT = empty(); prism([(.1, .55), (-.28, -.05), (-.02, -.05), (-.1, -.55), (.28, .1), (.03, .1)], .14, (0, 0, 0), YEL, BOLT, .03)
WR = empty(); box((.16, .1, .9), (0, 0, .45), STEEL, WR, .03); cyl(.24, .12, (0, 0, .98), STEEL, WR, .03, (math.pi / 2, 0, 0)); box((.16, .16, .26), (0, 0, 1.14), DARK, WR, .01)
FLY = []
for i in range(8): e = empty(); can(e, (0, 0, 0), i, 1.6); FLY.append(e)
BOX = box((1.0, .7, .6), (2.35, -1.7, .32), mat("D9A066", .8), bevel=.04)

# ---- 約195万台（別の場所） ----
X = 60
box((60, 90, .3), (X, 20, -.17), mat("3B4A8F", .8), bevel=0)
KIND = []
for c in ("E5383B", "F4F6FA", "2F6BE6"): q_ = machine(c, False); q_[2].set(1); KIND.append(pack(q_[0]))
MANY = [(inst(KIND[(i * 2 + j) % 3], (X + (i - 2.5) * 3.1 + (j % 2) * 1.55, j * 3.2, 0)), i, j) for i in range(6) for j in range(11)]

# ---- 100円玉の分け前（別の場所） ----
Z = -60
box((60, 40, .3), (Z, 8, -.17), mat("F2B84B", .8), bevel=0); box((60, .2, 40), (Z, 7, 8), mat("FFD98A", .9, emit=.35), bevel=0)
VM2 = inst(KIND[0], (Z, 2.6, 0))
OW2, OF2, _ = person("2EA86B", "E9BE5B", True); CO2, CF2, _ = person("2F6BE6", "1E4FC2")
for x, c in ((-1.75, "2EA86B"), (1.35, "2F6BE6")): box((1.7 if x < 0 else 2.6, 1.5, .16), (Z + x, -1.7, .06), mat(c, .5), bevel=.05)
COIN = []
for i in range(10):
    e = empty(); cyl(.36, .12, (0, 0, 0), SILV, e, .03, (math.pi / 2, 0, 0)); text("100", .3, (0, -.075, -.01), NAVY, e); COIN.append(e)

bg.inputs[1].default_value = .42
area((-4, -9, 11), (0, 0, 2), 4, 1000, (1, .87, .74)); area((6, -8, 5), (0, 0, 2), 5, 480, (.8, .86, 1)); area((3, 1.8, 5.8), (1, -1, 0), 1, 90, (1, .9, .6))
area((X - 7, -8, 18), (X, 10, 0), 8, 4200, (1, .9, .8)); area((X + 9, 0, 14), (X, 14, 0), 8, 2600, (.85, .9, 1))
area((Z - 4, -9, 10), (Z, 0, 1), 5, 1050, (1, .94, .86)); area((Z + 6, -8, 5), (Z, 0, 1), 5, 480, (.88, .94, 1))

C0 = ((0, 0, 2.15), (0, -13.6, 3.5)); C1 = ((0, 0, 1.75), (0, -14.0, 2.9)); C3 = ((0, 0, 2.6), (.6, -15.2, 4.0)); C4 = ((.35, 0, 2.0), (1.2, -12.6, 3.6)); C5 = ((.1, 0, 1.4), (1.0, -13.6, 5.0))
DROP = S[2] + .1; LAND = S[2] + D[2] * .42; OPEN = S[3] - .1; FIX = S[3] + D[3] * .42; PLACE = S[4] + D[4] * .55; POWER = S[4] + D[4] * .74; SPLIT = S[5] + D[5] * .22; HOME = S[6] + D[6] * .5
json.dump(dict(drop=DROP, land=LAND, open=OPEN, fix=FIX, place=PLACE, power=POWER, split=SPLIT, home=HOME), open(f"{W}/events.json", "w"))

def update(t):
    n2 = S[1] - .15 <= t < S[2] - .15; n5 = S[5] - .15 <= t < S[6] - .15
    if n2: u = ease(t, S[1] - .15, D[1] + .3); look((X, 3 + 5 * u, 1.2), (X, -9 + 1 * u, 7 + 10 * u))
    elif n5: u = cl((t - S[5]) / D[5]); look((Z, 0, 1.55), (Z - .5 + u, -12.8, 4.2))
    else: look(*cams(t, C0, [(.4, 2.4, C1), (S[2] - .16, .005, C3), (S[3] - .2, .6, C4), (S[4] - .15, .7, C5), (S[6] - .16, .005, C1), (HOME, 1.4, C0)]))
    # 自販機
    z = 0
    if S[2] - .15 <= t < LAND: z = 7.5 * (1 - cl((t - DROP) / (LAND - DROP)) ** 1.6)
    sq = hop(t, LAND, .3, .1) if t > S[2] else 0
    VM.location = (0, 0, .05 + z + hop(t, S[6] + D[6] * .3, .4, .3) + hop(t, HOME + .3, .4, .2)); VM.scale = (1 + sq, 1, 1 - sq); VM.rotation_euler = (0, .05 * math.sin(t * 7) * (z > 0) + .02 * math.sin(t * 5) * (t < S[1]), 0)
    for r in ROPE: r.hide_render = not (S[2] - .15 <= t < LAND + .15)
    VF.set(t, ph=1); o = ease(t, OPEN, .45) * (1 - ease(t, S[4] - .35, .4)); VD.rotation_euler = (0, 0, -1.9 * o)
    for i, e in enumerate(STOCK): e.location.z = 0 if t < OPEN - .5 or t > OPEN + .35 + i * .035 else -60
    for i, e in enumerate(FLY):
        g = cl((t - OPEN - .3 - i * .1) / .35); e.location = mix((2.35, -1.7, .7), (-.7 + i * .2, -.2, 1.3 + (i % 4) * .75), g) if 0 < g < 1 else HIDE
        if 0 < g < 1: e.location.z += 1.3 * math.sin(math.pi * g); e.rotation_euler = (9 * g, 4 * g, 0)
    BOX.location = (2.35, -1.7, .32) if S[3] - .15 < t < S[4] + .1 else HIDE
    w = cl((t - FIX) / .2) * (t < S[4] - .1); WR.location = (1.75, -1.35, 1.7) if w else HIDE; WR.rotation_euler = (0, .5 + .55 * math.sin(t * 15), 0); WR.scale = (1.3,) * 3
    # 二人
    p1 = t < S[1]; lone = S[2] - .15 <= t < S[3] - .1
    OW.location = (-2.05, -1.5, hop(t, .35, .4, .3) + hop(t, 1.35, .4, .3) + hop(t, LAND + .05, .4, .45) + hop(t, PLACE, .4, .3) + hop(t, S[6] + D[6] * .3, .4, .4) + hop(t, HOME + .5, .4, .3))
    CO.location = (2.05 if not (S[3] - .1 < t < S[4]) else 2.5, -1.5 if not (S[3] - .1 < t < S[4]) else -.9, hop(t, .8, .4, .3) + hop(t, 1.8, .4, .3) + hop(t, OPEN + .3, .4, .3) + hop(t, S[6] + D[6] * .36, .4, .4) + hop(t, HOME + .6, .4, .3)) if not lone and not (S[4] - .05 < t < S[5]) else HIDE
    if S[3] < t < S[4] - .1: OW.location = HIDE
    for o_, q in ((OW, -1), (CO, 1)):
        o_.scale = (1.15,) * 3; o_.rotation_euler = (0, .06 * math.sin(t * 5 + q), -q * -.25)
    OF.set(t, ph=2); CF.set(t, ph=3)
    # 場所と電気代
    s5 = S[4] - .15 <= t; pl = PLACE <= t < S[5]; bl = .06 * math.sin(t * 12)
    for i, r in enumerate(RIM): r.hide_render = not (pl or lone and t < LAND)
    CORD.hide_render = not (s5 or p1); 
    k = back(t, POWER, .3); BOLT.location = (2.35, -.7, 2.35 + bl) if POWER < t < S[5] else HIDE; BOLT.scale = (max(.01, k) * 1.5,) * 3
    for e, i, j in MANY:
        a = S[1] - .25 + (abs(i - 2.5) * .5 + j) * .16; g = back(t, a, .3); e.scale = (max(.01, g),) * 3; e.location.z = .3 * abs(math.sin(t * 5 - j * .6 + i * .4)) * (t > a + .3)
    # 分け前：10枚のうち2枚が持ち主へ
    OW2.location = (Z - 1.85, -.4, hop(t, SPLIT + 1.45, .4, .4) + hop(t, SPLIT + 1.9, .4, .3)); CO2.location = (Z + 1.75, -.4, hop(t, SPLIT + .9, .4, .3)); OF2.set(t, ph=1); CF2.set(t, ph=2)
    for o_ in (OW2, CO2): o_.scale = (1.35,) * 3
    for i, e in enumerate(COIN):
        a = S[5] - .1 + i * .05; g0 = ease(t, a, .3); g = ease(t, SPLIT + (.06 * i if i < 8 else .75 + .2 * (i - 8)), .45)
        row = (Z + (i - 4.5) * .46, -2.3, .5 + .08 * math.sin(t * 7 + i)); end = (Z + .5 + (i % 4) * .58, -2.0 - .0 * i, .52 + (i // 4) * .74) if i < 8 else (Z - 2.08 + (i - 8) * .72, -2.0, .52)
        p = mix(mix((Z, 1.6, 1.5), row, g0), end, g); e.location = (p[0], p[1] - .3 * math.sin(math.pi * g), p[2] + 1.1 * math.sin(math.pi * g) + .8 * math.sin(math.pi * g0)); e.scale = (1.0 * max(.01, g0),) * 3; e.rotation_euler = (0, 0, 6.283 * g)

run(update, dict(own=(-2.05, -1.5, 2.6), com=(2.05, -1.5, 2.6), vm=(0, -.8, 4.6), lot=(0, -1.4, .1), bolt=(2.2, -.7, 3.4), own2=(Z - 1.75, -2.6, -.1), com2=(Z + 1.35, -2.6, -.1), com4=(2.5, -.9, 2.6)))
