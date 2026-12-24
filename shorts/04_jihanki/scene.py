"""自販機の中身。扉が開くと缶が縦に並び、出口に近い段だけが冷えている。1本売れると列が落ちて、次の缶が冷える"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

BODY, TRIM, NAVY = mat("F4F6FA", .3, coat=.4), mat("12B5A6", .3, coat=.5), mat("22304F", .5)
STEEL, SIL = mat("C9CED6", .3, .8), mat("E8ECF2", .25, .4)
WARM, COLD, ICE = mat("FF9C5B", .8, emit=.12), mat("2E9BFF", .6, emit=.4), mat("EAF9FF", .35, emit=.35)
GOLD, YEL = mat("FFBE1A", .22, .6), mat("FFD21F", .35, emit=.5)
COL = [mat(c, .35, coat=.4) for c in ("FF4B55", "FFC21A", "2FBF71", "9B5DE5", "FF8FAB")]
Z0, PZ, ROWS = 1.85, .92, 2                              # いちばん下の缶の高さ・段の間隔・ふだん冷やす段数
CX = [-1.59, -.53, .53, 1.59]

box((80, .2, 60), (0, 8, 8), mat("FF9FB2", .9), bevel=0); box((80, 40, .4), (0, 0, -.2), mat("F27E96", .8), bevel=0)
box((5.0, .3, 10.2), (0, .9, 5.1), BODY, bevel=.1)
for x in (-2.38, 2.38): box((.36, 2.2, 10.2), (x, -.1, 5.1), BODY, bevel=.1)
box((5.1, 2.2, .3), (0, -.1, 10.25), TRIM, bevel=.1); box((5.1, 2.2, .3), (0, -.1, .15), TRIM, bevel=.08)
box((4.5, .1, 6.8), (0, .62, 5.1), WARM, bevel=0)
CB = box((4.5, .1, 1), (0, .56, .5), COLD, bevel=0)      # 冷えるゾーンの背景（高さが変わる）
for x in (-2.12, -1.06, 0, 1.06, 2.12): box((.06, .8, 6.6), (x, .1, 5.1), SIL, bevel=.01)
box((4.4, 1.0, .1), (0, .1, Z0 - .07), STEEL, bevel=.03)
EDGE = box((4.42, .1, .09), (0, -.48, 0), mat("8FF0FF", .4, emit=1.6), bevel=.03)
# 出口
box((4.4, .1, 1.45), (0, .5, 1.02), mat("2A3A5C", .7)); box((4.4, 1.5, .16), (0, -.3, .38), NAVY); box((4.4, .12, .3), (0, -1.05, .5), TRIM)
# 上の頭脳部屋：マイコンくんと売れ行きグラフ
box((4.4, .2, 1.75), (0, -.75, 9.2), mat("2B3B63", .5), bevel=.05); box((4.4, .3, .1), (0, -.8, 8.36), TRIM)
CHIP = empty((-1.05, -1.0, 9.22)); box((1.3, .22, 1.1), (0, 0, 0), mat("3ECF8E", .35, coat=.4), CHIP, .1)
for i in range(4):
    for q in (-1, 1): box((.14, .1, .12), (q * .72, 0, -.36 + i * .24), GOLD, CHIP, .02)
CF = Face(CHIP, 0, -.13, .05, 1.35)
BARS = [box((.36, .16, 1), (.35 + i * .5, -.95, 0), COL[i], bevel=.03) for i in range(4)]
box((2.1, .1, .05), (1.1, -.95, 8.62), SIL)

def can(m):
    r = empty()
    cyl(.4, .74, (0, 0, .41), m, r, .04, v=28); cyl(.36, .06, (0, 0, .03), SIL, r, .015, v=28); cyl(.36, .06, (0, 0, .8), SIL, r, .015, v=28)
    f = Face(r, 0, -.375, .47, .86, cheeks=False)
    for q in (-1, 1): ball(.055, (q * .3, -.27, .39), PINK, r, (1, .5, .7), 10)
    fr = empty((0, 0, .8), r); ball(.4, (0, 0, .02), ICE, fr, (1, 1, .28), 20)         # 冷えた缶の氷ぼうし
    for a, h in ((-1.0, .1), (-.45, .06), (.05, .09), (.5, .05), (1.0, .11)): ball(.085, (.385 * math.sin(a), -.385 * math.cos(a), -.05), ICE, fr, (1, .7, 1 + h * 9), 10)
    dr = ball(.055, (.33, -.27, .7), mat("6FD0FF", .15, emit=.4), r, (1, .7, 1.5), 10)  # ぬるい缶の汗
    return r, f, fr, dr
N = 12
CAN = [[can(COL[(c * 2 + i) % 5]) for i in range(N)] for c in range(4)]
SNOW = [(ball(.045 + .02 * (i % 3), (0, 0, 0), ICE, seg=8), random.uniform(-2.05, 2.05), random.random(), random.uniform(.12, .3)) for i in range(34)]
def bolt():
    r = empty(); prism([(-.08, .5), (.26, .5), (.1, .12), (.34, .12), (-.16, -.55), (-.02, -.06), (-.3, -.06)], .16, (0, 0, 0), YEL, r, .03)
    return r
BOLT = [bolt() for _ in range(16)]

# 扉（正面の顔）
DOOR = empty((-2.5, -1.3, 0)); box((5.0, .16, 10.0), (2.5, 0, 5.15), BODY, DOOR, .08)
box((4.4, .1, 3.9), (2.5, -.06, 7.75), mat("BFEFFF", .4, emit=.35), DOOR, .08)
for r_, z in enumerate((6.1, 7.95)):
    box((4.3, .5, .1), (2.5, -.25, z), SIL, DOOR, .03)
    for i in range(4):
        x = 1.0 + i * 1.0; cyl(.36, 1.1, (x, -.3, z + .62), COL[(i + r_ * 2) % 5], DOOR, .05, v=28); cyl(.32, .06, (x, -.3, z + 1.19), SIL, DOOR, .015, v=28)
        box((.5, .1, .2), (x, -.52, z - .02), mat("4F8BFF", .4, emit=.6), DOOR, .05)
DF = Face(DOOR, 2.5, -.12, 4.2, 3.0)
box((3.0, .1, 1.2), (2.5, -.08, 1.5), NAVY, DOOR, .1); box((2.7, .08, .5), (2.5, -.14, 1.72), mat("5A6B93", .4), DOOR, .05)
box((.1, .06, .42), (4.5, -.12, 4.9), NAVY, DOOR, .02); box((.4, .05, .6), (4.5, -.08, 4.9), GOLD, DOOR, .05); box((4.98, .1, .22), (2.5, -.06, 2.6), TRIM, DOOR, .04)

area((-4, -9, 13), (0, 0, 5), 4, 1150, (1, .96, .9)); area((6, -10, 5), (0, 0, 4), 5, 620, (.88, .93, 1)); area((0, 3, 15), (0, 0, 7), 5, 350, (1, .85, .8))

C0 = ((0, -.5, 5.3), (0, -14.4, 6.0)); OPENC = ((0, -.5, 5.1), (0, -13.6, 5.6)); LOW = ((0, -.5, 2.75), (0, -10.2, 3.5)); COLM = ((-.35, -.5, 2.6), (.3, -8.6, 3.4)); BRAIN = ((0, -.5, 6.0), (0, -12.9, 6.2)); WIDE = ((0, -.5, 5.2), (0, -14.6, 5.8))
OPEN = S[0] + .55; CLOSE = END - 1.25
MOVES = [(OPEN, .9, OPENC), (S[1] - .25, .8, LOW), (S[2] - .2, .6, COLM), (S[3] - .2, .8, BRAIN), (S[4] - .15, .7, WIDE), (S[5] - .15, .8, LOW), (S[6] - .1, .8, OPENC), (CLOSE - .1, 1.1, C0)]
s2, d2, s3, d3 = S[2], D[2], S[3], D[3]
SALE = [[s3 + d3 * .52, S[5] + 1.9], [s2 + d2 * .1, s3 + d3 * .4, s3 + d3 * .75, S[6] + 2.75], [s3 + d3 * .62, S[5] + 1.2, S[6] + 3.3], [S[6] + 1.2]]
def fall(c, t): return sum(back(t, a + d2 * .26, .4) for a in SALE[c])     # 列がどれだけ下がったか
def rows(t):                                              # 冷やす段数
    r = ROWS + ease(t, s3 + d3 * .55, .5) - ease(t, S[4] - .35, .3)
    return r + 5 * ease(t, S[4], .45) - 5 * ease(t, S[4] + D[4] * .5, .4)
json.dump(dict(sale=sorted(sum(SALE, [])), first=SALE[1][0], open=OPEN, close=CLOSE, full=S[4], small=S[4] + D[4] * .5), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES)); DF.set(t, ph=1); CF.set(t, ph=2)
    DOOR.rotation_euler = (0, 0, -2.6 * (back(t, OPEN, .6) if t < OPEN + 1 else 1 - ease(t, CLOSE, .7)))
    R_ = rows(t); zt = Z0 - .05 + PZ * R_
    CB.scale = (1, 1, zt - 1.75); CB.location.z = (zt + 1.75) / 2; EDGE.location.z = zt + .02
    CHIP.location.z = 9.22 + hop(t, s3 + .1, .4, .18) + hop(t, s3 + d3 * .55, .4, .22); CHIP.rotation_euler = (0, .06 * math.sin(t * 4), 0)
    for i, b in enumerate(BARS):
        h = .35 + .12 * i % .3 + .26 * sum(ease(t, a, .3) for a in SALE[i] if a < S[4]); b.scale = (1, 1, h); b.location.z = 8.64 + h / 2
    for c in range(4):
        fl = fall(c, t)
        for i, (r, f, fr, dr) in enumerate(CAN[c]):
            x, y, z = CX[c], -.12, Z0 + PZ * (i - fl); sc_ = 1; rot = 0
            sold = i < len(SALE[c]) and t > SALE[c][i]
            if sold:                                      # 売れた缶は出口へ落ちて、しばらくして消える
                u = t - SALE[c][i]; q = cl(u / .3)
                z = Z0 + (.46 - Z0) * q * q + hop(u, .3, .3, .28); y = -.12 - .45 * q; x = CX[c] * (1 - .25 * ease(u, .3, .4)); sc_ = 1.08 * (1 - ease(u, 1.5, .25))
                rot = .25 * math.sin(u * 14) * cl(1 - u)
            k = 1 if sold else ease(zt - z, .35, .5)       # 冷え具合
            if not sold and k > .5: z += hop((t + c * .13 + i * .21) % 2.0, 0, .35, .035)
            if not sold and t > S[5] and k > .5: z += hop(t, S[5] + D[5] * .62 + c * .08, .35, .1)
            if z > 8.5: r.location = HIDE; continue          # 天井裏の缶は描かない
            r.location = (x, y, z); r.scale = (max(sc_, .001),) * 3; r.rotation_euler = (0, rot + (.03 * math.sin(t * 9 + i) if k < .5 else 0), 0)
            fr.scale = (max(.001, back(k, 0, 1)),) * 3; f.set(t, k < .5, c + i * .37)
            dr.location.z = .68 - .3 * ((t * .7 + c * .3 + i * .23) % 1); dr.scale = (.001,) * 3 if k > .5 else (1, .7, 1.5)
    for i, (o, x, u, v) in enumerate(SNOW):
        h = (u - t * v) % 1; o.location = (x + .12 * math.sin(t * 2 + i), -.62, Z0 + (zt - Z0) * h)
    # 電気くん：全部冷やすと大量、下だけなら少し
    full = S[4] - .1 < t < S[4] + D[4] * .5; calm = S[4] + D[4] * .5 <= t < S[5] - .2; focus = S[5] - .2 <= t < S[6]
    for i, b in enumerate(BOLT):
        q = 1 if i % 2 else -1; b.scale = (.9,) * 3; b.rotation_euler = (0, .15 * math.sin(t * 9 + i), 0)
        bx, by = (2.72, -1.35) if q > 0 else (-1.95, -4.3)      # 左は開いた扉の手前
        if full: b.location = (bx, by, 1 + 9 * ((i / 16 + (t - S[4]) * .55) % 1)); b.scale = (.9 * ease(t, S[4] - .1, .2),) * 3
        elif calm and i < 4: b.location = (bx, by, 1.6 + 1.6 * ((i / 4 + (t - S[4]) * .55) % 1))
        elif focus and i < 10:
            e = ease(t, S[5] + D[5] * .45 + (i % 5) * .07, .5); a = (q * 2.2, -1.3, 5.6 + (i // 2) * .35 + .06 * math.sin(t * 8 + i)); g = (q * (.5 + (i // 2) * .36), -.9, Z0 + .5 + (i // 2 % 2) * .9)
            b.location = mix(a, g, e); b.scale = (.8 * (1 - ease(e, .75, .25)) + .001,) * 3
        else: b.location = HIDE

run(update, dict(zone=(0, -.6, Z0 + PZ * ROWS), warm=(0, -.6, 5.6), out=(-.4, -.6, 1.2), next=(CX[1], -.5, Z0 + PZ * 1.9), chip=(-1.05, -1, 9.9), low=(0, -.6, Z0 + .5)))
