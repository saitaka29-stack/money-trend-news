"""夜のレストランの壁が開くと、奥にソース工場がある。同じ皿をまとめて作るほど、1皿の費用が減る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WALN, WALN2, CREAM, GOLD = mat("6B432D", .4, coat=.4), mat("553322", .5), mat("FFF4DC", .5), mat("F2B632", .28, metal=.55)
INK, RED, GRN, COP = mat("1B1D2A", .5), mat("C9302C", .45, coat=.2), mat("23483A", .7), mat("B8683A", .35, metal=.5)
STEEL, PALE, WARM = mat("A9B4C4", .35, metal=.4), mat("DCE6EC", .5), mat("FFD48A", .5, emit=3)
DISH, SAUCE, BECH, RICE = mat("F5F1E8", .25, coat=.7), mat("9C2F1B", .4, coat=.5), mat("FFE9B0", .35, coat=.5), mat("E39A1C", .6)
TOAST = mat("B4672A", .5, coat=.2)
bg.inputs[0].default_value = (.7, .68, .8, 1); bg.inputs[1].default_value = .36

# ---------- 店（テーブルと、左右に開く壁） ----------
box((11, 3.2, .22), (0, .5, -.11), WALN, bevel=.07)
for i in range(4): box((11, .015, .012), (0, -.75 + i * .75, .001), WALN2, bevel=0)
for q in (-1, 1): box((.4, 2.4, 3), (q * 3.2, .5, -1.7), WALN2, bevel=.05)
box((30, 6, .2), (0, 1, -3.1), mat("3A2A26", .6), bevel=0)
box((2.9, 1.7, .025), (0, -.05, .012), mat("8E2A28", .85), bevel=.01); box((2.75, 1.55, .03), (0, -.05, .013), CREAM, bevel=.01)
DOOR = []
for q in (-1, 1):
    d = empty((0, 4, 0)); DOOR.append(d); c = q * 2.6
    box((5.2, .25, 14), (c, 0, 3.6), mat("C08A4E", .85), d, 0); box((5.2, .32, 3.6), (c, -.02, -1.4), GRN, d, .02); box((5.2, .4, .12), (c, -.04, .42), WALN, d, .02)
    for k in range(5): box((.8, .04, 2.6), (q * (.55 + k * 1.02), -.19, -1.3), mat("2C5747", .7), d, .02)
    # 夜の窓
    x = q * 1.75; box((1.7, .3, 2.2), (x, -.03, 2.25), WALN, d, .04); cyl(.85, .3, (x, -.03, 3.35), WALN, d, .03, (math.pi / 2, 0, 0), 48)
    box((1.44, .33, 2.1), (x, -.03, 2.3), mat("24305E", .5, emit=.6), d, 0); cyl(.72, .33, (x, -.03, 3.35), mat("24305E", .5, emit=.6), d, 0, (math.pi / 2, 0, 0), 48)
    for k in range(9): ball(.035, (x + random.uniform(-.6, .6), -.2, random.uniform(1.5, 3.8)), WARM, d, seg=8)
    box((.06, .36, 2.9), (x, -.04, 2.65), WALN, d, 0); box((1.5, .36, .06), (x, -.04, 2.5), WALN, d, 0)
    if q > 0: ball(.2, (x + .33, -.2, 3.45), mat("FFF1C2", .5, emit=1.6), d, (1, .2, 1))
LAMP = []
for x in (-1.9, 1.9):
    l = empty((x, 1.8, 0)); LAMP.append(l)
    cyl(.02, 6, (0, 0, 7.3), INK, l, 0, v=8); cyl(.42, .3, (0, 0, 4.3), RED, l, .1, v=32); ball(.2, (0, 0, 4.12), WARM, l, (1, 1, .7))
box((11, .1, 3.2), (0, 2.0, -1.75), WALN2, bevel=0)
# 卓上の小物
cyl(.17, .55, (-1.95, .95, .28), mat("3E5B2A", .2, coat=.8), v=24, bevel=.05); cyl(.06, .3, (-1.95, .95, .68), mat("3E5B2A", .2, coat=.8), v=16); cyl(.07, .1, (-1.95, .95, .86), WALN2, v=14)
cyl(.16, .22, (1.95, 1.05, .11), DISH, v=24); cyl(.1, .2, (1.95, 1.05, .3), CREAM, v=20); FLAME = ball(.055, (1.95, 1.05, .5), WARM, scale=(1, 1, 1.8), seg=12)

# ---------- 主役 ----------
def dish(k=1, full=True):
    r = empty(); u = empty((0, 0, .25 if full else 0), r); b = ball(1, (0, 0, .45 if full else .33), DISH, r, (1.2 * k, .82 * k, (.47 if full else .36) * k), 48 if full else 28)
    if full:
        for q in (-1, 1): ball(.24, (q * 1.2, 0, .44), DISH, u, (1.1, .9, .4))
        ball(1, (0, 0, .47), DISH, u, (1.24, .86, .11), 48)
    ri = ball(1, (0, 0, (.45 if full else .4 * k + .13)), RICE, u, (1.1 * k, .73 * k, .19 * k), 40 if full else 24)
    be = ball(1, (0, 0, (.49 if full else .4 * k + .19)), BECH, u, (1.06 * k, .7 * k, .2 * k), 40 if full else 24)
    sa = ball(1, (.02, 0, (.57 if full else .4 * k + .27)), SAUCE, u, (.74 * k, .46 * k, .17 * k), 40 if full else 24)
    return r, ri, be, sa
DOR, *_ = dish(); TOP = empty((0, 0, .25), DOR); DF = Face(DOR, 0, -.8, .44, 1.0, cheeks=False)
for i in range(34):
    a, q = random.uniform(0, 6.283), .72 + .24 * random.random(); ball(random.uniform(.035, .085), (1.03 * q * math.cos(a), .68 * q * math.sin(a), .49 + .2 * math.sqrt(1 - q * q)), TOAST, TOP, (1.3, 1, .4), 10)
for i in range(16): a, q = random.uniform(0, 6.283), .75 * math.sqrt(random.random()); ball(.05, (.72 * q * math.cos(a), .44 * q * math.sin(a), .57 + .17 * math.sqrt(1 - q * q)), mat("7A2114", .5), TOP, seg=10)
STEAM = [line([(.07 * math.sin(k * .55), 0, k * .055) for k in range(15)], .02, mat("FFFFFF", 1, emit=.35)) for _ in range(3)]

def board(w, h, s, states, frame, pole=1.4):
    r = empty(); box((w, .1, h), (0, 0, 0), frame, r, .06); box((w - .14, .04, h - .14), (0, -.05, 0), CREAM, r, .03)
    if pole: cyl(.045, pole, (0, .1, -pole / 2), STEEL, r, .01, v=14)
    return r, [text(a, s, (0, -.08, -.01), m, r) for a, m in states]
PB, PT = board(1.85, .82, .62, [("480円", INK), ("290円", RED), ("320円", RED)], GOLD, 3)
# 売値の内訳：下4枚=材料と手間、上4枚=利益
COINS = [cyl(.42, .19, HIDE, COP if i < 4 else GOLD, bevel=.04, v=40) for i in range(8)]
# 昔と今の値段の柱
PIL = []
for m, w, st in ((STEEL, "昔", [("480円", INK)]), (RED, "今", [("290円", RED), ("320円", RED)])):
    r = empty(); b = box((1.0, .5, 1), (0, 0, .5), m, r, .03); t, tx = board(1.2, .56, .4, st, GOLD if w == "今" else INK, 0); t.parent = r; PIL.append((r, b, t, tx))
# 外から買っていたソースのびん
def jar(m, s):
    r = empty(); cyl(.42, .85, (0, 0, .43), m, r, .09); cyl(.36, .14, (0, 0, .92), INK, r, .03); box((.6, .05, .3), (0, -.42, .62), CREAM, r, .02); text(s, .19, (0, -.455, .62), INK, r)
    return r, Face(r, 0, -.41, .33, .62, cheeks=False)
JAR = [jar(BECH, "ソース"), jar(SAUCE, "ソース")]

# ---------- 工場 ----------
FZ = -1.2
box((16, 11, .2), (0, 9.6, FZ - .1), mat("8FA3AE", .35, coat=.5), bevel=0); box((16, .2, 12), (0, 13.6, 4), mat("6F8794", .8), bevel=0)
for q in (-1, 1): box((.2, 10, 12), (q * 6.2, 9, 4), mat("647C8A", .8), bevel=0)
box((16, .1, .35), (0, 13.45, 1.2), RED, bevel=0)
for x in (-4, -1.3, 1.3, 4): box((1.5, .1, 1.1), (x, 13.4, 4.6), mat("BFD6E8", .4, emit=.5), bevel=.03)
for y in (12.6,): line([(-6, y, 3.2), (6, y, 3.2)], .11, STEEL); line([(-6, y, 2.85), (6, y, 2.85)], .08, COP)
BY = 8.0; BZ = .1
box((14, 1.7, .16), (0, BY, BZ - .1), INK, bevel=.06)
for y in (-.92, .92): box((14, .12, .34), (0, BY + y, BZ - .1), STEEL, bevel=.03)
for x in (-4.5, -1.5, 1.5, 4.5): box((.2, 1.4, 1.2), (x, BY, -.7), STEEL, bevel=.02)
RIB = [box((.05, 1.6, .02), (0, BY, BZ - .01), mat("454B5C", .6), bevel=0) for _ in range(24)]
TANK = []
for x, m in ((-1.35, BECH), (1.35, SAUCE)):
    r = empty((x, BY + .1, 0)); cyl(.98, 1.7, (0, 0, 3.1), PALE, r, .12); cyl(1.0, .5, (0, 0, 2.75), m, r, .03); ball(.95, (0, 0, 3.95), PALE, r, (1, 1, .4)); cyl(.5, .4, (0, 0, 2.1), STEEL, r, .05); cyl(.2, .4, (0, 0, 1.8), STEEL, r, .03)
    line([(0, .5, 4), (0, 1.5, 4.6), (0, 4.4, 4.6)], .13, STEEL, r); s = cyl(.13, 1, (0, 0, 0), m, bevel=.02, v=20); TANK.append((r, Face(r, 0, -.97, 3.42, 1.0, cheeks=False), s, x))
GAP, V, ND = 2.0, 2.1, 8
BELT = [dish(.76, False) for _ in range(ND)]
CC = [cyl(.36, .17, HIDE, COP, bevel=.04, v=36) for _ in range(9)]
box((1.0, 1.0, .1), (1.5, 5.6, .2), PALE, bevel=.03); box((.3, .3, 1.4), (1.5, 5.6, -.5), STEEL, bevel=.02)

area((-4, -6, 7), (0, .3, .5), 3.5, 520, (1, .86, .68)); area((5, -5, 4), (0, .3, .8), 4, 190, (.72, .8, 1)); area((0, 1.4, 6.5), (0, 3.5, 1), 3.5, 190, (1, .78, .5))
area((0, 4.6, 7.5), (0, 9, 0), 4, 270, (1, .92, .82)); area((-4, 5, 4), (0, 9, 2), 3, 110, (.85, .93, 1))

# ---------- 流れ ----------
C0 = ((0, 0, 1.22), (0, -6.9, 2.75)); COST = ((.45, 0, 1.15), (.3, -8.7, 2.8)); JARC = ((0, .3, 1.35), (0, -9.2, 3.1))
FAC = ((0, 8, 1.55), (0, -2.6, 4.5)); BAR = ((0, .5, 1.3), (0, -9.4, 3.0)); WIDE = ((0, 3.2, 1.45), (0, -11.2, 4.7))
s, d = S, D
DROP = s[1] + d[1] * .6; LOSS = s[2] + d[2] * .4; GONE = s[2] + d[2] * .76; OPEN = s[3] + d[3] * .1; AWAY = s[3] + d[3] * .43; INTO = s[3] + d[3] * .5
UP = s[5] + d[5] * .3; HOME = s[6] + d[6] * .5; SH = s[4] + d[4] * .15
MOVES = [(s[2] - .25, .7, COST), (s[3] - .25, .6, JARC), (INTO, 1.1, FAC), (s[5] - .3, 1.0, BAR), (s[6] - .3, .8, WIDE), (HOME, 1.1, C0)]
json.dump(dict(drop=DROP, loss=LOSS, gone=GONE, open=OPEN, away=AWAY, into=INTO, up=UP, home=HOME, shrink=SH), open(f"{W}/events.json", "w"))
def put(o, p, on=True, k=1): o.location = p if on else HIDE; o.scale = (max(.001, k),) * 3

def update(t):
    look(*cams(t, C0, MOVES))
    sad = GONE - .1 < t < OPEN + .3
    bob = .045 * abs(math.sin(math.pi * (t if t < s[2] else t - END) / .5)) if t < s[2] or t > HOME + 1 else 0
    DOR.location = (-.25 * (ease(t, s[2] - .2, .6) - ease(t, s[3] - .2, .5)), 0, .03 + bob + hop(t, DROP + .1, .42, .3) + hop(t, UP + .5, .4, .25)); DF.set(t, sad=sad)
    DOR.rotation_euler = (0, 0, .05 * math.sin(t * 24) * (GONE < t < GONE + .5))
    for i, o in enumerate(STEAM):
        u = (t * .5 + i / 3) % 1; k = math.sin(math.pi * u)
        o.location = Vector(((i - 1) * .55 + .05 * math.sin(t * 2 + i), -.1, 1.02 + u * .3)) + DOR.location; o.scale = (max(.01, k), max(.01, k), max(.01, .3 + .6 * k)); o.rotation_euler = (0, 0, math.pi * (i % 2))
    FLAME.scale = (1, 1, 1.8 + .25 * math.sin(t * 17))
    # 値札：480円がくるりと回って290円、最後は320円
    n = 0 if t < DROP + .12 else 1 if t < s[5] else 2
    for i, x in enumerate(PT): x.hide_render = i != n
    k = 1 - ease(t, s[3] - .3, .3) + back(t, HOME + .15, .45)
    if t < .35: k = .8 + .2 * back(t, 0, .35)
    e = ease(t, DROP, .35); z = 2.14 + .24 * (1 - e) + hop(t, DROP + .35, .25, .1)
    put(PB, (-.0 - .25 * (ease(t, s[2] - .2, .6)) * (t < s[4]), 1.0, z - (.15 if t > s[5] else 0)), k > .02, k); PB.rotation_euler = (0, 0, 2 * math.pi * e)
    # 売値の内訳
    a = back(t, s[2] - .1, .4) - ease(t, s[3] - .3, .3)
    for i, o in enumerate(COINS):
        g = ease(t, GONE + (7 - i) * .05, .5) if i >= 4 else 0; q = 1 if i % 2 else -1
        put(o, (1.62 + q * 1.1 * g, .1, .1 + i * .2 + 1.4 * math.sin(math.pi * g * .6) + .16 * (1 - a)), a > .02 and g < .98, a * (1 - .7 * g)); o.rotation_euler = (g * 4, g * 3, 0)
    # びんは「買っていた」で出て、「自分たちの工場で」で去る
    for i, (r, f) in enumerate(JAR):
        q = -1 if i == 0 else 1; a = back(t, OPEN + .35 + i * .12 + .2, .4); o = ease(t, AWAY + .18, .5)
        put(r, (q * (1.72 + 3.2 * o), -.35, .0 + hop(t, AWAY + .15, .5, .4)), a > .02 and o < .98, a); f.set(t, sad=t > AWAY, ph=i)
    # 壁
    op = ease(t, AWAY - .1, 1.0) - ease(t, s[5] - .35, .7) + ease(t, s[6] - .45, .8) - ease(t, HOME + .05, .85)
    for q, o in zip((-1, 1), DOOR): o.location.x = q * 3.7 * op
    for q, o in zip((-1, 1), LAMP): o.location.x = q * (1.9 + .9 * op); o.location.z = 1.6 * (ease(t, INTO, .7) - ease(t, s[5] - .3, .7))
    # 工場の皿：左のタンクで白いソース、右で赤いソース
    span = ND * GAP; pour = [0, 0]
    for i, (r, ri, be, sa) in enumerate(BELT):
        x = (t * V + i * GAP) % span - span / 2; r.location = (x, BY, BZ - .05)
        be.hide_render = x < -1.35; sa.hide_render = x < 1.35
        for j, tx in enumerate((-1.35, 1.35)): pour[j] = max(pour[j], cl(1 - abs(x - tx) / .5))
    for i, o in enumerate(RIB): o.location.x = (t * V + i * .6) % 14.4 - 7.2
    for (r, f, st, x), p in zip(TANK, pour):
        st.location = (x, BY + .1, 1.13); st.scale = (max(.01, p), max(.01, p), 1.05) if p > .05 else (.001,) * 3
        r.location.z = -.06 * p + .04 * abs(math.sin(t * 6)); f.set(t, ph=x)
    # 同じ皿をまとめて作るほど、費用のコインが減る
    for i, o in enumerate(CC):
        a = back(t, s[4] - .35 + i * .03, .3); g = ease(t, SH + (8 - i) * .33, .35) if i >= 4 else 0; f = 1 - ease(t, s[5] - .3, .2)
        put(o, (1.5 + 1.0 * g, 5.6, .34 + i * .18 + .5 * math.sin(math.pi * g)), a > .02 and g < .98 and f > .02, a * (1 - g) * f)
    # 昔と今の柱
    for i, (r, b, tb, tx) in enumerate(PIL):
        a = back(t, s[5] - .05 + i * .15, .45) - ease(t, s[6] - .3, .3); h = 2.55 if i == 0 else 1.54 + .16 * back(t, UP, .4)
        put(r, ((-1.72, 1.72)[i], 1.0, 0), a > .02, 1); b.scale = (1, 1, max(.01, h * a)); b.location.z = h * a / 2; tb.location = (0, -.3, h * a - .1)
        tb.scale = (max(.01, min(1, a)),) * 3
        if i: tx[0].hide_render, tx[1].hide_render = t > UP + .1, t <= UP + .1

run(update, dict(coin=(1.62, 0, 1.9), coinl=(1.62, -.4, .4), old=(-1.72, .9, 3.15), now=(1.72, .9, 2.35), jar=(0, -.35, 1.7), cc=(1.5, 5.6, 2.3), door=(0, 4, 5.4), front=(0, -.8, -.1)))
