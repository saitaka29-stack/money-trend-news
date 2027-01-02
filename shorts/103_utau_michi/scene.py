"""歌う道路。車はその場で走り、道路のほうが流れる。溝のかたまり1つが音符1つ（高い音ほど、溝の間がせまい）"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "../common")]
from kit import *
from song import MEL, E8

ASP, GRASS, SOIL, DARK = mat("565C72", .75), mat("7ED957", .8), mat("B9794A", .85), mat("20222E", .8)
LINE, RED, BLK, STEEL = mat("FFFFFF", .5, emit=.25), mat("FF4B4B", .25, coat=.8), mat("23242C", .6), mat("D5DAE3", .3, .6)
PAL = {72: "FF4D6D", 74: "FF9F1C", 76: "FFD60A", 79: "2EE59D", 81: "2EC4FF", 84: "B66DFF"}
COL = {k: mat(c, .4, emit=.9) for k, c in PAL.items()}
SKY = mat("8FD8FF", .9, emit=.25)
V, YF, Y0 = 5.0, .35, -3.0; L = V * E8 * len(MEL)

# ---------- A：歌う道路 ----------
box((140, .2, 160), (20, 46, 0), SKY, bevel=0)
box((6.8, 36, .3), (0, 15, -.16), GRASS, bevel=.1); box((6.8, 36, 2.1), (0, 15.02, -1.3), SOIL, bevel=.25)
box((3.5, 36, .32), (0, 14.99, -.15), ASP, bevel=.05); box((3.5, .3, 2.0), (0, -2.93, -1.05), ASP, bevel=.14)
for x in (-1.6, 1.6): box((.09, 35.9, .02), (x, 15, .02), LINE, bevel=0)
for x, y, r, c in ((-9, 40, 7, "6CCB5F"), (8, 41, 7.5, "5DBB63"), (0, 43, 5.5, "8ADB7A")): ball(r, (x, y, -3), mat(c, .9), scale=(1.3, .5, 1), seg=40)
for x, y, k in ((-3.6, 38, 1), (3.4, 38, 1.3)):
    for dx, r in ((-1.2, .8), (0, 1.25), (1.3, .9)): ball(r * k, (x + dx * k, y, 11 + k), mat("FFFFFF", .9, emit=.4), scale=(1, .5, .8))
ROAD = Face(None, 0, -3.09, -.72, 2.3)
MOUTH = ball(.3, (0, -3.05, -1.3), mat("7A1230", .6)); TONG = ball(.17, (0, -3.18, -1.42), mat("FF6B81", .6), scale=(1, .5, .6))
TREES = []
for i in range(14):
    e = empty(); s = 1 if i % 2 else -1; TREES.append((e, s * 2.75, i * 36 / 14))
    cyl(.09, .5, (0, 0, .25), SOIL, e, v=12); ball(.42, (0, 0, .85), mat("3FAE4E", .8), e, (1, 1, 1.15), 16); ball(.28, (0, 0, 1.3), mat("58C463", .8), e, seg=16)
GRV = []
for i, m in enumerate(MEL):
    if m is None: continue
    sp = .30 * 2 ** ((72 - m) / 12); n = int(.98 / sp) + 1; e = empty(); dk = []; lt = []
    for k in range(n):
        y = (k - (n - 1) / 2) * sp
        dk.append(box((2.9, sp * .5, .02), (0, y, .012), DARK, e, 0)); lt.append(box((2.9, sp * .55, .05), (0, y, .02), COL[m], e, 0))
    for g in (dk, lt):
        bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in g]
        bpy.context.view_layer.objects.active = g[0]; bpy.ops.object.join()
    GRV.append((i, m, e, dk[0], lt[0]))

CAR = empty(); CB = empty((0, 0, 0), CAR)
box((1.75, 2.7, .62), (0, 0, .62), RED, CB, .2); box((1.45, 1.55, .7), (0, .25, 1.18), RED, CB, .22)
box((1.25, .1, .42), (0, -.53, 1.2), mat("BDEBFF", .1, coat=1, emit=.3), CB, .08); CF = Face(CB, 0, -1.38, .74, 1.25)
for x in (-.55, .55): cyl(.03, .5, (x * .2, .9, 1.7), BLK, CB, v=10) if x > 0 else None
ball(.1, (.11, .9, 1.98), COL[76], CB, seg=14)
WHL = []
for x in (-.82, .82):
    for y in (-.85, .85):
        w = empty((x, y, .34), CAR); cyl(.36, .3, (0, 0, 0), BLK, w, .07, (0, math.pi / 2, 0)); cyl(.17, .33, (0, 0, 0), STEEL, w, .02, (0, math.pi / 2, 0))
        box((.34, .1, .3), (0, 0, 0), STEEL, w, .01); WHL.append(w)

def note(m, double):
    r = empty(); c = COL[m]
    for q in ((-.2, .2) if double else (0,)):
        b = ball(.17, (q, 0, 0), c, r, (1.25, .7, .9), 16); b.rotation_euler = (0, -.4, 0); box((.07, .09, .68), (q + .17, 0, .34), c, r, .02)
    if double: box((.47, .1, .15), (.17, 0, .66), c, r, .03)
    else: box((.24, .09, .1), (.28, 0, .6), c, r, .03).rotation_euler = (0, .6, 0)
    return r
NOTES = {m: [note(m, j % 2) for j in range(4)] for m in PAL}
HITS = [(c * len(MEL) + i, m) for c in range(-1, 5) for i, m in enumerate(MEL) if m is not None]

def person(shirt, helmet=None, hair="5B3A29"):
    r = empty(); b = empty((0, 0, 0), r); sk = mat("FFCF9E", .5)
    ball(.42, (0, 0, .5), mat(shirt, .5), b, (1, .85, 1.1)); ball(.4, (0, 0, 1.17), sk, b)
    if helmet: ball(.44, (0, .02, 1.32), mat(helmet, .3, coat=.6), b, (1, 1, .8)); cyl(.5, .06, (0, -.08, 1.3), mat(helmet, .3, coat=.6), b)
    else: ball(.42, (0, .07, 1.27), mat(hair, .6), b, (1, .95, .9))
    arm = [ball(.13, (q * .46, -.1, .62), sk, b, seg=14) for q in (-1, 1)]
    for q in (-1, 1): ball(.14, (q * .18, -.05, .08), BLK, r, (1, 1.4, .7), 14)
    return r, b, Face(b, 0, -.37, 1.1, .85), arm
BOSS = person("FF8A1F", "FFD60A"); BULB = empty()
BON = ball(.3, (0, 0, 0), mat("FFE66D", .3, emit=2.2), BULB); BOF = ball(.3, (0, 0, 0), mat("B9C2CF", .2, coat=1), BULB); cyl(.14, .2, (0, 0, -.33), STEEL, BULB)
FANS = []
for i in range(10):
    p = person(("FF4D6D", "3A86FF", "FFB400", "8338EC", "2EC4B6")[i % 5], hair=("5B3A29", "2B2B33", "B5651D")[i % 3]); FANS.append((p, (1 if i % 2 else -1) * (2.15 if i % 4 < 2 else 2.95), -2.2 + (i // 2) * 1.35))
CONF = [(box((.16, .03, .1), HIDE, list(COL.values())[i % 6], bevel=0), random.uniform(-3.3, 3.3), random.uniform(-2, 5), random.random(), random.uniform(1.6, 2.6)) for i in range(70)]
def speaker():
    r = empty(); box((.95, .7, 1.6), (0, 0, .8), mat("3B3F58", .5), r, .1)
    for z, k in ((.42, .32), (1.2, .0)):
        if k: cyl(k, .1, (0, -.36, z), STEEL, r, rot=(math.pi / 2, 0, 0)); cyl(k * .6, .14, (0, -.37, z), BLK, r, rot=(math.pi / 2, 0, 0))
    return r, Face(r, 0, -.38, 1.2, 1, ink=WHITE)
SPK = [speaker(), speaker()]

# ---------- B：横から見た断面（上＝せまい溝、下＝広い溝） ----------
BX = 40; LANE = []
for z, pit, c, cm in ((3.9, .38, "2EC4FF", 81), (-.35, 1.14, "FF9F1C", 74)):
    box((9, 2.2, 1.0), (BX, .6, z - .78), ASP, bevel=.06); box((9, 2.2, .5), (BX, .62, z - 1.5), SOIL, bevel=.06)
    teeth = [box((pit * .55, 2.2, .3), (0, .6, z - .15), mat(c, .5, emit=.15), bevel=.03) for _ in range(int(9 / pit) + 1)]
    ty = empty(); rol = empty((0, 0, 0), ty); cyl(.95, .8, (0, 0, 0), BLK, rol, .14, (math.pi / 2, 0, 0), 48); cyl(.66, .84, (0, 0, 0), mat("F4F6FA", .4), ty, .04, (math.pi / 2, 0, 0))
    for k in range(12):
        a = k * math.pi / 6; box((.14, .84, .12), (.93 * math.cos(a), 0, .93 * math.sin(a)), mat("3A3C48", .6), rol, .02).rotation_euler = (0, -a + math.pi / 2, 0)
    LANE.append((z, pit, teeth, ty, rol, Face(ty, 0, -.44, .08, 1.5), [note(cm, 0) for _ in range(7)]))

area((-5, -9, 13), (0, 1, 0), 5, 1500, (1, .95, .86)); area((7, -6, 8), (0, 2, 0), 5, 650, (.86, .93, 1)); area((0, 14, 12), (0, 16, 0), 8, 1500, (1, .97, .9))
area((BX - 4, -9, 10), (BX, 0, 2), 5, 1250, (1, .96, .9)); area((BX + 5, -9, 3), (BX, 0, 1), 5, 500, (.88, .93, 1))

C0 = ((0, 1.3, -.75), (0, -12.2, 7.2)); LOW = ((-.5, .2, .35), (-3.1, -6.0, 2.7)); DEMO = ((BX, 0, 1.55), (BX, -15.0, 3.6))
PRES = ((1.5, -1.2, .55), (.5, -9.8, 3.0)); BOTH = ((.75, -.6, .1), (-.5, -12.8, 4.9)); WIDE = ((0, 1.6, -.9), (0, -13.9, 8.6))
DIG = S[1] + 2.0                                      # 「正体は」
CUT1, CUT2 = S[2] - .12, S[3] - .15
AHA = S[4] + D[4] * .66; MEIBUTSU = S[5] + 1.27; BYE = S[6] + 1.95
LO2 = S[2] + 1.62                                      # 「広いと」
json.dump(dict(tag=S[5] + 2.35, dig=DIG, cut1=CUT1, cut2=CUT2, aha=AHA, mei=MEIBUTSU, bye=BYE, lo=LO2), open(f"{W}/events.json", "w"))

def update(t):
    if CUT1 <= t < CUT2: look(*cams(t, DEMO, [(CUT1, D[2] + .5, ((BX, 0, 1.55), (BX, -14.0, 3.6)))]))
    elif t < CUT1: look(*cams(t, C0, [(DIG - .1, .7, LOW)]))
    else: look(*cams(t, PRES, [(S[4] - .15, .8, BOTH), (S[5] - .2, .6, LOW), (MEIBUTSU - .55, .6, WIDE), (BYE - .2, 1.1, C0)]))
    b = t / E8; ugly = S[5] - .1 < t < MEIBUTSU - .45
    past = [(b - h, m, h) for h, m in HITS if 0 <= b - h]; last, lm, _ = min(past)
    sing = math.exp(-last * .55)
    # 道路と溝
    ROAD.set(t, ugly, 1); op = .35 + .9 * sing
    MOUTH.scale = (1.15, .35, .25 + .75 * op) if not ugly else (.01,) * 3; TONG.scale = (1, .5, .6 * op) if not ugly else (.01,) * 3
    for c in ROAD.m: c.hide_render = not ugly or c is ROAD.m[0]
    for i, m, e, dk, lt in GRV:
        y = (V * (t - i * E8)) % L                     # 前輪が踏んでから進んだ距離
        y = y - L if y > L - (YF - Y0) + .5 else y
        on = y >= -.05 and not ugly
        e.location = (0, YF + y, 0) if y < 32 else HIDE; dk.hide_render = on; lt.hide_render = not on
        u = 1 + 2.5 * math.exp(-max(0, y) * 1.1) if on else 1; lt.scale.z = u
    for e, x, p in TREES:
        y = Y0 + .5 + (p + V * t * 36 / 37.5) % 36
        near = S[1] - .2 < t < CUT1 or CUT2 <= t < S[5] or MEIBUTSU - .5 < t < BYE + .7
        e.location = (x, y, 0) if not (near and y < 6.5) else HIDE
    # 車
    CAR.location = (0, YF + .85, 0); bump = .09 * sing if not ugly else .11 * abs(math.sin(t * 31))
    CB.location.z = bump; CB.rotation_euler = (.03 * math.sin(t * 9), (.05 if ugly else .035) * math.sin(t * (29 if ugly else math.pi / E8 / 2)), 0); CF.set(t, ugly, 2)
    for w in WHL: w.rotation_euler = (-V * t / .36, 0, 0)
    # 音符
    for m, pool in NOTES.items():
        mine = [(a, h) for a, mm, h in past if mm == m and a * E8 < 1.5]
        for j, r in enumerate(pool):
            hit = next(((a, h) for a, h in mine if (h // 2) % 4 == j), None)
            if not hit or ugly or (S[5] + .0 < hit[1] * E8 < MEIBUTSU - .45): r.location = HIDE; continue
            a, h = hit; s = a * E8; q = 1 if (h // 3) % 2 else -1; k = back(s, 0, .22) * (1 - ease(s, 1.15, .35)); big = 1.25
            r.location = (q * (1.0 + 1.1 * s), YF - .3 + .5 * s, .5 + 2.5 * s - .55 * s * s); r.scale = (max(.001, k * big),) * 3; r.rotation_euler = (0, .3 * math.sin(s * 7 + h), 0)
    # スピーカー
    for i, (r, f) in enumerate(SPK):
        q = 1 if i else -1; a = back(t, S[1] - .15 + i * .12, .35); g = ease(t, S[1] + 1.25 + i * .1, .5)
        r.location = (q * (2.45 + 3.5 * g), -1.3, .02 + 2.2 * math.sin(math.pi * g)) if S[1] - .1 < t < DIG + .1 and a > .02 else HIDE
        r.scale = (max(.01, a),) * 3; r.rotation_euler = (0, q * 3 * g, 0); f.set(t, True, i)
    # 社長さん
    r, bd, f, arm = BOSS; a = S[5] - .1; on = CUT2 <= t < a + .1
    r.location = (2.35, -1.6, 0) if on else HIDE; r.scale = (1.3,) * 3
    bd.location.z = hop(t, S[3] + .25, .4, .3) + hop(t, AHA, .45, .5) + hop(t, AHA + .45, .35, .25); bd.rotation_euler = (0, 0, -.55 * ease(t, S[4], .4) * (1 - ease(t, AHA - .2, .2)))
    listen = ease(t, S[4] + .2, .3) * (1 - ease(t, AHA - .1, .15)); up = ease(t, AHA, .15)
    arm[0].location = mix((-.46, -.1, .62), (-.46, -.12, 1.15), max(listen, up)); arm[1].location = mix((.46, -.1, .62), (.5, -.1, 1.2), up); f.set(t, False, 3)
    BULB.location = (2.35, -1.6, 2.95 + .05 * math.sin(t * 5) + hop(t, AHA, .4, .3)) if on and t > S[4] + .3 else HIDE
    BULB.scale = (max(.01, back(t, S[4] + .3, .3)) * (1 + .35 * ease(t, AHA, .15)),) * 3; BON.hide_render = t < AHA; BOF.hide_render = t >= AHA
    # 聞きに来た人たち
    for i, ((r, bd, f, arm), x, y) in enumerate(FANS):
        a = back(t, MEIBUTSU - .5 + i * .05, .35) * (1 - ease(t, BYE + i * .03, .5))
        r.location = (x, y, 0) if MEIBUTSU - .5 < t and a > .02 else HIDE; r.scale = (max(.01, a) * 1.0,) * 3
        bd.location.z = .32 * abs(math.sin(math.pi * (b / 2 + (i % 2) * .5))); r.rotation_euler = (0, 0, .5 * (-1 if x > 0 else 1) * .7)
        for q, o in enumerate(arm): o.location = (.5 * (2 * q - 1), -.12, 1.25 + .12 * math.sin(t * 12 + q * 2)); f.set(t, False, i)
    for o, x, y, p, vv in CONF:
        s = t - MEIBUTSU + .1 - p * .5; z = 5.5 - vv * s
        o.location = (x + .3 * math.sin(s * 4 + p * 9), y, z) if s > 0 and z > .05 and t < END - .4 else HIDE; o.rotation_euler = (s * 7, p * 6 + s * 3, p * 9)
    # 断面のくらべっこ
    for j, (z, pit, teeth, ty, rol, f, ns) in enumerate(LANE):
        act = (t < LO2 - .05) if j == 0 else t >= LO2 - .05
        u = t * 1.55; n = len(teeth)
        for k, o in enumerate(teeth): o.location.x = BX - 4.5 + (k * pit - u) % (n * pit); o.hide_render = abs(o.location.x - BX) > 4.4
        ph = (u / pit) % 1; ty.location = (BX, .1, z + .95 + (.05 + .07 * j) * abs(math.sin(math.pi * u / pit)) * (1 if act else .4)); rol.rotation_euler = (0, u / .95, 0); f.set(t, False, j + 1)
        per = .2 if j == 0 else .5; t0 = S[2] + .1 if j == 0 else LO2
        for k, r in enumerate(ns):
            s = t - t0 - k * per
            if 0 < s < 1.3 and CUT1 <= t < CUT2 and (j or t < S[2] + 2.2):
                q = 1 if k % 2 else -1; r.location = (BX + q * (.95 + .7 * s), -.5, z + 1.0 + 1.25 * s); r.scale = ((1.0 if j == 0 else 2.0) * back(s, 0, .2) * (1 - ease(s, 1.0, .3)) + .001,) * 3
            else: r.location = HIDE

run(update, dict(spk=(0, -1.3, 2.3), groove=(-1.0, -1.2, 0), hi=(BX, 0, 6.3), lo=(BX, 0, 1.9), bulb=(2.35, -1.6, 3.6), car=(0, 1, 2.3)))
