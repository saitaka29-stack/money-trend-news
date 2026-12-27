"""クレーンゲーム。弱い力→ポロッ、決めた確率で強い力→ゲット。機械の下の部屋で店長がダイヤルを回す。
作業フォルダの名前が _en で終わると英語版の間（ま）になる。3Dの中に言葉は入れない"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
EN = W.rstrip("/").endswith("_en")
def at(i, jp, en): return S[i] + D[i] * (en if EN else jp)

BODY, TRIM, INN = mat("FF5C8A", .35, coat=.4), mat("FFFFFF", .35, coat=.3), mat("BDEBFF", .6)
GOLD, STEEL = mat("FFC83D", .28, .3, coat=.5), mat("C9D3E6", .22, .55)
COL = [mat(c, .75) for c in ("FFD166", "7BDFF2", "B79CFF", "8EE3A1", "FF9EBB", "FFFFFF", "FFB26B")]
FZ, TZ = 2.5, 6.9          # 景品の床・天井の高さ

# ---------- 店内 ----------
box((40, 40, .3), (0, 8, -.15), mat("6C5CE7", .5, coat=.2), bevel=0); box((40, .3, 24), (0, 7.5, 8), mat("4B3FB5", .8), bevel=0)
for i in range(9): box((.1, .1, 14), (-8 + i * 2, 7.25, 7), mat(("FF7EB6", "7CF5FF", "FFE27A")[i % 3], .4, emit=1.6), bevel=.03)
for x, c in ((-5.4, "FFB400"), (5.4, "2EC4B6")):       # となりの機械
    m = mat(c, .4, coat=.3)
    box((3.8, 3, 2.4), (x, 4, 1.2), m, bevel=.12); box((3.8, 3, .9), (x, 4, 6.6), m, bevel=.12); box((3.4, .1, 3.8), (x, 5.2, 4.3), INN)
    for q in (-1.75, 1.75): box((.2, .2, 4), (x + q, 2.7, 4.3), TRIM)
    for k in range(7): ball(.55, (x - 1.3 + (k % 4) * .85, 3.6 + (k // 4) * .8, 2.8 + (k // 4) * .3), COL[k])

# ---------- 本体 ----------
for x in (-2.35, 2.35): box((.3, 3.4, 2.5), (x, 1.6, 1.25), BODY, bevel=.08)
box((5, .2, 2.5), (0, 3.25, 1.25), mat("FFE9B8", .8)); box((5, 3.4, .25), (0, 1.6, .1), BODY, bevel=.08); box((5, 3.4, .25), (0, 1.6, FZ - .12), BODY, bevel=.08)
PANEL = box((4.5, .16, 2.2), (0, 0, 1.25), BODY, bevel=.07)
box((1.5, .1, 1.0), (-1.2, -.08, -.25), EYE, PANEL, .06); box((1.3, .12, .16), (-1.2, -.12, .1), TRIM, PANEL, .04)   # 取り出し口
for k in range(3): ball(.17, (.7 + k * .55, -.1, .35), mat(("FFE03A", "4DD7FF", "7CFF9B")[k], .3, emit=.4), PANEL, (1, .6, 1))
cyl(.05, .5, (1.25, -.25, -.1), STEEL, PANEL, rot=(.5, 0, 0)); ball(.16, (1.25, -.4, .13), mat("FF3B3B", .25, coat=.6), PANEL)
box((4.7, .1, 4.4), (0, 3.2, 4.7), INN)
for x in (-2.4, 2.4):
    for y in (.02, 3.2): box((.2, .2, 4.5), (x, y, 4.7), TRIM, bevel=.05)
box((5.1, 3.5, .3), (0, 1.6, TZ + .1), BODY, bevel=.1); box((5.1, .9, 1.1), (0, .4, TZ + .75), BODY, bevel=.18); box((4.4, .1, .75), (0, -.05, TZ + .75), TRIM, bevel=.1)
def star(r, loc, m, parent=None):
    return prism([((r if i % 2 == 0 else r * .5) * math.sin(math.pi * i / 5), (r if i % 2 == 0 else r * .5) * math.cos(math.pi * i / 5)) for i in range(10)], .12, loc, m, parent, .03)
for k in range(3): star(.27, (-1.2 + k * 1.2, -.13, TZ + .74), GOLD)
BULB = [ball(.1, (-2.35 + i * .47, -.1, TZ + 1.36), mat("FFE27A", .3, emit=1.5), seg=12) for i in range(11)]
# 出口（左手前）
HX, HY = -1.45, .75
box((1.6, 1.4, .06), (HX, HY, FZ + .04), EYE, bevel=.02)
for a, b, w, d in ((HX + .8, HY, .1, 1.5), (HX, HY + .72, 1.7, .1)): box((w, d, .75), (a, b, FZ + .38), mat("8CF0FF", .15, coat=.8), bevel=.03)

# ---------- ぬいぐるみ ----------
def plush(m, kind="bear", face=True):
    r = empty(); ball(.4, (0, 0, .4), m, r, (1, .88, 1.05)); ball(.46, (0, -.02, 1.02), m, r, (1.08, .95, .95))
    ball(.26, (0, -.21, .38), TRIM, r, (1, .62, 1.05))
    for q in (-1, 1):
        if kind == "bear": ball(.16, (q * .34, 0, 1.4), m, r, (1, .6, 1)); ball(.09, (q * .34, -.08, 1.4), PINK, r, (1, .5, 1))
        elif kind == "bunny": ball(.13, (q * .19, 0, 1.68), m, r, (1, .6, 2.6)); ball(.07, (q * .19, -.07, 1.66), PINK, r, (1, .4, 3))
        else: prism([(-.15, 0), (.15, 0), (0, .3)], .14, (q * .3, 0, 1.32), m, r, .04)
        ball(.15, (q * .4, -.1, .55), m, r, (1, .9, 1.4)); ball(.17, (q * .22, -.26, .1), m, r, (1, 1.25, .9))
    return r, (Face(r, 0, -.45, 1.02, .95) if face else None)
BEAR, BF = plush(mat("C98A4B", .8)); box((.5, .12, .14), (0, -.3, .7), mat("FF3B5C", .5), BEAR, .05)
PILE = []; spots = [(-.2, 2.7, 0), (.55, 2.75, 0), (1.3, 2.7, 0), (1.95, 2.6, 0), (-1.05, 2.65, 0), (-1.85, 2.6, 0), (1.75, 1.85, 0), (-1.5, 1.95, 0), (1.85, 1.15, 0), (1.0, .5, 0), (1.8, .42, 0), (.2, .45, 0)]
for i, (x, y, z) in enumerate(spots):
    o, f = plush(COL[i % 7], ("bunny", "cat", "bear")[i % 3]); PILE.append((o, f, x, y, FZ + z)); o.rotation_euler = (0, 0, random.uniform(-.35, .35)); o.scale = (.85 if i < 9 else .58,) * 3

# ---------- アーム ----------
RAIL = box((4.6, .16, .16), (0, 0, TZ - .15), STEEL, bevel=.03); CAR = box((.7, .6, .3), (0, 0, TZ - .3), GOLD, bevel=.06)
WIRE = cyl(.045, 1, (0, 0, 0), STEEL, v=12, bevel=0); CLAW = empty()
cyl(.27, .34, (0, 0, .12), TRIM, CLAW, .05); cyl(.33, .12, (0, 0, -.06), GOLD, CLAW, .04); HOT = mat("FF3B2E", .3, emit=1.6)
RING = cyl(.31, .1, (0, 0, .2), HOT, CLAW, .03)
FING = []
for k in range(3):
    h = empty((0, 0, 0), CLAW); h.rotation_euler = (0, 0, math.pi * 2 * k / 3 + math.pi / 2); p = empty((.22, 0, -.05), h)
    line([(0, 0, 0), (.42, 0, -.18), (.52, 0, -.62), (.34, 0, -.98), (.12, 0, -1.08)], .062, STEEL, p)
    for q in ((.42, 0, -.18), (.52, 0, -.62)): ball(.09, q, GOLD, p, seg=12)
    ball(.085, (.12, 0, -1.08), TRIM, p, seg=12); FING.append(p)

# ---------- 店長の部屋 ----------
MAN = empty((-1.05, 1.0, .22)); SK = mat("FFCF9E", .5)
ball(.42, (0, 0, .5), mat("2EA86B", .5), MAN, (1, .85, 1.1)); box((.5, .1, .5), (0, -.33, .48), TRIM, MAN, .05); ball(.4, (0, 0, 1.17), SK, MAN)
ball(.42, (0, .07, 1.28), mat("3B2A20", .6), MAN, (1, .95, .85)); MF = Face(MAN, 0, -.37, 1.14, .92)
box((.8, .8, .12), (0, -.02, 1.52), mat("FF5C8A", .4), MAN, .05); box((.6, .3, .06), (0, -.45, 1.47), mat("FF5C8A", .4), MAN, .02)
for q in (-1, 1): ball(.14, (q * .18, -.1, .06), EYE, MAN, (1, 1.4, .7))
ARM = empty((.36, -.1, .72), MAN); line([(0, 0, 0), (.42, -.1, 0)], .1, SK, ARM); ball(.14, (.46, -.12, 0), SK, ARM)
DX, DZ = .95, 1.28
cyl(.92, .14, (DX, 1.35, DZ), TRIM, rot=(math.pi / 2, 0, 0), bevel=.04)
for k in range(11):     # 目盛り：青（弱い）→赤（強い）
    a = math.radians(210 - 24 * k); ball(.085, (DX + .74 * math.cos(a), 1.26, DZ + .74 * math.sin(a)), mat(("2F9BFF", "2F9BFF", "2F9BFF", "35C9E8", "35C9E8", "FFD23F", "FFD23F", "FF8A2B", "FF8A2B", "FF3B2E", "FF3B2E")[k], .4, emit=.6), seg=12)
KNOB = empty((DX, 1.2, DZ)); cyl(.42, .22, (0, 0, 0), BODY, KNOB, .06, (math.pi / 2, 0, 0)); box((.13, .1, .48), (0, -.13, .22), TRIM, KNOB, .03)
def coin(m, face=True, parent=None):
    r = empty(parent=parent); cyl(.42, .16, (0, 0, 0), m, r, .04, (math.pi / 2, 0, 0)); cyl(.33, .18, (0, 0, 0), mat("FFDE7A", .35, .2) if m is GOLD else mat("E6ECF5", .4), r, .02, (math.pi / 2, 0, 0))
    return r, (Face(r, 0, -.1, .04, .82) if face else None)
RAIN = [(coin(GOLD, False)[0], (-.35 + (i % 5) * .54 if i < 5 else -.05 + (i % 4) * .54), .35 + (i % 3) * .1, .5 + (i // 5) * .42, i) for i in range(9)]

# ---------- 10回に1回 の台（はなれた場所） ----------
QX = 40
box((16, 12, .3), (QX, 2, -.15), mat("FFD98A", .7), bevel=0); box((16, .3, 20), (QX, 3, 6), mat("FFEBB8", .8), bevel=0)
for r in range(2): box((5.4, .9, .16), (QX, 1.6, 5.0 - r * 1.35), mat("FF8FB0", .4, coat=.3), bevel=.05)
COINS = [(*coin(GOLD if i == 9 else mat("B9C4D6", .3, .3)), QX - 2.0 + (i % 5) * 1.0, 5.5 - (i // 5) * 1.35) for i in range(10)]
cyl(1.15, .5, (QX, 1.0, .25), TRIM, bevel=.08); cyl(1.0, .1, (QX, 1.0, .53), GOLD)
B2, B2F = plush(mat("C98A4B", .8)); box((.5, .12, .14), (0, -.3, .7), mat("FF3B5C", .5), B2, .05)

area((-5, -8, 13), (0, 1, 3.5), 5, 1500, (1, .95, .9)); area((6, -6, 7), (0, 1, 4), 4, 700, (.88, .93, 1)); area((0, .6, 2.2), (0, 1.8, .8), 1.4, 30, (1, .92, .8))
area((QX - 4, -8, 11), (QX, 1, 3), 5, 1200, (1, .96, .9)); area((QX + 5, -6, 6), (QX, 1, 3), 4, 400, (.9, .94, 1))

# ---------- 時間割 ----------
DROP0 = .55; OPEN = S[1] - .15; TURN = at(1, .55, .55)
G1 = S[2] + .75; DROP1 = at(2, .93, .86); STRONG = at(3, .56, .5); G2 = STRONG - .25; WIN = G2 + 1.55
S4, CNT = S[4] + .1, at(4, .1, .05); CE = at(4, .52, .36); S5 = S[5] - .1; LAST = S[6]; CARRY = at(6, .5, .4)
C0 = ((-.75, .9, 4.35), (-.35, -7.6, 5.1)); FULL = ((0, 1, 4.0), (.4, -13.4, 5.4)); ROOM = ((0, 1, 2.05), (.1, -8.9, 2.9)); PLAY = ((-.05, 1.1, 3.7), (.4, -9.9, 5.0)); COUNT = ((QX, 1, 3.15), (QX, -12.2, 4.2))
MOVES = [(DROP0 + .75, .9, FULL), (OPEN, .7, ROOM), (S[2] - .2, .7, PLAY), (S5, .01, ROOM), (LAST - .15, .8, FULL), (CARRY, 1.2, C0)]
json.dump(dict(drop0=DROP0, open=OPEN, turn=TURN, g1=G1, drop1=DROP1, strong=STRONG, g2=G2, win=WIN, s4=S4, cnt=CNT, ce=CE, s5=S5, carry=CARRY), open(f"{W}/events.json", "w"))

BX, BY, BZ = .55, 1.35, FZ + .1       # クマの定位置
CH = 1.98                             # つかんだときの、足もとからアームまでの高さ
HANG = (HX + .32, HY + .1, 4.05)      # 冒頭と最後：出口の真上
UP = 6.1
def claw_pos(t):
    if t < G1 - .75: return keyed(t, [(DROP0 + .5, (HANG[0], HANG[1], HANG[2] + CH)), (DROP0 + 1.1, (HANG[0], HANG[1], UP)), (DROP0 + 2.2, (BX, BY, UP))])
    if t < G2 - 1.0: return keyed(t, [(G1 - .7, (BX, BY, UP)), (G1 - .1, (BX, BY, BZ + CH)), (G1 + .2, (BX, BY, BZ + CH)), (DROP1 - .1, (BX - .35, BY - .1, BZ + CH + 1.35)), (DROP1 + .3, (BX - .4, BY - .1, UP)), (G2 - 1.05, (BX, BY, UP))])
    if t < LAST - .3: return keyed(t, [(G2 - .75, (BX, BY, UP)), (G2 - .15, (BX, BY, BZ + CH)), (G2 + .25, (BX, BY, BZ + CH)), (G2 + .85, (BX, BY, UP - .05)), (WIN - .1, (HX, HY, UP - .05))])
    return keyed(t, [(LAST - .2, (BX, BY, BZ + CH)), (LAST + .3, (BX, BY, BZ + CH)), (CARRY - .1, (BX, BY, UP - .2)), (END - .35, (HANG[0], HANG[1], HANG[2] + CH))])
def grip(t):
    """0=ひらく 1=つかむ"""
    g = 1 - ease(t, DROP0 - .05, .15)
    if t > G1 - 1: g = ease(t, G1 - .1, .2) * (1 - ease(t, DROP1 - .04, .12))
    if t > G2 - 1: g = ease(t, G2 - .15, .2) * (1 - ease(t, WIN, .12))
    if t > LAST - .3: g = 1
    return g
def fall(z0, z1, t, a):
    d = t - a; tf = math.sqrt(2 * (z0 - z1) / 18)
    return z0 - 9 * d * d if d < tf else z1 + hop(t, a + tf, .35, .28) + hop(t, a + tf + .35, .2, .09)
def dial(t):
    k = .12 + .8 * ease(t, TURN, .5) - .8 * ease(t, TURN + 1.0, .5) + .8 * ease(t, STRONG - .1, .2)
    return .12 + .12 * (1 + math.sin(t * 5)) if t > S5 else k

def update(t):
    look(*(COUNT if S4 <= t < S5 else cams(t, C0, MOVES)))
    p = claw_pos(t); g = grip(t); sw = .05 * math.sin(t * 5) if g > .5 else .03 * math.sin(t * 4)
    strong = STRONG - .1 < t < S4
    CLAW.location = p; CLAW.rotation_euler = (0, sw + (.025 * math.sin(t * 60) if strong and t < G2 + .4 else 0), 0)
    top = TZ - .4; WIRE.location = (p[0], p[1], (top + p[2] + .2) / 2); WIRE.scale = (1, 1, max(.05, top - p[2] - .2))
    RAIL.location.y = p[1]; CAR.location = (p[0], p[1], TZ - .3); RING.scale = (1.35,) * 3 if strong else (.1,) * 3
    for f in FING: f.rotation_euler = (0, -.62 * (1 - g) + (.0 if not strong else .05 * g), 0)
    # クマ
    held = lambda: Vector((p[0] - CH * math.sin(sw), p[1], p[2] - CH))
    rot = 0; sad = False
    if t < DROP0: b = held(); rot = sw
    elif t < G1 - .75:
        k = ease(t, DROP0, .7); b = Vector((HANG[0] + (BX - .1 - HANG[0]) * k, HANG[1] + (BY - HANG[1]) * k, fall(HANG[2], BZ, t, DROP0))); sad = True; rot = -.5 * math.sin(math.pi * cl((t - DROP0) / .7))
        b.x += .1 * ease(t, DROP0 + 1, .5)
    elif t < G1 + .15: b = Vector((BX, BY, BZ)); sad = False
    elif t < DROP1: b = held(); rot = sw
    elif t < G2 + .2:
        k = ease(t, DROP1, .5); b = Vector((BX - .37 * (1 - k), BY, fall(BZ + 1.33, BZ, t, DROP1))); sad = t < STRONG; rot = .4 * math.sin(math.pi * cl((t - DROP1) / .5))
    elif t < WIN: b = held(); rot = sw
    elif t < LAST - .3: b = Vector((HX, HY, UP - CH - 9 * (t - WIN) ** 2)); b = b if b.z > FZ - .3 else Vector(HIDE)
    elif t < LAST + .3: b = Vector((BX, BY, BZ))
    else: b = held(); rot = sw
    BEAR.location = b; BEAR.rotation_euler = (0, rot, 0); BF.set(t, sad=sad)
    for i, (o, f, x, y, z) in enumerate(PILE):
        j = hop(t, DROP0 + .45 + (i % 4) * .05, .3, .12) + hop(t, DROP1 + .35 + (i % 4) * .05, .3, .12) + hop(t, WIN + .1 + (i % 5) * .08, .4, .3)
        o.location = (x, y, z + j); f.set(t, ph=i, sad=DROP1 + .2 < t < STRONG)
    for i, u in enumerate(BULB): u.scale = (1.4 if (int(t * 6) + i) % 3 == 0 else .85,) * 3
    # 店長とダイヤル
    k = ease(t, OPEN + .05, .6) - ease(t, CARRY + .1, .7); PANEL.location = (0, -.0 - .3 * k, 1.25 - 2.9 * k); 
    d = dial(t); KNOB.rotation_euler = (0, math.radians(-120 + 240 * d), 0)
    happy = S5 < t; MAN.location.z = .22 + (.16 * abs(math.sin((t - S5) * 7)) if happy and t < LAST else 0) + hop(t, OPEN + .5, .35, .25)
    MAN.rotation_euler = (0, .05 * math.sin(t * 4), .35 if TURN - .2 < t < TURN + 1.6 else 0); MF.set(t, ph=1)
    ARM.rotation_euler = (0, -.5 + .5 * math.sin(t * 9) if OPEN + .4 < t < TURN - .2 else -.25 - .3 * math.sin(d * 6), 0)
    for o, x, y, z, i in RAIN:
        a = S5 + .5 + i * .12; o.location = (x, y, max(z, 2.6 - 9 * max(0, t - a) ** 2) + hop(t, a + .5, .25, .15)) if t > a else HIDE
        o.rotation_euler = (0, i * .7, .2 * math.sin(i)); o.scale = (.72,) * 3
    # 10回に1回
    st = (CE - CNT) / 10
    for i, (o, f, x, z) in enumerate(COINS):
        a = CNT + i * st; s = max(.001, back(t, a, .22) if t > a else .001); big = i == 9
        o.location = (x, 1.35, z + hop(t, CE + .5 + i * .09, .4, .25) + (abs(math.sin(t * 6)) * .1 if big and t > a else 0)); o.scale = (s * (1.12 if big else .95),) * 3; f.set(t, sad=not big, ph=i * .3)
    a = CNT + 9 * st + .1; B2.location = (QX, 1.0, .58 + (hop(t, a, .5, .5) + hop(t, a + .9, .4, .3) + hop(t, a + 1.5, .4, .3))); q = max(.001, back(t, a, .35) * 1.45 if t > a else .001); B2.scale = (q,) * 3; B2F.set(t)

run(update, dict(bear=(BX, BY, BZ + 1.7), claw=(BX, BY, 5.9), weak=(DX - .72, 1.2, DZ - .72), strong=(DX + .72, 1.2, DZ - .72), man=(-1.05, .8, 2.0), dial=(DX, 1.2, 2.3), miss=(QX, 1.3, 6.25), win=(QX + 2.0, 1.3, 3.3), prize=(QX, .8, 3.1), hole=(HX, 0, 3.0)))
