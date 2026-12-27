"""1937年のスーパー。嫌われた買い物カートを、モデルが押して見せると、みんなが使い始める"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SH, WOOD = mat("FFF7EA", .5), mat("C98B52", .55)
COL = [mat(c, .4, coat=.3) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "7BC950", "FF7F11")]
STEEL, TYRE = mat("B9C3CE", .3, metal=.35), mat("2B2B33", .6)
# ---------- お店 ----------
box((40, 30, .4), (0, -5, -.2), mat("F2E3C9", .5, coat=.2), bevel=0)
for i in range(-9, 10):
    for j in range(-9, 5):
        if (i + j) % 2 == 0: box((1.2, 1.2, .02), (i * 1.2, j * 1.2, .002), mat("E2B98F", .5, coat=.2), bevel=0)
box((40, .3, 20), (0, 5.2, 8), mat("8FD3C8", .85), bevel=0)
rnd = random.Random(3)
for r in range(3):
    z = .25 + r * 1.15; box((16, 1.0, .12), (0, 4.5, z), WOOD, bevel=.02)
    for i in range(26):
        x = -7.6 + i * .61; m = COL[(i // 2 + r * 3) % 8]
        if (i // 4 + r) % 3 == 0: ball(.22, (x, 4.3, z + .28), m, seg=16)
        elif (i // 4 + r) % 3 == 1: cyl(.2, .55, (x, 4.3, z + .34), m, v=20); cyl(.205, .2, (x, 4.3, z + .34), SH, v=20, bevel=0)
        else: box((.42, .35, .68), (x, 4.3, z + .4), m)
box((16, .4, 3.7), (0, 4.98, 1.9), mat("E9D2AE", .7), bevel=0)
box((6.2, .3, 1.2), (0, 4.8, 4.35), mat("E63B2E", .5), bevel=.1); text("SUPER MARKET", .72, (0, 4.6, 4.35), WHITE)

# ---------- カート（昔風の2段カゴ） ----------
class Cart:
    def __init__(s, col):
        s.o = empty(); s.b = b = empty((0, 0, 0), s.o); m = mat(col, .35, coat=.5)
        for q in (-1, 1):
            line([(q * .42, -.45, .16), (q * .42, .42, 1.12), (q * .42, .55, 1.14)], .035, STEEL, b); line([(q * .42, .45, .16), (q * .42, -.4, .95)], .035, STEEL, b)
            for y in (-.45, .45): cyl(.13, .08, (q * .42, y, .13), TYRE, b, .02, (0, math.pi / 2, 0), 20)
        line([(-.44, .55, 1.14), (.44, .55, 1.14)], .055, m, b)
        for z, h in ((.78, .42), (.32, .3)):
            for k in range(4):
                u = 1 + .07 * k; zz = z + h * k / 3; X, Y = .4 * u, .44 * u
                line([(-X, -Y, zz), (X, -Y, zz), (X, Y, zz), (-X, Y, zz), (-X, -Y, zz)], .028 if k == 3 else .016, STEEL, b)
            for k in range(7):
                x = -.4 + k * .8 / 6
                for y in (-.44, .44): line([(x, y, z), (x * 1.2, y * 1.2, z + h)], .014, STEEL, b)
                for x2 in (-.4, .4): line([(x2, x * 1.1, z), (x2 * 1.2, x * 1.32, z + h)], .014, STEEL, b)
            box((.8, .88, .03), (0, 0, z), STEEL, b, .005)
        box((.86, .07, .46), (0, -.56, 1.0), m, b, .12); s.f = Face(b, 0, -.6, 1.04, .95)
        s.goods = empty((0, 0, .8), b)
        for i, (x, y) in enumerate(((-.2, -.1), (.18, -.18), (.05, .2), (-.22, .22), (.25, .15))):
            (ball(.18, (x, y, .3), COL[(i * 3) % 8], s.goods, seg=16) if i % 2 else box((.28, .22, .5), (x, y, .3), COL[(i * 3 + 1) % 8], s.goods))
    def hide(s): s.o.location = HIDE
    def pose(s, t, x, y, rz=0, sad=False, z=0, k=1, goods=False, tilt=0):
        s.o.location = (x, y, z); s.o.rotation_euler = (0, tilt, rz); s.o.scale = (k, k, k); s.f.set(t, sad, 1)
        s.goods.location = (0, 0, .8) if goods else HIDE
C = [Cart(c) for c in ("E63B2E", "3A86FF", "2FB36B", "FF9F1C")]
# ベビーカーの幌（「ベビーカーみたい」の場面で出る）
HOOD = empty((0, 0, 0), C[0].b)
for i in range(5):
    a = .15 + i * .35
    line([(.5 * math.cos(math.pi * j / 14), .12 + .55 * math.sin(math.pi * j / 14) * math.cos(a), 1.25 + .62 * math.sin(math.pi * j / 14) * math.sin(a)) for j in range(15)], .15, mat("FF9EC0" if i % 2 else "FFD1E0", .6), HOOD)
TEAR = ball(.055, (0, 0, 0), mat("4FB7FF", .1, emit=.4, coat=1), scale=(1, 1, 1.4))

# ---------- 人 ----------
W1, M1, W2 = Person("FF6F91", "7A4326", 0), Person("4D6FB3", "3A2A22", 1.3), Person("F4B23A", "2A2024", 2.1)
KP, A, B = Person("F4F7FA", "8A8A90", .6), Person("8338EC", "E0B04C", 0), Person("17B3A6", "231A18", 1.5)
for p, c in ((W1, "7A4326"), (W2, "2A2024"), (A, "E0B04C")): ball(.24, (0, .28, 1.98), mat(c, .6), p.b)
for p in (W1, W2, A): lathe([(.4, .75), (.62, .22), (.6, .2)], mat({W1: "FF6F91", W2: "F4B23A", A: "8338EC"}[p], .5), p.b, 32)
cyl(.55, .06, (0, .03, 1.76), mat("6B4A35", .7), M1.b); cyl(.4, .3, (0, .05, 1.92), mat("6B4A35", .7), M1.b, .1); cyl(.41, .08, (0, .05, 1.83), EYE, M1.b)
box((.66, .1, .75), (0, -.4, .55), mat("2FB36B", .5), KP.b, .06)
for q in (-1, 1): ball(.11, (q * .1, -.5, 1.29), mat("8A8A90", .6), KP.b, (1.3, .5, .55))
for p in (A, B):                       # モデルはサングラス
    box((.72, .05, .05), (0, -.51, 1.5), EYE, p.b, .01)
    for q in (-1, 1): box((.3, .07, .2), (q * .2, -.52, 1.45), EYE, p.b, .06); box((.08, .02, .03), (q * .2 - .06, -.565, 1.5), WHITE, p.b, 0)
def basket(p):
    e = empty((.0, -.62, .62), p.b); m = mat("D9A05B", .7); lathe([(0, -.18), (.32, -.18), (.42, .12), (.38, .12), (.3, -.1)], m, e, 24)
    for i in range(5): ball(.15, (.2 * math.cos(i * 1.3), .2 * math.sin(i * 1.3), .14), COL[(i * 3) % 8], e, seg=12)
    line([(.4 * math.cos(math.pi * j / 12), 0, .1 + .42 * math.sin(math.pi * j / 12)) for j in range(13)], .03, m, e); return e
BSK = {p: basket(p) for p in (W1, M1, W2)}
BULB = empty(); ball(.2, (0, 0, .1), mat("FFE34D", .3, emit=1.3), BULB); cyl(.1, .14, (0, 0, -.13), STEEL, BULB)
GOLD = mat("FFC21A", .25, metal=.5, emit=.12); COIN = [cyl(.15, .05, (0, 0, 0), GOLD, rot=(math.pi / 2, 0, 0), v=24) for _ in range(6)]

area((-4, -6, 9), (0, 0, 1), 4, 900, (1, .95, .87)); area((6, -5, 7), (0, 0, 1), 5, 420, (.88, .94, 1)); area((0, .5, 7.5), (0, 4.6, 2), 4, 260, (1, .97, .9))

# ---------- 時間割 ----------
CUT = [0] + [S[i] - .15 for i in range(1, 7)]
HOOD0, HOOD1 = S[2] + D[2] * .14, S[2] + D[2] * .62; MAN = S[2] + D[2] * .44
IDEA = S[3] + D[3] * .10; MODEL = S[3] + D[3] * .46; JOIN = S[5] + D[5] * .42; RUN = S[6] + .2
json.dump(dict(hood=HOOD0, man=MAN, idea=IDEA, model=MODEL, join=JOIN, run=RUN), open(f"{W}/events.json", "w"))
NEAR = ((0, .4, .55), (0, -7.6, 3.0))
def camera(t):
    if t < CUT[1]: return cams(t, NEAR, [(S[0] + D[0] * .4, 1.2, ((0, .2, .6), (0, -6.4, 2.7)))])
    if t < CUT[2]: return cams(t, ((0, 1.5, 1.55), (0, -13.2, 5.0)), [(CUT[1], D[1], ((0, 1.2, 1.2), (0, -11.4, 4.6)))])
    if t < CUT[3]: return cams(t, ((0, .3, .45), (0, -9.4, 3.3)), [(CUT[2], D[2], ((0, .3, .5), (0, -8.8, 3.2)))])
    if t < CUT[4]: return ((0, .2, .6), (0, -8.8, 3.0))
    if t < CUT[5]: return ((0, .3, .4), (0, -10.4, 3.6))
    if t < JOIN: return ((0, 1.6, .7), (0, -7.4, 2.9))
    if t < CUT[6]: return ((0, .3, .3), (0, -11.8, 5.0))
    return cams(t, ((0, .4, .55), (0, -9.0, 3.4)), [(S[6] + D[6] * .6, 1.0, NEAR)])

def pair(p, c, t, x, y, rz, goods=True, k=1):
    """人がカートを押して歩く"""
    c.pose(t, x, y, rz, goods=goods, k=k, z=.03 * abs(math.sin(t * 11)))
    p.pose(t, x - math.sin(rz) * 1.18 * k, y + math.cos(rz) * 1.18 * k, rz, 1, "push", k=k)
def update(t):
    look(*camera(t)); used = set()
    for o in C + [W1, M1, W2, KP, A, B]: o.hide()
    HOOD.location = (0, 0, -60); TEAR.location = BULB.location = HIDE; bask = {W1, M1, W2}
    for c in COIN: c.location = HIDE
    sq = .04 * abs(math.sin(t * math.pi / .5))
    if t < CUT[1]:
        C[0].pose(t, 0, -.6, .12 * math.sin(t * 2.2), sad=True, k=1.35, tilt=.03 * math.sin(t * 9) * (t > 1))
        u = (t * 1.1) % 1; TEAR.location = (-.42, -1.47, 1.3 - .75 * u)
        W1.pose(t, -1.75 + 1.05 * t, 1.5, 1.05, 1, "hold"); M1.pose(t, 1.8 - 1.0 * t, 2.3, -1.05, 1, "hold"); W2.pose(t, -5.2 + 1.5 * t, 2.0, 1.05, 1, "hold")
    elif t < CUT[2]:
        for i, c in enumerate(C):
            a = CUT[1] + .1 + i * .22; k = back(t, a, .3) if t > a else 0
            if k > .05: c.pose(t, -2.1 + i * 1.4, 0, .1 * math.sin(t * 3 + i), z=sq + hop(t, S[1] + D[1] * .72 + i * .12, .4, .5), k=1.15 * k)
    elif t < CUT[3]:
        sad = t > HOOD0 + .3; C[0].pose(t, 0, -.7, .05 * math.sin(t * 3), sad=sad, k=1.25, z=sq * (not sad), tilt=.04 * math.sin(t * 12) * (t > HOOD1))
        h = ease(t, HOOD0, .25) * (1 - ease(t, HOOD1, .2)); HOOD.scale = (h, h, h); HOOD.location = (0, 0, 1.2 * (1 - h)) if h > .05 else (0, 0, -60)
        no = lambda a: .28 * math.sin((t - a) * 13) * math.exp(-max(0, t - a - .5) * 2) if t > a else 0
        W1.pose(t, -1.45, .5, .45 + no(HOOD0 + .1) - 1.5 * ease(t, S[2] + D[2] * .82, .4), 0, "hold", sad=t > HOOD0); M1.pose(t, 1.45, .5, -.45 + no(MAN) + 1.5 * ease(t, S[2] + D[2] * .86, .4), 0, "hold", sad=t > MAN)
        if t > HOOD1: u = (t * 1.1) % 1; TEAR.location = (-.38, -1.5, 1.2 - .7 * u)
    elif t < CUT[4]:
        KP.pose(t, 0, .7 + .5 * ease(t, MODEL - .1, .3), 0, 0, "up" if t > IDEA + .15 else "down", z=hop(t, IDEA + .1, .4, .3) + hop(t, MODEL + .3, .4, .25))
        k = back(t, IDEA, .25) if t > IDEA else 0; BULB.location = (0, .9, 2.75 + .1 * math.sin(t * 5)) if k > .05 and t < MODEL + .1 else HIDE; BULB.scale = (k * 1.4,) * 3
        for q, p in ((-1, A), (1, B)):
            e = back(t, MODEL + (q > 0) * .15, .45); x = q * (4.2 - 2.9 * e)
            if t > MODEL: p.pose(t, x, -.5, -q * .15 + .1 * math.sin(t * 4), 0, "hip", z=hop(t, MODEL + .75, .4, .25), k=1.08, tilt=.08 * q)
        for i, c in enumerate(COIN):
            u = (t - MODEL - .5 - (i // 2) * .13) / .5; q = -1 if i % 2 else 1
            if 0 < u < 1: c.location = (q * (.45 + .9 * u), .2 - 1.3 * u, 1.3 + 1.0 * math.sin(math.pi * u)); c.rotation_euler = (math.pi / 2, 0, t * 14)
    elif t < CUT[5]:
        u = t - CUT[4]; pair(A, C[0], t, -.35 + .62 * u, -1.0, .85); pair(B, C[1], t, -2.9 + .62 * u, .3, .85)
        W1.pose(t, 1.2, 2.6, -.7 + .25 * u, 0, "hold"); M1.pose(t, -.2, 2.9, -.3 + .2 * u, 0, "hold")
    elif t < JOIN:
        u = t - CUT[5]; W1.pose(t, -.62, 1.4, .3 - .25 * u, 0, "hold", z=hop(t, CUT[5] + .55)); M1.pose(t, .62, 1.6, .3 - .25 * u, 0, "hold", z=hop(t, CUT[5] + .8))
        pair(A, C[0], t, -2.6 + 3.2 * u, -.7, 1.15, k=.8)
    elif t < CUT[6]:
        u = t - JOIN; bask = set()
        pair(W1, C[2], t, .9 + .75 * u, -1.6, .9); pair(A, C[0], t, -1.7 + .75 * u, -1.3, .9); pair(M1, C[1], t, .1 - .75 * u, 1.4, -.9); pair(W2, C[3], t, 2.7 - .75 * u, 1.8, -.9)
    else:
        bask = set(); e = ease(t, RUN, .5); w = 1 if 0 < e < 1 else 0
        C[0].pose(t, 0, -.6, .08 * math.sin(t * 4), k=1.35, z=sq + hop(t, RUN + .5, .4, .3) + hop(t, S[6] + D[6] * .62, .4, .3))
        for q, p in ((-1, W1), (1, M1)): p.pose(t, q * (3.6 - 2.25 * e), .35, -q * .6, w, "up" if e >= 1 else "down", z=(hop(t, RUN + .6 + q * .1) + hop(t, RUN + 1.2 + q * .1)))
        u = t - CUT[6]; pair(A, C[1], t, -3.4 + 1.5 * u, 2.6, 1.0); pair(B, C[2], t, 3.6 - 1.4 * u, 3.2 - .3, -1.0) if u > .9 else None
    for p, b in BSK.items(): b.location = (0, -.62, .62) if p in bask else HIDE

run(update, dict(cart=(0, -.6, 2.3), w1=(-1.45, .5, 2.4), m1=(1.45, .5, 2.4), kp=(0, 1, 2.6), a=(-1.35, -.5, 2.5), b=(1.35, -.5, 2.5), l=(-.62, 1.4, 2.4), r=(.62, 1.6, 2.4)))
