"""暗い部屋。ブタの貯金箱がコインを食べさせても、借金の怪物は小さくならない。総額に光を当てると縮む"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from spooky import *
frac = lambda i, k: S[i] + D[i] * k
for m_, e_ in ((GOLD, .55), (GOLD2, .4)): next(n for n in m_.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Emission Strength'].default_value = e_

# ---- 部屋 ----
WDD = mat("5B3A4A", .6); WL = mat("5D5A86", .85)
box((16, 26, .3), (0, -4, -.15), WDD, bevel=0)
for i in range(-6, 7): box((.04, 26, .02), (i * .95, -4, .005), mat("3A2433", .7), bevel=0)
box((16, .3, 18), (0, 5.2, 9), WL, bevel=0)
for i in range(-7, 8): box((.09, .05, 18), (i * .8, 5.03, 9), mat("6E6A9C", .85), bevel=0)
box((14, .12, .4), (0, 5.0, .2), mat("3A2433", .6))
# 窓と月
wm, ws = glow("7F9BFF", .5); WIN = empty((1.75, 4.98, 6.9)); box((1.9, .06, 2.3), (0, 0, 0), wm, WIN, .02); ball(.42, (.35, -.06, .45), glow("FFF3C4", 1.2)[0], WIN, (1, .1, 1))
for s, p in (((.1, .16, 2.4), (0, -.05, 0)), ((2.0, .16, .1), (0, -.05, 0)), ((2.1, .2, .14), (0, -.05, 1.2)), ((2.2, .4, .14), (0, -.1, -1.2)), ((.14, .2, 2.4), (1, -.05, 0)), ((.14, .2, 2.4), (-1, -.05, 0))): box(s, p, mat("3A2433", .6), WIN)
# ろうそく
CAN = []
for x, y in ((-2.35, -.6), (2.35, -.6)):
    e = empty((x, y, 0)); cyl(.32, .08, (0, 0, .04), GOLD2, e); c = cyl(.17, .8, (0, 0, .45), mat("FFF1D6", .5, emit=.1), e, .04); f = ball(.11, (0, 0, 1.0), glow("FFA62B", 3)[0], e, (1, 1, 1.9), 16); CAN.append((e, c, f, lamp((x, y - .1, 1.2), None, .15, (1, .55, .2), "POINT")))
l_room = lamp((-3.5, -5, 9), (0, 1.5, 1.5), 4, (.5, .5, 1)); l_red = lamp((0, -.9, .3), (0, 2.2, 3), 1.2, (1, .16, .3))
l_rim = lamp((0, 4.1, 3.4), None, .5, (.7, .25, 1), 'POINT'); l_day = lamp((-2.5, -6, 9), (0, 1, 1.5), 4, (1, .93, .82)); l_top = lamp((0, -5.2, 8), (0, -3.0, .6), .3, (1, .92, .78), 'SPOT'); l_top.spot_size = .5; l_top.spot_blend = .5

# ---- 怪物（高さ約3.4、原点は足もと） ----
MON = empty(); PU, PU2 = mat("6A2FBF", .55, coat=.2), mat("8E55E6", .55)
ball(1.6, (0, 0, 1.6), PU, MON, (1.06, .82, 1.02), 48)
random.seed(8)
for k in range(46):     # けばけばの毛
    a, b = random.uniform(0, 2 * math.pi), random.uniform(-.1, 1.25); x, y, z = math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)
    if y < -.35 and z < .75: continue
    bpy.ops.mesh.primitive_cone_add(radius1=.17, depth=.55, vertices=12, location=(x * 1.76, y * 1.36, 1.6 + z * 1.7)); o = bpy.context.object
    o.rotation_euler = Vector((x, y, z + .15)).to_track_quat("Z", "Y").to_euler(); fin(o, PU2 if k % 2 else PU, MON)
for q in (-1, 1):
    for j, (dx, dz, r) in enumerate(((0, 0, .24), (.14, .26, .19), (.2, .5, .13), (.18, .7, .07))): ball(r, (q * (.85 + dx), 0, 2.85 + dz), mat("FFD9A0", .4), MON, seg=18)
    ball(.3, (q * .75, -.75, .16), PU2, MON, (1.2, 1.4, .6))
MARM = [ball(.34, (q * 1.62, -.55, 1.35), PU2, MON, (.9, .9, 1.3)) for q in (-1, 1)]
EYM, EYS = glow("FFE94A", 1.4); MEY, MPU, LID = [], [], []
for q in (-1, 1):
    MEY.append(ball(.36, (q * .5, -1.13, 2.2), EYM, MON, (1, .5, 1))); MPU.append(ball(.13, (q * .47, -1.32, 2.18), EYE, MON, (.75, .5, 1.25)))
    LID.append(box((.85, .22, .22), (q * .52, -1.26, 2.52), PU, MON, .08))
MOUTH = empty((0, -1.22, 1.2), MON); ball(.8, (0, 0, 0), mat("2A0618", .6), MOUTH, (1.05, .3, .62), 32); ball(.45, (0, -.13, -.24), mat("FF4F7B", .4, coat=.4), MOUTH, (1.1, .4, .42))
for i in range(6):
    x = -.6 + i * .24; h = .3 - .1 * abs(i - 2.5) * .5; u = .46 * math.sqrt(max(.05, 1 - (x / .84) ** 2))
    prism([(-.11, 0), (.11, 0), (0, -h)], .08, (x, -.24, u), WHITE, MOUTH, .015); prism([(-.09, 0), (.09, 0), (0, h * .75)], .08, (x, -.2, -u), WHITE, MOUTH, .015)
ROSY = [ball(.2, (q * 1.02, -1.02, 1.72), PINK, MON, (1.2, .4, .7)) for q in (-1, 1)]

# ---- ブタの貯金箱 ----
PIG = empty(); PB = empty(parent=PIG); PK, PK2 = mat("FF9DB5", .35, coat=.5), mat("F0708F", .4, coat=.3)
ball(.62, (0, 0, .75), PK, PB, (1.08, 1, .95), 32); ball(.23, (0, -.58, .68), PK2, PB, (1.2, .6, .9))
for q in (-1, 1):
    ball(.045, (q * .09, -.72, .7), mat("B03E5C", .5), PB, seg=10)
    prism([(-.17, 0), (.17, 0), (q * .06, .3)], .12, (q * .36, -.05, 1.2), PK2, PB, .04); 
    for y in (-.28, .28): cyl(.13, .3, (q * .32, y, .15), PK2, PIG, .04)
PF = Face(PB, 0, -.56, .98, .95); box((.3, .1, .03), (0, .05, 1.335), mat("B03E5C", .5), PB, .01)
for p in PF.m: p.location.z = -.16; p.location.y = -.05
CO = [coin(.2) for _ in range(20)]
FLY = [coin(.24) for _ in range(6)]

# ---- 借金の山（積み木） / カレンダー / 値札 ----
DM = mat("4A5268", .6); DEBT = empty()
for j in range(6):
    for i in range(3): box((.62, .5, .3), ((i - 1) * .64 + (.06 if j % 2 else -.04), 0, .16 + j * .32), mat("8792AE" if (i + j) % 2 else "6D7793", .5, coat=.2), DEBT, .05)
text("借金", .62, (0, -.32, 1.0), mat("FFFFFF", .4, emit=.9), DEBT)
CHIP = [box((.13, .5, .13), (0, 0, 0), mat("8792AE", .5), None, .03) for _ in range(5)]
CAL = empty(); box((2.5, .12, 2.6), (0, .1, 0), mat("FFFFFF", .5), CAL, .06); box((2.5, .16, .6), (0, .08, 1.15), mat("FF4D5E", .4), CAL, .06)
for x in (-.7, .7): cyl(.07, .4, (x, 0, 1.45), mat("AEB8C2", .3, metal=.5), CAL)
YR = [text(f"{i}年目", .78, (0, 0, -.2), mat("2B2440", .5), CAL) for i in range(1, 10)]
PAGE = box((2.4, .03, 1.95), (0, -.05, -.25), mat("FFF9EC", .5), CAL, .02)
TAG = empty(); box((2.5, .12, 1.0), (0, 0, 0), mat("FFE03A", .4, emit=.35), TAG, .1); text("月5,000円", .5, (0, -.09, 0), mat("2B2440", .5), TAG)

C0 = ((0, 0, 3.3), (0, -15.6, 3.7)); CN = ((0, 0, 3.1), (0, -13.8, 3.4)); CE = ((0, 0, 1.6), (0, -8.6, 2.2)); CD = ((0, 0, 1.9), (0, -10.2, 2.7)); CK = ((0, 0, 4.1), (0, -17.2, 4.2)); CT = ((0, 0, 2.7), (0, -13.6, 2.3))
EAT0, FALL, PAGE0 = frac(2, .28), frac(3, .46), S[4] + .15; PEND = frac(4, .5); BIG = frac(5, .56); LIGHT = frac(6, .38); SMALL = frac(6, .62); DARK = END - .5
MOVES = [(.6, S[1] - .7, CN), (S[1] - .1, .7, CD), (S[2] - .1, .6, C0), (S[3] - .15, .6, CD), (S[4] - .1, .7, CK), (S[5] - .1, .55, CT), (BIG - .05, .5, C0), (SMALL + .1, .9, CE)]
FEED = [.35, 1.0, 1.65, 2.3, 2.95, 3.6]
json.dump(dict(eat=EAT0, fall=FALL, page=PAGE0, pend=PEND, big=BIG, light=LIGHT, small=SMALL, dark=DARK, feed=FEED), open(f"{W}/events.json", "w"))
GX = [(-1.44 + .72 * (i % 5), 0, 2.72 - .5 * (i // 5)) for i in range(20)]      # 5000円 = 250円×20枚

def update(t):
    look(*cams(t, C0, MOVES)); dead = t > DARK
    # 怪物の大きさ：食べても減らず、年がたつほど大きい
    yr = ease(t, PAGE0, PEND - PAGE0); shr = ease(t, SMALL, .6)
    sz = 1.4 if t < S[4] - .2 else .95 + .5 * yr if t < S[5] else 1.6
    sz = sz * (1 - shr) + .45 * shr
    gone = S[1] - .05 < t < S[2] - .25 or S[3] - .1 < t < S[4] - .15
    behind = S[5] - .05 < t < BIG
    br = 1 + .025 * math.sin(t * 3.2); MON.location = HIDE if gone else (0, 1.9 - 1.2 * shr, 0)
    MON.scale = (sz / br, sz, sz * br); MON.rotation_euler = (0, .035 * math.sin(t * 2.1), 0)
    sm = shr > .5; op = .75 + .12 * math.sin(t * 4)
    chew = [abs(t - (f + .5)) for f in FEED if t < S[1]]
    if chew and min(chew) < .3: op = 1.25 if t < min(FEED, key=lambda f: abs(t - f - .5)) + .5 else .25
    if EAT0 < t < S[3] - .3: op = .85 + .4 * math.sin((t - EAT0) * 24)
    if sm: op = .28
    MOUTH.scale = (1 if not sm else .5, 1, op)
    for o in LID: o.hide_render = sm
    for o in ROSY: o.hide_render = not sm
    for q, o in zip((-1, 1), LID): o.rotation_euler = (0, -q * .4, 0)
    bl = .1 if (t + 1.2) % 2.9 < .12 else 1
    for q, o, p in zip((-1, 1), MEY, MPU): o.scale = (1, .5, bl); p.scale = (.75 + .5 * sm, .5, 1.25 * bl); p.location.x = q * .47 + .07 * math.sin(t * 1.3)
    for q, o in zip((-1, 1), MARM): o.location.z = 1.35 + .25 * math.sin(t * 2.6 + q) + (.9 * ease(t, BIG, .3) * (1 - shr))
    # 明かり
    day = flick(t, LIGHT, .35) if t < DARK else 0; fk = .85 + .15 * math.sin(t * 17) * math.sin(t * 7.3)
    if behind: dim = .02
    elif S[4] < t < S[5]: dim = 1 - .55 * yr
    elif dead: dim = 0 if t < END - .08 else .6
    else: dim = 1
    for e, c, f, l in CAN: h = 1 - .7 * yr * (S[4] < t < S[5]); c.scale.z = h; c.location.z = .05 + .4 * h; f.location.z = .2 + .8 * h; f.scale = ((1, 1, 1.9 * fk) if dim > .1 else (0, 0, 0)); l.energy = 55 * fk * dim
    neutral = gone or S[4] - .15 < t < S[5]
    l_room.energy = (420 + 420 * neutral) * max(dim, .05); l_red.energy = 85 * fk * dim * (1 - day) * (not neutral); l_rim.energy = (60 if gone else 260) * dim * (1 - day)
    l_day.energy = 1500 * day; l_top.energy = 1500 if behind else 0; world((.3, .3, .8), .10 * dim + .02) if day < .5 else world((1, .9, .8), .5)
    EYS.default_value = 1.4 if not sm else .7
    if dead: EYS.default_value = 2
    # ブタ
    v = 0
    if t < S[1] - .1: p, v = (-1.75, -2.4, 0), 1
    elif t < S[2] - .15: p = mix((-1.3, -1.2, 0), (0, -.9, 0), ease(t, frac(1, .64), .3))
    elif t < S[3] - .1: p = (-1.9, -2.2, 0)
    elif t < S[4] - .1: p = (-1.55, -.9, 0)
    elif t < S[5] - .05: p = (0, -2.6, 0)
    elif t < BIG: p = (-1.1, -3.1, 0)
    else: p = mix((-1.75, -2.6, 0), (-1.05, -.4, 0), shr)
    scared = t > BIG - .1 and not day; shake = .03 * math.sin(t * 60) if scared or (t < S[1] and v) or (S[4] < t < S[5]) else 0
    h = sum(hop(t, f, .4, .35) for f in FEED) if t < S[1] else 0
    h += hop(t, S[1] + .1) + hop(t, SMALL + .3, .45, .5) + hop(t, SMALL + .85, .45, .4) + hop(t, S[5] + .4, .4, .3)
    PIG.location = (p[0] + shake, p[1], h) if not dead else HIDE; PIG.scale = (.8 if S[1] - .1 < t < S[2] - .15 else .95,) * 3; PIG.rotation_euler = (0, 0, .35 if t < S[1] - .1 or S[2] - .15 < t < S[4] - .1 else 0)
    PF.set(t, sad=not (day or S[1] < t < S[2] or S[5] < t < BIG - .1), ph=1)
    # 冒頭：コインを投げ込む
    for f, o in zip(FEED, FLY):
        k = cl((t - f) / .5); p = mix((-1.6, -2.6, 1.5), (0, 0, 1.75), k)
        put(o, (p[0], p[1], p[2] + 1.9 * math.sin(math.pi * k)), 1.7 if 0 < k < 1 else 0); o.rotation_euler = (k * 9, 0, .3)
    # 20枚を並べる → 15枚は怪物、5枚だけが借金へ
    for i, o in enumerate(CO):
        a = frac(1, .70) + i * .035; g = GX[i]
        if t < a or t > S[4] - .1: put(o, None); continue
        x, y, z = g; s = 1.25 * back(t, a, .2); q = ease(t, S[2] - .15, .5)
        x, y, z = mix((x, -1.0, z + .55), (x * 1.05, -3.0, z * .95 + 2.95), q) if i < 15 else mix((x, -1.0, z + .55), ((i - 17) * .56 + .55, -3.0, .5), q); s *= 1 - .1 * q
        if i < 15:
            e = ease(t, EAT0 + (14 - i) * .13, .4); x, y, z = mix((x, y, z), (0, .1, 1.75), e); s *= 1 - .6 * e
            if e >= 1: s = 0
        elif t > S[3] - .15:
            e = ease(t, FALL + (i - 15) * .1, .4); x, y, z = mix(((i - 17) * .55, -1.2, 3.35), ((i - 17) * .3, .0, 2.1), e); s *= 1.1 * (1 - .6 * e)
            if e >= 1: s = 0
        put(o, (x, y, z), s); o.rotation_euler = (0, 0, .25 * math.sin(t * 5 + i))
    # 借金の山：1枚分のかけらしか減らない
    on = S[3] - .1 < t < S[4] - .1; e1 = S[1] < t < frac(1, .68)
    put(DEBT, (.55 if on else 0, .2 if on else 1.2, .04 * math.sin(t * 40) * (FALL < t < FALL + .8)), 1.0 if on else 1.25 * back(t, frac(1, .17), .3) if e1 and t > frac(1, .17) else 0)
    for i, o in enumerate(CHIP):
        k = (t - FALL - .35 - i * .1) / .7; put(o, (.55 + (i - 2) * .3 + (i - 2) * .5 * k, -.3 - .8 * k, max(.07, 2.05 + 1.2 * k - 3.6 * k * k)) if k > 0 and on else None); o.rotation_euler = (k * 5, k * 4, 0)
    # カレンダー
    on = S[4] - .05 < t < S[5] - .05; put(CAL, (0, -.4, 6.9) if on else None, 1.35); CAL.rotation_euler = (0, .02 * math.sin(t * 3), 0)
    k = cl((t - PAGE0) / (PEND - PAGE0)) * 8; n = int(min(8, k)); r = k - n
    for i, o in enumerate(YR): o.hide_render = i != n
    PAGE.location = (0, -.08 - .6 * r, -.25 + 2.4 * r * r) ; PAGE.rotation_euler = (-1.9 * r, 0, 0); PAGE.hide_render = not (.12 < r < .8)
    # 月額の札
    s = back(t, S[5] + .15, .25) if t < DARK and t > S[5] + .15 else 0
    q = ease(t, BIG, .4); put(TAG, mix((.75, -3.1, .75), (1.15, -2.9, .7), q) if s else None, s * (.92 - .1 * q) * (1 - ease(t, LIGHT, .25)))

run(update, dict(debt0=(0, 1.2, 2.5), mon=(0, .6, 3.9), mouth=(0, .3, 1.9), debt=(.55, 0, 2.1), pig=(0, -.9, 1.3), small=(0, .5, 1.6)))
