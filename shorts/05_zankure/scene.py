"""残クレ。車（x=0）を2つに切る → 3つの扉（x=60）→ 傷の確認 → コインの塔（x=260）→ 車に戻る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
from cast import *
P = json.load(open(f"{W}/ph.json")); at = lambda i, j: S[i] + D[i] * P[i][j]
sun()
def stage(x, floor, wall):
    box((70, 60, .3), (x, 5, -.15), mat(floor, .9), bevel=0); box((70, .3, 60), (x, 11, 15), mat(wall, .9), bevel=0)
stage(0, "35B8A6", "62D2C3"); stage(100, "6C7BEA", "95A1F5"); stage(260, "F59E3F", "FFBE73")
TB = cyl(3.1, .22, (0, 0, .1), mat("FFFFFF", .35, coat=.3), v=64, bevel=.05); cyl(3.25, .1, (0, 0, .04), GOLD, v=64)

# ---------- 車（前半分と後ろ半分に分かれる） ----------
BODY, GLASS, TIRE, RIM = mat("E63946", .25, coat=1), mat("22334A", .1, coat=1), mat("22252E", .7), mat("E8ECF4", .3, .4)
CUTM = mat("FFD9A8", .6)
class Half:
    def __init__(s, front, parent):
        s.r = empty((0, 0, 0), parent); q = -1 if front else 1
        if front:
            pts = [(0, .38), (0, 2.2), (-.65, 2.12), (-1.3, 1.34), (-2.0, 1.2), (-2.25, 1.0), (-2.25, .38)]; win = [(-.1, 1.36), (-.1, 2.02), (-.58, 1.96), (-1.05, 1.36)]
        else: pts = [(0, 2.2), (0, .38), (2.25, .38), (2.25, 1.4), (2.0, 2.12)]; win = [(1.02, 1.36), (1.02, 2.02), (.1, 2.02), (.1, 1.36)][::-1]
        prism(pts[::-1], 1.9, (0, 0, 0), BODY, s.r, .09)
        prism([(x * .86, .45 + (z - .38) * .88) for x, z in pts][::-1], 1.7, (-.02 * q, 0, 0), CUTM, s.r, .02)
        prism(win, .06, (0, -.95, 0), GLASS, s.r, .02)
        if not front: prism([(1.16, 1.36), (1.98, 1.36), (1.84, 1.98), (1.16, 2.02)], .06, (0, -.95, 0), GLASS, s.r, .02)
        for y in (-.82, .82): cyl(.44, .3, (q * 1.4, y, .44), TIRE, s.r, .06, (math.pi / 2, 0, 0), 28)
        cyl(.24, .34, (q * 1.4, -.83, .44), RIM, s.r, .04, (math.pi / 2, 0, 0), 20)
        if front:
            for y in (-.62, .62): box((.1, .42, .24), (-2.24, y, .92), mat("FFF6C9", .2, emit=.6), s.r, .05)
            box((.1, 1.3, .22), (-2.24, 0, .6), GLASS, s.r, .04)
            prism([(-1.12, 1.4), (-.6, 2.04), (-.68, 2.1), (-1.24, 1.42)], 1.6, (-.05, 0, .02), GLASS, s.r, .01)
        else:
            for y in (-.75, .75): box((.1, .2, .5), (2.24, y, 1.1), mat("FF9AA2", .2, emit=.4), s.r, .04)
        s.f = Face(s.r, q * .5, -.96, 1.02, 1.25)
CAR = empty((0, 0, .2)); FR, RE = Half(True, CAR), Half(False, CAR)
SCR = [line([(.55 + i * .16, -.99, 1.22 - i * .05), (.95 + i * .16, -1.0, .78 + i * .04)], .022, mat("FFFFFF", .8), CAR) for i in range(3)]
KNIFE = empty(HIDE); prism([(-.09, 0), (.09, 0), (.09, 2.4), (-.09, 2.4)], 2.6, (0, 0, 0), mat("EEF3FA", .15, .5), KNIFE, .03); box((.34, .4, 1.3), (0, -.9, 2.95), mat("7A4A2E", .5), KNIFE, .1)
CLOTH = empty(HIDE); cm = mat("5A3E9B", .85); box((2.75, 2.3, 2.5), (0, 0, 1.25), cm, CLOTH, .35)
for i in range(9): ball(.2, (-1.25 + i * .31, -1.12, .16), cm, CLOTH, (1, .6, 1.2), 14)
text("5年後", .72, (0, -1.19, 1.55), WHITE, CLOTH); CLF = Face(CLOTH, 0, -1.17, .8, 1.3)
IMP = []
for i in range(9):
    o = empty(HIDE); m = mat("FF3B3B", .4, coat=.4); ball(.34, (0, 0, .34), m, o, seg=22)
    for q in (-1, 1): bpy.ops.mesh.primitive_cone_add(radius1=.09, depth=.26, location=(q * .18, 0, .72), rotation=(0, q * .35, 0), vertices=12); fin(bpy.context.object, mat("FFC21A", .4), o)
    IMP.append((o, Face(o, 0, -.31, .4, .8, cheeks=False)))
PAY = [coin(1.05) for _ in range(12)]; EXT = [coin(1.0) for _ in range(9)]
MAN, INS = Person("3A86FF", "5B3A29"), Person("F1F5F9", "2B2320", 1.15, "22334A")
LENS = empty((.62, -.35, 1.2), INS.b); bpy.ops.mesh.primitive_torus_add(major_radius=.26, minor_radius=.05, rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, GLASS, LENS); line([(.16, 0, -.2), (.34, 0, -.45)], .06, mat("7A4A2E", .5), LENS)

# ---------- 3つの扉 ----------
DX = 100; DOOR = []
for i, c in enumerate(("2EC27E", "3A86FF", "FF9F1C")):
    r = empty(HIDE); box((2.1, .35, 3.5), (0, 0, 1.75), WHITE, r, .1); box((1.7, .3, 3.1), (0, -.1, 1.6), mat(c, .45, coat=.4), r, .08)
    ball(.11, (.62, -.32, 1.35), GOLD, r, seg=14); DOOR.append((r, Face(r, 0, -.28, 2.2, 1.7)))

# ---------- コイン（月々と総額） ----------
GX = 260
def slab(x): 
    r = empty(HIDE); cyl(.85, .2, (0, 0, .1), GOLD, r, .04, v=36); cyl(.87, .05, (0, 0, .1), mat("D99400", .4, .2), r, .01, v=36); return r
SMALL = [slab(0) for _ in range(2)]; BIG = [slab(0) for _ in range(40)]
SE, BE = empty(HIDE), empty(HIDE); SF, BF = Face(SE, 0, -.86, 0, .9), Face(BE, 0, -.9, 0, 2.0)

C0 = ((0, 0, 1.3), (-1.0, -12.4, 4.0)); C1 = ((0, 0, 1.5), (0, -15.5, 4.8)); C3 = ((1.5, 0, 1.9), (1.0, -10.5, 4.0)); C4 = ((DX, 0, 1.9), (DX, -17.5, 5.2)); C5 = ((.2, 0, 1.3), (.2, -13.0, 4.0))
G1 = ((GX - 1.3, 0, 1.0), (GX - 1.3, -9.0, 2.6)); G2 = ((GX, 0, 3.7), (GX, -17.5, 5.6))
CHOP = at(1, 1) + .55; COVER = at(2, 2) + .1; GREW = at(6, 2) - .1; HOME = at(6, 4) + .4
MOVES = [(S[1] - .1, .6, C1), (S[3] - .2, .6, C3), cut(S[4] - .12, C4), cut(S[5] - .12, C5), cut(S[6] - .12, G1), (GREW, .7, G2), cut(HOME, C0)]
json.dump(dict(chop=CHOP, cover=COVER, imp=S[3] + .1, door=[at(4, j) for j in (1, 2, 3)], bill=at(5, 2), grow=GREW, home=HOME, ph=P), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES))
    op = t < S[1] or t >= HOME; tt = t if t < S[1] else t - HOME - .0
    sp = ease(t, CHOP, .35) if t < S[4] else 0; ins = S[5] - .12 <= t < S[6] - .12; doors = S[4] - .12 <= t < S[5] - .12
    CAR.location = (0, 0, .2 + (.12 * abs(math.sin(tt * math.pi / .5)) if op else 0)); CAR.scale = (1, 1, 1)
    CAR.rotation_euler = (0, 0, (.38 + .10 * math.sin(tt * 1.4)) * (1 - ease(t, S[1] - .1, .5)) if t < S[4] else .38 + .10 * math.sin(tt * 1.4) if op else .12)
    if doors: CAR.location = (DX, -4.2, .1); CAR.scale = (.62,) * 3; CAR.rotation_euler = (0, 0, .15 * math.sin(t * 4))
    TB.location.z = .1
    # 切る
    k = keyed(t, [(CHOP - .55, (4.6, 0)), (CHOP, (.25, 0)), (CHOP + .35, (.25, 0)), (CHOP + .8, (7, 0))])[0]; show(KNIFE, CHOP - .55 < t < CHOP + .8, (0, 0, k))
    j = .1 * math.sin((t - CHOP) * 22) * math.exp(-(t - CHOP) * 4) if t > CHOP and t < S[4] else 0
    # 前半分は、毎月払うたびに小さくなる
    pay = cl((t - at(2, 1) + .5) / (COVER - at(2, 1) + .2)) if S[2] < t < S[4] else 0; st = math.floor(pay * 5 + .0001) / 5; st += ease(pay * 5 % 1, .6, .4) / 5 if pay < 1 else 0
    f = max(.001, 1 - st); FR.r.scale = (f,) * 3; FR.r.location = (-.75 * sp - 1.0 * (1 - f), 0, 0); FR.r.rotation_euler = (0, j, 0)
    RE.r.location = (.75 * sp, 0, 0); RE.r.rotation_euler = (0, -j, 0)
    if t >= S[4]: FR.r.scale = (1, 1, 1); FR.r.location = RE.r.location = (0, 0, 0)
    FR.f.set(t, sad=ins and t > at(5, 1)); RE.f.set(t, sad=ins and t > at(5, 1) or S[1] < t < S[4], ph=1 if CHOP < t < S[4] else 0)
    # 車がくっついている間、顔は前だけ
    one = t < CHOP or t >= S[4]
    for e in RE.f.eyes: e.scale = (.001,) * 3 if one else e.scale
    if one: RE.f.m[0].hide_render = RE.f.m[1].hide_render = True
    for i, o in enumerate(PAY):
        u = (t - (at(2, 0) + .35) - i * .2) / .55; on = 0 < u < 1 and t < S[3]
        show(o, on, mix((-2.0, -2.6, 1.1), (-1.6, -.9, 1.3), u) if on else None)
        if on: o.location.z += 1.6 * math.sin(math.pi * u); o.rotation_euler = (0, 0, u * 8)
    # 後ろ半分は布をかぶせて後回し
    c = ease(t, COVER, .4); on = COVER < t < S[4] - .12; wob = .05 * math.sin((t - COVER) * 16) * math.exp(-max(0, t - COVER - .4) * 3)
    show(CLOTH, on, (1.87, 0, .2 + 5.5 * (1 - c))); CLOTH.scale = (1 + wob, 1 + wob, 1 - wob); CLF.set(t, sad=t > S[3] + 1.0, ph=2)
    # 利息
    spots = [(.75, -.2, 2.72), (1.95, -.3, 2.72), (3.0, -.2, 2.72), (1.35, -.3, 3.35), (2.5, -.3, 3.35), (1.92, -.35, 3.98), (-.1, -1.0, .2), (.3, -1.9, .1), (3.3, -1.7, .1)]
    for i, (o, fc) in enumerate(IMP):
        a = S[3] + .15 + i * .22; k = max(.001, back(t, a, .28)); on = a < t < S[4] - .12
        x, y, z = spots[i]; show(o, on, (x, y, z + hop(t, a, .3, .5) + .06 * abs(math.sin(t * 9 + i)))); o.scale = (k * 1.05,) * 3; fc.set(t, ph=i)
    # 扉
    for i, (r, fc) in enumerate(DOOR):
        a = (S[4] - .5 if 0 else at(4, i + 1)) - .08; k = max(.001, back(t, a, .32)); show(r, doors and t > a, (DX + (i - 1) * 2.55, 0, 0)); r.scale = (k, 1, k); fc.set(t, ph=i)
    # 人
    INS.set(t, None); MAN.set(t, None)
    if doors: MAN.set(t, (DX + 2.3, -4.2), .4 * math.sin(t * 5), 0, 1, jump=.2 * abs(math.sin(t * 6)))
    if ins: p, y, w = follow(t, [(S[5] - .2, (3.6, -1.6)), (S[5] + .8, (2.15, -1.8)), (at(5, 1) + 1.0, (2.15, -1.8)), (at(5, 2), (2.2, -1.7))]); INS.set(t, p, y * .5 if w > .2 else -.5, w, 2)
    if S[2] <= t < S[3] - .1: MAN.set(t, (-2.55, -2.5), .9, 0, 1, jump=.12 * abs(math.sin(t * 8)))
    for i, l in enumerate(SCR): l.hide_render = not (ins and t > at(5, 1) + .35 + i * .12)
    for i, o in enumerate(EXT):
        u = (t - at(5, 2) - .15 - i * .13) / .8; on = ins and 0 < u < 1; q = 1 if i % 2 else -1
        show(o, on, (-.4 + q * u * (1.0 + .18 * i), -1.4 - u, 1.6 + 4 * u - 5 * u * u) if on else None)
        if on: o.rotation_euler = (0, 0, u * 8)
    # 月々と総額
    g = S[6] - .12 <= t < HOME
    for i, o in enumerate(SMALL): show(o, g, (GX - 1.6, 0, i * .2 + 2 * (1 - ease(t, S[6] + i * .08 - .1, .25)))); o.scale = (.8, .8, 1)
    show(SE, g, (GX - 1.6, 0, .85)); SE.location.y = .16; show(SE, False)
    n = 40 * ease(t, GREW + .05, .55)
    for i, o in enumerate(BIG): show(o, g and i < n, (GX + 1.0 + .05 * math.sin(i * 1.7), 0, i * .2)); o.scale = (1.35, 1.35, 1)
    show(BE, g and n > 30, (GX + 1.0, -.3, 6.2)); BF.set(t, sad=True)

run(update, dict(front=(-1.6, -1, 2.9), rear=(1.9, -1, 2.9), d0=(DX - 2.55, -.3, 3.9), d1=(DX, -.3, 3.9), d2=(DX + 2.55, -.3, 3.9), scr=(.9, -1, 1.2), wheel=(-1.4, -1, .6), small=(GX - 1.6, -.8, .8), big=(GX + 1, -.8, 8.3)))
