"""夕方の駄菓子屋。日めくりの年が進むあいだ10円を守り、そのぶん「信頼」の貯金箱がふくらむ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WOOD, WOOD2, CREAM, GOLD = mat("9A6236", .5, coat=.25), mat("6E4226", .6), mat("FFF4DC", .5), mat("F2B632", .28, metal=.55)
INK, RED, COP, WARM = mat("1B1D2A", .5), mat("C9302C", .5), mat("B8683A", .35, metal=.5), mat("FFD48A", .5, emit=3)
PUFF, CRUMB, TEAL, YEL = mat("EDB458", .75), mat("D08F35", .8), mat("1F8A8A", .3, coat=.6), mat("FFD23F", .35, coat=.5)
bg.inputs[0].default_value = (1, .8, .68, 1); bg.inputs[1].default_value = .34

# ---------- 店 ----------
box((9, 3.6, .25), (0, 1.0, -.125), WOOD, bevel=.06); box((9, .15, 4), (0, -.7, -2.2), WOOD2, bevel=0)
for i in range(19): box((.04, .04, 3.9), (-4.3 + i * .48, -.79, -2.2), mat("54301B", .7), bevel=0)
box((30, 6, .2), (0, -3, -4.2), mat("4A3428", .8), bevel=0)
box((12, .2, 13), (0, 4.2, 3), mat("B98A5B", .8), bevel=0)
for i in range(25): box((.03, .03, 13), (-6 + i * .5, 4.09, 3), mat("8F6540", .8), bevel=0)
# 夕焼けの障子窓
box((2.7, .12, 3.6), (0, 4.08, 2.6), WOOD2, bevel=.03)
for k, (z, c) in enumerate(((1.45, "FFB066"), (2.6, "FF9A5C"), (3.75, "F27E63"))): box((2.44, .1, 1.17), (0, 4.03, z), mat(c, .8, emit=.55), bevel=0)
ball(.42, (.72, 4.0, 3.0), mat("FFE3A0", .6, emit=1.6), scale=(1, .1, 1))
for x in (-.6, 0, .6): box((.05, .06, 3.4), (x, 3.95, 2.6), WOOD2, bevel=0)
for z in (1.45, 2.03, 2.6, 3.18, 3.75): box((2.44, .06, .05), (0, 3.95, z), WOOD2, bevel=0)
CAN = [mat(c, .35, coat=.5) for c in ("E4572E", "F3A712", "4FA3A5", "D65C8A", "7BA05B", "F6D365", "8E7CC3")]
for q in (-1, 1):
    for r, z in enumerate((.75, 2.05, 3.35, 4.65)):
        box((2.5, .8, .1), (q * 2.85, 3.7, z), WOOD, bevel=.02)
        for i in range(3):
            x = q * (1.98 + i * .78); m = CAN[(i * 2 + r * 3 + (q > 0)) % 7]
            if (i + r) % 3: cyl(.31, .72, (x, 3.6, z + .42), m, bevel=.07, v=28); cyl(.26, .13, (x, 3.6, z + .84), RED if m is not CAN[0] else GOLD, bevel=.03, v=28); box((.36, .05, .22), (x, 3.28, z + .42), CREAM, bevel=.02)
            else:
                box((.66, .5, .5), (x, 3.6, z + .3), m, bevel=.03); box((.5, .03, .3), (x, 3.34, z + .3), CREAM, bevel=.02)
                for k in range(3): cyl(.075, .5, (x - .2 + k * .2, 3.6, z + .72), CAN[(k + r + i) % 7], bevel=.03, v=14)
for i in range(7): box((1.12, .06, 1.1), (-3.6 + i * 1.2, 2.9, 6.55), RED, bevel=.02)
box((9, .1, .1), (0, 2.9, 7.12), WOOD2, bevel=0)
for x in (-1.75, 1.75): cyl(.018, 3, (x, 1.7, 6.3), INK, v=8, bevel=0); cyl(.3, .16, (x, 1.7, 4.82), mat("2F4B45", .4, coat=.4), bevel=.05, v=28); ball(.17, (x, 1.7, 4.68), WARM)
# 手前の菓子箱
for q in (-1, 1):
    for k in range(2):
        b = empty((q * (2.75 + k * .1), .2 + k * 1.0, k * .28)); box((1.1, .8, .34), (0, 0, .17), CAN[(k * 2 + (q > 0)) % 7], b, .03)
        for i in range(8): ball(.13, (-.4 + i % 4 * .26, -.18 + i // 4 * .34, .4), CAN[(i + 2 + k) % 7], b, seg=14)

# ---------- 主役：コーンのお菓子 ----------
def stick():
    r = empty(); b = empty(parent=r)
    n = 40; prof = [(.40, 1.2), (.445, 1.35), (.45, 1.9), (.445, 2.35), (.40, 2.52), (.30, 2.58), (.19, 2.53), (.15, 2.3), (.0, 2.28)]
    vs, fs = [], []
    for k, (q, z) in enumerate(prof):
        for i in range(n):
            a = 2 * math.pi * i / n; w = 1 + (.018 * math.sin(a * 7 + z * 5) + .014 * math.sin(a * 4 - z * 9)) * (q > .25); vs.append((q * w * math.cos(a), q * w * math.sin(a), z))
        if k: fs += [((k - 1) * n + i, (k - 1) * n + (i + 1) % n, k * n + (i + 1) % n, k * n + i) for i in range(n)]
    me = bpy.data.meshes.new("s"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("s", me); sc.collection.objects.link(o); fin(o, PUFF, b)
    cyl(.14, .02, (0, 0, 2.4), mat("5E3A14", .9), b, 0)
    for i in range(46):
        a, z = random.uniform(0, 6.283), random.uniform(1.4, 2.5)
        if math.sin(a) < -.6 and z < 2.2: continue
        ball(random.uniform(.02, .045), (.445 * math.cos(a), .445 * math.sin(a), z), CRUMB, b, seg=8)
    cyl(.47, 1.3, (0, 0, .68), TEAL, b, .05); cyl(.478, .5, (0, 0, .72), YEL, b, .01); cyl(.48, .07, (0, 0, .2), RED, b, .01); cyl(.48, .07, (0, 0, 1.18), RED, b, .01)
    for i in range(12):   # 破いた袋のふち
        a = 2 * math.pi * i / 12; e = prism([(-.13, 0), (.13, 0), (.02, .2 + .07 * (i % 2))], .02, (.48 * math.cos(a), .48 * math.sin(a), 1.3), TEAL, b, 0); e.rotation_euler = (-.35, 0, a + math.pi / 2)
    text("コーン", .23, (0, -.5, .72), RED, b)
    return r, b, Face(b, 0, -.44, 1.86, .95, cheeks=False)
UM, UB, UF = stick()
def board(w, h, s, states, frame):
    r = empty(); box((w, .1, h), (0, 0, 0), frame, r, .06); box((w - .14, .04, h - .14), (0, -.05, 0), CREAM, r, .03); cyl(.045, 1.1, (0, .08, -.75), WOOD2, r, .01, v=14)
    return r, [text(a, s, (0, -.08, -.01), m, r) for a, m in states]
PB, PT = board(1.36, .78, .56, [("10円", INK), ("12円", RED), ("15円", RED)], GOLD)
TEN = empty(); cyl(.52, .13, (0, 0, .52), COP, TEN, .03, (math.pi / 2, 0, 0), 48); cyl(.44, .15, (0, 0, .52), mat("CE8250", .35, metal=.45), TEN, .01, (math.pi / 2, 0, 0), 48); text("10", .36, (0, -.09, .68), INK, TEN); TF = Face(TEN, 0, -.08, .4, .6, cheeks=False)

# ---------- 日めくり ----------
CAL = empty(); box((2.5, .12, 2.1), (0, 0, 0), CREAM, CAL, .04); box((2.5, .16, .42), (0, -.01, 1.0), RED, CAL, .04)
for x in (-.7, .7): cyl(.05, .3, (x, -.08, 1.2), GOLD, CAL, .01, v=14); cyl(.012, 6, (x, 0, 4.2), INK, CAL, 0, v=6)
YRS = list(range(1979, 2027)); YT = [text(str(y), .86, (0, -.09, -.12), RED if y >= 2022 else INK, CAL) for y in YRS]
PAGE = [empty(parent=CAL) for _ in range(3)]
for p in PAGE: box((2.4, .015, 1.65), (0, 0, -.83), mat("FFFDF4", .6), p, 0)

# ---------- 信頼の貯金箱 ----------
PIG = empty(); PK = mat("F2A0A0", .3, coat=.7); PK2 = mat("E07F86", .4, coat=.5)
ball(.8, (0, 0, .92), PK, PIG, (1.08, .95, .95), 40); box((.5, .1, .04), (0, 0, 1.69), INK, PIG, 0)
for x in (-.42, .42):
    for y in (-.35, .35): cyl(.17, .4, (x, y, .2), PK, PIG, .05, v=20)
    e = prism([(-.17, 0), (.17, 0), (0, .3)], .1, (x * .95, -.38, 1.5), PK2, PIG, .03); e.rotation_euler = (-.3, x * .5, 0)
ball(.24, (0, -.74, .98), PK2, PIG, (1.15, .6, .85)); [ball(.045, (x, -.885, .98), INK, PIG, (1, .5, 1.4), 10) for x in (-.09, .09)]
GF = Face(PIG, 0, -.68, 1.22, 1.25, cheeks=False)
for m in GF.m: m.location = (0, -.11, -.32)
box((1.16, .06, .54), (0, -.76, .4), GOLD, PIG, .05); box((1.06, .03, .44), (0, -.79, .4), CREAM, PIG, .03); text("信頼", .42, (0, -.815, .4), RED, PIG)
TR = [cyl(.2, .06, HIDE, GOLD, bevel=.015, v=28) for _ in range(9)]
# 値段のコイン：10枚に、赤い5枚が乗る
ST = [cyl(.4, .13, HIDE, COP if i < 10 else RED, bevel=.03, v=36) for i in range(15)]

# ---------- お客さん ----------
def guest(c, hair, k):
    r = empty(); b = empty(parent=r); sk = mat("F2C096", .55)
    ball(.42, (0, 0, .55), mat(c, .6), b, (1, .85, 1.15), 28); ball(.38, (0, 0, 1.22), sk, b, seg=28); ball(.41, (0, .07, 1.31), mat(hair, .6), b, (1, .97, .9), 28)
    hs = [ball(.1, (q * .46, -.12, .7), sk, b, seg=14) for q in (-1, 1)]; r.scale = (k,) * 3
    return r, b, Face(b, 0, -.345, 1.18, .85, cheeks=False), hs
GU = [guest("5B6C8F", "2B2430", 1.2), guest("A8573F", "5B3A29", 1.1), guest("3F6F62", "8A8A92", 1.15), guest("C08A3E", "33241E", 1.15)]; GX = (-1.95, -.85, .85, 1.95)
hp = [(.031 * 16 * math.sin(a) ** 3, .031 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in [2 * math.pi * i / 28 for i in range(28)]]
HRT = [prism(hp, .14, HIDE, mat("F0506E", .35, coat=.5, emit=.15), None, .03) for _ in range(9)]

area((-4, -6, 6), (0, 0, 1), 3.5, 500, (1, .82, .6)); area((5, -5, 4), (0, .3, 1), 4, 200, (.8, .78, 1)); area((0, 1.6, 6.6), (0, 3.6, 2), 3.5, 120, (1, .74, .48))

# ---------- 流れ ----------
C0 = ((0, 0, 1.55), (0, -7.2, 2.7)); YR = ((0, .8, 2.25), (0, -10.2, 3.2)); STK = ((0, .2, 1.65), (0, -8.8, 3.0)); CHR = ((0, .8, 2.0), (0, -9.8, 3.1)); PG = ((.45, .4, 2.15), (.3, -9.9, 3.1)); WIDE = ((0, 1.0, 2.35), (0, -11.6, 4.0))
s, d = S, D
FL0 = s[0] + d[0] * .56; BK = s[1] - .2; RUN0 = s[1] + d[1] * .36; RUN1 = s[1] + d[1] * .97
Y22 = s[2] + d[2] * .12; T12 = s[2] + d[2] * .4; Y24 = s[2] + d[2] * .56; T15 = s[2] + d[2] * .8
ADD = s[3] + d[3] * .28; ANG = s[3] + d[3] * .52; JOY = s[4] + d[4] * .4; FILL = s[5] + .1; HOME = s[6] + d[6] * .5
MOVES = [(s[1] - .3, .8, YR), (s[3] - .3, .7, STK), (s[4] - .25, .7, CHR), (s[5] - .3, .8, PG), (s[6] - .3, .8, WIDE), (HOME, 1.1, C0)]
json.dump(dict(flip=FL0, run0=RUN0, run1=RUN1, y22=Y22, t12=T12, y24=Y24, t15=T15, add=ADD, ang=ANG, joy=JOY, fill=FILL, home=HOME), open(f"{W}/events.json", "w"))
def put(o, p, on=True, k=1): o.location = p if on else HIDE; o.scale = (max(.001, k),) * 3
def year(t):
    if t < RUN0: return 0
    if t < Y22: return min(42, int(43 * cl((t - RUN0) / (RUN1 - RUN0))))
    if t < Y24: return 43
    if t < s[5] - .1: return 45
    if t < s[6] - .35: return min(42, int(43 * cl((t - FILL) / (d[5] * .55))))
    return 47

def update(t):
    look(*cams(t, C0, MOVES))
    far = 1 - ease(t, s[1] - .3, .7) + ease(t, HOME, .8)
    # 主役
    bob = .05 * abs(math.sin(math.pi * (t if t < s[1] else t - END) / .5)) if t < s[1] or t > HOME + 1 else 0
    shy = ease(t, T12, .3) - ease(t, JOY - .1, .4)
    UM.location = (0, 0, .02 + bob + hop(t, FL0 + .05, .4, .25) + hop(t, JOY, .45, .45) + hop(t, JOY + .6, .4, .3) + hop(t, s[6] + d[6] * .8, .4, .22)); UF.set(t, sad=T12 < t < JOY)
    UB.rotation_euler = (.13 * shy, .035 * math.sin(t * 2.4) + .02 * math.sin(t * 34) * (ANG < t < JOY), .22 * math.sin(t * 1.3) * (t < s[1]) - .35 * (ease(t, s[5] - .2, .5) - ease(t, s[6] - .2, .5)) * -1)
    # 値札
    def turn(a): return ease(t, a, .32)
    e = turn(FL0) + turn(BK) + turn(T12) + turn(T15)
    n = 2 if FL0 + .14 < t < BK + .14 or t > T15 + .14 else 1 if t > T12 + .14 else 0
    for i, x in enumerate(PT): x.hide_render = i != n
    L = ease(t, s[1] - .3, .6) - ease(t, HOME + .1, .7); PB.location = (.97 - 2.22 * L, -.35 - .5 * math.sin(math.pi * L), 1.22 + hop(t, T12, .3, .2) + hop(t, T15, .3, .25)); PB.rotation_euler = (0, 0, 2 * math.pi * e); PB.scale = (.88 + .12 * L,) * 3
    put(TEN, (-1.06 - 2.6 * (1 - far), -.25, .02 + bob * .8), far > .02, 1); TF.set(t, ph=1)
    if t > HOME: put(TEN, (-1.06 - 2.6 * (1 - far), -.25, .02 + bob * .8), far > .02, 1)
    # 日めくり
    c = back(t, s[1] - .15, .6) - ease(t, s[3] - .3, .4) + back(t, s[5] - .25, .5) - ease(t, HOME, .6); CAL.location = (0, 2.5, 4.35 + 5 * (1 - c))
    y = year(t)
    for i, x in enumerate(YT): x.hide_render = i != y
    spin = RUN0 < t < RUN1 or FILL < t < FILL + d[5] * .55
    for i, p in enumerate(PAGE):
        u = (t * 5 + i / 3) % 1; one = [cl((t - a) / .3) for a in (Y22 - .02, Y24 - .02, s[6] - .37)]
        v = u if spin else next((w for w in one if 0 < w < 1), 0) if i == 0 else 0
        p.location = (0, -.13, .78); p.rotation_euler = (-math.pi * (.45 + .5 * v if spin else .95 * v), 0, 0); p.scale = (1, 1, 1) if v > 0 else (.001,) * 3
    # 貯金箱：年が進むほどふくらむ
    tr = .7 * ease(t, RUN0, RUN1 - RUN0) if t < s[5] - .3 else .7 + .3 * ease(t, FILL, d[5] * .75)
    a = back(t, s[1] - .1, .5) - ease(t, s[3] - .3, .35) + back(t, s[5] - .3, .5) - ease(t, HOME, .5)
    k = (.72 + .5 * tr) * max(0, a); pulse = 1 + .05 * abs(math.sin(t * 10)) * spin; PIG.location = (1.72, .35 - .15 * (t > s[5] - .3), .02 + hop(t, s[5] + d[5] * .8, .4, .25) + hop(t, s[6] + d[6] * .25, .4, .2)) if k > .02 else HIDE
    PIG.scale = (max(.001, k * pulse), max(.001, k * pulse), max(.001, k / pulse)); GF.set(t, ph=3)
    for i, o in enumerate(TR):
        u = (t * 2.2 + i / 9 * 3) % 3; on = spin and u < 1
        put(o, (1.72 + (1 - u) * (-.5 + .12 * i), .3, 1.7 * k + 2.3 * (1 - u * u)), on); o.rotation_euler = (math.pi / 2, u * 5 + i, 0)
    # コインの山（10枚＋5枚）
    f = 1 - ease(t, s[4] - .3, .3)
    for i, o in enumerate(ST):
        b = s[3] - .1 + i * .025 if i < 10 else ADD + (i - 10) * .11; e = ease(t, b, .22)
        put(o, (1.42, -.1, .09 + i * .135 + 1.6 * (1 - e) ** 2), t > b and f > .02, f)
    # お客さん：だまって見つめて、そのあと応援
    for i, (r, b, f, hs) in enumerate(GU):
        up = back(t, ANG + i * .07, .45) - ease(t, s[5] - .3, .35) + back(t, s[6] - .25 + i * .06, .5) - ease(t, HOME, .45)
        r.location = (GX[i], 1.75 + .25 * (i in (1, 2)), -2.6 + 3.25 * up + .35 * (i in (1, 2)) * up) if up > .02 else HIDE
        j = JOY < t < s[5] or s[6] < t < HOME; b.location.z = .22 * abs(math.sin(t * 7 + i * .9)) * j; b.rotation_euler = (0, .09 * math.sin(t * 7 + i) * j, 0)
        for h in hs: h.location.z = 1.5 + .12 * math.sin(t * 14 + i) if j else .7
        f.set(t, sad=t < JOY, ph=i)
    for i, o in enumerate(HRT):
        u = ((t - JOY) * .75 + i * .37) % 1; on = JOY < t < s[5] - .25 or s[6] + .1 < t < HOME - .1; x = (-2.2, -1.5, -.75, .7, 1.45, 2.15, -1.9, 1.1, 1.85)[i]
        put(o, (x + .15 * math.sin(u * 7 + i), 1.2, 2.5 + 2.2 * u), on, 1.0 * math.sin(math.pi * u) * (.6 + .1 * (i % 4)))

run(update, dict(pb=(-1.25, -.4, 1.75), st=(1.42, -.1, 2.15), pig=(1.72, .3, 2.45), cal=(0, 2.4, 5.6), ten=(-1.18, -.25, 1.2)))
