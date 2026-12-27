"""昔のスーパー。みんなに逃げられたカートが、雇われた2人をきっかけに人気者になる。日英共通の映像なので、画面に言葉は入れない"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

STEEL, DARK, WHT = mat("C3CBD6", .3, .5), mat("2B3550", .5), mat("FFFFFF", .4)
WOOD, SKIN, GOLD = mat("B9793F", .65), mat("FFCF9E", .5), mat("FFBE1A", .25, .8)
CO = [mat(c, .4, coat=.3) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8B5CF6", "FF8FAB", "7BC950", "FF7F11")]
Z = Vector(HIDE)

# 店：市松の床・壁・商品棚・ランプ
box((40, 34, .3), (0, -4, -.16), mat("F8E2C4", .55, coat=.2), bevel=0)
for i in range(-7, 8):
    for j in range(-9, 6):
        if (i + j) % 2: box((1.4, 1.4, .02), (i * 1.4, j * 1.4 - .6, 0), mat("F0B98F", .55, coat=.2), bevel=0)
box((40, .3, 16), (0, 7.6, 7), mat("59C3B0", .8), bevel=0)
box((40, .1, .5), (0, 7.4, 5.6), mat("FFE9B8", .6), bevel=.03)
for c in (-6.0, 0, 6.0):
    box((5.5, .2, 4.6), (c, 7.2, 2.3), WOOD); [box((.18, 1.2, 4.7), (c + q * 2.75, 6.7, 2.35), WOOD) for q in (-1, 1)]
    for r, z in enumerate((.15, 1.6, 3.05, 4.55)):
        box((5.5, 1.2, .14), (c, 6.7, z), WOOD)
        if r == 3: continue
        for i in range(8):
            x = c - 2.3 + i * .66; m = CO[(i * 3 + r * 2 + int(c)) % 8]; k = (i // 2 + r) % 3
            if k == 0: cyl(.23, .7, (x, 6.4, z + .43), m, v=20, bevel=.04); cyl(.235, .3, (x, 6.4, z + .43), WHT, v=20, bevel=.01)
            elif k == 1: box((.5, .35, .85), (x, 6.4, z + .5), m, bevel=.05); box((.32, .03, .3), (x, 6.21, z + .52), WHT, bevel=.02)
            else: cyl(.2, .55, (x, 6.4, z + .35), m, v=20, bevel=.08); cyl(.13, .2, (x, 6.4, z + .7), WHT, v=16, bevel=.03)
for x in (-3.2, 0, 3.2): cyl(.03, 5, (x, 5.0, 10.4), DARK, v=8, bevel=0); cyl(.6, .3, (x, 5.0, 7.85), CO[0], bevel=.1); ball(.32, (x, 5.0, 7.65), mat("FFF3B0", .4, emit=1.4))

# カート（進む向きは左。持ち手は右。原点=床の真ん中）
def cart(m):
    r = empty(); b = empty((0, 0, 0), r)
    lo, hi = .62, 1.42; X0, X1, x0, x1, Y, y = -.88, .82, -.7, .74, .5, .42
    top = [(X0, -Y, hi), (X1, -Y, hi), (X1, Y, hi), (X0, Y, hi), (X0, -Y, hi)]; bot = [(x0, -y, lo), (x1, -y, lo), (x1, y, lo), (x0, y, lo), (x0, -y, lo)]
    line(top, .055, m, b); line(bot, .045, STEEL, b)
    for k in (.33, .66): line([mix(p, q, k) for p, q in zip(bot, top)], .022, STEEL, b)
    for (p, q), (u, v), n in zip(zip(bot, bot[1:]), zip(top, top[1:]), (9, 5, 9, 5)):
        for i in range(n): line([mix(p, q, i / (n - 1)), mix(u, v, i / (n - 1))], .022, STEEL, b)
    box((1.44, .84, .04), (.02, 0, lo), STEEL, b, .01)
    for q in (-1, 1):
        line([(.72, q * y, lo), (.62, q * y, .22), (-.62, q * y, .22)], .04, STEEL, b); line([(X1, q * .45, hi), (1.08, q * .45, 1.52)], .045, STEEL, b)
        for x in (-.6, .6): cyl(.13, .1, (x, q * y, .13), DARK, r, rot=(math.pi / 2, 0, 0), v=20); cyl(.06, .12, (x, q * y, .13), WHT, r, rot=(math.pi / 2, 0, 0), v=12, bevel=0)
    cyl(.06, 1.05, (1.1, 0, 1.53), m, b, rot=(math.pi / 2, 0, 0))
    box((1.12, .06, .62), (-.02, -.52, 1.03), m, b, .12)
    return r, b, Face(b, -.02, -.57, 1.08, 1.12)
CART = [cart(mat("FF4F45", .35, coat=.5))] + [cart(m) for m in (CO[1], CO[2], CO[3], CO[4], CO[5], CO[6], CO[7], CO[1])]     # 0=主役、1〜8=お客さんi-1の分
TEAR = [ball(.075, HIDE, mat("5BC8FF", .1, emit=.4, coat=1), scale=(1, 1, 1.3), seg=14) for _ in range(4)]

# 人
def man(shirt, hair, style=0, k=1):
    r = empty(); b = empty((0, 0, 0), r); h = mat(hair, .6)
    ball(.42, (0, 0, .58), mat(shirt, .5), b, (1, .85, 1.1)); hd = empty((0, 0, 1.3), b)
    ball(.4, (0, 0, 0), SKIN, hd); ball(.425, (0, .06, .12), h, hd, (1, .97, .85))
    if style == 1: ball(.2, (0, .1, .55), h, hd)                                                      # おだんご
    if style == 2: [ball(.17, (q * .42, .1, -.05), h, hd, (.8, 1, 1.4)) for q in (-1, 1)]             # ふたつ結び
    if style == 3: cyl(.55, .05, (0, 0, .24), h, hd); cyl(.34, .3, (0, 0, .4), h, hd, .08); cyl(.35, .09, (0, 0, .32), CO[0], hd, .01)   # 帽子
    f = Face(hd, 0, -.37, -.05, .9)
    ft = [ball(.15, (q * .2, -.05, .1), DARK, r, (1, 1.4, .7)) for q in (-1, 1)]
    hn = [ball(.12, (q * .46, -.12, .68), SKIN, b) for q in (-1, 1)]
    return r, b, f, ft, hn, hd
A_ = [man("FFD23F", "7A3E1D", 3), man("FF6FA3", "3A2A20", 1), man("E5383B", "3A2A20", 0), man("3A86FF", "7A3E1D", 2), man("7BC950", "22304F", 0), man("8B5CF6", "D9903D", 1), man("FF8A1F", "22304F", 3), man("2EC4B6", "3A2A20", 2)]
for q in (-1, 1): ball(.24, (q * .5, 0, .85), SKIN, A_[2][1]); ball(.17, (q * .62, -.05, .6), SKIN, A_[2][1])   # 力自慢
SZ = [1.15, 1.15, 1.45] + [1.15] * 5
GRO = man("4C6FA8", "8A8F99", 0); gb = GRO[1]
box((.56, .06, .62), (0, -.36, .55), WHT, gb, .05); box((.5, .5, .22), (0, .02, .5), WHT, GRO[5], .05)
for q in (-1, 1): ball(.11, (q * .1, -.4, -.12), mat("8A8F99", .6), GRO[5], (1.3, .5, .6))

def item(i):
    r = empty(); m = CO[(i * 3) % 8]; k = i % 4
    if k == 0: ball(.2, (0, 0, .2), m, r); cyl(.02, .12, (0, 0, .42), WOOD, r, 0, v=8)
    elif k == 1: box((.32, .26, .46), (0, 0, .23), m, r, .04); box((.2, .02, .16), (0, -.135, .25), WHT, r, .01)
    elif k == 2: cyl(.16, .38, (0, 0, .19), m, r, .04, v=20); cyl(.165, .16, (0, 0, .19), WHT, r, .01, v=20)
    else: ball(.2, (0, 0, .17), mat("E0A050", .6), r, (1.5, .9, .8))
    return r
def basket(p=None, items=3):
    r = empty((0, 0, 0), p); w = mat("D99A55", .7)
    box((.74, .5, .34), (0, 0, .17), w, r, .06); box((.78, .54, .07), (0, 0, .34), WOOD, r, .02)
    line([(math.cos(math.pi * i / 10) * .34, 0, .34 + math.sin(math.pi * i / 10) * .4) for i in range(11)], .035, WOOD, r)
    for i in range(items): o = item(i * 5 + 1); o.parent = r; o.location = (-.2 + (i % 3) * .2, -.05 * (i % 2), .24 + .22 * (i // 3))
    return r
BASK = [None, None] + [basket(A_[i][1], 4 if i == 2 else 2) for i in range(2, 8)]
SOLO = basket(None, 3)
GOODS = [item(i) for i in range(14)]
GP = [(-.5 + (i % 5) * .25, -.16 + .3 * (i % 2), .66 + .3 * (i // 5)) for i in range(14)]
COIN = [empty() for _ in range(2)]
for e in COIN: cyl(.24, .08, (0, 0, 0), GOLD, e, rot=(math.pi / 2, 0, 0)); text("$", .36, (0, -.05, 0), mat("7A4300", .6), e)
GLOBE = empty(); ball(.62, (0, 0, 0), mat("2A9DF4", .3, coat=.6), GLOBE, seg=36)
for a, z, k in ((-1.9, .2, .3), (-1.2, -.22, .24), (-.7, .3, .26), (.4, .1, .33), (1.6, -.2, .28), (2.6, .25, .3)):
    c = math.sqrt(.36 - z * z); ball(k, (c * math.cos(a) * .8, c * math.sin(a) * .8, z * .85), mat("52C86A", .5), GLOBE, (1.1, 1.1, .9))

area((-6, -12, 14), (0, 0, 1), 6, 1900, (1, .94, .85)); area((8, -9, 9), (0, 0, 1), 6, 800, (.88, .94, 1)); area((0, 2, 12), (0, 5, 2), 6, 650, (1, .9, .76))

# ---------- 段取り ----------
at = lambda i, k: S[i] + D[i] * k
HOME = (0, -.9, 0)
C0 = ((0, 0, 1.75), (0, -17.6, 7.6)); C2 = ((0, .2, 1.3), (0, -18.4, 7.2)); C3 = ((-.1, -1.2, 1.15), (-.1, -12.4, 4.4)); C4 = ((0, .2, 1.2), (0, -18.0, 8.6)); C5 = ((0, .1, .9), (0, -16.4, 11.4)); C6 = ((0, -5.2, 1.25), (0, -15.4, 4.2))
FLEE = .3
MOVES = [(S[1] - .25, .8, C2), (S[2] - .2, .7, C3), (S[3] - .2, .8, C4), (S[4] - .1, .8, C5), (S[5] - .25, .8, C6), (S[6] - .3, .9, C0)]
PAY = [at(3, .3), at(3, .42)]; GO = at(3, .62)
JOIN = {i: at(4, .3) + .33 * n for n, i in enumerate((4, 5, 3, 6, 2))}; JOIN[7] = at(4, .3) + 3.7
LOAD = [at(5, .06) + i * .1 for i in range(14)]; EARTH = at(5, .68)
RING = at(6, .52)
json.dump(dict(flee=FLEE, roll=S[1], pay=PAY, go=GO, join=sorted(JOIN.values()), load=LOAD, earth=EARTH, ring=RING), open(f"{W}/events.json", "w"))
RP = [(-1.35, 2.3), (1.35, 2.3), (2.75, -1.5), (-2.75, .75), (-2.75, -1.5), (0, 1.55), (2.75, .75), (-.0, 3.6)]     # カートを囲む位置
PAR, V = 11.6, 1.9
wrap = lambda x: (x + 4.8) % PAR - 4.8
STAND = {3: (-3.0, 2.7), 4: (-1.5, 2.9), 5: (0, 2.7), 6: (1.5, 2.9), 7: (3.0, 2.7), 2: (2.7, -2.9)}
SHIFT = {3: -2.6, 4: 1.0, 5: 2.7, 6: -.8, 2: 1.1, 7: 0}                 # 押す列で重ならないための前後のずらし
LANE = {0: (0, .1), 1: (0, 3.2), 7: (-2.7, 6.9), 3: (2.6, -3.0), 4: (2.6, .9), 5: (2.6, 4.8), 6: (-2.7, -2.0), 2: (-2.7, 2.7)}   # 0,1は出発時、他は参加時の位置
def lane(i, t):
    y, x = LANE[i]; t0 = GO if i < 2 else JOIN[i]
    return wrap(x - V * (t - t0) - (V * .35 * (1 - math.exp(-3 * max(0, t - t0))) * 0)), y

def push_x(i, u): return lane(i, u)[0] if i < 2 else wrap(STAND[i][0] - V * max(0, u - JOIN[i] - .35) + SHIFT[i] * ease(u, JOIN[i] + .1, 2.0))

def pose(i, t, p, q, happy=True, turn=None, push=False, shake=0):
    r, b, f, ft, hn, hd = A_[i]; v = math.dist(p, q) / .08; w = cl(v / 1.5); dx = q[0] - p[0]
    r.location = (p[0], p[1], r.location.z if 0 else 0); r.scale = (SZ[i],) * 3
    b.location = (0, 0, abs(math.sin(t * 11 + i)) * .13 * w); rz = max(-.75, min(.75, dx * 9)) if v > .1 else 0
    b.rotation_euler = (0, .07 * math.sin(t * 11 + i) * w + shake, rz if turn is None else 0); hd.rotation_euler = (0, 0, turn or 0)
    f.set(t, not happy, i)
    for n, o in enumerate(ft): o.location.z = .1 + .15 * max(0, math.sin(t * 11 + i + n * math.pi)) * w
    for n, o in enumerate(hn): o.location = ((-.42, -.3 - n * .1, .95) if push else ((-1, 1)[n] * .46, -.12, .68))

def update(t):
    look(*cams(t, C0, MOVES))
    for o in A_: o[0].location = Z
    for c in CART: c[0].location = Z; c[0].scale = (1.12,) * 3; c[1].rotation_euler = (0, 0, 0); c[1].location = (0, 0, 0)
    for i in range(2, 8): BASK[i].location = (.12, -.52, .42 if i > 2 else .1); BASK[i].scale = (.001,) * 3; BASK[i].rotation_euler = (0, 0, 0)
    for o in TEAR + COIN + GOODS + [SOLO, GLOBE]: o.location = Z
    GRO[0].location = Z
    # ---- お客さん
    for i in range(8):
        run_ = None
        if t < S[1]:                                                    # 逃げる
            def ps(u):
                x, y = RP[i]; k = max(0, u - FLEE - .05 * (i % 3)); s = (1 if x > 0 or i == 5 else -1); return (x + s * 6.5 * k * min(1, k * 2), y + .5 * k)
            p = ps(t)
            if abs(p[0]) < 7.5: pose(i, t, p, ps(t + .08), t < .2); A_[i][0].location.z = hop(t, .12, .3, .4)
        elif t < S[2] - .1:                                             # 素通り
            if i >= 3:
                x = 5.6 + (i - 3) * 2.3 - 2.9 * (t - S[1] - .55); p = (x, -2.6 - .25 * (i % 2))
                if -6.5 < x < 6.5: pose(i, t, p, (x - .23, p[1])); BASK[i].scale = (1,) * 3
        elif t < S[3] + .1:                                             # 力自慢がやせがまん
            if i == 2:
                q = ease(t, S[2] - .1, .6); p = (1.35 + 4 * (1 - q), -1.6); no = .75 * math.sin((t - at(2, .3)) * 9) * (at(2, .3) < t < at(2, .85))
                pose(i, t, p, (1.35 + 4 * (1 - ease(t + .08, S[2] - .1, .6)), -1.6), False, turn=no if q >= 1 else None, shake=.05 * math.sin(t * 31)); BASK[2].scale = (1,) * 3; BASK[2].location = (.1, -.62, .1 + .03 * math.sin(t * 37))
        elif t < RING:
            if i < 2:                                                   # 雇われた2人
                x0 = LANE[i][1]
                if t < GO: q = ease(t, S[3] - .1, .5); pose(i, t, (x0 + 5 * (1 - q), 0), (x0 + 5 * (1 - ease(t + .08, S[3] - .1, .5)), 0), True, turn=-.6 if q >= 1 else None); A_[i][0].location.z = hop(t, PAY[i] + .4, .35, .35)
                else: x, y = lane(i, t); pose(i, t, (x, y), (x - .15, y), True, push=True)
            else:
                j = JOIN[i]; sx, sy = STAND[i]
                if t < j:                                               # 見ている
                    q = ease(t, GO - .5 + .08 * i, .8); s = 1 if sx > 0 else -1; p = (sx + s * 5 * (1 - q), sy); q2 = ease(t + .08, GO - .5 + .08 * i, .8)
                    look_ = max(-.8, min(.8, (lane(i % 2, t)[0] - sx) * .3))
                    if q: pose(i, t, p, (sx + s * 5 * (1 - q2), sy), True, turn=look_ if q >= 1 else None); BASK[i].scale = (1,) * 3; A_[i][0].location.z = hop(t, j - .4, .35, .4)
                else:                                                   # まねして押し始める
                    y, x = LANE[i]; e = ease(t, j, .5); f_ = lambda u: push_x(i, u)
                    pose(i, t, (f_(t), sy + (y - sy) * e), (f_(t + .08), sy + (y - sy) * ease(t + .08, j, .5)), True, push=True)
        else:                                                           # カートを囲む
            a = LANE[i][0]; x = push_x(i, RING); x = max(-5, min(5, x)); e, e2 = ease(t, RING, 1.0), ease(t + .08, RING, 1.0)
            pose(i, t, mix((x, a), RP[i], e), mix((x, a), RP[i], e2), True); A_[i][0].location.z = sum(hop(t, RING + 1.05 + k * .42 + .05 * (i % 3), .36, .35) for k in range(int((END - RING - 1.4) / .42)))
        # その人のカート
        o = CART[i + 1]; sad = False; k = 1
        if i < 2 and S[1] < t < GO:                                     # 店主が置いた2台
            q = ease(t, S[1] + .1 + .2 * i, .7); x = (.0, 2.1)[i] - 7 * (1 - q); y = .9; m = ease(t, S[3] - .1, .7); o[0].location = (x + (LANE[i][1] - 1.5 - x) * m, y - y * m, 0); sad = at(1, .5) < t < PAY[0] + .4
            o[0].location.z = hop(t, at(1, .3), .35, .3)
        elif t >= GO - .01 and i < 2 or i >= 2 and t > JOIN.get(i, 0):
            p = A_[i][0].location; k = back(t, JOIN[i] - .01, .3) if i > 1 else 1
            k *= 1 - ease(t, RING, .3); o[0].location = (p.x - 1.5 * (1.16 if i == 2 else 1), p.y, 0) if k > .02 else Z; o[1].location.z = .03 * abs(math.sin(t * 14 + i))
        o[0].scale = (1.12 * max(.02, k),) * 3; o[2].set(t, sad, i)
    # ---- 主役のカート
    r, b, f = CART[0]; r.scale = (1.25,) * 3; sad = .25 < t < S[1] + .1 or at(1, .5) < t < S[4]; big = 1.25
    if t < S[1]: r.location = HOME; r.location.z = hop(t - END if t > END else t, 9e9)
    elif t < S[2]: q = ease(t, S[1], .6); r.location = mix(HOME, (-2.1, .9, 0), q); r.location.z = hop(t, at(1, .3) - .15, .35, .3)
    elif t < S[3] + .8:
        q = ease(t, S[2] - .0, .6); x = -2.1 + .75 * q; n = at(2, .18); x += .35 * ease(t, n, .4) - .5 * ease(t, at(2, .55), .5); m = ease(t, S[3] - .1, .7); r.location = (x - 6 * m, .9 - 2.5 * q, hop(t, n, .4, .3))
    elif t > S[5] - .3: 
        m = ease(t, S[6] - .2, .9); r.location = mix((1.15, -5.6, 0), HOME, m) if t > S[5] - .3 else Z; r.scale = (mix((1.35,), (1.25,), m)[0],) * 3; big = r.scale.x
        r.location.z = sum(hop(t, RING + .95 + k * .42, .36, .25) for k in range(int((END - RING - 1.3) / .42)))
        sq = 1 + sum(.05 * math.sin(math.pi * cl((t - a - .3) / .15)) for a in LOAD + [EARTH]); r.scale = (big * sq, big * sq, big / sq)
    f.set(t, sad, 2)
    if sad and t < S[2] or at(2, .6) < t < S[3]:
        for i, o in enumerate(TEAR):
            u = (t * 1.3 + i * .25) % 1; s = 1 if i % 2 else -1; L = r.location; o.location = (L.x + s * (.3 + .28 * u), L.y - .8, L.z + 1.3 + .3 * math.sin(math.pi * u) - 1.2 * u * u) if t > .6 else Z
    # ---- 店主とお金
    b = GRO; b[0].scale = (1.2,) * 3
    if S[1] < t < at(4, .1):
        q = ease(t, S[1] + .3, .6); m = ease(t, S[3] - .1, .7); o_ = ease(t, GO + .5, .8); bad = at(1, .5) < t < S[3]
        b[0].location = (-3.3 - 3 * (1 - q) - 3.5 * o_, 1.2 - .6 * m, hop(t, at(1, .3), .35, .35) + hop(t, GO, .35, .35)); b[2].set(t, bad, 5); b[1].rotation_euler = (0, .05 * math.sin(t * 6), .35); b[5].rotation_euler = (0, 0, .25 * math.sin(t * 5) * bad)
        for i, o in enumerate(COIN):
            u = cl((t - PAY[i] + .1) / .5)
            if 0 < u < 1: o.location = Vector((-3.0, -.1, 1.2)).lerp(Vector((LANE[i][1], -.6, 1.1)), u) + Vector((0, 0, 1.8 * math.sin(math.pi * u))); o.rotation_euler = (0, 0, u * 9); o.scale = (1.5,) * 3
    # ---- カゴ対カート
    if S[5] - .3 < t < S[6] + .5:
        k = 1 - ease(t, S[6] - .2, .3)
        if k > .02: SOLO.location = (-1.65, -5.6, 0); SOLO.scale = (1.35 * k,) * 3
        for i, o in enumerate(GOODS):
            q = cl((t - LOAD[i]) / .3); g = GP[i]; L = r.location; e = ease(t, EARTH - .1 + .01 * i, .35)
            if q and e < 1: o.location = (L.x + g[0] * big + 0, L.y + g[1] * big, g[2] * big + 5 * (1 - q * q) + 4 * e); o.scale = (big * (1 - .9 * e),) * 3; o.rotation_euler = (0, .25 * math.sin(i * 7), i)
        q = cl((t - EARTH - .1) / .3); e = ease(t, S[6] + .1, .35)
        if q and e < 1: GLOBE.location = (r.location.x - .05, r.location.y, 1.95 * r.scale.z / 1.35 * 1.0 + .25 + 5 * (1 - q * q)); GLOBE.scale = (1.25 * (1 - .95 * e),) * 3; GLOBE.rotation_euler = (.3, 0, t * 2)

run(update, dict(cart=(0, -1.4, 2.2), man=(1.35, -1.9, 3.3), gro=(-3.2, .4, 2.7), h0=(.1, 0, 2.5), h1=(3.1, 0, 2.5), bask=(-1.65, -5.8, 1.5), big=(1.15, -5.6, 3.4)))
