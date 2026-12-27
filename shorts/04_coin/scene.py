"""コインのギザギザ。泥棒がコインのふちを削る → 使う → ギザギザ登場 → 削るとバレる → 最初の画に戻る。
言語ごとの合図の時刻は 作業フォルダの marks.json（文の中の割合）で渡す。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
MK = json.load(open(f"{W}/marks.json"))
at = lambda k: S[MK[k][0]] + D[MK[k][0]] * MK[k][1]

GOLD, GOLD2 = mat("FFB81C", .28, .45, coat=.4), mat("FFD65C", .3, .35, coat=.4)
SILV, SILV2 = mat("C4CEDA", .28, .5, coat=.4), mat("E9EFF6", .3, .35)
COPR, COPR2 = mat("D9783F", .3, .45, coat=.4), mat("F2A06B", .3, .35)
WOOD, WOOD2, STEEL = mat("A9683A", .6), mat("7C4524", .7), mat("B9C3CE", .25, .8)
RED, INK, SKIN = mat("F0383C", .35, coat=.5), mat("1B1726", .5), mat("FFC79A", .6)
NAVY, WH = mat("4A3F8F", .55), mat("F7F3EA", .6)
OFF, ON = mat("7A3438", .4), mat("FF2020", .4, emit=2.5)
R, CZ, BX = 1.35, 1.42, 10.
CUTA = [36, 78, 118, 158, 205, -4]                     # 削る場所（度）

# ---------- 背景 ----------
box((70, .2, 40), (5, 6, 8), mat("37A9A6", .9), bevel=0)
random.seed(4)
for i in range(46): box((1.5, .16, .62), (random.uniform(-7, 18), 5.88 - i * .004, round(random.uniform(0, 14)) * .8 - .6), mat("46B9B4", .9), bevel=.08)
box((40, 5.2, .34), (5, 1.1, -.17), WOOD, bevel=.06); box((40, .3, 7), (5, -1.2, -3.8), WOOD2)
for i in range(26): box((.05, .06, 7), (-8 + i * 1.05, -1.36, -3.8), mat("673618", .8), bevel=0)
for x in (0.7, BX):                                    # 丸窓
    cyl(1.25, .3, (x - 1.2, 5.7, 5.3), WOOD2, rot=(math.pi / 2, 0, 0)); cyl(1.05, .34, (x - 1.2, 5.68, 5.3), mat("FFF0B0", .5, emit=.8), rot=(math.pi / 2, 0, 0))
    box((.12, .4, 2.1), (x - 1.2, 5.6, 5.3), WOOD2); box((2.1, .4, .12), (x - 1.2, 5.6, 5.3), WOOD2)
for x, n in ((-2.5, 7), (-3.1, 4), (4.6, 6), (5.2, 3)):
    for j in range(n): cyl(.34, .12, (x + .04 * math.sin(j * 2), 2.2, .07 + j * .13), GOLD if j % 3 else GOLD2)

# ---------- コイン ----------
def disc(radius, m, parent, cuts=(), ridges=0, depth=.42):
    pts = []; n = ridges * 4 if ridges else 180
    for i in range(n):
        a = 2 * math.pi * i / n; r = radius - (.06 * radius if ridges and i % 4 > 1 else 0)
        for c, d in cuts:
            q = math.cos(a - math.radians(c))
            if q > .3: r = min(r, (radius - d) / q)
        pts.append((r * math.cos(a), r * math.sin(a)))
    o = prism(pts, depth, (0, 0, 0), m, parent, 0 if ridges else .045)
    if ridges: o.data.shade_flat()
    return o
class Coin:
    def __init__(s, radius, m, m2, kinds, face=1.9):
        s.r = empty(); s.v = [disc(radius, m, s.r, **k) for k in kinds]; s.rad = radius
        cyl(radius * .74, .47, (0, 0, 0), m2, s.r, rot=(math.pi / 2, 0, 0), bevel=.05, v=64)
        s.f = Face(s.r, 0, -.25, radius * .06, face * radius / 1.35)
    def show(s, k):
        for i, o in enumerate(s.v): o.hide_render = i != k
    def put(s, p, rot=(0, 0, 0), sc=1): s.r.location = p; s.r.rotation_euler = rot; s.r.scale = (sc,) * 3
CUTS = [(a, d) for a, d in zip(CUTA, (.17, .15, .16, .14, .16, .15))]
NK = 7
HERO = Coin(R, GOLD, GOLD2, [dict(cuts=CUTS[:k]) for k in range(NK)] + [dict(ridges=76), dict(ridges=76, cuts=[(36, .3)])])
RIDGE, RCUT = NK, NK + 1
SIL = Coin(1.0, SILV, SILV2, [{}, dict(ridges=64)]); COP = Coin(.82, COPR, COPR2, [{}, dict(ridges=56)])

# ---------- 泥棒 ----------
TH = empty(); BODY = empty(parent=TH)
ball(.95, (0, 0, 1.0), NAVY, BODY, (1, .85, 1.12), 40)
for z, r in ((.45, .8), (.82, .945)): cyl(r, .15, (0, 0, z), WH, BODY, bevel=.03, v=56).scale = (1, .85, 1)
ball(.72, (0, -.3, 1.45), SKIN, BODY, (1, .74, .74), 32)
box((1.36, .3, .36), (0, -.72, 1.56), INK, BODY, .14)
EYES = []
for q in (-1, 1):
    e = ball(.17, (q * .29, -.86, 1.57), WHITE, BODY, (1, .5, 1)); EYES.append(ball(.085, (0, -.13, 0), EYE, e, (1, 1, 1)))
GRIN = line([(math.cos(math.pi * i / 12) * .24, -.87, 1.24 - math.sin(math.pi * i / 12) * .12) for i in range(13)], .03, INK, BODY)
OOPS = ball(.13, (0, -.86, 1.14), INK, BODY, (1, .4, 1.3))
ball(.76, (0, .0, 1.82), INK, BODY, (1, .86, .62), 32); ball(.17, (0, 0, 2.36), RED, BODY)
for q in (-1, 1): ball(.24, (q * .42, -.25, .1), INK, BODY, (1, 1.3, .6))
SWEAT = [ball(.09, HIDE, mat("8FE3FF", .2, emit=.4), BODY, (.8, .8, 1.3)) for _ in range(3)]
FILE = empty(); box((.2, .13, 1.7), (0, 0, .35), STEEL, FILE, .03)
for i in range(13): box((.22, .15, .035), (0, 0, -.4 + i * .125), mat("7D8894", .4, .5), FILE, .005)
cyl(.13, .6, (0, 0, -.78), RED, FILE, bevel=.05); ball(.24, (0, -.05, -.8), SKIN, FILE)

# ---------- 金の粉・小物 ----------
DUST = [ball(random.uniform(.03, .065), HIDE, GOLD2, seg=8) for _ in range(34)]
PILE = empty((1.55, -.95, 0)); random.seed(7)
for i in range(110):
    h = random.random() ** 1.6; a = random.uniform(0, 6.28); rr = .75 * (1 - h) * random.uniform(.55, 1)
    ball(random.uniform(.07, .12), (rr * math.cos(a), rr * math.sin(a) * .7, h * .62 + .04), GOLD2 if i % 2 else GOLD, PILE, seg=8)
RING = empty(); bpy.ops.mesh.primitive_torus_add(major_radius=R + .22, minor_radius=.17, rotation=(math.pi / 2, 0, 0), major_segments=64); fin(bpy.context.object, STEEL, RING)
box((.34, .34, 5), (0, 0, 4.1), STEEL, RING, .05)
LAMP = empty((-1.55, .9, 0)); cyl(.42, .3, (0, 0, .15), INK, LAMP, .05); L1, L2 = [ball(.36, (0, 0, .42), m, LAMP, (1, 1, 1.15)) for m in (OFF, ON)]
SIGN = empty((-1.0, -.75, 0)); cyl(.06, 1.5, (0, .05, .7), WOOD2, SIGN)      # 「ダメ」の看板
cyl(.62, .1, (0, 0, 1.75), WH, SIGN, rot=(math.pi / 2, 0, 0)); box((.13, .1, .8), (0, -.05, 1.75), STEEL, SIGN, .02)
bpy.ops.mesh.primitive_torus_add(major_radius=.6, minor_radius=.085, location=(0, -.05, 1.75), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, RED, SIGN)
box((1.15, .1, .14), (0, -.1, 1.75), RED, SIGN, .03).rotation_euler = (0, math.pi / 4, 0)

# ---------- 市場（文4） ----------
for q in (-1, 1): box((.16, .16, 5.2), (BX + q * 2.45, .9, 2.5), WOOD2)
for i in range(8): box((.68, 1.7, .16), (BX - 2.38 + i * .68, .6, 5.0), RED if i % 2 else WH, bevel=.05).rotation_euler = (.35, 0, 0)
SHOP = empty((BX + 1.45, .7, 0)); BR, BR2 = mat("E39A47", .6), mat("FFE2AE", .7)
ball(1.0, (0, 0, 1.25), BR, SHOP, (1.02, .7, 1.2), 40); SF = Face(SHOP, 0, -.66, 1.45, 2.0)
for k in (-1, 0, 1): box((.7, .1, .1), (k * .02, -.5, 2.02 + k * .16), BR2, SHOP, .04).rotation_euler = (.5, .35, 0)
cyl(.55, .3, (0, 0, 2.5), WH, SHOP, .08); [ball(.36, (x, 0, 2.8), WH, SHOP) for x in (-.32, 0, .32)]
LOAF = empty(); ball(.42, (0, 0, .3), BR, LOAF, (1.5, .9, .8)); [box((.09, .5, .07), (x, -.12, .59), BR2, LOAF, .03) for x in (-.28, 0, .28)]
for i in range(3): ball(.32, (BX + 2.15 + .05 * i, -.7 + i * .1, .25 + i * .3), BR, None, (1.4, .9, .8))
GHOST = empty(); [ball(.055, ((R * 1.02) * math.cos(a), 0, (R * 1.02) * math.sin(a)), mat("FFFFFF", .4, emit=1.6), GHOST, seg=8) for a in [2 * math.pi * i / 40 for i in range(40)]]

area((-4, -8, 9), (2, 0, 1), 4, 900, (1, .95, .86)); area((8, -9, 6), (4, 0, 1), 5, 750, (.9, .94, 1)); area((BX + 1, -7, 8), (BX, 0, 1), 4, 500, (1, .95, .86)); area((1, 4, 9), (0, 0, 1.5), 4, 450, (1, .9, .7))

# ---------- 時刻 ----------
C0 = ((.76, 0, 1.45), (.3, -10.1, 2.45)); CS = ((1.15, 0, 1.55), (.9, -8.8, 2.5)); C1 = ((-.5, 0, 1.4), (-.8, -10.6, 2.6)); C2 = ((.0, 0, 1.4), (-.4, -12.2, 2.9))
CB = ((BX, 0, 1.75), (BX - .3, -11.6, 2.7)); CE = ((.0, 0, 1.45), (-2.4, -10.2, 2.9)); CW = ((.35, 0, 1.45), (.1, -11.8, 2.7))
LOOP = END - 1.25
MOVES = [(S[1] - .25, .6, C1), (S[2] - .2, .6, CS), (S[3] - .28, .5, CB), (S[4] - .28, .5, CE), (at("shave") - .15, .5, C0), (S[5] - .2, .6, CW), (S[6] - .1, .6, C2), (LOOP - .2, .9, C0)]
SW = S[1] - .02                                        # ギザギザ→昔のなめらかなコインへ変身
SH0, SH1 = S[2] + .1, S[2] + D[2] * .97                # 削る
STEPS = [SH0 + (SH1 - SH0) * (k + .7) / 6 for k in range(6)]
PAY = at("pay"); STAMP = at("ridge"); SHV = at("shave"); BUST = at("bust"); NOPE = S[5] + .05; WIN = at("win"); RUN = WIN + .35
json.dump(dict(sw=SW, sh0=SH0, sh1=SH1, steps=STEPS, pay=PAY, stamp=STAMP, shv=SHV, bust=BUST, nope=NOPE, win=WIN, run=RUN, loop=LOOP), open(f"{W}/events.json", "w"))
FILING = [(-1, S[1] - .45), (SH0, SH1), (SHV, BUST), (NOPE + .55, WIN - .1), (LOOP + .55, END + 1)]
filing = lambda t: any(a <= t < b for a, b in FILING)
CA = math.radians(36)

def update(t):
    look(*cams(t, C0, MOVES)); u = t - END if t > LOOP else t     # 終わりと始まりで同じ動き
    st = math.sin(u * 2 * math.pi * 2.6); fl = filing(t)
    # 主役のコイン
    k = RIDGE if t < SW else 0
    if SH0 <= t < S[4] - .05: k = sum(t >= s for s in STEPS)
    elif t >= S[4] - .05: k = 0 if t < STAMP else (RCUT if BUST - .12 <= t < S[5] - .1 else RIDGE)
    HERO.show(k)
    rim = 0
    if SH0 <= t < S[3] - .05:                          # 削る所がいつもヤスリの前に来るよう、ふちだけ回す
        j = min(k, 5); rim = CUTA[max(0, j - 1)] + (CUTA[j] - CUTA[max(0, j - 1)]) * ease(t, STEPS[k - 1] + .06 if k else 0, .25) - 36
        if k == 6: rim = CUTA[5] - 36
    for o in HERO.v: o.rotation_euler = (0, math.radians(rim), 0)
    x, y, z = 0, 0, CZ; yaw = 0; roll = 0; sz = 1
    yaw = 2 * math.pi * ease(t, SW - .3, .6)
    z += hop(t, SW - .3, .6, .5)
    if fl: x += -.035 * st; roll = .025 * st
    if S[3] - .05 <= t < S[4] - .05:                   # 市場で支払う
        a = S[3] - .05; p = ease(t, a, PAY - a - .1); x = BX - 3.6 + 3.3 * p; sz = .72; z = .98 + abs(math.sin(p * math.pi * 3)) * .5 * (p < 1) + hop(t, PAY, .4, .35); y = -.6
    if S[4] - .05 <= t < SHV:
        yaw += -.55 * ease(t, S[4] - .05, .3) + .55 * ease(t, SHV - .3, .3); sz = 1 + .16 * math.sin(math.pi * cl((t - STAMP) / .35)); z += hop(t, STAMP + .25, .4, .35)
    if t > WIN: z += hop(t, WIN, .45, .55) + hop(t, WIN + .5, .4, .3); yaw += 2 * math.pi * ease(t, WIN, .6)
    if t > S[6]: yaw += 2 * math.pi * ease(t, S[6] + .1, 1.2)
    HERO.put((x, y, z), (0, roll, yaw), sz)
    sad = fl and not (NOPE < t < WIN) or (SH0 < t < S[4] - .05 and t < S[3]) or fl
    HERO.f.set(t, sad)
    # 銀と銅のコイン
    old = t < STAMP; SIL.show(0 if old else 1); COP.show(0 if old else 1)
    sx = [HIDE, HIDE]
    a, b = S[1] + .15, S[2] - .15
    for i, (cx, cy, cz) in enumerate(((-1.95, .5, 1.05), (1.95, .5, .87))):
        for a, b in ((S[1] + D[1] * .35 + i * .18, S[2] - .1), (S[6] + .15 + i * .25, LOOP + .1)):
            if a <= t < b + .4:
                drop = 7 * (1 - ease(t, a, .32)) ** 1; up = 8 * ease(t, b, .4)
                sx[i] = (cx, cy, cz + drop + up + hop(t, a + .32, .3, .25) + hop(t, a + .9 + i * .1, .35, .25))
    if S[1] < t < S[2] and sx[1] != HIDE: sx[1] = HIDE    # 昔は金と銀だけ
    SIL.put(sx[0], (0, 0, .25 * math.sin(t * 3))); COP.put(sx[1], (0, 0, -.25 * math.sin(t * 3))); SIL.f.set(t, False, 1); COP.f.set(t, False, 2)
    # 泥棒
    hx, hy = 2.42, .35; away = 8.5; tz = .05 * abs(math.sin(t * 6)); tr = .05 * math.sin(t * 6)
    off = ease(t, S[1] - .35, .4) * (1 - ease(t, S[2] - .35, .45)) if t < S[3] else ease(t, S[4] - .3, .05) * (1 - ease(t, SHV - .5, .45)) if t < S[5] - .1 else ease(t, RUN, .55) * (1 - ease(t, LOOP, .5))
    tx = hx + 3.2 * off
    if S[3] - .05 <= t < S[4] - .05: tx = BX - 1.95; hy = .95; tz = hop(t, PAY + .3, .35, .3) + hop(t, PAY + .7, .35, .3)
    if fl: tx += .05 * st; tr = .04 * st
    shock = BUST <= t < S[5] - .05 or t > WIN and t < LOOP - .1
    if BUST <= t < S[5]: tz = hop(t, BUST, .4, .6); tr = .06 * math.sin(t * 40); tx += .35 * ease(t, BUST, .25)
    if SH1 <= t < S[3] - .05: tz = hop(t, SH1, .3, .3)
    if t > LOOP and not fl: tz = .12 * abs(math.sin((t - LOOP) * 14)); 
    TH.location = (tx, hy, tz); BODY.rotation_euler = (0, tr, -.28)
    GRIN.hide_render = shock; OOPS.hide_render = not shock
    for e in EYES: e.location = (-.05, -.13, -.02) if not shock else (.02 * math.sin(t * 50), -.13, 0); e.scale = (1, 1, 1) if not shock else (.6, .6, .6)
    for i, o in enumerate(SWEAT): o.location = ((-.75 + i * .75) * 1.15, -.5, 2.0 + .25 * ((t * 2 + i * .3) % 1)) if shock else HIDE
    # ヤスリ
    c, s_ = math.cos(CA), math.sin(CA); rr = R - .1 if k not in (0, RIDGE) or fl else R
    if fl: q = st * .32 - .35; FILE.location = ((rr + .08) * c - s_ * q, -.28, CZ + (rr + .08) * s_ + c * q); FILE.rotation_euler = (0, -CA, 0)
    elif S[3] - .05 <= t < S[4] - .05: FILE.location = HIDE
    else: FILE.location = (tx - .85, hy - .85, 1.05 + tz); FILE.rotation_euler = (0, -.35 + tr, 0)
    # 粉
    for i, o in enumerate(DUST):
        life = .55; ph = ((u + i * .137 * life * 1.7) % life); vx = -.6 + 2.0 * ((i * 37) % 17) / 17; vz = 1.0 + 1.6 * ((i * 23) % 13) / 13
        if fl and filing(t - ph + 1e-3): o.location = (R * c + vx * ph, -.45 - .5 * ph, max(.05, CZ + R * s_ + vz * ph - 11 * ph * ph))
        else: o.location = HIDE
    g = ease(t, SH0 + .2, SH1 - SH0 - .2) if S[2] < t < S[3] - .02 else 0; PILE.scale = (max(.001, g),) * 3; PILE.location = (1.55, -.95, 0) if g else HIDE
    # 金型・ランプ・看板
    RING.location = (0, 0, CZ + 8 * (1 - ease(t, STAMP - .28, .26)) + 8 * ease(t, STAMP + .16, .3)) if S[4] - .1 < t < SHV else HIDE; RING.rotation_euler = (0, 0, -.55)
    on = S[4] <= t < WIN + 9 and t < S[6]; LAMP.location = (-1.6, .95, 0) if on else HIDE; bl = BUST <= t < S[5] - .05 and ((t - BUST) * 4) % 1 < .6; L1.hide_render = bl; L2.hide_render = not bl
    p = back(t, NOPE, .3); fa = ease(t, WIN - .1, .3)
    SIGN.location = (-1.25, -.85, -3 + 3 * p - 5 * ease(t, WIN + .15, .35)) if NOPE <= t < S[6] - .1 else HIDE; SIGN.rotation_euler = (0, -1.45 * fa, 0)
    # 市場
    SHOP.location.z = hop(t, PAY + .05, .4, .3) + .04 * abs(math.sin(t * 5)); SF.set(t, False, 1)
    lf = ease(t, PAY + .35, .45); LOAF.location = mix((BX + .7, -1.05, .0), (BX - 1.75, -1.15, .0), lf)[:2] + (1.3 * math.sin(math.pi * lf),)
    GHOST.scale = (.72,) * 3; GHOST.location = (x, y - .28, z) if PAY - .05 <= t < S[4] - .05 else HIDE

run(update, dict(cut=(R * math.cos(CA), -.3, CZ + R * math.sin(CA)), top=(0, 0, CZ + R), silver=(-1.95, .5, 2.05), lamp=(-1.6, .95, .8), shop=(BX - .3, -.6, 2.1), thief=(2.42, .35, 2.5), pile=(1.55, -.95, .6), sign=(-1.25, -.85, 2.4)))
