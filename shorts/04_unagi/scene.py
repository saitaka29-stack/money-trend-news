"""うなぎ屋の松竹梅を、夕焼けの昔ばなし絵巻で。松が来たとたん、お客さんが梅から竹へ移る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

bg.inputs[0].default_value = (1, .74, .55, 1); bg.inputs[1].default_value = .55
WOOD, DARK, THATCH = mat("A8683A", .7), mat("5A3420", .7), mat("9A7440", .95)
GOLD, RED, RICE = mat("FFC02E", .25, .7), mat("D93A2B", .45, coat=.3), mat("FFF9EA", .6)

# 夕焼けの空・日・山（版画のような平たい重なり）
for i, c in enumerate(("FFD98A", "FFC271", "FFA45C", "F9834F", "E8654C", "C94F57", "9C4060")):
    box((70, .1, 5.2), (0, 24 - i * .02, 1 + i * 4.6), mat(c, .9, emit=.55), bevel=0)
cyl(3.6, .2, (3.4, 23, 13.2), mat("FF4B33", .8, emit=.9), rot=(math.pi / 2, 0, 0), v=64, bevel=0)
def mount(x, w, h, y, c): prism([(-w, 0), (w, 0), (w * .18, h), (-w * .12, h * .96)], .4, (x, y, -.5), mat(c, .9), bevel=.25)
mount(-7, 9, 9.5, 21, "8A5578"); mount(6, 9, 7, 20, "75507E"); mount(-1.5, 9, 5, 19, "5F4A78")
for x, y, k in ((-6.2, 21.5, 1), (.2, 22, .8), (7, 21.5, .9)):              # かすみ雲
    for q, z in ((0, 0), (1.3, .5), (-1.4, .45)): box((4.6 * k, .3, .5), (x + q, y, 16.5 + z * 1.4 + k * 2), mat("FFE9B8", .9, emit=.4), bevel=.24)
box((70, 60, .4), (0, 5, -.2), mat("D8A05C", .95), bevel=0)

# うなぎ屋
box((9.4, 3, 6), (0, 5.4, 3), mat("F3DDB4", .9), bevel=.05)
for x in (-4.6, -1.6, 1.6, 4.6): box((.3, .3, 6), (x, 3.8, 3), DARK)
for z in (.5, 4.3, 5.9): box((9.6, .28, .28), (0, 3.82, z), DARK)
prism([(-6.4, 0), (6.4, 0), (4.6, 2.9), (-4.6, 2.9)], 5.4, (0, 5.2, 5.9), THATCH, bevel=.3)
for i in range(23): x = -5.5 + i * .5; line([(x, 2.45, 6.0), (x * .8, 2.45, 8.7)], .035, mat("6E4F28", .95))
box((9.8, 1.2, .5), (0, 5.2, 8.9), DARK, bevel=.15)
NOREN = []
for i, ch in enumerate("うなぎや"):
    e = empty((-2.4 + i * 1.6, 3.5, 5.75)); NOREN.append(e)
    box((1.5, .08, 1.75), (0, 0, -.88), mat("B3262A", .8), e, .03); text(ch, 1.1, (0, -.07, -.9), WHITE, e)
LAMP = []
for x in (-4.3, 4.3):
    e = empty((x, 3.1, 5.5)); LAMP.append(e); ball(.62, (0, 0, -.8), mat("FF9A3C", .7, emit=.75), e, (1, 1, 1.25)); cyl(.32, .16, (0, 0, 0), DARK, e); cyl(.32, .16, (0, 0, -1.6), DARK, e)
# 松の木
for x, s in ((-6.3, 1), (6.4, .85)):
    cyl(.28, 6 * s, (x, 6.5, 3 * s), DARK)
    for dx, z, r in ((-.7, 6, 1.5), (.8, 5, 1.3), (-.4, 3.9, 1.2)): ball(r * s, (x + dx, 6.2, z * s), mat("3E7A4E", .9), scale=(1.25, .8, .42))

# 台（ひな壇）
box((8.4, 2.0, 1.7), (0, .4, .85), WOOD, bevel=.08); box((8.7, 2.3, .16), (0, .4, 1.75), DARK, bevel=.05)
box((8.5, .06, .9), (0, -.63, .95), RED, bevel=.02)
for i in range(9): prism([(-.42, 0), (.42, 0), (0, -.5)], .05, (-3.6 + i * .9, -.69, 1.36), GOLD, bevel=.02)
ZT = 1.83

def unaju(kind):
    r = empty(); c, inner = dict(matsu=("D9A21B", "B3262A"), take=("3F9B54", "B3262A"), ume=("E8688C", "7A2038"))[kind]
    m = mat(c, .25, .35 if kind == "matsu" else 0, coat=.7); n = 2 if kind == "matsu" else 1
    if n == 2: box((1.9, 1.4, .5), (0, 0, .25), m, r, .08); box((1.94, 1.44, .07), (0, 0, .5), RED, r, .02)
    z0 = .5 * (n - 1); box((1.8, 1.35, .82), (0, 0, z0 + .41), m, r, .1); box((1.84, 1.39, .09), (0, 0, z0 + .82), mat(inner, .3, coat=.6), r, .03)
    ball(.7, (0, .02, z0 + .82), RICE, r, (1.1, .82, .3))
    for i in range({"ume": 1, "take": 2, "matsu": 3}[kind]):                 # 値段が上がるほど、うなぎが増える
        k = {"ume": 1, "take": 2, "matsu": 3}[kind]; e = empty(((i - (k - 1) / 2) * .52, -.05, z0 + 1.03 + (i % 2) * .04), r); e.rotation_euler = (.28, .05 * (i - 1), .12)
        box((.47, 1.05, .15), (0, 0, 0), mat("8A3E12", .16, coat=1), e, .07)
        for j in (-1, 0, 1): box((.42, .05, .03), (0, j * .3, .08), mat("4A1E08", .3), e, .01)
    f = Face(r, 0, -.7, z0 + .47, 1.25)
    sg = empty((0, .75, 0), r); box((.1, .1, 2.6), (0, 0, z0 + 1.3), DARK, sg, .02)     # 木札
    box((1.0, .14, 1.05), (0, -.05, z0 + 2.45), mat("F7E3B5", .8), sg, .06); text(dict(matsu="松", take="竹", ume="梅")[kind], .82, (0, -.14, z0 + 2.45), mat("2A1710", .8), sg)
    if kind == "matsu":
        for q in (-1, 1): ball(.24, (q * .78, -.35, z0 + 1.0), mat("2F8F4E", .8), r, (1, 1, .7))
    return r, f, sg
MAT, TAK, UME = unaju("matsu"), unaju("take"), unaju("ume")
XM, XT, XU = 2.75, 0, -2.75
def koban(n, x):                                                          # 小判＝値段の目安
    g = empty()
    for i in range(n): cyl(.25, .07, (0, 0, .04 + i * .08), GOLD, g, bevel=.015, v=24).scale = (1.0, .75, 1)
    g.location = (x, -.55, ZT); return g
KU, KT, KM = koban(1, XU + 1.15), koban(3, XT + 1.17), koban(9, XM + 1.18)
# 松が落ちてくるときの後光
RAY = empty((XM, 1.9, ZT + 1.3)); [box((.22, .05, 3.4), (math.sin(k * math.pi / 6) * 2.4, 0, math.cos(k * math.pi / 6) * 2.4), mat("FFE36B", .5, emit=1.2), RAY, .02).__setattr__("rotation_euler", (0, k * math.pi / 6, 0)) for k in range(12)]

SKIN, HAIR = mat("FFD0A1", .55), mat("1E1820", .5)
def person(col, girl=False, boss=False):
    r = empty(); b = empty(parent=r); m = mat(col, .75)
    ball(.5, (0, 0, .6), m, b, (1, .85, 1.15)); cyl(.515, .16, (0, 0, .58), mat("2F2440" if not boss else "FFFFFF", .7), b, bevel=.05).scale = (1, .86, 1)
    for q in (-1, 1): ball(.17, (q * .5, -.08, .68), m, b, (.9, 1, 1.5))
    ball(.46, (0, 0, 1.42), SKIN, b); f = Face(b, 0, -.42, 1.4, 1.02)
    if girl:
        ball(.49, (0, .1, 1.53), HAIR, b, (1, .95, .9)); ball(.24, (0, .12, 2.0), HAIR, b); ball(.09, (.26, -.1, 1.93), RED, b)
    else:
        ball(.475, (0, .13, 1.47), HAIR, b, (1.02, .9, .92)); box((.17, .5, .14), (0, .02, 1.92), HAIR, b, .06)
    if boss: cyl(.485, .13, (0, 0, 1.62), WHITE, b, bevel=.03); ball(.1, (.42, -.25, 1.66), WHITE, b)
    ft = [ball(.15, (q * .2, -.08, .08), DARK, r, (1, 1.4, .6)) for q in (-1, 1)]
    return r, b, f, ft
P = [person("4C78C9"), person("E07A5F", True), person("6BA368"), person("9A6FC0", True), person("E0A030"), person("3AA6A0", True)]
BOSS = person("2E4C8C", boss=True)

area((-7, -9, 12), (0, 0, 2.5), 5, 1500, (1, .83, .62)); area((8, -8, 9), (0, 1, 2), 5, 750, (1, .72, .6)); area((0, 1, 12), (0, 5, 3), 5, 500, (1, .8, .55))

HOOK = ((0, 0, 3.1), (0, -18.6, 5.2)); SHOP = ((-.1, 0, 2.5), (-.1, -20.8, 7.4)); CM = ((1.75, 0, 2.3), (1.0, -13.8, 5.4))
CU = ((-2.0, 0, 1.75), (-1.3, -14.2, 5.8)); CT = ((0, 0, 1.6), (0, -14.8, 6.0)); PAIR = ((1.4, 0, 2.9), (.6, -11.6, 4.0))
d = D
CLOSE = 1.05; OPEN = 1.75; END0 = S[6] + d[6] * .56                                   # 絵巻が閉じる／開く
LAND = S[2] + d[2] * .62
MOVE = S[3] + d[3] * .36; PICK = [MOVE + .28 * k for k in range(5)]
json.dump(dict(close=CLOSE, open=OPEN, land=LAND, picks=PICK, end=END0, wink=S[6] + d[6] * .3), open(f"{W}/events.json", "w"))
MOVES = [(1.4, .02, SHOP), (S[2] + d[2] * .4, .7, CM), (S[3] - .1, .8, SHOP), (S[4] - .1, .5, CM), (S[4] + d[4] * .33, .5, CU), (S[4] + d[4] * .7, .5, CT),
         (S[5] - .1, .8, SHOP), (S[6] - .1, .7, PAIR), (END0, .9, HOOK)]
SPOT = [(-3.1, -2.3), (-1.8, -2.5), (-3.3, -3.7), (-2.2, -3.9), (-1.0, -4.1), (3.0, -2.6)]   # 梅の前
GOAL = [(-.75, -2.3), (.8, -2.4), (-1.3, -3.7), (0, -3.9), (1.3, -3.8), None]                # 竹の前

def update(t):
    look(*cams(t, HOOK, MOVES)); hook = t < 1.4 or t > END0 + .3
    for i, e in enumerate(NOREN): e.rotation_euler = (.1 * math.sin(t * 2 + i * .7), 0, 0)
    for i, e in enumerate(LAMP): e.rotation_euler = (0, .06 * math.sin(t * 1.7 + i), 0)
    bob = lambda k, a=.05: a * abs(math.sin((t + k * .13) * math.pi / .55))
    sadT = 1.4 <= t < MOVE + .4
    crowd = S[3] + d[3] * .4 < t < END0
    # 竹
    r, f, sg = TAK; r.location = (XT, .2, ZT + (0 if sadT else bob(0, .14 if crowd else .06))); f.set(t, sadT, 1)
    r.rotation_euler = (0, .05 * math.sin(t * 1.6) if sadT else .04 * math.sin(t * 6), 0); u = 1.18 if S[5] < t < S[6] else 1; r.scale = (mix((1,), (u,), ease(t, S[5], .4))[0],) * 3
    # 梅
    r, f, sg = UME; happy = 1.4 < t < MOVE; r.location = (XU, .2, ZT + bob(1, .12 if happy else .05)); f.set(t, MOVE + .8 < t < S[6], 2); r.rotation_euler = (0, .04 * math.sin(t * 5), 0)
    # 松：空から降ってくる
    r, f, sg = MAT; z = ZT + 11 * (1 - ease(t, LAND - .55, .55) ** 1.5) if 1.4 < t < LAND else ZT + hop(t, LAND, .3, .3) + bob(2, .05)
    if 1.4 < t < LAND - .6: z = -60
    r.location = (XM, .2, z); f.set(t, False, 3); r.rotation_euler = (0, .03 * math.sin(t * 4), 0)
    w = EV_W = S[6] + d[6] * .3
    if w < t < w + .6: f.eyes[0].scale = (1.5, .5, .16); r.rotation_euler = (0, -.13 * math.sin(math.pi * (t - w) / .6), -.35 * math.sin(math.pi * (t - w) / .6))
    KM.location.z = ZT if hook or t > LAND + .25 else -60
    ray = LAND - .1 < t < S[3] - .1; RAY.location.z = ZT + 1.6 if ray else -60; RAY.rotation_euler = (0, t * .8, 0); s = .6 + .4 * back(t, LAND - .1, .4); RAY.scale = (s, s, s)
    # 店主
    r, b, bf, ft = BOSS; up = ease(t, S[2] - .1, .4) * (1 - ease(t, S[4] - .3, .3)); r.location = (1.35 if t < S[3] else 1.45, 1.9, -1.0 + 2.6 * up) if up > 0 else HIDE
    r.scale = (1.25,) * 3; b.location.z = bob(3, .1) if t > LAND else 0; bf.set(t, t < LAND - .5, 2); b.rotation_euler = (0, .12 * math.sin(t * 9) if t < LAND - .5 else 0, .4 if t > LAND - .5 else 0)
    # お客さん
    for k, (r, b, cf, ft) in enumerate(P):
        if hook: r.location = HIDE; continue
        g = GOAL[k]; keys = [(1.6 + k * .22, (-9 + k * .3, -3.2 - .2 * k)), (2.9 + k * .28, SPOT[k])]
        if k == 5: keys = [(LAND + .5, (9, -2.6)), (LAND + 1.3, SPOT[5]), (S[3] + .4, SPOT[5]), (MOVE + 1.3, (2.1, -2.6))]
        elif g: keys += [(PICK[k], SPOT[k]), (PICK[k] + .75, g)]
        p, q = keyed(t, keys), keyed(t + .08, keys); v = math.dist(p, q) / .08; w = cl(v / 1.5)
        r.location = (*p, 0); r.scale = (1.12,) * 3; b.location.z = abs(math.sin(t * 11 + k)) * .15 * w + (0 if w > .1 else bob(k, .1))
        b.rotation_euler = (0, .07 * math.sin(t * 11) * w, max(-1.1, min(1.1, (q[0] - p[0]) * 9)))
        for i, o in enumerate(ft): o.location.z = .08 + .15 * max(0, math.sin(t * 11 + i * math.pi)) * w
        cf.set(t, k == 5 and t < MOVE + 1, k)

run(update, dict(matsu=(XM, 0, ZT + 3.6), take=(XT, 0, ZT + 3.1), ume=(XU, 0, ZT + 3.1), takeb=(XT, -.8, ZT + .4)))
