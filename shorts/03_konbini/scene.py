"""コンビニを斜め上から。お客さんが売り場の前を通って、一番奥の飲み物まで歩く"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

FL, WALL, SH = mat("DCEBE5", .35, coat=.3), mat("FFD9C7", .8), mat("FFFFFF", .4)
COL = [mat(c, .4, coat=.3) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "7BC950", "FF7F11")]
GLOW = mat("BFE3FF", .5, emit=.45)
box((60, 60, .3), (0, 5, -.46), mat("7CC6B8", .9), bevel=0)
box((7.4, 14.6, .3), (0, 5.8, -.15), FL, bevel=.08)
for i in range(-3, 4): box((.03, 14.4, .02), (i * 1.0, 5.8, .005), mat("CFE3DC", .5), bevel=0)
for j in range(14): box((7.2, .03, .02), (0, j - .5, .005), mat("CFE3DC", .5), bevel=0)
box((7.6, .25, 5.2), (0, 13.2, 2.6), WALL)
for x in (-3.75, 3.75): box((.22, 14.6, 1.5), (x, 5.8, .75), WALL)
box((7.6, .3, .5), (0, 12.95, 4.9), mat("2EA86B", .4, emit=.2)); box((7.6, .32, .16), (0, 12.94, 4.55), mat("FF8A1F", .4, emit=.2))

# 奥の冷蔵庫
box((6.6, .15, 4), (0, 12.9, 2.1), GLOW)
for x in (-3.3, -1.15, 1.15, 3.3): box((.16, 1.04, 4.0), (x, 12.4, 2.12), SH)
box((6.7, 1.1, .2), (0, 12.4, 4.2), SH); box((6.7, 1.1, .3), (0, 12.4, .15), SH)
def bottle(x, y, z, m, k=1):
    cyl(.15 * k, .5 * k, (x, y, z + .25 * k), m, v=16, bevel=.05); cyl(.07 * k, .16 * k, (x, y, z + .57 * k), SH, v=12, bevel=.01)
for r, z in enumerate((.32, 1.55, 2.85)):
    box((6.5, .95, .07), (0, 12.4, z), SH)
    for i in range(15):
        x = -2.98 + i * .425
        if r == 1 and abs(x) < 1.1: continue
        bottle(x, 12.15, z + .03, COL[(i * 3 + r * 2 + i // 5) % 8], 1.15)

def milk():
    r = empty(); w = mat("FFFFFF", .35, coat=.3); b = mat("3A86FF", .35, coat=.4)
    box((.8, .7, .85), (0, 0, .43), w, r, .05); box((.815, .715, .2), (0, 0, .13), b, r, .05)
    prism([(-.4, 0), (.4, 0), (.12, .34), (-.12, .34)], .7, (0, 0, .83), b, r, .03).rotation_euler = (0, 0, math.pi / 2)
    box((.74, .1, .16), (0, 0, 1.22), w, r, .03); text("牛乳", .27, (0, -.275, 1.005), WHITE, r, (.88, 0, 0))
    return r, Face(r, 0, -.37, .58, 1.05)
MILK = [milk(), milk()]

# 棚（1列目=雑誌、2列目=お菓子）
def shelf(x0, x1, y, kind):
    w = x1 - x0; c = (x0 + x1) / 2; o = empty((0, y, 0))
    box((w, .8, .2), (c, 0, .1), SH, o); box((w, .12, 1.5), (c, .2, .8), SH, o)
    for z in (.22, .85):
        box((w, .55, .06), (c, -.12, z), SH, o)
        n = int(w / .47)
        for i in range(n):
            x = x0 + (i + .5) * w / n; m = COL[(i * 5 + int(z * 7)) % 8]
            if kind == "mag":
                e = box((.36, .06, .5), (x, -.25, z + .3), m, o, .01); e.rotation_euler = (-.2, 0, 0)
                box((.26, .02, .12), (x, -.32, z + .42), SH, o, .005).rotation_euler = (-.2, 0, 0)
            else:
                e = box((.34, .2, .44), (x, -.2, z + .27), m, o, .09); box((.2, .03, .16), (x, -.31, z + .28), SH, o, .04)
    return o
MAG = shelf(-3.4, 1.1, 3.6, "mag"); SNK = shelf(-1.1, 3.4, 7.0, "snk")
# お弁当ケース（左の壁ぎわ）
BEN = empty((-3.1, 8.6, 0)); box((1.0, 2.6, .7), (0, 0, .35), SH, BEN); box((.9, 2.5, .08), (0, 0, .73), GLOW, BEN)
for j in range(3):
    y = -.9 + j * .62
    box((.7, .5, .12), (0, y, .83), EYE, BEN, .03); box((.36, .42, .1), (-.13, y, .9), SH, BEN, .03)
    box((.2, .18, .1), (.18, y - .1, .91), COL[0], BEN, .03); box((.2, .18, .1), (.18, y + .11, .91), COL[1], BEN, .03)

def onigiri():
    r = empty(); prism([(-.42, 0), (.42, 0), (.09, .72), (-.09, .72)], .36, (0, 0, 0), mat("FFFDF6", .5), r, .12)
    box((.34, .4, .3), (0, 0, .13), mat("12241A", .5), r, .03)
    return r, Face(r, 0, -.2, .43, .62)
ONI, ONF = onigiri()

# お客さん
MAN = empty(); BOD = empty((0, 0, 0), MAN); SK = mat("FFCF9E", .5)
ball(.5, (0, 0, .62), mat("3A86FF", .5), BOD, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), SK, BOD, seg=32)
ball(.5, (0, .07, 1.56), mat("5B3A29", .6), BOD, (1, .97, .92), 32); MF = Face(BOD, 0, -.43, 1.42, 1.05)
FEET = [ball(.17, (q * .22, -.05, .1), mat("22304F", .5), MAN, (1, 1.4, .7)) for q in (-1, 1)]
BAS = empty((.0, -.62, .55), BOD); OB = mat("FF7F11", .4, coat=.3)
box((.9, .55, .06), (0, 0, -.12), OB, BAS)
for y in (-.27, .27): box((.9, .06, .36), (0, y, .04), OB, BAS, .02)
for x in (-.44, .44): box((.06, .58, .36), (x, 0, .04), OB, BAS, .02)

# 道しるべ
ROUTE = [(-2.3, -1.2), (-2.3, 2.2), (2.3, 2.2), (2.3, 5.4), (-2.0, 5.4), (-2.0, 10.4), (0, 10.4)]
DOTS = [cyl(.13, .05, (0, 0, 0), mat("FF3D7F", .4, emit=1.2), v=20, bevel=.01) for _ in range(int(length(ROUTE) / .5))]

area((-5, -5, 14), (0, 6, 0), 5, 1250, (1, .95, .88)); area((7, 2, 11), (0, 8, 0), 5, 700, (.88, .94, 1)); area((0, 8.2, 6.5), (0, 12.6, 1.6), 3, 130, (.9, .96, 1))

C0 = ((0, 12.2, 2.15), (0, 6.2, 3.3)); WIDE = ((0, 5.3, 0), (0, -10.8, 17.2)); TOP = ((0, 5.6, 0), (0, -5.2, 21.0)); C2 = ((-2.1, 8.0, .75), (-.9, 1.6, 4.6))
OUTT = S[0] + D[0] * .45; GRAB = S[6] + .35; HOME = S[6] + D[6] * .47
MOVES = [(OUTT, .8, WIDE), (S[3] - .15, .8, C2), (S[4] - .1, .9, WIDE), (S[5] - .1, .9, TOP), (S[6] - .1, .7, WIDE), (HOME, 1.1, C0)]
a2, d2 = S[2], D[2]
WALK = [(S[1] + .5, ROUTE[0]), (a2 + .1, ROUTE[1]), (a2 + d2 * .5, ROUTE[2]), (a2 + d2 * .64, ROUTE[3]), (a2 + d2 * .9, ROUTE[4]), (S[3] + .2, (-2.0, 7.9)),
        (S[4] + .1, (-2.0, 7.9)), (S[4] + .9, ROUTE[5]), (S[4] + 1.7, ROUTE[6]), (HOME - .1, ROUTE[6]), (HOME + .75, (3.0, 10.0))]
POP = S[3] + D[3] * .5
json.dump(dict(walk=[w[0] for w in WALK], pop=POP, grab=GRAB, out=OUTT, home=HOME), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES))
    # お客さん
    p, q = keyed(t, WALK), keyed(t + .08, WALK); v = math.dist(p, q) / .08; w = cl(v / 1.5)
    show = S[1] + .2 < t < HOME + .9
    MAN.location = (p[0], p[1], 0) if show else HIDE
    MAN.scale = (1.15,) * 3
    BOD.location.z = abs(math.sin(t * 11)) * .16 * w + hop(t, POP + .55) + hop(t, GRAB + .5)
    dx, dy = q[0] - p[0], q[1] - p[1]
    BOD.rotation_euler = (0, .07 * math.sin(t * 11) * w, max(-.7, min(.7, dx * 9)) if v > .1 else (-.35 if S[3] < t < S[4] else 0))
    for i, f in enumerate(FEET): f.location.z = .1 + .16 * max(0, math.sin(t * 11 + i * math.pi)) * w
    MF.set(t, ph=2)
    # 棚は、お客さんが前を通るとぴょこっと動く
    for o, a in ((MAG, a2 + d2 * .27), (SNK, a2 + d2 * .75), (BEN, S[3] - .1)):
        o.location.z = hop(t, a, .4, .28) + hop(t, S[4] + 2.0 + (0 if o is MAG else .2 if o is SNK else .4), .35, .25)
    # おにぎりがカゴへ
    bx = MAN.matrix_world.translation if 0 else Vector((p[0], p[1], 0)); e = ease(t, POP, .55)
    home = Vector((-2.95, 7.35, .8 + BEN.location.z)); r = BOD.rotation_euler.z; k = 1.15
    bas = Vector((p[0] + .62 * k * math.sin(r), p[1] - .62 * k * math.cos(r), (.5 + BOD.location.z) * k))
    ONI.location = home.lerp(bas, e) + Vector((0, 0, 1.5 * math.sin(math.pi * e) + (hop(t, S[3] + .5, .35, .3) + hop(t, S[3] + .95, .35, .3))))
    ONI.rotation_euler = (0, 2 * math.pi * e, .1); ONI.scale = (1.0,) * 3; ONF.set(t, ph=3)
    if t > HOME + .9 or t < OUTT: ONI.location = home; 
    # 牛乳：1本取られると、次の1本が前に出てくる
    for i, (m, f) in enumerate(MILK):
        f.set(t, ph=i * 0); m.scale = (1.15,) * 3; bob = .5 * abs(math.sin(t * math.pi / .5)) * .12 if t < OUTT + .4 else 0
        if i == 0:
            g = ease(t, GRAB, .6); a = Vector((0, 12.1, 1.6 + bob + hop(t, S[4] + 1.9, .4, .3) + hop(t, S[4] + 2.4, .4, .3)))
            m.location = a.lerp(bas + Vector((-.3, .05, .05)), g) + Vector((0, 0, .7 * math.sin(math.pi * g)))
            m.scale = (1.15 - .55 * g,) * 3
            if t > HOME + .9: m.location = HIDE
        else:
            g = ease(t, GRAB + .7, .5); m.location = (0, 12.75 - .65 * g, 1.6 + (.06 * abs(math.sin((t - END) * math.pi / .5)) if t > HOME + 1.2 else 0)) if t > GRAB + .5 else HIDE
    # 通った道
    n = len(DOTS); L = length(ROUTE)
    walked = 0
    if t > WALK[0][0]:
        for a, b in zip(ROUTE, ROUTE[1:]):
            d = math.dist(a, b); s = math.dist(a, p)
            if s <= d + .01 and abs(math.dist(p, b) + s - d) < .05: walked += s; break
            walked += d
    for i, o in enumerate(DOTS):
        s = (i + .5) * L / n; x, y = along(ROUTE, s)
        on = walked >= s and t < HOME + .9 and t > WALK[0][0]
        o.location = (x, y, .04) if on else HIDE
        u = 1 + .5 * max(0, math.sin(t * 6 - i * .45)) * (t > S[4]); o.scale = (u, u, 1)

run(update, dict(mag=(-1.1, 3.4, 1.7), snk=(1.1, 6.8, 1.7), ben=(-2.9, 8.6, 1.4), milk=(0, 12, 3.1), ent=(-2.3, -1, 0)))
