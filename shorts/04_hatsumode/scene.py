"""海の鳥居へ電車がやって来る。方角の円盤 → 線路がのびる → 宣伝 → 参拝客が増える → 切符の裏は『行く理由』"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from umi import *
fuji((-13, 150, -1), 21, 42); torii(name="初詣"); shore(6.5, 44)
WOOD, WOOD2, STEEL = mat("9A6B45", .7), mat("6E4A32", .8), mat("8D8F96", .3, .8)
CREAM, GREEN, NAVY = mat("FFF0D2", .35, coat=.4), mat("1F7A5C", .35, coat=.4), mat("2B2D42", .4, coat=.3); PAPER = mat("FFF7E6", .6, emit=.12); INK = mat("2A1B18", .6); VERM = mat("C8321E", .5)

# 線路
Y0, Y1 = -8.5, 70
SL = [(box((2.0, .3, .12), (0, Y0 + i * .72, .1), WOOD2, bevel=.02), Y0 + i * .72) for i in range(109)]
RAIL = [box((.1, 1, .12), (s * .62, 0, .22), STEEL, bevel=0) for s in (-1, 1)]
# 電車
def car(face):
    r = empty(); box((1.75, 5, 1.1), (0, 2.5, .95), GREEN, r, .16); box((1.75, 5, 1.05), (0, 2.5, 1.9), CREAM, r, .2); box((1.77, 4.9, .08), (0, 2.5, 1.46), GOLD, r, .02)
    box((1.5, 4.7, .22), (0, 2.5, 2.48), NAVY, r, .1); box((1.5, 4.6, .3), (0, 2.5, .38), NAVY, r, .05)
    for y in (.75, 1.9, 3.1, 4.25):
        for s in (-1, 1): box((.04, .8, .6), (s * .87, y, 1.98), glow("FFE3A0", 1.0), r, .06); ball(.17, (s * .86, y, 1.85), mat(random.choice(("3B2A22", "7A4A2B", "4A4A55")), .7), r, (.4, 1, 1.1), 12)
    for y in (.8, 1.9, 3.3, 4.3):
        for s in (-1, 1): cyl(.24, .1, (s * .62, y, .5), STEEL, r, .02, (0, math.pi / 2, 0), 20)
    if face:
        for s in (-1, 1): ball(.13, (s * .6, -.02, .78), glow("FFF3C4", 3), r, (1, .5, 1), 16)
        box((1.4, .16, .2), (0, -.04, .45), STEEL, r, .05); box((.95, .08, .26), (0, .0, 2.3), VERM, r, .04); mincho("初詣", .22, (0, -.05, 2.3), PAPER, r)
        return r, Face(r, 0, -.05, 1.75, 1.25)
    return r, None
TR, TF = car(True); T2, _ = car(False); T2.parent = TR; T2.location = (0, 5.25, 0)

# 方角の円盤
CX, CY = -60, -10; DISC = empty((CX, CY, 0)); cyl(3.3, .3, (0, 0, .1), mat("7C7873", .8), DISC, .06, v=80); cyl(3.0, .06, (0, 0, .28), mat("EAD9B5", .7), DISC, .02, v=80)
for i in range(16): a = i * math.pi / 8; box((.05, .3, .02), (2.75 * math.sin(a), 2.75 * math.cos(a), .32), INK, DISC, 0).rotation_euler = (0, 0, -a)
DIR = [math.radians(a) for a in (75, 195, 285, 345)]                    # 縁起のいい方角の例
GATES = [torii((2.15 * math.sin(a), 2.15 * math.cos(a), .3), 2.0, 5, DISC, k=.19, legs=False) for a in DIR]
ARW = empty((0, 0, .36), DISC); prism([(-.14, -1.0), (.14, -1.0), (.14, .75), (.4, .75), (0, 1.4), (-.4, .75), (-.14, .75)], .12, (0, 0, .04), VERM, ARW, .03).rotation_euler = (-math.pi / 2, 0, 0)
cyl(.2, .2, (0, 0, .06), GOLD, ARW)
COLS = ("3A6EA5", "D9536F", "E8A33D", "5B8C5A", "8A5FA8", "2EA8A0", "F07A5A", "F2C6D0")
WALK = [person(COLS[i], .95) for i in range(3)]

# 宣伝の看板
def board(rows, w, h, size, loc):
    r = empty(loc); box((w, .12, h), (0, 0, 0), WOOD, r, .04); box((w - .16, .06, h - .16), (0, -.06, 0), PAPER, r, .02); cyl(.07, 3, (0, .08, -1.4 - h / 2 + .1), WOOD2, r)
    for i, (s, m) in enumerate(rows): mincho(s, size, (0, -.11, (len(rows) - 1) / 2 * size * 1.15 - i * size * 1.15), m, r)
    return r
BD = [(board([("お正月は", INK), ("お参りへ", VERM)], 1.75, 1.2, .38, (-1.75, -5.2, 0)), 2.05), (board([("電車で", VERM), ("すぐ!", INK)], 1.55, 1.2, .42, (1.8, -5.2, 0)), 2.15), (board([("初詣", VERM)], 2.3, 1.1, .85, (0, -1.2, 0)), 3.95)]
# 参道と参拝客
PIER = empty(); [box((1.15, .82, .14), (s * 1.75, -8 + j * .9, .2), WOOD, PIER, .02) for s in (-1, 1) for j in range(17)]
CR = []
for j in range(13):
    for s in (-1, 1):
        for q in (0, 1): CR.append((person(random.choice(COLS), .95, random.choice(("3B2A22", "6B4423", "222226", "B9B2AA"))), s * (1.45 + .58 * q), -7.6 + j * .98 + random.uniform(-.15, .15), random.random()))
ORD = list(range(len(CR))); random.shuffle(ORD); RANK = {k: i for i, k in enumerate(ORD)}
# 切符
TK = empty(); box((3.3, .12, 1.95), (0, 0, 0), mat("F6B8A6", .6, emit=.1), TK, .05)
for s in (-1, 1):
    for m, dy in ((PAPER, .062),): box((3.05, .03, 1.7), (0, s * dy, 0), m if s < 0 else mat("FFE08A", .5, emit=.2), TK, .02)
mincho("きっぷ", .8, (0, -.1, .1), INK, TK); mincho("お正月号", .24, (0, -.1, -.58), VERM, TK); b = mincho("行く理由", .72, (0, .1, 0), VERM, TK, (math.pi / 2, 0, math.pi))

C0 = ((1.75, 0, 4.0), (1.75, -19.5, 2.7)); CC = ((CX, CY - .1, .5), (CX, CY - 8.6, 10.2)); C2 = ((.5, -1.5, 2.5), (3.6, -18.5, 5.2)); C3 = ((0, -3, 2.3), (0, -17, 2.6))
C4 = ((0, -1.6, 1.5), (3.6, -17.5, 9.2)); C4B = ((0, -1.0, 1.5), (2.2, -20, 10.2)); C5 = ((0, -8, 2.35), (0, -18.2, 2.7))
HOME = S[6] + D[6] * .52
MOVES = [(S[0] + D[0] * .5, 2.2, ((1.4, 0, 3.6), (1.4, -17, 2.6))), (S[1] - .16, .001, CC), (S[2] - .16, .001, C2), (S[3] - .15, .8, C3), (S[4] - .1, .9, C4), (S[4] + 1.2, 2.5, C4B), (S[5] - .1, .9, C5), (S[6] - .1, .9, C4), (HOME, 1.2, C0)]
TURN = [S[1] + D[1] * k for k in (.30, .52, .74)]; YEAR = [S[4] + D[4] * k for k in (0, .33, .62)]; FLIP = S[5] + D[5] * .55; BT = [S[3] + D[3] * k for k in (.05, .3, .55)]
STOP = -3.4; ARR = S[2] + 1.0
json.dump(dict(turn=TURN, year=YEAR, flip=FLIP, bt=BT, arr=ARR, home=HOME), open(f"{W}/events.json", "w"))

def update(t):
    drift(t); look(*cams(t, C0, MOVES)); cd.lens = 50
    # 線路：明治になると奥から鳥居までのびてくる
    fr = Y0 if t < S[2] - .16 else Y1 - (Y1 - Y0) * ease(t, S[2] - .1, 1.6)
    for o, y in SL: o.location.z = .1 if y >= fr else -9
    for o in RAIL: o.location.y = (fr + Y1) / 2; o.scale.y = max(.01, Y1 - fr)
    # 電車
    if t < S[2] - .16: y = 15 + (STOP - 15) * ease(t, -.5, 3.2)
    elif t < HOME: y = 58 + (STOP - 58) * (1 - (1 - cl((t - ARR) / 2.6)) ** 2.2)
    else: y = STOP + (15 + (STOP - 15) * ease(0, -.5, 3.2) - STOP) * ease(t, HOME + .3, END - HOME - .35)
    moving = t < 2.6 or ARR < t < ARR + 2.4 or t > HOME + .3
    TR.location = (0, y, .02 + (.03 * math.sin(t * 40) if moving else 0) + sum(hop(t, b + .05, .4, .3) for b in BT) + hop(t, FLIP + .3, .45, .35) + hop(t, S[6] + .3) + hop(t, S[6] + .9))
    TR.rotation_euler = (0, .012 * math.sin(t * 13) if moving else 0, 0); TF.set(t)
    # 方角の円盤
    a = DIR[0]
    for q, d in zip(TURN, DIR[1:]): a += ((d - DIR[DIR.index(d) - 1]) % (2 * math.pi)) * back(t, q, .45)
    ARW.rotation_euler = (0, 0, -a)
    for i, g in enumerate(GATES): on = abs(math.sin((a - DIR[i]) / 2)) < .12; g.scale = (.19 * (1.35 if on else 1),) * 3
    for i, (r, b, f) in enumerate(WALK):
        lag = a if t > TURN[0] + .5 else DIR[0]; k = -1
        for n, q in enumerate(TURN): k = n if t >= q else k
        a0 = DIR[k + 1 - (k >= 0)]; u = ease(t, TURN[k] + .2 + i * .07, .5) if k >= 0 else 1; a1 = DIR[k + 1]; p = lambda z, o: (CX + (1.35 - .1 * (o == 1)) * math.sin(z + (o - 1) * .42), CY + (1.35 - .1 * (o == 1)) * math.cos(z + (o - 1) * .42))
        A_, B_ = p(a0, i), p(a1, i); q = mix(A_, B_, u); r.location = (*q, .32 + abs(math.sin(u * math.pi * 2)) * .3 * (u < 1)); r.rotation_euler = (-.25, 0, 0); f.set(t, ph=i)
    # 看板
    for (o, z), q in zip(BD, BT): o.location.z = -3 + (z + 3) * (back(t, q, .4) - ease(t, S[4] - .2, .4)); o.rotation_euler = (0, .05 * math.sin(t * 5 + z), 0)
    # 参拝客
    up = ease(t, S[4] - .3, .4) - ease(t, END - .8, .5); PIER.location.z = -1 + up; n = 0
    for q, c in zip(YEAR, (7, 20, 52)): n = c if t >= q else n
    for i, ((r, b, f), x, y_, ph) in enumerate(CR):
        k = RANK[i]; st = YEAR[0] if k < 7 else YEAR[1] if k < 20 else YEAR[2]; g = back(t, st + ph * .4, .3) if t > st + ph * .4 else 0
        if g <= 0 or up <= 0.02: r.location = HIDE; continue
        r.location = (x, y_, .27 - 1 + up); r.scale = (.95 * g,) * 3; b.location.z = .22 * abs(math.sin(t * 7 + ph * 6)); f.set(t, ph=ph * 3)
    # 切符
    g = back(t, S[5] + .1, .45) * (1 - ease(t, S[6] - .1, .4)) if t > S[5] + .1 else 0
    TK.location = (0, -8, 2.55 + .06 * math.sin(t * 3)) if g > .01 else HIDE; TK.scale = (max(g, .01),) * 3; TK.rotation_euler = (0, .03 * math.sin(t * 2.4), math.pi * back(t, FLIP, .6))
run(update, dict(train=(0, -3.4, 2.9)))
