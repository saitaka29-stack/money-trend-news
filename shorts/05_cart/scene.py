"""買い物カートの発明。だれも使わなかったカートが、使っている人を見せることで広まる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from chara import *
EN = open(f"{W}/lang.txt").read().strip() == "en"
STEEL, WIRE, BLUE, TIRE, CREAM = mat("DDE5F0"), mat("7F8CA6"), mat("2F7BF6"), mat("2A2A38"), mat("FFF1D6")
PK = mat("FFA6C9"); GOODS = [mat(c) for c in ("FF5A5F", "FFB400", "3AC47D", "FF9F1C", "9B5DE5", "17B8C9")]

# ---------- カート（1937年ごろの形：折りたたみの枠に、かごを2段） ----------
def basket(p, w, d, h, z, m, n):
    box((w, d, .07), (0, 0, z), m, p, .03)
    for q in (-1, 1): box((.07, d, h), (q * w / 2, 0, z + h / 2), m, p, .03); box((w, .07, h), (0, q * d / 2, z + h / 2), m, p, .03)
    for i in range(n):
        y = (i + .5) / n * d - d / 2
        for q in (-1, 1): box((.03, .045, h * .62), (q * (w / 2 + .035), y, z + h / 2), WIRE, p, 0)
def cart():
    r = empty(); b = empty((0, 0, 0), r)
    for q in (-1, 1):
        line([(q * .56, -.42, .16), (q * .56, .5, 1.75), (q * .56, .74, 1.86)], .045, BLUE, b); line([(q * .56, .48, .16), (q * .56, -.44, 1.55)], .045, BLUE, b)
    line([(-.6, .74, 1.86), (.6, .74, 1.86)], .065, RED, b)
    basket(b, 1.0, .88, .34, .42, STEEL, 4); basket(b, 1.2, 1.0, .62, 1.0, STEEL, 4)
    box((1.22, .06, .1), (0, -.52, 1.64), RED, b, .03); f = Face(b, 0, -.53, 1.36, 1.15)
    wh = []
    for x in (-.56, .56):
        for y in (-.42, .48):
            e = empty((x * 1.08, y, .17), r); wh.append(e); cyl(.17, .1, (0, 0, 0), TIRE, e, rot=(0, math.pi / 2, 0), v=20); box((.12, .05, .24), (0, 0, 0), GOLD, e, .01)
    g = empty((0, 0, 1.12), b)
    for i, (x, y, z, s) in enumerate(((-.33, -.2, .35, .2), (.05, -.15, .42, .22), (.36, -.18, .34, .19), (-.2, .2, .4, .22), (.25, .2, .42, .22))): ball(s, (x, y, z), GOODS[i], g, seg=16)
    box((.17, .17, .7), (.02, .3, .55), GOODS[1], g, .07).rotation_euler = (.2, .25, 0)
    return dict(r=r, b=b, f=f, wh=wh, g=g)
C = [cart() for _ in range(10)]
HOOD = empty(); ball(.72, (0, .12, 0), PK, HOOD, (1, 1, 1), 32); [ball(.13, (x, -.55, .42), WH_, HOOD, seg=14) for x in (-.36, -.12, .12, .36)]   # ベビーカーの幌
P = [bean(i) for i in range(10)]; KEEP = bean(20, 6, "FFCB8E"); PF = Puffs(3)
TEAR = [ball(.075, HIDE, mat("5CC8FF"), None, (1, 1, 1.4), 12) for _ in range(4)]

# ---------- お店 ----------
def slab(size, loc, m):
    """大きな平らな面。なめらか陰影をかけると角に変な影が出るので、平らに塗る"""
    o = box(size, loc, m, bevel=0); o.data.shade_flat(); return o
def tile(x, y, m):
    bpy.ops.mesh.primitive_plane_add(size=1.4, location=(x, y, .004)); o = bpy.context.object; o.data.materials.append(m); o["idx"] = 31000
T1, T2 = mat("FFE9C2"), mat("F7C98B")
slab((40, 40, .3), (0, 6, -.16), T1)["idx"] = 31000
for i in range(-6, 7):
    for j in range(-10, 9):
        if (i + j) % 2: tile(i * 1.4, j * 1.4, T2)
slab((26, .3, 7), (0, 8.4, 3.5), mat("8FD6C4")); slab((26, .4, .7), (0, 8.2, .35), mat("5FB3A0"))
box((5.6, .2, 1.3), (0, 8.1, 5.0), RED, bevel=.12); text("MARKET", .95, (0, 7.96, 5.0), WH_)
def shelf(x, y, rot):
    o = empty((x, y, 0)); o.rotation_euler = (0, 0, rot); box((3.0, .9, .2), (0, 0, .1), BROWN, o); box((3.0, .14, 2.7), (0, .4, 1.35), BROWN, o)
    for r_, z in enumerate((.2, 1.05, 1.9)):
        box((3.0, .8, .1), (0, 0, z), BROWN, o)
        for i in range(6):
            m = GOODS[(i * 5 + r_ * 2 + int(y)) % 6]; X_ = -1.22 + i * .49
            if (i + r_) % 3: cyl(.18, .5, (X_, -.12, z + .3), m, o, v=18); cyl(.185, .2, (X_, -.12, z + .3), WH_, o, .0, v=18)
            else: box((.36, .3, .56), (X_, -.12, z + .33), m, o, .04)
for y in (-4.4, -.9, 2.6, 6.0):
    for q in (-1, 1): shelf(q * 4.75, y, -q * math.pi / 2)
for x in (-2.0, 2.0): shelf(x * 1.05, 7.6, 0)

# ---------- 小さな舞台（黄=冒頭、灰=前、金=後） ----------
AX, BX, DX = 60, 90, 120
for x, c in ((AX, "FFD84D"), (BX, "9AA3B5"), (DX, "FFB3D1")): slab((26, 60, .3), (x, 12, -.16), mat(c))
for q in (-1, 1): cyl(.1, 1.5, (DX + q * 2.0, 1.2, .75), GOLD, v=16); ball(.2, (DX + q * 2.0, 1.2, 1.6), GOLD, seg=16)
box((3.6, 2.6, .24), (DX, .3, .12), RED, bevel=.08); box((3.2, 2.6, .24), (BX, .3, -.2), GOODS[0])

# ---------- 時間割り ----------
HIT = .3; J = lambda a, b: a if not EN else b
STORE = S[1] - .12; JAN = S[1] + .12
MAN = S[2] - .12; LADY = S[2] + D[2] * J(.42, .47); HOODT = LADY + D[2] * J(.18, .22)
IDEA = S[3] - .12; ACT = S[3] + D[3] * J(.23, .4)
WATCH = S[4] - .12; JOIN = [S[4] + D[4] * u for u in (.3, .42, .54, .66, .78)]
SAME = S[5] - .12; SHOW = S[5] + D[5] * J(.52, .46)
MARCH = S[6] - .12; LOOP = END - .5
json.dump(dict(hit=HIT, store=STORE, jan=JAN, man=MAN, lady=LADY, hood=HOODT, idea=IDEA, act=ACT, watch=WATCH, join=JOIN, same=SAME, show=SHOW, march=MARCH, loop=LOOP), open(f"{W}/events.json", "w"))

NOW = {}
def cut(a, tg, ps, zoom=.06, d=3): look(tg, mix(ps, tg, cl((NOW["t"] - a) / d) * zoom))
def putc(i, loc, t, ang=0, sad=False, full=False, s=1, roll=0, bob=0):
    c = C[i]; c["r"].location = loc; c["r"].rotation_euler = (0, 0, ang); c["r"].scale = (s,) * 3; c["f"].set(t, sad, i); c["g"].scale = (1,) * 3 if full else (.001,) * 3
    c["b"].location.z = bob; c["b"].rotation_euler = (0, .035 * math.sin(roll * 9) * (roll != 0), 0)
    for w in c["wh"]: w.rotation_euler = (roll * 5.8, 0, 0)
def putp(p, loc, t, ang=0, sad=False, s=1.12, tilt=0, rot=0):
    r, f = p; r.location = loc; r.scale = (s,) * 3; r.rotation_euler = (-tilt, rot, ang); f.set(t, sad, hash(loc[0]) % 5)
def unit(i, x, y, t, ang, dist, s=.95, full=True, z=0):
    """カートと、それを押す人。ang=0 で手前向きに進む"""
    putc(i, (x, y, z), t, ang, False, full, s * .84, dist + .01, .03 * abs(math.sin(dist * 6 + i)))
    putp(P[i], (x - math.sin(ang) * 1.25 * s, y + math.cos(ang) * 1.25 * s, z + .38 * s + .12 * abs(math.sin(dist * 4 + i))), t, ang, False, 1.5 * s, .22, .06 * math.sin(dist * 4 + i))
def cry(loc, t, s=1.):
    for k, o in enumerate(TEAR):
        u = (t * 1.5 + k * .25) % 1; q = -1 if k % 2 else 1; o.location = Vector(loc) + Vector((q * (.3 + .35 * u), -.62, 1.3 + .35 * math.sin(math.pi * u) - .9 * u * u)) * s; o.scale = (s, s, 1.4 * s)

def update(t):
    NOW["t"] = t
    for r, _ in P + [KEEP]: r.location = HIDE
    for c in C: c["r"].location = HIDE
    for o in TEAR: o.location = HIDE
    HOOD.location = HIDE
    for k in range(3): PF.set(k, (0, 0, 0), 0, 9)
    if t < STORE or t >= LOOP:                                              # 1 全員そっぽを向く
        u = t if t < LOOP else t - END; a = u - HIT; cut(0, (AX, 0, 1.75), (AX, -12.6, 4.4), .06 if t < LOOP else 0)
        e = max(0, min(1, a / .16)); wob = 1 + (.12 * math.exp(-a * 6) * math.cos(a * 22) if a > 0 else 0)
        putc(0, (AX, -.4, .02 + (hop(u, -.42, .4, .35) if u < 0 else 0)), t, 0, a > 0, False, 1.45 * (wob if a > 0 else 1))
        if a > .35: cry((AX, -.4, 0), t, 1.45)
        for k, (i, x, y) in enumerate(((0, -1.95, -.5), (2, 1.95, -.5), (3, -1.3, 1.9), (4, 1.3, 1.9))):
            q = -1 if x < 0 else 1; z = 1.0 if y > 1 else 0
            face = -q * -.55 if a < 0 else 0
            ang = (q * .5) * (1 - e) * -1 + q * 2.35 * e
            putp(P[i], (AX + x + q * .12 * e, y, z + hop(u, HIT - .02, .3, .4) + .03 * abs(math.sin(t * 6 + k))), t, ang, False, 1.4)
    elif t < MAN:                                                           # 2 1937年、お店に登場
        cut(STORE, (0, .4, 1.7), (0, -15.6, 6.4), .1)
        y = 5.0 - 6.4 * ease(t, STORE, .5); putc(0, (.35, y, hop(t, JAN + .35, .3, .4)), t, 0, False, False, 1.35, y)
        putp(KEEP, (-1.55, -.9, hop(t, JAN + .4, .35, .5) + .05 * abs(math.sin(t * 7))), t, .25, False, 1.45, .08, .05 * math.sin(t * 7))
        for k, (i, x) in enumerate(((3, -2.6), (4, 2.5), (5, 1.5))): putp(P[i], (x, 3.4 + .3 * k, .02), t, -.2 * x, False, 1.15)
    elif t < IDEA:                                                          # 3 嫌がられる
        m = t < LADY; i, x = (3, -1.15) if m else (2, 1.15); c0 = MAN if m else LADY
        cut(c0, (0, 0, 1.55), (-1.1 if m else 1.1, -12.0, 3.6), .08)
        putc(0, (-x * .95, -.2, 0), t, 0, t > c0 + .5, False, 1.4)
        sh = .13 * math.sin(t * 26) * (t > c0 + .35)
        putp(P[i], (x * 1.12, -.5, 0), t, sh + (.35 if m else -.35), True, 1.75)
        if not m and t > HOODT:
            e = ease(t, HOODT, .22); HOOD.location = (-x * .95, .15, 2.35 + 3 * (1 - e)); HOOD.scale = (1.4 * (1 + .15 * math.sin(math.pi * cl((t - HOODT - .2) / .2))),) * 3
        if t > c0 + .7: cry((-x * .95, -.2, 0), t, 1.4)
    elif t < WATCH:                                                         # 4 店主のひらめき → 押す役の人
        if t < ACT:
            cut(IDEA, (0, 0, 1.75), (0, -10.4, 3.2), .1, 1.6); putp(KEEP, (0, 0, hop(t, IDEA + .25, .35, .5)), t, .12 * math.sin(t * 4), t < IDEA + .22, 2.0)
        else:
            cut(ACT, (0, .3, 1.25), (0, -14.6, 8.2), .08)
            for k in range(3):
                u = ease(t, ACT + k * .16, .75); xx = (k - 1) * 2.0; dy = 7.2 * (1 - u); y = -1.2 + (1.0 if k != 1 else -.3) + dy
                unit(k + 1, xx, y, t, .22 * math.sin(t * 3 + k) * (u >= 1), y + (t if u >= 1 else 0) * .4, 1.12)
            putp(KEEP, (0, 3.9, .05 + hop(t, ACT + .8, .4, .5)), t, 0, False, 1.35)
    elif t < SAME:                                                          # 5 まねする人が増える
        cut(WATCH, (0, -.1, .7), (0, -15.2, 13.6), .08, 4)
        for k in range(8):
            g = -(t * .62) - k * 2 * math.pi / 8 + 3.9; X_, Y_ = 2.35 * math.cos(g), -.2 + 3.7 * math.sin(g)
            dx, dy = 2.35 * math.sin(g), -3.7 * math.cos(g); ang = math.atan2(dx, -dy); d_ = t * 2.0
            order = (0, 3, 6, 1, 4, 7, 2, 5); n = order.index(k); a = -9 if n < 3 else JOIN[n - 3]
            if t < a: continue
            e = back(t, a, .3); unit(k + 1, X_, Y_, t, ang, d_, max(.05, .86 * e), z=hop(t, a, .35, .8))
            if n >= 3: PF.set(n % 3, (X_, Y_, .3), t, a, .9)
        putp(KEEP, (0, -.2, hop(t, JOIN[4] + .1, .4, .8) + .06 * abs(math.sin(t * 7))), t, 0, False, 1.3, .3)
    elif t < MARCH:                                                         # 6 商品は同じ、見せ方だけ変えた
        b = t >= SHOW; X_ = DX if b else BX; cut(SHOW if b else SAME, (X_, 0, 1.7), (X_, -11.6, 4.0), .06)
        z = .24 if b else 0; putc(0, (X_, 0, z + (hop(t, SHOW + .05, .35, .5) + .05 * abs(math.sin(t * 7)) if b else 0)), t, .1 * math.sin(t * 4) * b, not b, b, 1.5)
        if b:
            for k, x in enumerate((-1.95, 1.95)): putp(P[(3, 2)[k]], (DX + x, -.6, hop(t, SHOW + .15 + k * .1, .35, .5) + .06 * abs(math.sin(t * 8 + k))), t, -.35 * (1 if x > 0 else -1), False, 1.35)
        else: cry((BX, 0, 0), t, 1.5)
    else:                                                                   # 7 カートの大行進
        cut(MARCH, (0, -.6, 1.0), (0, -13.6, 8.8), .08, 4)
        for k in range(9):
            col, row = k % 3, k // 3; y = 6.6 - ((row * 3.9 + (t - MARCH) * 2.1 + col % 2 * 1.9 + 3.2) % 11.7); unit(k, (col - 1) * 2.05, y, t, 0, -y, 1.08)

W3 = lambda o, dz=0: (lambda: o.matrix_world.translation + Vector((0, 0, dz)))
run(update, dict(cart=W3(C[0]["r"], 2.6), keep=W3(KEEP[0], 2.6), man=W3(P[3][0], 2.5), lady=W3(P[2][0], 2.5), a1=W3(C[1]["r"], 2.2), a2=W3(C[2]["r"], 2.2), a3=W3(C[3]["r"], 2.2)))
