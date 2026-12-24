"""空港の模型。奥が到着口、手前が荷物の受け取り場所。通路がぐんと伸びて、待つ時間が歩く時間に変わる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

FL, SHIRO, STEEL, RUB = mat("D3DBEC", .4, coat=.3), mat("FFFFFF", .35, coat=.4), mat("AEB8C8", .35, .4), mat("3A3F52", .6)
GLASS, BLU, YEL = mat("BFE3FF", .15, emit=.3, coat=1), mat("2F6BFF", .4, coat=.4), mat("FFC93C", .4, emit=.3)
box((120, 120, .3), (0, 0, -.6), mat("86CFA3", .9), bevel=0); box((26, 16, .1), (0, 9.5, -.42), mat("707A90", .8), bevel=.03)
for x in range(-5, 6): box((1.1, .14, .03), (x * 2.2, 5.2, -.36), SHIRO, bevel=0)

# 到着口（y=-1.6 が手前のふち）
box((6.2, 4.2, .4), (0, .5, -.2), FL, bevel=.08); WL = mat("FFD9C7", .7)
for q in (-1, 1): box((2.2, .25, 2.5), (q * 2.0, 2.4, 1.25), WL); box((1.3, .06, 1.1), (q * 2.0, 2.25, 1.35), GLASS)
box((6.2, .3, .75), (0, 2.4, 2.75), BLU); text("到着口", .5, (0, 2.22, 2.75), SHIRO); box((1.8, .1, 2.3), (0, 2.55, 1.15), mat("4B5570", .6))
# まわりの景色
for i in range(46):
    x, y = random.choice((-1, 1)) * random.uniform(4.6, 9.5), random.uniform(-24, 0); k = random.uniform(.8, 1.4)
    if i % 7 == 0: h = random.uniform(1, 2); box((1.5, 1.4, h), (x * 1.1, y, h / 2 - .45), mat(random.choice(("FFB4A2", "A0C4FF", "CDB4DB", "FFD166")), .6), bevel=.08); box((1.3, 1.2, .1), (x * 1.1, y, h - .42), SHIRO)
    else: cyl(.07 * k, .5 * k, (x, y, -.25), mat("8A5A3B", .8), v=10); ball(.4 * k, (x, y, .2 * k), mat(("3FA76A", "56BF7E")[i % 2], .8), seg=16)
# 飛行機
PL = empty((0, 8.4, 2.3)); ball(1.25, (0, 0, 0), SHIRO, PL, (1, 2.6, 1), 36); ball(1.0, (0, -1.6, -.62), BLU, PL, (1.02, 1.6, .7), 24)
for q in (-1, 1):
    box((4.6, 1.3, .16), (q * 3.0, .5, -.25), SHIRO, PL, .07); cyl(.42, 1.1, (q * 2.6, -.2, -.75), BLU, PL, .08, (math.pi / 2, 0, 0)); box((1.6, .7, .12), (q * 1.1, 3.0, .4), SHIRO, PL, .05)
prism([(-.6, 0), (.6, 0), (.5, 1.7), (.0, 1.7)], .16, (0, 3.0, .8), BLU, PL).rotation_euler = (0, 0, math.pi / 2)
PF = Face(PL, 0, -2.98, .38, 2.1)

# 通路のタイル（到着口から手前へ）
NT = 30; TL = .5; TILE = []
for i in range(NT):
    r = empty(HIDE); box((2.7, .5, .34), (0, 0, -.17), FL, r, 0); box((.9, .5, .03), (0, 0, .012), mat("7C8AA5", .5) if i % 2 else mat("93A1BB", .5), r, .0)
    for q in (-1, 1): box((.12, .47, .55), (q * 1.3, 0, .27), GLASS, r, .03); box((.16, .5, .08), (q * 1.3, 0, .57), BLU, r, .02)
    if i % 6 == 3:
        for q in (-1, 1): cyl(.2, .3, (q * 1.75, 0, .0), mat("FF9F6B", .6), r, .03); ball(.33, (q * 1.75, 0, .4), mat("3FA76A", .8), r, seg=16)
    TILE.append(r)

# 受け取り場所
P = empty(); box((6.2, 4.0, .4), (0, 0, -.2), FL, P, .08)
HX, HR = 1.55, .72
def oval(u, r=HR):
    a, b = 2 * HX, math.pi * r; s = (u % 1) * (2 * a + 2 * b)
    if s < a: return HX - s, -r
    s -= a
    if s < b: g = s / r; return -HX - r * math.sin(g), -r * math.cos(g)
    s -= b
    if s < a: return -HX + s, r
    g = (s - a) / r; return HX + r * math.sin(g), r * math.cos(g)
def cap(r, h, z, m, bev=.04): return prism([oval(i / 48, r) for i in range(48)], h, (0, 0, z), m, P, bev)
for r, h, z, m in ((1.08, .5, .25, STEEL), (1.02, .06, .53, RUB), (.44, .5, .55, SHIRO)): o = cap(r, h, z, m); o.rotation_euler = (math.pi / 2, 0, 0)
SLAT = [box((.05, .52, .03), (0, 0, .57), STEEL, P, 0) for _ in range(30)]
for q in (-1, 1): cyl(.07, 3.3, (q * 2.75, 1.88, 1.65), STEEL, P)
box((5.8, .22, .8), (0, 1.88, 3.45), mat("1F2A48", .4), P); text("荷物 受け取り", .5, (0, 1.75, 3.45), YEL, P)

def suit(c, d):
    r = empty(); m = mat(c, .3, coat=.7); box((.62, .34, .74), (0, 0, .46), m, r, .1)
    for x in (-.2, .2): box((.05, .36, .72), (x, 0, .46), mat(d, .4), r, .02); cyl(.06, .1, (x, 0, .06), RUB, r, .01, (0, math.pi / 2, 0), 12)
    line([(-.14, 0, .8), (-.14, 0, 1.02), (.14, 0, 1.02), (.14, 0, .8)], .03, RUB, r)
    return r, Face(r, 0, -.19, .52, .72)
SUIT = [suit(*c) for c in (("FF5A5F", "D93A45"), ("FFC93C", "E0A300"), ("2EC4B6", "1C9A8E"), ("8338EC", "6320C0"))]

def person(c, hair, k=1):
    r = empty(); b = empty((0, 0, 0), r); sk = mat("FFCF9E", .5)
    ball(.42, (0, 0, .55), mat(c, .5), b, (1, .8, 1.15), 24); ball(.42, (0, 0, 1.28), sk, b, seg=28); ball(.445, (0, .09, 1.38), mat(hair, .6), b, (1, .95, .9), 24)
    f = Face(b, 0, -.4, 1.24, .82); red = ball(.424, (0, -.005, 1.28), mat("FF6B5E", .5), b, seg=28)
    ft = [ball(.14, (q * .18, -.04, .09), mat("22304F", .5), r, (1, 1.4, .7), 14) for q in (-1, 1)]
    return r, b, f, ft, red
COLS = [("3A86FF", "5B3A29"), ("FF8FAB", "2B2430"), ("7BC950", "8A5A3B"), ("FF9F1C", "3A2A22")]
MEN = [person(*c) for c in COLS]
PUFF = [ball(1, HIDE, mat("FF5A4D", .7, emit=.3), seg=12) for _ in range(16)]

# 「歩く」と「待つだけ」の比較（別の場所に置く）
Z = 60; box((14, 14, .3), (Z, 0, -.35), mat("BDE0FE", .9), bevel=0); WLL = box((14, .3, 14), (Z, 4, 5), mat("BDE0FE", .9), bevel=0)
box((2.3, 2.4, .3), (Z - 1.35, 0, -.05), mat("19C37D", .5, coat=.3), bevel=.1); box((2.3, 2.4, .3), (Z + 1.35, 0, -.05), mat("FF5A5F", .5, coat=.3), bevel=.1)
TREAD = [box((1.1, .1, .03), HIDE, SHIRO, bevel=0) for _ in range(5)]
TW = [person(*COLS[0]), person(*COLS[3])]
def clock(c):
    r = empty(); cyl(.62, .2, (0, 0, 0), mat(c, .4, coat=.5), r, .05, (math.pi / 2, 0, 0)); cyl(.52, .1, (0, -.08, 0), SHIRO, r, .02, (math.pi / 2, 0, 0))
    for i in range(12): a = i * math.pi / 6; box((.04, .02, .09), (.43 * math.sin(a), -.14, .43 * math.cos(a)), RUB, r, 0).rotation_euler = (0, a, 0)
    h = empty((0, -.16, 0), r); box((.055, .02, .36), (0, 0, .16), RUB, h, 0); g = empty((0, -.17, 0), r); box((.07, .02, .24), (0, 0, .1), mat("FF2D6F", .4), g, 0)
    return r, h, g
CK = [clock("19C37D"), clock("FF5A5F")]

area((-7, -14, 15), (0, -5, 0), 7, 1500, (1, .95, .88)); area((8, -20, 14), (0, -14, 0), 7, 1000, (.95, .95, 1)); area((8, 3, 11), (0, 0, 0), 5, 500, (.88, .94, 1)); area((0, -34, 9), (0, -17, 1), 6, 1300, (1, .97, .93)); area((0, -17, 7), (0, -3, 1), 4, 350, (1, .97, .93)); area((Z - 3, -7, 8), (Z, 0, 1), 5, 800, (1, .97, .92))

NEAR, MID, FAR = .5, 2.5, 15
a0 = S[0] + D[0] * .66; EXT = S[3] + .55; RW = S[6] + D[6] - .02
LK = [(0, (NEAR,)), (a0, (NEAR,)), (a0 + 1.3, (FAR,)), (S[2] - .85, (FAR,)), (S[2] - .1, (MID,)), (EXT, (MID,)), (EXT + 1.3, (FAR,)), (RW, (FAR,)), (RW + .8, (NEAR,))]
C0 = ((0, -2.9, 1.15), (0, -14.6, 6.6)); WIDE = ((0, -12.0, 0), (0, -30.5, 24.0)); C2 = ((0, -4.4, .9), (0, -17.2, 10.2)); C4 = ((0, -19.4, .9), (0, -31.6, 7.6))
MOVES = [(a0 - .1, 1.4, WIDE), (S[2] - .85, .9, C2), (EXT - .05, 1.4, WIDE), (S[4] + .9, 1.3, C4), (S[6] + D[6] * .4, 1.2, WIDE), (RW, .85, C0)]
CMP = (S[5] - .05, S[6] - .1); ZC = ((Z, 0, 1.45), (Z, -11.6, 3.3))
W0, W1 = S[2] + D[2] * .22, S[2] + D[2] * .5          # 1分歩く
G0, G1 = EXT + 1.35, S[4] + D[4] * .5                 # 約6倍歩く
BAG = S[4] + D[4] * .42; GRAB = S[4] + D[4] * .62
json.dump(dict(slide=a0, ext=EXT, back=S[2] - .85, w0=W0, w1=W1, g0=G0, g1=G1, bag=BAG, grab=GRAB, rw=RW, cmp=CMP), open(f"{W}/events.json", "w"))
GX = [-2.1, -.7, .7, 2.1]; py = lambda t: -1.6 - keyed(t, LK)[0] - 2.0
POS = dict(claim=Vector((0, 0, 0)), man=Vector((0, 0, 0)))

def walker(m, t, x, y, amt, sad, i, red=0, sc_=1.1, jump=0, turn=0):
    r, b, f, ft, rd = m; r.location = (x, y, 0); r.scale = (sc_,) * 3
    b.location.z = .13 * abs(math.sin(t * 10 + i)) * amt + jump; b.rotation_euler = (0, .07 * math.sin(t * 10 + i) * amt, turn)
    for j, o in enumerate(ft): o.location.z = .09 + .15 * max(0, math.sin(t * 10 + i + j * math.pi)) * amt + jump
    f.set(t, sad=sad, ph=i); rd.hide_render = not red

def update(t):
    cmpr = CMP[0] <= t < CMP[1]
    look(*(ZC if cmpr else cams(t, C0, MOVES)))
    y0 = py(t); P.location = (0, y0, 0); edge = y0 + 2.0; POS["claim"] = Vector((0, y0, 3.4))
    for i, r in enumerate(TILE):
        y = -1.6 - (i + .5) * TL; k = cl((y + TL / 2 - edge) / .25); r.location = (0, y, -.45 * (1 - k)) if k > 0 else HIDE
    PL.location.z = 2.3 + .05 * math.sin(t * 2 * math.pi / END * 6); PF.set(t, ph=3)
    # 人
    angry0 = t < a0 + .15 or t > RW + .3
    for i, m in enumerate(MEN):
        gate = (GX[i] * .95, -1.2); lag = i * .07
        def wait(): return GX[i] * .95, y0 + 1.42
        x, y = gate; amt = 0; sad = red = False; jump = 0
        if t < S[2] - .2: sad = t < S[1]; red = angry0; jump = .16 * abs(math.sin(t * 9 + i * 1.3)) if angry0 else hop(t, a0 + .1 + lag, .4, .45)
        elif t < S[3] + .05:
            e = ease(t, W0 + lag, W1 - W0); x, y = mix(gate, wait(), e); lane = 4 * e * (1 - e); x *= 1 - .62 * lane; amt = 1 if 0 < e < 1 else 0
            u = (t - W1) / (S[3] - W1); sad = u > .15; red = u > .5; jump = .14 * abs(math.sin(t * 9 + i * 1.3)) if red else 0
        elif t < G0 + lag: e = ease(t, S[3] + .05, .45); x, y = mix((gate[0], -1.6 - MID - 2 + 1.42), gate, e); jump = .8 * math.sin(math.pi * e) + hop(t, EXT + .2 + lag, .4, .3)
        elif t < RW:
            e = cl((t - G0 - lag * 2.4) / (G1 - G0)); x, y = mix(gate, wait(), e); x *= 1 - .62 * min(1, 6 * e, 7 * (1 - e)); y -= (0, .25, -.25, .1)[i] * math.sin(math.pi * e) * 5; amt = 1 if e < 1 else 0
            jump = hop(t, GRAB + lag * 2, .4, .4) + hop(t, GRAB + .5 + lag * 2, .4, .3) + (hop(t, S[6] + 1.5 + lag * 3, .4, .3))
        else: e = ease(t, RW, .8); x, y = mix((GX[i] * .95, -1.6 - FAR - .58), gate, e); sad = red = angry0; jump = .16 * abs(math.sin((t - END) * 9 + i * 1.3)) if angry0 else 0
        walker(m, t, x, y, amt, sad, i, red, 1.1, jump)
        if i == 1: POS["man"] = Vector((x, y, 2.5))
        for j in range(4):                                # 怒りの湯気
            u = ((t * 1.3 + j * .25 + i * .13) % 1); o = PUFF[i * 4 + j]; s = .16 * math.sin(math.pi * u) ** .6
            o.location = (x + (.34 + .3 * u) * (1 if j % 2 else -1), y - .1, 1.75 + .75 * u) if red else HIDE; o.scale = (max(s, .001),) * 3
    # ベルトと荷物
    for i, o in enumerate(SLAT):
        u = i / 30 + t * 6 / END / 2 % 1; x, y = oval(u, .73); x2, y2 = oval(u + .004, .73); o.location = (x, y, .565); o.rotation_euler = (0, 0, math.atan2(y2 - y, x2 - x))
    for i, (r, f) in enumerate(SUIT):
        f.set(t, ph=i * .8); r.rotation_euler = (0, 0, 0)
        if BAG - .1 < t < RW + .1:
            k = max(.001, back(t, BAG + i * .13, .35)); g = ease(t, GRAB + i * .16, .45); x, y = GX[i] * .62, y0 - .72; bob = .06 * abs(math.sin(t * 6 + i))
            gx, gy = GX[i] * .95 + .0, y0 - 1.62; r.scale = (1.05 * k,) * 3
            r.location = (x + (gx - x) * g, y + (gy - y) * g, .56 * (1 - g) + bob + .75 * math.sin(math.pi * g) + hop(t, S[6] + 1.5 + i * .2, .4, .3))
        else: r.location = HIDE
    # 比較
    walker(TW[0], t, Z - 1.35, .1, 1, False, 0, 0, 1.35); w = cl((t - S[5] - D[5] * .33) / (D[5] * .5))
    walker(TW[1], t, Z + 1.35, .1, 0, t > S[5] + D[5] * .3, 3, w > .55, 1.35, .05 * abs(math.sin(t * 9)) * (w > .55))
    for i, o in enumerate(TREAD): o.location = (Z - 1.35, 1.0 - ((i / 5 + t * 1.1) % 1) * 2.1, .11)
    for i, (r, h, g) in enumerate(CK):
        k = .72 if i == 0 else .72 + .95 * ease(t, S[5] + D[5] * .36, D[5] * .5); r.scale = (k,) * 3
        r.location = (Z + (-1.35, 1.35 - .25 * (k - .72))[i], .2, 2.75 + k * .66 + .03 * math.sin(t * 5)); v = (5.5, 1.1)[i]; h.rotation_euler = (0, t * v, 0); g.rotation_euler = (0, t * v / 12 + 2, 0)
        r.rotation_euler = (0, .05 * math.sin(t * 20) * (i == 1 and w > .5), 0)

run(update, dict(claim=lambda: POS["claim"], man=lambda: POS["man"], mid=(1.3, -9, .5), w=(Z - 1.35, -1.2, -.2), n=(Z + 1.35, -1.2, -.2)))
