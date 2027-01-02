"""鍵盤をたたくと笑い声が出る、南京錠つきの箱"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from person import *
BOXC, BOXD, GOLD, WOOD = mat("FF6B5E", .35, coat=.4), mat("B93A3F", .5), mat("FFC23A", .25, .8), mat("9A5B33", .5)
STEEL, CREAM, INK = mat("D5DAE2", .25, .9), mat("FFF4DC", .4), mat("2A2230", .4)
BT = END / 64
box((60, .3, 40), (0, 4.6, 10), mat("2FB3A6", .9), bevel=0); box((60, 30, .3), (0, 0, -.15), mat("F0C987", .7), bevel=0)
for i in range(-9, 10): box((.9, .05, 40), (i * 1.8, 4.43, 10), mat("3CC2B4", .9), bevel=0)
# 机
TZ = 1.25
box((5.2, 2.9, .22), (0, 0, TZ - .11), WOOD, bevel=.06)
for x in (-2.3, 2.3):
    for y in (-1.15, 1.15): box((.24, .24, TZ - .2), (x, y, (TZ - .2) / 2), WOOD)
# 笑い声の箱（ふたが口みたいに開く）
BX = empty((0, .15, TZ)); BH = 1.75
box((3.3, .14, BH), (0, -.88, BH / 2), BOXC, BX, .06); box((3.3, .14, BH), (0, .88, BH / 2), BOXC, BX, .06); box((3.3, 1.8, .14), (0, 0, .07), BOXC, BX)
for x in (-1.6, 1.6): box((.14, 1.8, BH), (x, 0, BH / 2), BOXC, BX, .06)
box((3.0, 1.6, .05), (0, 0, .9), INK, BX)
for x in (-1.58, 1.58):
    for z in (.14, BH - .1): box((.3, .2, .3), (x, -.9, z), GOLD, BX, .05)
LID = empty((0, .92, BH), BX); box((3.46, 1.98, .3), (0, -.92, .17), BOXD, LID, .1); box((3.2, .1, .1), (0, -1.9, .1), GOLD, LID, .03)
BF = Face(BX, 0, -.97, 1.28, 2.0); BM = ball(.26, (0, -.96, .98), MOUTH, BX, (1.3, .3, .8)); BT2 = ball(.12, (0, -1.03, .87), PINK, BX, (1.3, .3, .6))
# 鍵盤
box((3.1, .85, .26), (0, -1.42, .16), BOXD, BX, .06); KEYS = []
KC = [mat(c, .3, coat=.5) for c in ("FFFFFF", "FFE08A", "FFFFFF", "A8E6CF", "FFFFFF", "FFB3C1", "FFFFFF", "A9D6FF")]
for i in range(8):
    e = empty(((i - 3.5) * .365, -1.44, .34), BX); KEYS.append(e); box((.33, .74, .16), (0, 0, 0), KC[i], e, .04)
# 南京錠
LOCK = empty(HIDE); box((.72, .3, .6), (0, 0, 0), GOLD, LOCK, .1); LF = Face(LOCK, 0, -.18, .05, .72, cheeks=False)
SHK = line([(.23 * math.cos(a * math.pi / 12), 0, .3 + .16 * (a % 12 > 0) + .26 * math.sin(a * math.pi / 12)) for a in range(13)], .055, STEEL, LOCK)
# 笑う顔たち
HEADS = []
for i, (c, h) in enumerate((("FFCF9E", "5B3A29"), ("E8B07A", "2B2320"), ("FFD9B8", "E3B55B"), ("FFCF9E", "B5651D"), ("F1C08D", "8C8C94"))):
    r = empty(HIDE); ball(.36, (0, 0, 0), mat(c, .5), r); ball(.38, (0, .06, .09), mat(h, .6), r, (1, .97, .92)); f = Face(r, 0, -.33, -.02, .8)
    m = ball(.11, (0, -.33, -.14), MOUTH, r, (1.2, .35, 1)); f.m[0].hide_render = f.m[1].hide_render = True
    sp = line([(.11 * math.cos(a * .8), .11 * math.sin(a * .8), -.3 - a * .035) for a in range(40)], .03, STEEL, r); HEADS.append((r, f, m))
# 昔のテレビ
def tv(c):
    r = empty(HIDE); box((1.75, .9, 1.4), (0, 0, .78), mat(c, .45, coat=.3), r, .14); box((1.28, .08, 1.02), (-.14, -.45, .8), INK, r, .12)
    box((1.16, .08, .9), (-.14, -.48, .8), mat("CDEFF7", .3, emit=.5), r, .12); f = Face(r, -.14, -.55, .92, 1.15); m = ball(.14, (-.14, -.54, .72), MOUTH, r, (1.2, .3, .9))
    for z in (1.1, .8): cyl(.08, .08, (.68, -.48, z), GOLD, r, rot=(math.pi / 2, 0, 0), v=16)
    for q in (-1, 1): line([(0, 0, 1.45), (q * .42, 0, 2.05)], .025, STEEL, r); ball(.055, (q * .42, 0, 2.05), GOLD, r, seg=10)
    for q in (-.6, .6): cyl(.07, .14, (q, 0, .05), WOOD, r, v=12)
    return r, f, m
TVS = [tv(c) for c in ("B5713F", "3A86FF", "FFB400", "8338EC", "2EC4B6", "FF5A7A", "7BC950")]
TP = [(0, 3.5, 5.0), (-1.95, 3.5, 5.0), (1.95, 3.5, 5.0), (-1.95, 3.5, 7.3), (0, 3.5, 7.3), (1.95, 3.5, 7.3), (0, 3.5, 9.6)]
for z in (5.0, 7.3, 9.6): box((6.4, 1.3, .14), (0, 3.6, z - .08), WOOD)
# 人
def phones(p):
    line([(.53 * math.cos(a * math.pi / 12), .02, .08 + .56 * math.sin(a * math.pi / 12)) for a in range(13)], .05, INK, p.h)
    for q in (-1, 1): ball(.17, (q * .5, 0, .02), mat("E5383B", .4), p.h, (.6, 1, 1.1), 16)
DG = Person("3F5B8C", hair="6B4A2F", glasses=True, legs=True); phones(DG)
FAM = [Person(c, hair=h, legs=True) for c, h in (("FF8FAB", "B5651D"), ("7BC950", "6B4A2F"))]
# スベった舞台（x=40）
X0 = 40; box((30, .3, 30), (X0, 5, 8), mat("4B2E83", .9), bevel=0); box((30, 30, .3), (X0, 0, -.16), mat("33235C", .8), bevel=0)
for i in range(-9, 10): cyl(.42, 12, (X0 + i * .72, 4.5, 6), mat("7B3FC4", .6), bevel=0, v=20)
box((7.2, 2.8, 1.2), (X0, 2.2, .6), WOOD, bevel=.08); cyl(1.35, .04, (X0, 1.9, 1.22), mat("FFF3B0", .4, emit=.9))
COM = Person("FFB400", hair="2B2320", legs=True); bow = [ball(.11, (q * .11, -.44, 1.0), mat("E5383B", .4), COM.b, (1.2, .5, .9), 14) for q in (-1, 1)]
cyl(.035, 1.5, (X0 + .75, 1.2, 1.95), STEEL); ball(.14, (X0 + .75, 1.2, 2.78), INK); cyl(.3, .07, (X0 + .75, 1.2, 1.23), INK)
SW = [ball(.07, HIDE, mat("5BC8FF", .1, emit=.3, coat=1), None, (1, 1, 1.4), 12) for _ in range(2)]
ROWS = [Person(c, hair=h) for c, h in (("3A86FF", "5B3A29"), ("2EC4B6", "E3B55B"), ("FF8FAB", "2B2320"), ("7BC950", "8C8C94"), ("FF9F1C", "B5651D"))]
def coin(r=.2):
    e = empty(HIDE); cyl(r, r * .3, (0, 0, 0), GOLD, e, rot=(math.pi / 2, 0, 0), bevel=.03); text("¥", r * 1.3, (0, -r * .17, 0), mat("A86A00", .5), e); return e
COIN = [coin() for _ in range(22)]; random.seed(8); CX = [(random.uniform(-2.5, 2.5), random.uniform(-1.7, -.9), random.random()) for _ in COIN]

area((-4, -8, 11), (0, 0, 3), 4, 1150, (1, .95, .86)); area((6, -8, 6), (0, 0, 3), 5, 480, (.86, .93, 1)); area((0, -3, 13), (0, 3, 7), 5, 420, (1, .9, .75))
area((X0 - 3, -7, 11), (X0, 1, 2), 4, 900, (.9, .88, 1)); area((X0, -1, 9), (X0, 2, 2), 1.5, 420, (1, .93, .75))
C0 = ((0, 0, 2.75), (0, -9.4, 3.9)); CD = ((-.5, 0, 2.3), (-.9, -12.6, 3.9)); CST = ((X0, 1.2, 2.1), (X0, -12.6, 4.4)); CK = ((0, -.3, 3.0), (0, -8.6, 4.9))
CLK = ((0, 0, 2.3), (0, -10.6, 3.2)); CT = ((0, 2.5, 4.5), (0, -15.6, 5.1)); CE = ((0, 0, 3.9), (0, -12.8, 4.6))
HOME = S[6] + D[6] * .74; DROP = S[4] + .25; PEEK = S[4] + D[4] * .60; TV0 = S[5] + .3; TOP = S[6] + D[6] * .50
MOVES = [(S[1] - .15, .7, CD), (S[2] - .2, .01, CST), (S[3] - .2, .01, CK), (S[4] - .15, .6, CLK), (S[5] - .15, .9, CT), (S[6] - .1, .7, CE), (HOME + .5, .7, C0)]
# 鍵盤を押す時刻と、どの顔が笑うか
K0 = math.ceil((S[3] + D[3] * .46) / BT) * BT; PR = [(K0 + k * BT, (0, 2, 4, 1, 3, 0, 4, 2)[k % 8], (1, 4, 6, 2, 5, 0, 7, 3)[k % 8]) for k in range(int((S[4] - .25 - K0) / BT))]
LAUGHS = [(-1, 2.35), (S[1] - .75, .55), (TOP, 1.0), (S[6] + D[6] - .05, END)]
json.dump(dict(bt=BT, press=PR, home=HOME, drop=DROP, peek=PEEK, tv0=TV0, top=TOP, laughs=LAUGHS), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES))
    lau = any(a <= t < a + d for a, d in LAUGHS); op3 = ease(t, S[3] - .1, .4) * (1 - ease(t, S[4] - .25, .25))
    fl = abs(math.sin(math.pi * t / .17)) if lau else 0
    LID.rotation_euler = (-(.30 * fl * (not TOP <= t < S[6] + D[6] - .1) + 1.75 * op3), 0, 0)
    BX.location = (0, .15, TZ + .10 * fl + hop(t, DROP + .33, .25, .12)); BX.rotation_euler = (0, .03 * math.sin(t * 18) * (1 if lau else 0), 0)
    BF.set(t); BF.m[1].hide_render = True; BF.m[0].hide_render = lau
    for o in (BM, BT2): o.hide_render = not lau
    BM.scale = (1.3, .3, .55 + .5 * fl)
    if lau:
        for e in BF.eyes: e.scale = (1.15, .5, .3)
    for i, k in enumerate(KEYS):
        d = sum(math.sin(math.pi * cl((t - a + .04) / .26)) for a, _, j in PR if j == i)
        if lau: d = max(d, .8 * abs(math.sin(math.pi * t / .34 + i * 1.1)) ** 4)
        k.location.z = .34 - .1 * d
    for i, (r, f, m) in enumerate(HEADS):
        last = max([a for a, h, _ in PR if h == i and t >= a - .03] or [-9]); u = t - last
        e = back(t, last, .22) * (1 - ease(t, last + BT * 2.1, .25)) if u < 3 else 0
        e *= op3; r.location = ((i - 2) * .62, .1 + .15 * (i % 2), TZ + 1.1 + 1.55 * e + (.25 if i % 2 else 0) * e) if op3 > .05 else HIDE
        f.set(t, False, i); f.m[0].hide_render = f.m[1].hide_render = True; r.rotation_euler = (0, .25 * math.sin(t * 16 + i) * e, 0); m.scale = (1.2, .35, .7 + .5 * abs(math.sin(t * 17)))
        for q in f.eyes: q.scale = (1.15, .5, .3)
    # 南京錠：上から落ちて、カチャッ
    e = cl((t - DROP) / .33); z = 5.6 * (1 - e * e); on = DROP <= t and t < HOME + .9 and not S[5] + .9 < t < S[5] + .0
    LOCK.location = (1.02, -1.02, TZ + BH - .02 + z + (BX.location.z - TZ)) if on else HIDE; LOCK.rotation_euler = (0, .35 * math.exp(-max(0, t - DROP - .33) * 4) * math.sin(t * 22), 0); LF.set(t, ph=1)
    k = 1 - ease(t, HOME + .45, .35); LOCK.scale = (max(.01, 1.15 * k),) * 3
    # テレビ
    for i, (r, f, m) in enumerate(TVS):
        a = TV0 + i * .28; on = i == 0 or a < t < HOME + .75; e = 1 if i == 0 else back(t, a, .35) * (1 - ease(t, HOME + .35, .35))
        g = lau or (t > a and (t < S[6] or TOP < t < HOME + .4)); r.location = (TP[i][0], TP[i][1], TP[i][2] + (.13 * abs(math.sin(t * 11 + i)) if g else 0)) if on else HIDE; r.scale = (max(.01, e),) * 3
        r.rotation_euler = (0, .05 * math.sin(t * 12 + i) if g else 0, 0); f.set(t, ph=i); m.hide_render = not g; f.m[0].hide_render = g; m.scale = (1.2, .3, .6 + .5 * abs(math.sin(t * 17 + i)))
        if g:
            for q in f.eyes: q.scale = (1.15, .5, .3)
    # ダグラスさん
    if S[1] - .2 < t < S[2] - .2:
        p = keyed(t, [(S[1] - .1, (-5.2, -1.7, 0)), (S[1] + .75, (-1.75, -2.1, 0))]); w = 1 if t < S[1] + .75 else 0; DG.at(p, 0, 1.35)
        DG.set(t, "smile", 1, [(-.5, -.3, .62), (.5, -.35, 1.25 + .1 * math.sin(t * 9))] if not w else None, .1 * abs(math.sin(t * 11)) * w + hop(t, S[1] + D[1] * .62), .06 * math.sin(t * 11) * w, 0, w)
    elif S[2] - .2 <= t < S[3] - .2: DG.at((X0 - 1.75, -3.3, 0), .6, 1.15); DG.set(t, "sad", 1, [(-.3, -.5, 1.35), (.3, -.5, 1.35)], 0, .05 * math.sin(t * 3), .25 * math.sin(t * 2.2))
    elif PEEK - 1.2 < t < S[5] + .5: DG.at((-1.75, -2.2, 0), .3, 1.2); DG.set(t, "smile", 1, [(-.5, -.3, .62), (.06, -.62, 1.32)], hop(t, PEEK, .35, .2), .04 * math.sin(t * 4))
    elif S[6] - .15 < t < HOME + 1.0:
        u = ease(t, HOME + .4, .5); DG.at((0 - 5.5 * u, .1, TZ + BH + .3 + BX.location.z - TZ + 1.5 * math.sin(math.pi * u)), 0, 1.25)
        g = t > TOP; DG.set(t, "laugh" if g else "smile", 1, [(-.62, -.2, 1.5 + .12 * math.sin(t * 13)), (.62, -.2, 1.5 - .12 * math.sin(t * 13))] if g else None, .12 * abs(math.sin(t * 12)) * g, .08 * math.sin(t * 9) * g)
    else: DG.at(HIDE)
    for i, p in enumerate(FAM):
        a = PEEK + .2 + i * .25; e = back(t, a, .35) * (1 - ease(t, S[5] - .1, .3)) if t > a else 0
        p.at(((1.3, 2.05)[i], -2.2 + .3 * i, 0) if e > .02 else HIDE, -.25, (.95, .8)[i] * max(e, .02)); p.set(t, "smile", i * 2, [(-.06, -.6, 1.3), (.5, -.25, .62)], hop(t, a + .5, .3, .15))
    # スベった舞台
    st = S[2] - .3 < t < S[3]
    COM.at((X0, 1.7, 1.24) if st else HIDE, 0, 1.15); joke = S[2] + D[2] * .28
    COM.set(t, "laugh" if t < joke else "flat", 0, [(-.62, -.2, 1.2), (.62, -.2, 1.2)] if t < joke else None, hop(t, S[2] + .2, .5, .35), .03 * math.sin(t * 30) if t > joke else 0, 0 if t < joke else .5 * math.sin(t * 2.5))
    for k, o in enumerate(SW): u = (t * .9 + k * .5) % 1; o.location = (X0 + (.42 if k else -.42), 1.15, 3.25 - .75 * u) if st and t > joke else HIDE
    for k, p in enumerate(ROWS):
        x, y = ((-1.5, -1.0), (0, -1.15), (1.5, -1.0), (.75, -2.6), (2.25, -2.6))[k]; p.at((X0 + x, y, 0) if st else HIDE, math.pi + (.5 * math.sin(k * 2 + .6)) * ease(t, joke + .4, .5) * 2.2, 1.1); p.set(t, "flat", k)
    for (x, y, h), c in zip(CX, COIN):
        u = (t - TOP - h * 1.0) / .7; rest = TZ + .2 if abs(x) > 1.7 else TZ + .55
        c.location = (x * 1.0, y - .2, max(rest, 9 - 8 * u * u)) if 0 < u and t < HOME + .8 else HIDE; c.rotation_euler = (0, 0, t * 8 + h * 9) if u < 1 else (1.2, 0, h)
        c.scale = (max(.01, 1 - ease(t, HOME + .45, .3)),) * 3

run(update, dict(box=(0, -1, 4.0), dg=(-1.75, -2.1, 2.9), com=(X0, 1.7, 3.6), lock=(1.02, -1, 3.0), fam=(-1.75, -2.2, 2.7), tv=(0, 3.5, 6.7)))
