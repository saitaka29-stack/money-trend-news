"""赤いクリップが、交換のたびに大きな物へ。渡した品は、次の相手が大事に持っている"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

sun((.7, .15, .5), 3.1); paint = sky(); pi = math.pi
CS = [0, 4.18, 9.0, 13.66, 18.65, 22.86, 27.42]
def at(i, raw): return S[i] + (raw - CS[i]) / 1.08       # 元の声の秒 → 動画の秒
RED, WH, YE, GRN, BL, DK, MET, ORG = mat("F0283C", .3, coat=.6), mat("FFFFFF", .4), mat("FFC93A", .4, coat=.3), mat("2F9E6B", .4, coat=.3), mat("2F7BFF", .35, coat=.5), mat("2A2A33", .5), mat("C9D0DA", .25, .6), mat("FF8A2A", .4, coat=.4)
GLASS, PINKH = mat("BFE8FF", .15, coat=.6), mat("FF4F8B", .35, emit=.25, coat=.4)

def cone(r, h, loc, m, parent=None, rot=(0, 0, 0), v=20, r2=0):
    return fin(bm(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=v, radius1=r, radius2=r2, depth=h), loc, rot), m, parent, .02)
def arc(cx, cz, r, a, b, n=10): return [(cx + r * math.cos(a + (b - a) * i / n), 0, cz + r * math.sin(a + (b - a) * i / n)) for i in range(n + 1)]
def pine(x, y, k, parent):
    cyl(.14 * k, .6 * k, (x, y, .3 * k), mat("7A5236", .8), parent, v=10)
    for i in range(3): cone((.85 - .2 * i) * k, 1.0 * k, (x, y, (1.0 + .55 * i) * k), mat("2E8B63", .9), parent, v=14)
def pedestal(x, r, parent, c): cyl(r, .3, (x, 0, .15), WH, parent, .05, v=48); cyl(r * 1.05, .12, (x, 0, .08), c, parent, .03, v=48)
def heart(parent=None):
    pts = [(16 * math.sin(a) ** 3 / 34, (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 34) for a in [2 * pi * i / 28 for i in range(28)]]
    return prism(pts, .22, (0, 0, 0), PINKH, parent, .05)

# ---------- 交換される品（底が原点、顔つき） ----------
def clip(p):
    r = empty(parent=p)
    line([(-.25, 0, .55), (-.25, 0, 1.55)] + arc(0, 1.55, .25, pi, 0) + arc(-.125, .42, .375, 0, -pi) + arc(0, 1.7, .5, pi, 0) + [(.5, 0, .6)], .085, RED, r)
    return r, Face(r, 0, -.1, 1.12, 1.2)
def pen(p):
    r = empty(parent=p); ball(.5, (0, 0, .62), ORG, r, (1.5, .6, .95), 32); prism([(-.65, .62), (-1.25, 1.05), (-1.1, .62), (-1.25, .2)], .2, (0, 0, 0), YE, r)
    prism([(-.2, .95), (.25, .98), (-.1, 1.3)], .14, (0, 0, 0), YE, r); cone(.22, .5, (.95, 0, .62), MET, r, (0, pi / 2, 0)); cone(.05, .14, (1.22, 0, .62), DK, r, (0, pi / 2, 0))
    return r, Face(r, .18, -.31, .7, .85)
def knob(p):
    r = empty(parent=p); box((1.0, .16, 1.7), (0, .1, .85), mat("A9743F", .5, coat=.3), r, .08); cyl(.2, .3, (0, -.1, .95), MET, r, .02, (pi / 2, 0, 0)); ball(.46, (0, -.42, .95), YE, r, seg=32)
    for z in (.18, 1.52): ball(.06, (0, 0, z), MET, r, seg=10)
    return r, Face(r, 0, -.84, 1.0, .85)
def stove(p):
    r = empty(parent=p); box((1.6, 1, .7), (0, 0, .4), GRN, r, .08); box((1.6, .08, .9), (0, .5, 1.1), GRN, r, .04)
    for q in (-.4, .4): cyl(.28, .1, (q, 0, .8), DK, r, .02); cone(.17, .42, (q, 0, 1.02), mat("FF9A2A", .5, emit=1.2), r); cone(.09, .24, (q, -.08, .95), mat("FFE45A", .5, emit=1.5), r)
    return r, Face(r, 0, -.52, .45, .95)
def gen(p):
    r = empty(parent=p); box((1.7, .95, .95), (0, 0, .72), RED, r, .12); box((1.1, 1.0, .25), (0, 0, 1.3), DK, r, .06)
    for y in (-.6, .6): line([(-1.05, y, .15), (-1.05, y, 1.6), (1.05, y, 1.6), (1.05, y, .15), (-1.05, y, .15)], .06, MET, r)
    for x in (-1.05, 1.05): line([(x, -.6, 1.6), (x, .6, 1.6)], .06, MET, r)
    ball(.09, (.62, -.5, 1.05), YE, r, seg=12); return r, Face(r, -.05, -.5, .75, 1.05)
def snow(p):
    r = empty(parent=p); prism([(-1.5, .45), (1.3, .45), (1.55, .75), (.9, 1.25), (.1, 1.15), (-.3, .95), (-1.5, 1.0)], .95, (0, 0, 0), BL, r, .1); box((1.3, .7, .22), (-.85, 0, 1.1), DK, r, .1)
    box((2.0, .7, .4), (-.55, 0, .25), DK, r, .18); prism([(.55, 1.2), (.95, 1.2), (.6, 1.8), (.5, 1.8)], .8, (0, 0, 0), GLASS, r, .02); line([(.2, -.5, 1.55), (.2, .5, 1.55)], .06, DK, r); line([(.45, 0, 1.15), (.2, 0, 1.55)], .06, DK, r)
    for y in (-.45, .45): line([(.5, y, .07), (1.7, y, .07), (1.95, y, .3)], .08, YE, r); line([(1.15, y, .1), (1.0, y * .8, .6)], .05, MET, r)
    return r, Face(r, .55, -.5, .83, .95)
def van(p):
    r = empty(parent=p); box((2.3, 1.4, 1.7), (-.45, 0, 1.2), WH, r, .1); box((1.0, 1.35, 1.05), (1.15, 0, .85), YE, r, .15); box((.5, 1.36, .45), (1.05, 0, 1.12), GLASS, r, .05); box((2.32, 1.42, .2), (-.45, 0, .55), YE, r, .04)
    for x in (-1.05, 1.05):
        for y in (-.68, .68): cyl(.32, .2, (x, y, .32), DK, r, .04, (pi / 2, 0, 0)); cyl(.14, .24, (x, y, .32), WH, r, .02, (pi / 2, 0, 0))
    return r, Face(r, -.45, -.73, 1.35, 1.35)
def film(p):
    r = empty(parent=p); box((2.0, .2, 1.3), (0, 0, .75), DK, r, .06); a = empty((-.95, 0, 1.45), r); a.rotation_euler = (0, -.3, 0)
    for q, z in ((a, .12), (r, 1.42)):
        ox = .95 if q is a else 0
        box((2.0, .22, .22), (ox, 0, z), DK, q, .03); [box((.24, .24, .23), (ox - .7 + i * .47, 0, z), WH, q, .02) for i in range(4)]
    return r, Face(r, 0, -.12, .75, 1.3, ink=WH)
def house(p):
    r = empty(parent=p); w = mat("FFF4DE", .6); rf = mat("E8433F", .55); br = mat("8A5A3C", .6)
    box((4.2, 3, 2.6), (0, 0, 1.3), w, r, .06); prism([(-2.6, 0), (2.6, 0), (0, 2.0)], 3.5, (0, 0, 2.55), rf, r, .08); prism([(-1.5, 0), (1.5, 0), (0, 1.1)], .1, (0, -1.76, 2.75), w, r, .02)
    box((.6, .6, 1.5), (1.35, .4, 4.0), mat("B5563C", .7), r, .04); box((.95, .12, 1.4), (0, -1.52, .7), br, r, .05); ball(.07, (.3, -1.62, .7), YE, r, seg=10); box((1.5, .7, .14), (0, -1.75, .07), mat("CFC6B8", .8), r)
    for x in (-1.4, 1.4): box((.95, .12, .95), (x, -1.5, 1.35), WH, r, .04); box((.75, .16, .75), (x, -1.5, 1.35), GLASS, r, .02); box((.06, .2, .75), (x, -1.5, 1.35), WH, r, 0); box((1.0, .3, .22), (x, -1.62, .78), br, r, .03); [ball(.12, (x + q * .28, -1.7, .95), c, r, seg=10) for q, c in ((-1, RED), (0, YE), (1, PINKH))]
    return r, Face(r, 0, -1.55, 2.05, 1.5)

# ---------- A：クリップと家（最初と最後） ----------
def ground(x, col): r = empty((x, 0, 0)); box((260, 200, .4), (0, 60, -.2), mat(col, .9), r, 0); return r
A0 = ground(0, "9ADB86"); pedestal(0, 1.15, A0, YE); CA, FA = clip(A0); HA, FHA = house(A0)
for x, y, k in ((-5, 8, 1.9), (5.2, 9, 2.1), (-7.5, 13, 2.4), (8, 14, 2.6), (-3.4, 15, 2), (3.6, 16, 2.2)): pine(x, y, k, A0)
PL, PR = Person("5B7BA8", "2B2320", parent=A0), Person("FF7F11", "5B3A29", long=True, parent=A0); HTA = [heart(A0) for _ in range(5)]
for x, z, k in ((-5, 13, 1.4), (5.5, 15.5, 1.7)): cloud((x, 24, z), k, A0)

# ---------- B：ネットで相手を探す ----------
B0 = empty((300, 0, 0)); box((40, 30, .3), (0, 8, -.15), mat("C98F5C", .6), B0, 0); box((40, .3, 14), (0, 5, 7), mat("7FB7D9", .8), B0, 0)
box((3.2, .2, 3.0), (-1.6, 4.85, 5.2), WH, B0, .05); box((2.8, .24, 2.6), (-1.6, 4.84, 5.2), mat("DDF1FF", .3, emit=.5), B0, 0); [pine(-2.4 + i * .8, 4.6, .55 + .15 * (i % 2), empty((0, 0, 3.95), B0)) for i in range(3)]
box((.14, .3, 2.6), (-1.6, 4.8, 5.2), WH, B0, 0); box((3.4, .5, .16), (-1.6, 4.65, 3.65), WH, B0)
box((5.6, 2.2, .25), (0, -.6, 1.6), mat("F2D3A6", .5), B0, .05); [box((.25, .25, 1.5), (x, y, .75), mat("E0B983", .5), B0) for x in (-2.5, 2.5) for y in (-1.4, .2)]
MB = Person("F0283C", "8A5A32", parent=B0); LP = empty((.95, -.9, 1.73), B0); LP.rotation_euler = (0, 0, .55)
box((1.9, 1.2, .1), (0, 0, .05), MET, LP, .03); sc_ = empty((0, -.6, .1), LP); sc_.rotation_euler = (.28, 0, 0); box((1.9, .1, 1.3), (0, 0, .65), MET, sc_, .04); box((1.72, .12, 1.12), (0, -.005, .65), mat("FFFFFF", .4, emit=.6), sc_, .02)
text("交換しませんか？", .19, (0, -.08, .98), DK, sc_); line([(-.12, -.08, .4), (-.12, -.08, .62)] + [(x * .5, -.08, z * .5 - .08) for x, _, z in arc(0, 1.42, .24, pi, 0)] + [(.12, -.08, .35)] + [(x * .5, -.08, z * .5 + .1) for x, _, z in arc(-.12, .5, .36, 0, -pi)] + [(-.24, -.08, .65)], .025, RED, sc_)
CB, FB = clip(B0)

# ---------- C：交換の道 ----------
C0 = ground(600, "9ADB86"); box((90, 5.6, .03), (22, -.2, .015), mat("F3E6C4", .9), C0, 0)
MAKE = [clip, pen, knob, stove, gen, snow, van, film, house]
SX = [0, 5, 10, 15.2, 21, 28, 36.5, 45, 56]; SC = [.8, .85, .85, .95, 1.1, 1.35, 1.45, 1.35, 1.5]; PRD = [.75, 1.1, .85, 1.15, 1.45, 2.4, 2.6, 1.7, 0]
IT = [f(C0) for f in MAKE]; RC = [YE, ORG, GRN, RED, BL, YE, ORG, GRN]
for x, r, c in zip(SX, PRD, RC): pedestal(x, r, C0, c)
box((9.4, 6.5, .1), (SX[8], .4, .05), mat("6CC45E", .9), C0, .03)
for i in range(18): cyl(.09, .8, (SX[8] - 4.6 + i * .54, 3.7, .45), WH, C0, .03, v=10)
TR = [None] + [Person(c, h, long=l, parent=C0) for c, h, l in (("FF5A7A", "5B3A29", 1), ("2EC4B6", "2B2320", 0), ("8338EC", "8A8A92", 0), ("FFB400", "3B2A20", 1), ("3A86FF", "2B2320", 0), ("7BC950", "5B3A29", 1), ("FF7F11", "3B2A20", 0), ("2F9E6B", "8A8A92", 1))]
MC = Person("F0283C", "8A5A32", parent=C0); HT = [[heart(C0) for _ in range(3)] for _ in range(9)]
STAR = [ball(.13, (0, 0, 0), m, C0, seg=8) for m in (YE, RED, BL, PINKH, WH, ORG, GRN, YE, RED, BL, PINKH, WH)]
for i in range(26):
    x = -6 + i * 2.8; pine(x + random.uniform(-.8, .8), random.uniform(6, 10), random.uniform(1.5, 2.7), C0)
for i in range(11): cone(random.uniform(7, 10), random.uniform(6, 11), (-10 + i * 8.5, 42, 3), mat(["7FA6CF", "91B5DA"][i % 2], .9), C0, v=7)
for i in range(9): cloud((-6 + i * 9, 30, 13 + (i * 5) % 6), 1.3 + (i % 3) * .4, C0)

for i in range(110):
    x, y = random.uniform(-7, 64), random.uniform(-9.5, -3.6); k = random.uniform(.8, 1.4); cyl(.025 * k, .3 * k, (x, y, .15 * k), GRN, C0, 0, v=6); ball(.13 * k, (x, y, .34 * k), [WH, YE, PINKH, ORG][i % 4], C0, (1, 1, .7), 10)
# ---------- 時間割 ----------
T_ = [0, at(2, 9.86), at(2, 12.45), at(3, 13.75), at(3, 14.7), at(3, 15.72), at(3, 16.95), at(3, 17.65), at(4, 21.0)]
NO = [0, 1, 2, 3, 4, 6, 8, 13, 14]
DROP = at(0, 1.5); CUT = [S[1] - .16, S[2] - .16, S[6] - .16]; STG = [A0, B0, C0, A0]; now = [None]
WANT, DIFF, HOME = at(6, 28.5), at(6, 30.3), S[6] + D[6] * .84
json.dump(dict(t=T_, no=NO, cut=CUT, drop=DROP, want=WANT, diff=DIFF, home=HOME, treasure=at(5, 24.85)), open(f"{W}/events.json", "w"))
def hold(j):        # 品 j を受け取った相手の頭上
    return (SX[j + 1] + PRD[j + 1] + (1.0 if j < 7 else 4.4), .9)
def spot(j): return Vector((SX[j], 0, .3 if j < 8 else .1))
LOOKX = [0, 5.2, 10.1, 15.5, 21.3, 28.4, 37.0, 45.4, 56.0]; WD = [10.5, 12, 12, 13, 14.5, 19, 21, 19, 23]
def cp(j, dx=0): w = WD[j]; return ((600 + LOOKX[j] + dx, 0, w * .085 + .55), (600 + LOOKX[j] + dx - 1.0, -w, w * .24 + .8))
def hearts(hs, t, a, pos, k):
    for i, h in enumerate(hs):
        u = (t - a - i * .22) % 1.1 / 1.1; on = t > a + i * .22
        h.location = (pos[0] + (i - (len(hs) - 1) / 2) * .55 * k + .1 * math.sin(t * 5 + i), pos[1] - .3, pos[2] + u * 1.3 * k) if on else HIDE
        h.scale = (max(.01, .75 * k * math.sin(pi * min(1, u * 1.05))),) * 3

def update(t):
    n = sum(t >= c for c in CUT); s = STG[n]
    if now[0] is not s:
        for q in (A0, B0, C0): show(q, q is s)
        now[0] = s
    if s is A0:
        paint(srgb("48B0F7"), srgb("E3F6FF")); near = ((0, 0, 2.0), (-.5, -7.4, 2.5)); far = ((.9, 2, 3.5), (1.4, -14.5, 4.4)); two = ((0, 0, 2.1), (0, -12.2, 3.2))
        FA.set(t); bob = .1 * abs(math.sin((t if n == 0 else t - END) * pi / .5)); CA.scale = (1.25,) * 3
        if n == 0:
            c = cams(t, near, [(DROP - .5, .6, far)]); sh = .16 * math.exp(-(t - DROP) * 7) * math.sin(t * 60) if t > DROP else 0
            look(c[0], (c[1][0], c[1][1], c[1][2] + sh)); e = cl((t - DROP + .5) / .5); sq = 1 - .16 * math.sin(pi * cl((t - DROP) / .28)); HA.location = (1.9, 6.2, 22 * (1 - e * e)) if t > DROP - .5 else HIDE
            HA.scale = (1.35 * (2 - sq), 1.35, 1.35 * sq); FHA.set(t); CA.location = (0, 0, .3 + bob * (t < DROP - .3) + hop(t, DROP + .03, .5, 1.0)); CA.rotation_euler = (0, 0, 0)
            PL.set(t, HIDE); PR.set(t, HIDE); hearts(HTA, 0, 9, (0, 0, 0), 1)
        else:
            look(*cams(t, two, [(HOME, .75, near)])); HA.location = HIDE; o = ease(t, HOME - .1, .6)
            w = t > HOME - .1; PL.set(t, (-2.1 - 5 * o, -.3, 0), -pi / 2 if w else .45, w, not w and t > S[6] + .3, 1.15); PR.set(t, (2.1 + 5 * o, -.3, hop(t, WANT, .35, .4) + hop(t, WANT + .4, .35, .4)), pi / 2 if w else -.45, w, False, 1.15)
            e = ease(t, DIFF, .5) * (1 - ease(t, HOME - .15, .5)); CA.location = (.8 * e, -.5 * e, .3 + bob * (t > HOME + .6 or t < DIFF) + 1.0 * math.sin(pi * e) + .9 * e); CA.rotation_euler = (0, .25 * e, 0)
            hearts(HTA, t if t < HOME - .1 else 0, WANT, (2.1, -.3, 2.6), 1)
    elif s is B0:
        paint(srgb("7FB7D9"), srgb("7FB7D9")); k = at(1, 6.8); MB.set(t, (-.55, .75, .55 + .06 * abs(math.sin(t * 8)) * (t > k)), -.12, k=1.45)
        FB.set(t); u = back(t, S[1] + .15, .4); CB.scale = (max(.01, .72 * u),) * 3; CB.location = (-1.55, -1.1, 1.75 + hop(t, k, .4, .5) + hop(t, k + .5, .4, .5)); CB.rotation_euler = (0, 0, .15)
        look(*cams(t, ((299.7, 0, 3.1), (299.2, -11.5, 4.6)), [(k - .5, 1.0, ((299.85, -.4, 2.7), (300.1, -9.6, 4.0)))]))
    else:
        paint(srgb("48B0F7"), srgb("E3F6FF")); j = max(i for i in range(9) if i == 0 or t >= T_[i] - .12)
        mv = [(T_[i] - .3, .55 if i < 8 else .1, cp(i)) for i in range(1, 8)] + [(at(4, 18.7) - .2, .9, cp(8))]
        b = S[5] - .15; hv = lambda j, w: ((600 + hold(j)[0] + (1.2 if j > 4 else 0), .4, 1.9), (600 + hold(j)[0], -w, 3.6)); mv += [(b, .7, hv(5, 15)), (b + .75, D[5] * .5, hv(1, 11)), (at(5, 25.7) - .3, .7, ((600 + hold(0)[0] - .6, .5, 1.9), (600 + hold(0)[0] - 1.0, -8.6, 2.9)))]
        c = cams(t, cp(0), mv); sh = .2 * math.exp(-(t - T_[8]) * 7) * math.sin(t * 60) if t > T_[8] else 0; look(c[0], (c[1][0], c[1][1], c[1][2] + sh))
        for i, (o, f) in enumerate(IT):
            k = SC[i]
            if i and t < T_[i] - .12: o.location = HIDE; continue
            f.set(t, ph=i); p = spot(i); g = back(t, T_[i] - .12, .35) if i else 1
            if i == 8:
                e = cl((t - T_[8] + .45) / .45); e = cl((t - T_[8] + .12) / .12); sq = 1 - .18 * math.sin(pi * cl((t - T_[8]) / .3)); o.location = p + Vector((0, .6, 9 * (1 - e))); o.scale = (k * (2 - sq), k, k * sq); continue
            o.scale = (max(.01, k * g),) * 3; p.z += hop(t, T_[i] + .02, .3, .35) + .06 * abs(math.sin(t * 7))
            if i + 1 <= 8 and t > T_[i + 1] - .12:          # 相手へ渡す
                e = ease(t, T_[i + 1] - .12, .42); hx, hy = hold(i); big = i in (5, 6); hz = 1.85 if not big else .1; h = Vector((hx + (2.6 if big else 0), hy + (.6 if big else 0), hz + .05 * abs(math.sin(t * 6))))
                p = p.lerp(h, e) + Vector((0, -.6 * math.sin(pi * e), 1.6 * math.sin(pi * e))); o.scale = (k * (1 - .15 * e * (not big)),) * 3; o.rotation_euler = (0, 2 * pi * e if e < 1 else 0, 0)
            o.location = p
        for i in range(1, 9):
            hx, hy = hold(i - 1); a = T_[i]; jump = hop(t, a + .3, .3, .35) + (.25 * abs(math.sin(t * 7 + i)) if t > S[5] - .2 else 0)
            TR[i].set(t, (hx, hy, jump), -.25, 0, False, .9); hearts(HT[i], t if t > S[5] - .1 else 0, S[5] - .1 + i % 3 * .1, (hx, hy, 2.9 + (.6 if i < 6 else -.6)), .9)
        for h in HT[0]: h.location = HIDE
        mj = lambda q: SX[q] - PRD[q] - .85 if q < 8 else SX[8] - 4.0
        x = mj(0)
        for i in range(1, 9): x += (mj(i) - mj(i - 1)) * ease(t, (T_[i] - .3) if i < 8 else at(4, 18.7), .5 if i < 8 else .9)
        x2 = x + .001; run_ = any(T_[i] - .3 < t < T_[i] + .2 for i in range(1, 8)) or at(4, 18.7) < t < at(4, 18.7) + .9
        MC.set(t, (x, -.4 if j < 7 else -1.6, sum(hop(t, T_[8] + .1 + q * .4, .38, .7) for q in range(4))), pi / 2 if run_ else .2, run_, False, .9)
        for i, o in enumerate(STAR):
            u = (t - T_[j]) / .5; a = 2 * pi * i / len(STAR); r = SC[j] * (1.0 + 1.3 * cl(u)) * (1 if j < 8 else 2)
            on = j and 0 <= u < 1; o.location = (SX[j] + r * math.cos(a), -1.0 if j < 8 else -2.5, .3 + SC[j] * (.9 if j < 8 else 2) + r * math.sin(a) * .9) if on else HIDE; o.scale = (max(.01, (2.0 + SC[j] * .6) * (1 - u)),) * 3 if on else (.01,) * 3

anc = {f"i{i}": (600 + SX[i], 0, .3 + h * SC[i]) for i, h in enumerate((2.4, 1.6, 1.9, 1.8, 1.9, 2.1, 2.3, 2.3, 5.2))}
run(update, dict(anc, clipa=(0, 0, 3.4), pl=(-2.1, -.3, 2.75), pr=(2.1, -.3, 2.75), hold0=(600 + hold(0)[0], .9, 4.0)))
