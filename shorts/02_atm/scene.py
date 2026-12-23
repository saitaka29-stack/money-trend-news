"""ATMの中身。正面から見た断面で、お札のキャラが 分ける→確かめる→待つ→金庫→また外へ と巡る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

BODY, BLUE, NAVY = mat("E3E8F1", .3, coat=.4), mat("2F7BF6", .3, coat=.5), mat("22304F", .5)
IN, RAIL, STEEL = mat("33456B", .7), mat("18233D", .5), mat("C9CED6", .25, 1)
ORG, GOLD = mat("FF8A1F", .35, coat=.4), mat("FFBE1A", .22, .85)
G_ON, R_ON, OFF = mat("1FD35F", .4, emit=.9), mat("FF2A2A", .4, emit=.9), mat("55617C", .5)
YN = -.55                                             # お札が動く面

# 背景・本体
box((60, .2, 60), (0, 7, 8), mat("FFC94D", .9), bevel=0)
box((60, 30, .4), (0, 0, -.2), mat("F2A93B", .8), bevel=0)
box((5.2, .3, 9.6), (0, .9, 4.8), BODY, bevel=.1)
box((4.4, .1, 5.9), (0, .7, 3.0), IN)
for x in (-2.4, 2.4): box((.4, 2.4, 9.6), (x, -.2, 4.8), BODY, bevel=.12)
box((5.2, 2.4, .6), (0, -.2, 9.72), BLUE, bevel=.1); box((5.2, 2.4, .2), (0, -.2, .1), BODY); text("ATM", .5, (0, -1.42, 9.72), WHITE)
box((4.5, 1.2, 3.0), (0, .3, 7.95), BODY, bevel=.05)
box((4.5, .35, .75), (0, -1.15, 6.15), BLUE, bevel=.1)          # 投入口の手前カバー（お札は後ろに隠れる）
box((1.7, .1, .12), (0, -1.33, 6.42), NAVY)
box((3.5, .14, 1.75), (0, -.36, 8.35), NAVY, bevel=.08)         # 画面＝ATMの顔
box((3.2, .06, 1.45), (0, -.45, 8.35), mat("8FE3FF", .3, emit=.55), bevel=.05)
ATM = Face(None, 0, -.52, 8.45, 2.3)
BTN = cyl(.27, .22, (1.5, -1.4, 6.15), mat("35C46A", .3, coat=1), rot=(math.pi / 2, 0, 0), bevel=.05)
DOOR = empty((-2.2, -1.12, 0)); box((4.36, .12, 5.6), (2.2, 0, 2.95), BODY, DOOR, .06)
box((2.6, .06, .3), (2.2, -.08, 4.6), BLUE, DOOR); box((2.6, .06, .12), (2.2, -.08, 4.2), BLUE, DOOR)
cyl(.09, .3, (4.05, -.14, 2.9), STEEL, DOOR)

# 通り道
P_IN = [(0, 6.9), (0, 5.35), (-1.35, 5.35), (-1.35, 4.15), (.75, 4.15), (.75, 3.2), (-.55, 3.2), (-.55, 2.6)]
P_BAD = [(.75, 4.15), (1.6, 4.15), (1.6, 2.82)]
P_OUT = [(-.55, 1.0), (-1.75, 1.0), (-1.75, 5.75), (0, 5.75), (0, 6.9)]
def rail(pts, y=.3):
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        box((abs(a[0] - b[0]) + .34, .1, abs(a[1] - b[1]) + .34), ((a[0] + b[0]) / 2, y + i * .012, (a[1] + b[1]) / 2), RAIL, bevel=.05)
rail(P_IN[1:]); rail(P_BAD, .29); rail(P_OUT[:4], .36)
ROLL = []
for x, z in P_IN[1:6] + P_BAD[1:2] + P_OUT[1:3] + [(-.3, 4.15)]:
    e = empty((x, .12, z)); ROLL.append(e); cyl(.2, .22, (0, 0, 0), ORG, e, rot=(math.pi / 2, 0, 0))
    box((.3, .06, .07), (0, -.12, 0), WHITE, e, .01)
# センサー
for z in (3.62, 4.72): box((.95, .9, .22), (.0, -.3, z), STEEL, bevel=.05)
BEAM = box((.07, .5, .9), (0, -.35, 4.17), mat("5BE8FF", .4, emit=3), bevel=.01)
LG, LR, LO = [ball(.17, (0, -.62, 5.0), m) for m in (G_ON, R_ON, OFF)]
# 待機トレイ・はじく箱・金庫
box((1.7, .9, .1), (-.55, -.3, 2.12), GOLD); [box((.1, .9, .42), (x, -.3, 2.28), GOLD) for x in (-1.38, .28)]
box((1.05, .9, .1), (1.6, -.3, 2.36), R_ON if 0 else mat("E5383B", .4)); [box((.1, .9, .7), (x, -.3, 2.66), mat("E5383B", .4)) for x in (1.1, 2.1)]
box((3.0, .1, 1.5), (.2, .55, 1.0), mat("0F172A", .6))
for x in (-1.3, 1.75): box((.18, 1.1, 1.6), (x, -.1, 1.0), STEEL, bevel=.05)
for z in (.25, 1.78): box((3.2, 1.1, .16), (.22, -.1, z), STEEL, bevel=.05)
for i in range(5):
    for j in range(3 + i % 3): cyl(.2, .09, (.35 + i * .27, .2 - (i % 2) * .3, .4 + j * .1), GOLD)
SAFE = empty((1.75, -.72, 1.0)); box((3.05, .14, 1.62), (-1.52, 0, 0), STEEL, SAFE, .06)
WHEEL = empty((-1.52, -.14, 0), SAFE)
cyl(.34, .1, (0, 0, 0), BLUE, WHEEL, rot=(math.pi / 2, 0, 0))
for k in range(3): box((.95, .07, .08), (0, -.05, 0), GOLD, WHEEL, .02).rotation_euler = (0, k * math.pi / 3, 0)

def note(bad):
    r = empty(); c = mat("8E86A8" if bad else "9BE0A5", .55); b = mat("6B6388" if bad else "3FA75B", .5)
    box((1.12, .07, .62), (0, 0, 0), b, r, .05); box((1.0, .05, .5), (0, -.02, 0), c, r, .04)
    f = Face(r, 0, -.07, .06, .92, cheeks=not bad)
    if bad:                                            # あやしいお札はサングラス
        for q in (-1, 1): box((.24, .05, .15), (q * .17, -.13, .07), EYE, r, .03)
        box((.2, .04, .035), (0, -.13, .11), EYE, r, .01)
    return r, f
BAD = 3                                                # 何枚目があやしいお札か
N = [note(i == BAD) for i in range(5)]

area((-4, -8, 12), (0, 0, 4), 4, 1050, (1, .95, .86)); area((6, -9, 5), (0, 0, 4), 5, 520, (.85, .92, 1)); area((0, 3, 14), (0, 0, 6), 5, 400, (1, .85, .6))

C0 = ((0, -.5, 6.9), (0, -9.6, 7.6)); C1 = ((0, -.5, 4.15), (0, -11.4, 4.9)); C2 = ((0, -.5, 1.75), (0, -10.4, 2.6)); WIDE = ((0, -.5, 4.3), (0, -16.8, 5.4))
MOVES = [(S[1] - .5, .8, C1), (S[3] - .1, .8, C2), (S[4] - .1, 1.0, WIDE), (S[6] + D[6] * .5, 1.1, C0)]
SP = 2.2; GATE = length(P_IN[:4]) + 1.35; JUNC = length(P_IN[:5]); L_IN = length(P_IN)
T0 = [S[1] - .1 + k * .85 for k in range(5)]         # お札ごとの出発時刻
PASS = [a + GATE / SP for a in T0]                     # センサー通過時刻
PRESS = S[3] + D[3] * .62                              # 確認ボタン
json.dump(dict(passes=PASS, press=PRESS, go=T0, bad=BAD), open(f"{W}/events.json", "w"))
GOUT = S[4] + D[4] * .42; L_OUT = length(P_OUT); BACK = GOUT + L_OUT / 3.6
TOUR = [(-.55, 1.0)] + P_OUT[1:4] + [(0, 5.35)] + P_IN[2:]                 # 金庫→外→また確認、と回り続ける

def update(t):
    look(*cams(t, C0, MOVES)); ATM.set(t, ph=1)
    o = ease(t, S[1] - .75, .6) * (1 - ease(t, S[6] + D[6] * .45, .8)); DOOR.rotation_euler = (0, 0, -2.55 * o)
    for i, e in enumerate(ROLL): e.rotation_euler = (0, t * 5 * (1 if i % 2 else -1), 0)
    BTN.location.y = -1.4 + .14 * (math.sin(math.pi * cl((t - PRESS) / .3)))
    cur = min(range(5), key=lambda k: abs(t - PASS[k])); near = abs(t - PASS[cur]) < .28
    if S[5] < t < S[6] + D[6] * .5: near = (t * 2) % 1 < .6; cur = 0
    LG.location.z = 5.0 if near and cur != BAD else -50; LR.location.z = 5.0 if near and cur == BAD else -50; LO.location.z = 5.0 if not near else -50
    BEAM.location.x = .32 * math.sin(t * 14) if near else 0
    op = ease(t, S[4] - .1, .5) + (1 - ease(t, PRESS + .75, .45)) if t < S[4] - .1 or 1 else 0
    SAFE.rotation_euler = (0, 0, 1.9 * cl(op)); WHEEL.rotation_euler = (0, 6 * ease(t, PRESS + 1.1, .7) + 6 * ease(t, S[4] - .6, .5), 0)
    good = 0
    for k, (r, f) in enumerate(N):
        s = (t - T0[k]) * SP; bad = k == BAD; y = YN; rot = 0; slot = good
        if not bad: good += 1
        if s <= 0:                                     # 入る前：最初のお札だけ顔を出している
            x, z = 0, 6.9 if k == 0 else 5.6; y = YN if k == 0 else HIDE[2]
            if k == 0: z += .06 * math.sin(t * 7); rot = .07 * math.sin(t * 5)
        elif bad and s > JUNC: x, z = along(P_BAD, s - JUNC); rot = -.5 * cl((s - JUNC - .85) / 1.1)
        else:
            x, z = along(P_IN, s); q = cl((s - L_IN + .6) / .6)
            z += (slot * .1) * q; y -= .13 * slot * q; x += .1 * (slot - 1.5) * q
            if t < PRESS and q >= 1: z += hop(t, PRESS - 1.4 + slot * .1, .3, .12)
            d = ease(t, PRESS + .15 + slot * .06, .4)
            x, z = mix((x, z), (-.35 + slot * .28, .62 + slot * .2), d); y = y + (-.12 - .07 * slot - y) * d
        if t > GOUT:
            if k == 0:
                x, z = along(P_OUT, (t - GOUT) * 3.6); y = YN - .15
                if t > BACK: z += hop(t, BACK, .4, .45) + hop(t, BACK + .45, .4, .3) + .06 * math.sin(t * 7); rot = .07 * math.sin(t * 5) * cl(t - BACK); y = YN
            elif not bad and t > S[5] - .2 + slot * .75:
                u = (t - (S[5] - .2 + slot * .75)) * 3.2
                x, z = along(TOUR, min(u, length(TOUR))); y = YN - .1 * slot
        if k == 0 and t > END - .8: z = 6.9 + .06 * math.sin((t - END) * 7) + (z - 6.9) * (END - t) / .8; rot = .07 * math.sin((t - END) * 5)
        r.location = (x, y, z); r.rotation_euler = (0, rot, 0); f.set(t, bad and s > GATE, k)

run(update, dict(gate=(0, -.6, 5.0), bad=(1.6, -.6, 3.0), tray=(-.55, -.6, 2.4), safe=(.2, -.6, 1), btn=(1.5, -1.4, 6.15), slot=(0, -.6, 6.9)))
