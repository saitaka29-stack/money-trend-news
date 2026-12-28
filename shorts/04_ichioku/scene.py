"""もし全員に1億円配ったら：お札の雨の町 → 予算100年分の塔 → おにぎり屋に殺到 → 値段が跳ねる → 百兆ドル札 → シーソー → おにぎりが増えて笑顔"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from cast import *

COL = [mat(c, .5) for c in ("FF8FAB", "FFD166", "7FD1C7", "9DB7FF", "FFB27A", "C3A6FF")]
ROOF = [mat(c, .6) for c in ("E4576B", "3A86FF", "2EA86B", "FF7F11", "8338EC", "E09F00")]
SKY, WOOD, CREAM, RED = mat("7FD3FF", 1, emit=.25), mat("B9773F", .6), mat("FFF4DC", .6), mat("FF4D5E", .5)
# ---- 町 ----
box((90, .2, 60), (0, 16, 12), SKY, bevel=0); box((90, 40, .4), (0, 0, -.2), mat("8ED6A0", .9), bevel=0); box((90, 7, .06), (0, -1.5, .0), mat("F2E2C4", .9), bevel=0)
for i, (x, z, s) in enumerate(((-6, 11, 1.2), (5, 14, 1.5), (-1, 17.5, 1.3), (8, 9.5, 1))):
    for dx, r in ((-1, .8), (0, 1.1), (1, .8)): ball(r * s, (x + dx * s, 15, z), mat("FFFFFF", 1, emit=.3), scale=(1.1, .4, .75))
for i, (x, h) in enumerate(((-8.6, 3), (-5.9, 4.2), (-3.2, 3.2), (3.3, 3.0), (6.3, 3.8), (9, 3))):
    box((2.3, 2, h), (x, 7, h / 2), COL[i], bevel=.08); prism([(-1.35, 0), (1.35, 0), (0, 1.1)], 2.3, (x, 7, h), ROOF[i])
    for q in (-.5, .5): box((.55, .1, .6), (x + q, 5.98, h * .62), mat("FFF6C8", .4, emit=.4))
    box((.6, .1, 1.1), (x, 5.98, .55), WOOD)
# ---- おにぎり屋 ----
box((3.5, 1.0, 1.1), (0, 1.6, .55), WOOD); box((3.7, 1.15, .1), (0, 1.55, 1.1), CREAM)
for x in (-1.72, 1.72): cyl(.08, 3.4, (x, 1.3, 1.7), WOOD)
for i in range(8): box((.48, 1.5, .12), (-1.68 + i * .48, 1.2, 3.45), RED if i % 2 else CREAM, bevel=.03).rotation_euler = (.3, 0, 0)
box((3.0, .2, .8), (0, 1.1, 4.1), WOOD); text("おにぎり", .58, (0, .98, 4.1), WHITE)
box((3.3, .1, 1.9), (0, 2.1, 2.0), mat("FFE3B8", .8))
PB = empty((0, 1.0, 2.68)); box((2.0, .1, .82), (0, 0, 0), WHITE, PB, .05); PRICE = signs(["100円", "200円", "500円", "1,000円"], .5, (0, -.07, 0), mat("E5162F", .5), PB)
ONI = [onigiri(1) for _ in range(3)]; EX = [onigiri(.8) for _ in range(9)]
P = [Person(a, b, k=.95) for a, b in (("3A86FF", "5B3A29"), ("FF6B81", "2A1B14"), ("2EC4B6", "8A5A2B"), ("FFB400", "3B2A20"), ("8338EC", "5B3A29"), ("7BC950", "1F1A17"))]
HOLD = [bill("1億")[0] for _ in P]
HOME_ = [(-2.35, -1.2), (-1.25, -2.4), (-.1, -1.5), (1.05, -2.5), (2.3, -1.3), (0.0, -3.4)]
SHOP = [(-1.55, -.35), (-2.15, -1.3), (-1.5, -2.35), (1.5, -.35), (2.15, -1.3), (1.45, -2.4)]
# ---- お札の雨・塔 ----
b0 = bill()[0]; RAIN = [b0] + [dup(b0) for _ in range(109)]; RP = [(random.uniform(-5, 5), random.uniform(-6, 5), random.uniform(0, 1), random.uniform(0, 6.28), random.choice((1, 2))) for _ in RAIN]
TW = [box((1.7, 1.2, .115), (0, 0, 0), mat("6CC983" if i % 2 else "3FA75B", .6), bevel=.02) for i in range(100)]
ONE = box((1.7, 1.2, .115), (0, 0, -60), mat("FFBE1A", .4), bevel=.02)
BIG, BF = bill("1億円", True, 1.5)
# ---- 百兆ドル札（x=120） ----
X4 = 120; box((30, .2, 40), (X4, 4, 4), mat("4B2E83", .9), bevel=0); box((30, 44, .4), (X4, 0, -.2), mat("38216B", .9), bevel=0)
GB = empty((X4, 0, 3.0)); box((4.9, .25, 2.9), (0, 0, 0), mat("3FA75B", .5), GB, .1); box((4.55, .3, 2.55), (0, 0, 0), mat("9BE0A5", .55), GB, .08)
GF = Face(GB, 0, -.2, .55, 2.2); 
DIG = signs([f"{10 ** i:,}" for i in range(15)], .43, (0, -.18, -.72), mat("1E6B38", .5), GB)
# ---- シーソー（x=200） ----
X5 = 200; box((30, .2, 40), (X5, 4, 4), mat("FFC94D", .9), bevel=0); box((30, 44, .4), (X5, 0, -.2), mat("F2A93B", .8), bevel=0)
prism([(-.6, 0), (.6, 0), (0, 1.5)], 1, (X5, 0, 0), mat("3A86FF", .4)); PL = empty((X5, 0, 1.6)); box((4.7, 1, .16), (0, 0, 0), WOOD, PL)
bun = empty(); box((1.2, .8, .3), (0, 0, 0), mat("6CC983", .6), bun, .04); box((.25, .84, .32), (0, 0, 0), CREAM, bun, .02); BN = [bun] + [dup(bun) for _ in range(7)]
TAG = empty(parent=PL); box((1.5, .3, 1.15), (0, 0, .6), RED, TAG, .1); text("値段", .46, (0, -.2, .36), WHITE, TAG); TF = Face(TAG, 0, -.18, .87, .7, WHITE, False)
SO = [onigiri(.85) for _ in range(3)]

for X in (0, X4, X5): area((X - 5, -9, 13), (X, 0, 2), 5, 1500, (1, .95, .86)); area((X + 7, -9, 7), (X, 0, 2), 5, 750, (.86, .92, 1))
C0 = ((0, 0, 3.0), (0, -14.5, 4.0)); C1 = ((1.0, 2, 5.3), (-.4, -19.5, 4.8)); C2 = ((0, .4, 1.9), (0, -10.6, 3.4)); C3 = ((0, 1, 2.1), (0, -8.2, 2.9))
C4 = ((X4, 0, 2.5), (X4, -12.2, 2.8)); C5 = ((X5, 0, 1.9), (X5, -12.6, 3.0)); C6 = ((0, .6, 1.9), (0, -9.8, 3.4))
OUT = S[6] + D[6] * .7; PT = [S[3] + D[3] * q for q in (.23, .35, .455)]; SHR = S[3] + D[3] * .59
DT = [S[4] + D[4] * (.3 + .034 * i) for i in range(15)]; BT = [S[5] + D[5] * (.27 + .055 * i) for i in range(8)]; EXT = [S[6] + D[6] * .12 + i * .13 for i in range(9)]
json.dump(dict(price=PT, shrink=SHR, digits=DT, bundles=BT, extra=EXT, out=OUT, tower=[S[1] + .2, S[1] + D[1] * .58]), open(f"{W}/events.json", "w"))

def update(t):
    if t < S[4] - .17: look(*cams(t, C0, [(S[1] - .2, .9, C1), (S[2] - .3, .8, C2), (S[3] - .1, .6, C3)]))
    elif t < S[5] - .17: k = ease(t, S[4] - .17, D[4]); look((X4, 0, 2.5), (X4 - .8 + 1.6 * k, -12.6 + .9 * k, 2.8))
    elif t < S[6] - .17: look(*C5)
    else: look(*cams(t, C6, [(OUT, .9, C0)]))
    tt = t if t < END / 2 else t - END                        # つなぎ目で動きがつながる時計
    rain = 1 - ease(t, S[2] - .5, .9) if t < END / 2 else ease(t, OUT - .1, .7)
    for i, (o, (x, y, z, r, v)) in enumerate(zip(RAIN, RP)):
        u = (z + tt * v / 6.5) % 1; o.location = (x + .5 * math.sin(tt * 2 + r), y, 12.5 * (1 - u)) if rain > .01 else HIDE
        if S[4] - .2 < t < S[5] and i < 60: o.location = (X4 + x, 2.6, 12 * (1 - u)); rain_ = 1
        else: rain_ = rain
        o.rotation_euler = (math.sin(tt * 3 + r) * .9, r + tt * 1.5, math.cos(tt * 2 + r)); o.scale = (.95 * rain_,) * 3
    a, b = S[1] + .2, S[1] + D[1] * .58
    for i, o in enumerate(TW):
        q = a + (b - a) * i / 100; o.location = (2.7, 1.2, .06 + .117 * i + 1.2 * (1 - ease(t, q, .15))) if q < t < S[2] + .5 else HIDE
        o.rotation_euler = (0, 0, .06 * math.sin(i * 1.7))
    ONE.location = (4.45, -.2, .1) if S[1] - .1 < t < S[2] + .5 else HIDE; ONE.scale = (1, 1, 1)
    # 人
    for i, (p, h) in enumerate(zip(P, HOLD)):
        away = (HOME_[i][0] * 1.0 - (3.1 if i % 2 else 2.4), HOME_[i][1])
        run_ = S[2] - .15 + i * .1; e = ease(t, run_, .9); back_ = ease(t, OUT, .8)
        x, y = mix(mix(HOME_[i], SHOP[i], e), HOME_[i], back_); w = 1 if .02 < e < .98 or .02 < back_ < .98 else 0
        inside = e * (1 - back_); side = 1 if SHOP[i][0] < 0 else -1
        joy = 1 if t < S[1] + D[1] or t > S[6] + D[6] * .14 else 0; poor = S[3] + D[3] * .3 < t < S[6]
        if S[1] + .1 < t < S[2] - .3: x -= 1.3
        p.put(tt, (x, y, 0), side * .75 * inside * (1 if t < S[6] else .55), w, joy * (1 - w), poor, i)
        z = .95 * (1.72 if joy and not w else .95) + p.b.location.z; r = p.r.rotation_euler.z
        h.location = (x + .62 * math.sin(r) * .95, y - .62 * math.cos(r), z + (.62 if joy and not w else 0)); h.rotation_euler = (0, .1 * math.sin(tt * 9 + i), r)
        sh = 1 - .72 * ease(t, SHR, D[3] * .35) if t < S[6] else .28 + .72 * ease(t, OUT, .5); h.scale = (.8 * sh,) * 3
    # おにぎりと値札
    n = sum(t >= q for q in PT) if t < S[6] - .2 else 0; last = PT[n - 1] if n else -9
    PRICE(n, 1 + .55 * (1 - cl((t - last) / .3))); PB.location.z = 2.68; PB.rotation_euler = (0, .12 * math.sin((t - last) * 40) * (1 - cl((t - last) / .3)), 0)
    for i, (o, f) in enumerate(ONI):
        o.location = ((i - 1) * 1.0, 1.35, 1.16 + hop(t, S[2] + 1.0 + i * .2, .35, .3) + sum(hop(t, q + i * .03, .3, .22) for q in PT) + (hop(t, S[6] + .1 + i * .1, .4, .3)))
        o.rotation_euler = (0, .05 * math.sin(tt * 30 + i) if S[2] + 1.5 < t < S[4] else 0, 0); f.set(t, S[2] + 1.6 < t < S[4], i)
    for i, (o, f) in enumerate(EX):
        k = max(0, back(t, EXT[i], .3)) * (1 - ease(t, END - .75, .35)) if t > EXT[i] else 0
        o.location = ((i % 5 - 2) * .74 if i < 5 else (i - 6.5) * .85, .92 if i < 5 else .1, (1.16 if i < 5 else .02) + hop(t, EXT[i] + .3, .35, .25)) if k > .02 else HIDE
        if i >= 5: o.location.y = -.1
        o.scale = (.85 * k + .001,) * 3; f.set(t, False, i)
    s = 1.55 - 1.2 * ease(t, SHR + .25, D[3] * .3); on = SHR < t < S[4] + .1
    BIG.location = (0, -1.3, .62 + .2 * s + hop(t, SHR, .35, .3)) if on else HIDE; BIG.scale = (s * max(.02, back(t, SHR, .25)),) * 3; BF.set(t, True)
    BIG.rotation_euler = (0, .04 * math.sin(t * 35), 0)
    # 百兆ドル札
    c = sum(t >= q for q in DT); DIG(max(0, min(14, c - 1)), 1); GB.location = (X4, 0, 3.0 + .1 * math.sin(t * 5)); k = .85 + .15 * back(t, S[4] - .1, .4) + .015 * c; GB.scale = (min(k, 1.08),) * 3
    GB.rotation_euler = (0, .03 * math.sin(t * 9), .12 * math.sin(t * 2)); GF.set(t)
    # シーソー
    m = sum(ease(t, q + .28, .2) for q in BT) / 8; an = .3 - .6 * m; PL.rotation_euler = (0, an, 0); ca, sa = math.cos(an), math.sin(an)
    for i, o in enumerate(BN):
        lx, lz = -1.6, .24 + .31 * i; fall = 6 * (1 - ease(t, BT[i], .3))
        o.location = (X5 + lx * ca + lz * sa, 0, 1.6 - lx * sa + lz * ca + fall) if t > BT[i] else HIDE; o.rotation_euler = (0, an, 0)
    TAG.location = (1.6, 0, .08); TF.set(t, False)
    for i, (o, f) in enumerate(SO): o.location = (X5 + (i - 1) * .95, -1.7, .02 + hop(t, S[5] + D[5] * .5 + i * .12, .35, .25)); f.set(t, t > S[5] + D[5] * .5, i)

run(update, dict(tower=(2.7, 1.2, 12.4), one=(4.45, -.2, .4), oni=(0, 1.3, 2.0), tag=(X5 + 1.6, 0, 3.4), so=(X5, -1.7, .9), pile=(X5 - 1.6, 0, 4)))
