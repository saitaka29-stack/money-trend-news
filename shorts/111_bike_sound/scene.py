"""架空のバイクが自分の「ドドド」を登録しようとする→ライバル9台が待った→取り下げ→でも音で思い出してもらえる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

BLK, CHR, TIRE = mat("2A2D3A", .5), mat("DCE2EA", .18, .85), mat("23242C", .7)
CREAM, GOLD, NAVY = mat("FFF3DC", .35, coat=.4), mat("FFC02E", .25, .7), mat("22304F", .5)
box((80, 80, .3), (0, 10, -.15), mat("FFD36B", .85), bevel=0); box((80, .3, 50), (0, 14, 15), mat("6FC7E8", .9), bevel=0)
for i, (x, z, s) in enumerate(((-4, 9, 1.2), (3.5, 11.5, 1), (1, 14.5, 1.3), (-3, 17, 1))):
    for dx, r in ((-1, .8), (0, 1.15), (1.1, .75)): ball(r * s, (x + dx * s, 13, z), WHITE, None, (1, .4, .8))
for i in range(7): ball(1.6 + i % 3 * .5, (-7 + i * 2.4, 12.5, 0), mat(("7BC950", "5FB548")[i % 2], .8), None, (1.2, .5, 1))

def bike(col, full=True):
    r = empty(); b = empty((0, 0, 0), r); m = mat(col, .25, coat=.9); WH = []
    for y in (-1.3, 1.2):
        w = empty((0, y, .72), b); WH.append(w); torus(.53, .2, (0, 0, 0), TIRE, w, (0, math.pi / 2, 0)); cyl(.2, .26, (0, 0, 0), CHR, w, rot=(0, math.pi / 2, 0))
        for k in range(4 if full else 2): cyl(.035, 1.0, (0, 0, 0), CHR, w, rot=(k * math.pi / (4 if full else 2), 0, 0), v=10)
    ball(.55, (0, -.32, 1.62), m, b, (.72, 1.25, .62), 32); ball(.48, (0, .72, 1.42), BLK, b, (.8, 1.35, .38)); ball(.5, (0, 1.25, 1.2), m, b, (.55, 1.15, .6))
    ball(.44, (0, .1, .72), CHR, b, (.75, 1.1, .8))
    for a in (-.45, .45):                               # V字のエンジン
        e = empty((0, .1, .72), b); e.rotation_euler = (a, 0, 0); cyl(.2, .75, (0, 0, .5), BLK, e)
        for j in range(5 if full else 3): cyl(.31, .05, (0, 0, .32 + j * (.12 if full else .2)), CHR, e, v=28, bevel=.01)
    for q in (-.17, .17): line([(q, -1.3, .72), (q, -1.0, 1.75)], .055, CHR, b)
    line([(-.75, -.62, 2.12), (-.5, -.86, 2.1), (.5, -.86, 2.1), (.75, -.62, 2.12)], .055, CHR, b)
    for q in (-1, 1): cyl(.085, .3, (q * .8, -.56, 2.12), BLK, b, rot=(.3, 1.2 * q, 0))
    for z in (.5, .72): line([(-.34, -.25, .95), (-.42, .1, z), (-.42, 1.75, z)], .095, CHR, b)
    ball(.56, (0, -1.12, 1.86), m, b, (1, .7, 1), 32); ball(.5, (0, -1.24, 1.86), CREAM, b, (1, .72, 1), 32)
    return r, b, WH, Face(b, 0, -1.6, 1.9, 1.08)
ME = bike("FF4F79"); RC = ("3A86FF", "2EC4B6", "8338EC", "7BC950", "FF8A1F", "4CC9F0", "FFB400", "5B6CFF", "B5651D")
RV = [bike(c, False) for c in RC]
PUFF = [ball(.24, HIDE, WHITE) for _ in range(9)]

# 受付
OFF = empty(); box((2.5, 1.0, 1.25), (0, 0, .62), mat("B9794A", .5), OFF); box((2.7, 1.2, .14), (0, 0, 1.3), mat("E0A66E", .4), OFF)
for x in (-1.25, 1.25): box((.12, .12, 4.2), (x, .5, 2.1), NAVY, OFF)
box((2.9, .25, .8), (0, .4, 4.2), mat("2F7BF6", .35, coat=.5), OFF); text("商標 受付", .5, (0, .25, 4.2), WHITE, OFF)
CLK = Person("6B7A99", "3B2F2A"); PAPER = empty(); box((.72, .05, .95), (0, 0, 0), WHITE, PAPER, .02); text("申請", .25, (0, -.04, .2), NAVY, PAPER)
for z in (-.05, -.2): box((.5, .03, .05), (0, -.03, z), mat("9AA3B2", .5), PAPER, .005)
text("ド", .01, HIDE, NAVY)
# 金庫と音のブロック
SAFE = empty(); ST = mat("6C7BA0", .35, .3, coat=.4)
box((2.5, .15, 2.5), (0, .9, 1.35), ST, SAFE); box((2.3, 1.5, .1), (0, .1, .2), mat("1B2440", .6), SAFE)
for x in (-1.2, 1.2): box((.16, 1.7, 2.5), (x, .1, 1.35), ST, SAFE)
for z in (.15, 2.55): box((2.55, 1.7, .16), (0, .1, z), ST, SAFE)
SD = empty((1.2, -.8, 1.35), SAFE); box((2.45, .16, 2.45), (-1.2, 0, 0), ST, SD, .06); torus(.4, .07, (-1.2, -.2, 0), GOLD, SD, (math.pi / 2, 0, 0))
for k in range(3): box((.8, .08, .09), (-1.2, -.2, 0), GOLD, SD, .02).rotation_euler = (0, k * math.pi / 3, 0)
def dobl(c):
    r = empty(); box((.86, .5, .86), (0, 0, 0), mat(c, .3, coat=.6), r, .12); text("ド", .62, (0, -.27, 0), WHITE, r); return r
DO = [dobl(c) for c in ("FF7F11", "FFB400", "FF4F79")]
# 波形
WAVE = [[box((.2, .2, 1), (0, 0, 0), mat(c, .3, emit=.5), None, .05) for _ in range(7)] for c in ("FF4F79", "3A86FF")]
# カレンダー
CAL = empty(); box((3.3, .3, 2.7), (0, .1, 1.35), WHITE, CAL, .12); box((3.3, .34, .7), (0, .08, 2.55), mat("E5383B", .4), CAL, .1)
for x in (-.9, .9): cyl(.1, .5, (x, 0, 2.95), CHR, CAL)
YRS = [text(str(y), 1.15, (0, -.1, 1.15), NAVY, CAL) for y in range(1994, 2001)]
# かべと聞いている人
WALL = empty(); 
for j in range(4):
    for i in range(5): box((1.2, .5, .62), (-2.5 + i * 1.25 + (j % 2) * .3, 0, .33 + j * .66), mat(("E07A5F", "D96C50")[(i + j) % 2], .7), WALL, .05)
FAN = [Person(c, h) for c, h in (("3A86FF", "5B3A29"), ("2EC4B6", "2B2233"), ("FFB400", "A0522D"))]
def heart():
    r = empty(); m = mat("FF2E63", .3, emit=.5, coat=.5)
    for q in (-1, 1): ball(.2, (q * .14, 0, .1), m, r)
    cyl(.01, .01, (0, 0, 0), m, r); prism([(-.31, .03), (0, -.36), (.31, .03)], .26, (0, 0, 0), m, r, .05); return r
HRT = [heart() for _ in range(3)]

area((-5, -9, 13), (0, 0, 2), 5, 1400, (1, .95, .87)); area((7, -8, 6), (0, 0, 2), 5, 620, (.85, .92, 1)); area((0, 3, 15), (0, 5, 0), 6, 700, (1, .97, .9))

C0 = ((.1, 0, 1.75), (.1, -9.0, 3.0)); C1 = ((0, .2, 2.5), (0, -14.2, 4.6)); C3 = ((0, 2.5, 2.3), (0, -12.5, 8.8)); C6 = ((0, 0, 2.3), (0, -13.4, 4.2))
BACK = S[6] + D[6] * .58
MOVES = [(S[1] - .3, .5, C1), (S[3] - .25, .5, C3), (S[4] - .25, .5, C1), (S[6] - .25, .4, C6), (BACK + .15, .9, C0)]
SEND = S[1] + D[1] * .62; INS = [S[2] + D[2] * f for f in (.12, .3, .48)]; SHUT = S[2] + D[2] * .78
COME = [S[3] + .1 + i * .13 for i in range(9)]; WAIT = S[3] + D[3] * .5
YR = [S[5] + .1 + i * D[5] * .075 for i in range(7)]; RET = S[5] + D[5] * .62; HEAR = S[6] + .35
json.dump(dict(send=SEND, ins=INS, shut=SHUT, come=COME, wait=WAIT, yr=YR, ret=RET, hear=HEAR, back=BACK), open(f"{W}/events.json", "w"))
GRID = [(x * 1.95, y) for y in (1.6, 4.0, 6.4) for x in (0, -1, 1)]
LOUD = lambda t: t < S[1] - .2 or S[4] < t < S[5] - .1 or S[6] < t
bt = lambda t: (t % .36) / .36                          # ドドのリズム（.36秒）
def shake(t): u = bt(t) * .36; return .07 * (math.exp(-u * 22) + (math.exp(-(u - .14) * 22) if u > .14 else 0))

def pose(b, x, y, rz, t, k=1, roll=0, on=True):
    r, bod, wh, f = b; r.location = (x, y, 0); r.rotation_euler = (0, 0, rz); r.scale = (k,) * 3
    s = shake(t) if on else 0; bod.location.z = s; bod.rotation_euler = (.02 * math.sin(t * 40) * on, 0, 0)
    for w in wh: w.rotation_euler = (roll, 0, 0)

def update(t):
    look(*cams(t, C0, MOVES)); sad = WAIT - .1 < t < S[4] - .2 or RET - .2 < t < S[6] - .1
    ME[3].set(t, sad, 1)
    for o in (OFF, PAPER, SAFE, CAL, WALL, CLK.root, *DO, *HRT): o.location = HIDE
    for o in (*[r[0] for r in RV], *[p.root for p in FAN]): o.location = HIDE
    for ws in WAVE: [setattr(o, "location", HIDE) for o in ws]
    a1, a2, a3, a4, a5, a6 = [s - .15 for s in S[1:]]
    R0 = .62; px, py, rz, k, roll = 0, 0, R0, 1, 0
    if t < a1: pass
    elif t < a2:                                         # 受付へ
        e = ease(t, a1, S[1] + D[1] * .45 - a1); px, py, rz, k = -4.5 + 3.3 * e, -1.2, 1.0 - .2 * e, .9; roll = -3.3 * e / .6
        OFF.location = (1.35, 1.2, 0); CLK.root.location = (1.35, 2.1, .55); CLK.root.scale = (1.15,) * 3; CLK.face.set(t, ph=2); CLK.bod.location.z = hop(t, SEND + .55)
        q = ease(t, SEND, .55); p = Vector((-.5, -1.9, 2.0)).lerp(Vector((1.3, .55, 1.95)), q); PAPER.location = p + Vector((0, 0, 1.2 * math.sin(math.pi * q)))
        PAPER.rotation_euler = (-.15, 0, 2 * math.pi * q); PAPER.scale = (max(.01, back(t, SEND - .5, .3)),) * 3
    elif t < a3:                                         # 音を金庫に
        px, py, rz, k = -1.35, -1.1, .95, .9; SAFE.location = (1.25, 1.7, 0); SAFE.rotation_euler = (0, 0, -.12); SAFE.scale = (1.12,) * 3
        SD.rotation_euler = (0, 0, 2.2 * (1 - ease(t, SHUT - .2, .25)) if t < SHUT + .1 else 0)
        for i, (o, a) in enumerate(zip(DO, INS)):
            q = ease(t, a, .55); d = Vector(((.55, 1.9, .7), (1.75, 1.9, .7), (1.15, 1.75, 1.6))[i])
            if t > a - .25 and t < SHUT + .1: o.location = Vector((-1.9, .2, 1.0)).lerp(d, q) + Vector((0, -.6 * math.sin(math.pi * q), 2.3 * math.sin(math.pi * q))); o.scale = (.95 * max(.01, back(t, a - .25, .25)),) * 3; o.rotation_euler = (0, 2 * math.pi * q, 0)
        SAFE.location.z = hop(t, SHUT + .05, .25, .18)
    elif t < a4:                                         # ライバル9台
        px, py, rz, k = 0, -2.2 - .5 * ease(t, WAIT, .2), .5 - .35 * ease(t, WAIT, .2), .85
        for i, (b, (x, y), a) in enumerate(zip(RV, GRID, COME)):
            e = back(t, a, .45) if t > a else 0; sx = (-1 if x < 0 else 1 if x > 0 else (-1) ** i) * 7
            pose(b, x + (sx - x) * (1 - e), y, (.35 if x < 0 else -.35 if x > 0 else 0), t + i * .05, .72, e * 8); b[0].location.z = hop(t, WAIT + i * .015, .35, .5) + hop(t, WAIT + .7 + i * .05, .35, .25); b[3].set(t, True, i * .3)
    elif t < a5:                                         # 似た音
        px, py, rz, k = -1.5, -.3, .8, .82; pose(RV[0], 1.5, -.3, -.8, t, .82); RV[0][3].set(t, ph=4)
        for j, ws in enumerate(WAVE):
            for i, o in enumerate(ws):
                h = .2 + 1.25 * abs(math.sin(i * 1.9 + 1)) * (.35 + shake(t) * 9) * ease(t, a4 + .2, .4)
                o.location = ((-1.5, 1.5)[j] + (i - 3) * .3, .2, 3.75); o.scale = (1, 1, h)
    elif t < a6:                                         # 6年後、取り下げ
        px, py, rz, k = -.9, -1.5, .6, .85; CAL.location = (.55, 2.0, 2.0 + .15 * max(hop(t, y, .15, 1) for y in YR)); CAL.scale = (1.15,) * 3
        CLK.root.location = (2.05, .9, 0); CLK.root.scale = (1.15,) * 3; CLK.face.set(t, ph=2); CLK.bod.location.z = hop(t, RET - .1, .35, .2)
        n = max(0, sum(t >= y for y in YR) - 1)
        for i, o in enumerate(YRS): o.hide_render = i != n
        box_ = Vector((2.0, .05, .95)); q = ease(t, RET, .7); PAPER.location = box_.lerp(Vector((.75, -2.6, .75)), q) + Vector((0, 0, 1.1 * math.sin(math.pi * q))); PAPER.rotation_euler = (-.1, .25 * math.sin(t * 3) * (1 - q) + .12, 0); PAPER.scale = (1.15,) * 3
    else:                                                # 音だけでわかる
        px, py, rz, k = 0, 1.9 * (1 - ease(t, BACK, .7)), R0, 1
        g = ease(t, BACK - .25, .35); WALL.location = (-.15, .3, -3.2 * g) if t < BACK + .15 else HIDE
        for i, (p, h) in enumerate(zip(FAN, HRT)):
            x = (-1.75, 0, 1.75)[i]; away = ease(t, BACK - .1, .4); a = HEAR + .25 + i * .18
            if away < 1: p.root.location = (x + (x or .0) * 1.6 * away, -1.7 - 4 * away * (i == 1), -3.5 * away * (i == 1)); p.root.scale = (1.1,) * 3
            p.bod.location.z = hop(t, a, .4, .45) + hop(t, a + .9, .4, .3); p.bod.rotation_euler = (0, 0, .4 * math.sin(t * 7 + i) * (t < a)); p.face.set(t, ph=i)
            up = ease(t, a, .15)
            for hh, q in zip(p.hands, (-1, 1)): hh.location = (q * .56, -.22, .72 + .7 * up)
            if away < .3 and t > a: h.location = (x, -1.8, 3.15 + p.bod.location.z + .06 * math.sin(t * 8)); h.scale = (1.2 * max(.01, back(t, a, .25)),) * 3
    pose(ME, px, py, rz, t, k, roll, True)
    if WAIT < t < S[4] - .2: ME[0].location.z = hop(t, WAIT, .35, .5)
    # 排気のけむり：ドドに合わせて後ろへ
    c, s = math.cos(rz), math.sin(rz)
    for i, o in enumerate(PUFF):
        u = ((t / .36) - i / 3) / 3 % 1 if i < 3 else ((t / .36) - i * .31) / 3 % 1
        lx, ly = -.42 - .1 * i % .3, 1.85 + 1.9 * u; q = .3 + 1.1 * math.sin(math.pi * min(1, u * 1.15))
        o.location = (px + (lx * c - ly * s) * k, py + (lx * s + ly * c) * k, (.6 + .9 * u) * k); o.scale = (q * k,) * 3
        if u > .87 or i > 5 or (S[6] - .15 < t < BACK): o.location = HIDE

run(update, dict(head=(0, -1, 3), exh=(-1.3, 1.2, 1.9), wl=(-1.5, .2, 4.9), wr=(1.5, .2, 4.9), safe=(1.25, 1, 3.6), fans=(0, -1.7, 4.2), paper=(.75, -2.6, 1.6)))
