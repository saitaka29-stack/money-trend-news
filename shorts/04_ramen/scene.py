"""食品サンプルのラーメン。A=カウンター（本物と偽物）、B=お店の前、C=工房 の3か所を切り替える"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

XB, XC = 40, -40                       # お店・工房の置き場所
RED, CREAM, WOOD, DWOOD = mat("E63B2E", .25, coat=.6), mat("FFF6E3", .4), mat("D99A5B", .55), mat("7A4A2B", .6)
GOLD, NAVY, SK = mat("FFC21A", .25, metal=.5, emit=.12), mat("24407A", .7), mat("FFCF9E", .5)

def lathe(prof, m, parent=None, n=48):
    vs = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in prof for i in range(n)]
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new("l", me); sc.collection.objects.link(o)
    return fin(o, m, parent)

def ramen(shine):
    """器＋具。具は [麺, チャーシュー, 卵, なると, のり, ねぎ] の順に返す"""
    r = empty(); c = 1 if shine else .2; g = .08 if shine else .4
    lathe([(0, .02), (.5, .0), (.52, .1), (.8, .2), (1.0, .45), (1.09, .75), (1.12, 1.0), (1.09, 1.03)], RED, r)
    lathe([(1.09, 1.03), (1.05, .98), (1.0, .7), (.7, .35), (0, .3)], CREAM, r)
    lathe([(1.105, .86), (1.125, .87), (1.137, .94), (1.125, .945)], CREAM, r)
    soup = cyl(1.03, .05, (0, 0, .82), mat("D9822B", g, coat=c), r, 0)
    P = [empty((0, 0, 0), r) for _ in range(6)]
    nm = mat("FFD970", g + .1, coat=c); rnd = random.Random(7)
    for i in range(17):
        a = i * .37; x0, y0 = .16 * math.cos(a * 5), .16 * math.sin(a * 3) - .05; R = .28 + .55 * (i % 6) / 6
        pts = []
        for k in range(26):
            u = a + k * .13; q = R + .035 * math.sin(k * 1.5 + i); x, y = x0 + q * math.cos(u), y0 + q * math.sin(u)
            d = math.hypot(x, y); s = min(1, .95 / d); pts.append((x * s, y * s, .86 + .1 * (1 - (d * s) ** 2) + .02 * math.sin(k + i) + .012 * (i % 4)))
        line(pts, .042, nm, P[0])
    pork, fat = mat("C9744F", g + .15, coat=c), mat("FFD9C2", g + .1, coat=c)
    for k, (x, y) in enumerate(((.42, .2), (.55, -.2))):
        e = empty((x, y, 1.02 + .05 * k), P[1]); e.rotation_euler = (.3, .22, k)
        cyl(.35, .08, (0, 0, 0), fat, e, .03); cyl(.29, .09, (0, 0, .004), pork, e, .03)
        line([(.17 * (1 - i / 30) * math.cos(i * .42), .17 * (1 - i / 30) * math.sin(i * .42), .055) for i in range(22)], .018, fat, e)
    for x, y, a in ((-.5, -.38, .3), (-.02, -.58, -.2)):
        e = empty((x, y, 1.03), P[2]); e.rotation_euler = (.35, 0, a)
        ball(.27, (0, 0, 0), mat("FFFDF5", g, coat=c), e, (1.12, .9, .45)); ball(.155, (0, 0, .075), mat("FF9A1F", g, coat=1), e, (1, 1, .45))
    e = empty((-.55, .12, 1.03), P[3]); e.rotation_euler = (.45, -.2, 0)
    pts = []
    for i in range(24):
        a = 2 * math.pi * i / 24; q = .27 + .03 * math.cos(a * 8); pts.append((q * math.cos(a), q * math.sin(a)))
    n = prism(pts, .09, (0, 0, 0), mat("FFFFFF", g, coat=c), e, .02); n.rotation_euler = (math.pi / 2, 0, 0)
    line([((.02 + .16 * i / 26) * math.cos(i * .42), (.02 + .16 * i / 26) * math.sin(i * .42), .055) for i in range(27)], .024, mat("FF5C93", .4), e)
    for x, a in ((-.12, .12), (.22, -.1)):
        o = box((.5, .035, .72), (x, .62 + x * .2, 1.24), mat("173324", .35, coat=c * .6), P[4], .01); o.rotation_euler = (-.16, a, a)
    for i in range(16):
        a, q = rnd.random() * 6.28, .28 * rnd.random() ** .5
        bpy.ops.mesh.primitive_torus_add(major_radius=.062, minor_radius=.022, major_segments=14, minor_segments=8, location=(.02 + q * math.cos(a), .02 + q * math.sin(a), 1.05 + .05 * rnd.random()), rotation=(rnd.random(), rnd.random(), 0))
        fin(bpy.context.object, mat("6CC644" if i % 3 else "B7E07A", g + .1, coat=c), P[5])
    return r, P, Face(r, 0, -1.045, .56, 1.25, CREAM if 0 else EYE), soup
REAL, RP, RF, RS = ramen(False)
FAKE, FP, FF, FS = ramen(True)

# ---------- A カウンター ----------
box((30, 24, .4), (0, -4, -.2), WOOD, bevel=0)
for i in range(-9, 4): box((30, .03, .02), (0, i * 1.3 - 1, .003), mat("B97A40", .6), bevel=0)
box((30, .3, 20), (0, 4.6, 6), mat("FFCF56", .9), bevel=0)
box((5.6, .9, 1.45), (0, 1.75, .72), mat("B5703A", .55), bevel=.08)
def card(s, col):
    e = empty(); box((1.75, .1, .98), (0, 0, .5), WHITE, e, .08); box((1.6, .11, .83), (0, -.01, .5), mat(col, .5), e, .06)
    text(s, .68, (0, -.09, .5), WHITE, e); return e
C10, C100 = card("$10", "2F9E57"), card("$100", "E6352B")
def coin():
    e = empty(); cyl(.4, .13, (0, 0, .065), GOLD, e, .025); cyl(.29, .14, (0, 0, .067), mat("FFDD66", .3, metal=.4, emit=.15), e, .02); return e
COINS = [coin() for _ in range(11)]
STEAM = mat("FFFFFE", .9, emit=.5)
next(n for n in STEAM.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Alpha"].default_value = .28
PUFF = [ball(.2, (0, 0, 0), STEAM, seg=20) for _ in range(9)]
STK = empty()
for q in (-1, 1):
    line([(q * .05, 0, 0), (q * .13 + .95, .5, 2.2)], .05, mat("8E2B1F", .3, coat=.6), STK)

# ---------- B お店の前 ----------
B = empty((XB, 0, 0))
box((30, 16, .4), (0, -4, -.2), mat("B9C3CF", .8), B, 0)
for i in range(-5, 6): box((.04, 16, .02), (i * 1.5, -4, .003), mat("9AA6B4", .8), B, 0)
box((30, .4, 20), (0, 1.8, 6), mat("FFE9C9", .85), B, 0)
for x in (-3.2, .55, 3.2): box((.22, .3, 5), (x, 1.5, 2.5), DWOOD, B)
box((30, .7, .3), (0, 1.35, 4.5), DWOOD, B); box((30, .35, .12), (0, 1.5, .9), DWOOD, B)
# ショーケース
box((3.4, 1.3, 1.1), (-1.35, .95, .55), DWOOD, B); box((3.4, .1, 2.7), (-1.35, 1.5, 2.5), mat("FFF3C4", .6, emit=.35), B, 0)
box((3.4, 1.3, .14), (-1.35, .95, 3.8), DWOOD, B)
for x in (-3.0, .3): box((.1, .1, 2.7), (x, .35, 2.45), DWOOD, B, .02)
box((3.2, .55, .07), (-1.35, 1.2, 2.75), mat("FFFFFF", .3), B, .02)
def plate(x, z, f, k=.36):
    e = empty((x, 1.15, z), B); cyl(k, .06, (0, 0, .04), WHITE, e, .02); f(e); return e
def omu(e): ball(.27, (0, 0, .16), mat("FFCB2E", .2, coat=1), e, (1.1, .8, .65)); line([(-.18, -.12, .31), (-.05, -.16, .33), (.06, -.1, .35), (.18, -.14, .3)], .03, RED, e)
def pudding(e): lathe([(.26, .06), (.2, .36), (0, .37)], mat("FFD36B", .2, coat=1), e); cyl(.2, .05, (0, 0, .38), mat("8A4318", .15, coat=1), e, .02); ball(.07, (0, 0, .46), RED, e)
def gyoza(e): [ball(.13, (-.2 + .2 * i, 0, .13), mat("F3CF92", .25, coat=1), e, (.7, 1.5, .8)) for i in range(3)]
SIDE = [plate(-2.35, 2.79, omu), plate(-1.35, 2.79, gyoza), plate(-.35, 2.79, pudding)]
# 入口とのれん
box((2.3, .1, 3.6), (1.88, 1.55, 1.8), mat("5A3825", .7), B, 0)
NOREN = []
for i in range(3):
    e = empty((1.15 + i * .74, 1.22, 4.2), B); box((.7, .05, 1.25), (0, 0, -.62), NAVY, e, .02); text("らぁ麺"[i], .52, (0, -.04, -.62), WHITE, e); NOREN.append(e)
box((6.6, .3, 1.25), (0, 1.25, 5.45), mat("C9302A", .5), B, .08); text("ラーメン", 1.0, (0, 1.05, 5.45), CREAM, B)
LAMP = []
for x in (-2.75,):
    e = empty((x, .3, 4.35), B); ball(.42, (0, 0, -.55), mat("FF4B33", .5, emit=.5), e, (1, 1, 1.2)); LAMP.append(e)
    for z in (-.04, -1.05): cyl(.2, .1, (0, 0, z), EYE, e)
# 読めないメニュー
MENU = empty((2.05, -.35, 0), B); MENU.rotation_euler = (-.12, 0, -.12)
box((1.35, .1, 2.0), (0, 0, 1.1), DWOOD, MENU); box((1.15, .11, 1.75), (0, -.01, 1.12), mat("1F3B33", .8), MENU, .02)
for i, s in enumerate(("醤油拉麺", "味噌拉麺", "叉焼麺", "餃子定食")): text(s, .25, (0, -.08, 1.75 - i * .4), CREAM, MENU)

# ---------- C 工房 ----------
C = empty((XC, 0, 0))
box((30, 5.4, .4), (0, -1.6, -.2), mat("B9CBD6", .6), C, .05); box((30, .3, 20), (0, 4.6, 4), mat("7CC9C3", .9), C, 0)
for z in (4.0, 5.7):
    box((6.4, .9, .12), (0, 4.0, z), mat("FFFFFF", .5), C, .03)
    for i in range(6):
        x = -2.5 + i; f = (omu, pudding, gyoza)[(i + int(z)) % 3]; e = empty((x, 3.9, z + .06), C); e.scale = (1.15,) * 3
        cyl(.36, .06, (0, 0, .04), WHITE, e, .02); f(e)
for x, c in ((-2.1, "FFCB2E"), (2.1, "E6352B"), (2.05, "6CC644")):
    y = -.2 if c != "6CC644" else .75
    cyl(.24, .5, (x, y, .25), WHITE, C, .04); cyl(.25, .16, (x, y, .3), mat(c, .4), C, .01); cyl(.2, .03, (x, y, .51), mat(c, .3), C, .01)

def person(shirt, hair):
    m = empty(); b = empty((0, 0, 0), m)
    ball(.5, (0, 0, .62), mat(shirt, .5), b, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), SK, b, seg=32)
    if hair: ball(.5, (0, .07, 1.56), mat(hair, .6), b, (1, .97, .92), 32)
    return m, b, Face(b, 0, -.43, 1.42, 1.05), [ball(.17, (q * .22, -.05, .1), mat("22304F", .5), m, (1, 1.4, .7)) for q in (-1, 1)]
ART, AB, AF, _ = person("F4F7FA", "3A2A22")
bpy.ops.mesh.primitive_torus_add(major_radius=.475, minor_radius=.055, location=(0, .02, 1.68), rotation=(-.12, 0, 0)); fin(bpy.context.object, NAVY, AB)
box((.62, .1, .6), (0, -.4, .55), NAVY, AB, .04)
HAND = [ball(.15, (0, 0, 0), SK) for _ in (0, 1)]
for q in (-1, 1): line([(q * .05, .0, .02), (q * .015, -.1, -.5)], .02, mat("B8C2CC", .2, metal=.8), HAND[1])
ART.location = (XC, 1.55, -.5); ART.scale = (1.75,) * 3
def tourist(shirt, hair, hat, pack):
    p = person(shirt, hair); box((.7, .34, .8), (0, .5, .85), mat(pack, .5), p[1], .12)
    cyl(.68, .06, (0, .03, 1.75), mat(hat, .7), p[1], .02); cyl(.42, .34, (0, .03, 1.92), mat(hat, .7), p[1], .1)
    p[1]["hand"] = 0; return p, ball(.13, (0, 0, 0), SK, p[1])
(T1, T1B, T1F, T1L), T1H = tourist("2EC4B6", "C98B3B", "FFF0C9", "FF7F11")

# ---------- 光（いま映している場所へ動かす） ----------
RIG = empty()
for a in (((-4, -6, 9), (0, 0, 1), 4, 900, (1, .95, .87)), ((6, -5, 7), (0, 0, 1), 5, 420, (.88, .94, 1))):
    area(*a); o = sc.collection.objects[-1]; o.parent = RIG; RIG[f"l{int(a[0][0])}"] = a[3]
LIGHTS = [(o, o.data.energy) for o in RIG.children]

# ---------- 時間割 ----------
CUT = lambda i: S[i] - .15
TAP0 = S[0] + D[0] * .68; TAP1 = S[6] + D[6] * .82; LOOPT = S[6] + D[6] * .40      # カチン・お店からカウンターへ
SMILE = S[4] + D[4] * .50; SOG = S[5] + .15; YEARS = S[5] + D[5] * .42
DROP = [S[2] + D[2] * k for k in (.40, .50, .58, .66, .74, .84)]
COIN = [S[3] + D[3] * .35 + .09 * i for i in range(11)]
json.dump(dict(tap0=TAP0, tap1=TAP1, loop=LOOPT, smile=SMILE, sog=SOG, years=YEARS, drop=DROP, coin=COIN), open(f"{W}/events.json", "w"))
def place(t):
    if t < CUT(1) or CUT(3) <= t < CUT(4) or CUT(5) <= t < CUT(6) or t >= LOOPT: return "A"
    return "C" if CUT(2) <= t < CUT(3) else "B"
CA = ((0, .3, .95), (0, -9.7, 5.6))
def camera(t):
    if t < CUT(1): return cams(t, CA, [(S[0] + D[0] * .45, .5, ((.75, .1, .9), (.6, -7.6, 4.8)))])
    if t < CUT(2): return cams(t, ((XB, 0, 2.35), (XB, -14.2, 4.0)), [(S[1] + .35, 1.3, ((XB - 1.35, .3, 2.0), (XB - 1.1, -7.6, 3.4)))])
    if t < CUT(3): return cams(t, ((XC, .3, .75), (XC, -10.8, 5.0)), [(CUT(2), D[2], ((XC, .2, .55), (XC, -9.2, 5.0)))])
    if t < CUT(4): return cams(t, CA, [(S[3] + D[3] * .3, 1.2, ((0, .5, .85), (0, -9.9, 6.6)))])
    if t < CUT(5): return cams(t, ((XB + .9, 0, 1.2), (XB + .9, -11.4, 3.2)), [(S[4] + D[4] * .40, .6, ((XB - .55, 0, 1.2), (XB - .4, -11.2, 3.2)))])
    if t < CUT(6): return CA
    if t < LOOPT: return cams(t, ((XB - 1.35, .3, 2.0), (XB - 1.1, -7.2, 3.3)), [(CUT(6), 1.7, ((XB, 0, 2.35), (XB, -14.2, 4.0)))])
    return cams(t, ((.75, .1, .9), (.6, -7.6, 4.8)), [(TAP1 + .15, .7, CA)])

def update(t):
    p = place(t); look(*camera(t))
    RIG.location = dict(A=(0, 0, 0), B=(XB, -1.5, 1), C=(XC, 0, 0))[p]
    # 年月が流れるときは、光がちかちか昼夜に変わる
    dim = 1 - .55 * (.5 - .5 * math.cos((t - YEARS) / .9 * 6 * math.pi)) if YEARS < t < YEARS + .9 else 1
    for o, e in LIGHTS: o.data.energy = e * dim
    beat = .05 * abs(math.sin((t if t < END / 2 else t - END) * math.pi / .5))
    sog = ease(t, SOG, 1.0) if CUT(5) <= t < CUT(6) else 0; gone = CUT(5) <= t and t >= YEARS + .3 and t < CUT(6)
    # 本物
    REAL.location = HIDE if gone else (-1.25, 0, beat * (1 - sog)); REAL.scale = (1, 1, 1 - .05 * sog)
    RP[0].scale = (1 + .03 * sog, 1 + .03 * sog, 1 + .24 * sog); RP[0].location.z = .06 * sog
    for i, q in enumerate(RP[1:]): q.location.z = .1 * sog if i in (0, 1, 2, 4) else 0
    RP[4].scale = (1, 1, 1 - .22 * sog)
    RF.set(t, sad=sog > .4, ph=1)
    for i, o in enumerate(PUFF):
        u = (t * .55 + i / 9) % 1; k = math.sin(math.pi * u) * (1 - sog)
        o.location = (-1.25 + .5 * math.sin(i * 2.4) + .1 * math.sin(t * 3 + i), .1 + .3 * math.cos(i * 1.7), 1.25 + 1.0 * u) if p == "A" and k > .05 and not gone else HIDE; o.scale = (k, k, k * 1.2)
    # 偽物
    knock = sum(.05 * math.sin((t - a) * 45) * math.exp(-(t - a) * 9) for a in (TAP0, TAP0 + .32, TAP1, TAP1 + .32) if 0 < t - a < .6)
    FAKE.rotation_euler = (0, knock, 0); FAKE.scale = (1,) * 3; FAKE.rotation_euler.z = 0
    if p == "A":
        FAKE.location = (1.25, 0, beat + hop(t, YEARS + 1.0) + hop(t, S[3] + .3, .35, .25))
    elif p == "B":
        FAKE.location = (XB - 1.35, .72, 1.1 + hop(t, S[1] + 1.4, .4, .3) + hop(t, SMILE - .35, .35, .25) + hop(t, SMILE, .35, .25) + hop(t, S[6] + .3, .4, .25)); FAKE.scale = (.98,) * 3
    else: FAKE.location = (XC, -1.0, .0 + hop(t, DROP[5] + .3, .35, .25))
    FF.set(t, ph=2)
    for i, q in enumerate(FP):
        if p == "C":
            e = ease(t, DROP[i] - .3, .3); q.location = (0, 0, 1.0 * (1 - e)) if e > 0 else HIDE; s = .7 + .3 * e; q.scale = (s, s, s)
        else: q.location = (0, 0, 0); q.scale = (1, 1, 1)
    # 値札とコイン
    coins = CUT(3) <= t < CUT(4)
    for c, x in ((C10, -1.25), (C100, 1.25)):
        c.location = HIDE if coins and t > COIN[0] - .25 or (c is C10 and gone) else (x, 1.65, 1.46); w = 1 + .06 * math.sin(t * 6 + x); c.scale = (w, w, w)
    for i, c in enumerate(COINS):
        k = 1 - ease(t, COIN[i] - .2, .2); x, n = (-1.25, 0) if i == 0 else (1.25, i - 1)
        c.location = (x + .03 * math.sin(i * 5), 1.6, 1.46 + .135 * n + 2.5 * k) if coins and k < 1 else HIDE
    # おはし
    def tapper(a): return ease(t, a - .18, .16) - .35 * ease(t, a + .02, .12) + .35 * ease(t, a + .2, .1) - 1.0 * ease(t, a + .45, .35)
    k = tapper(TAP0) if t < CUT(1) else tapper(TAP1) if t >= LOOPT else 0
    vis = TAP0 - .75 < t < TAP0 + .9 or TAP1 - .75 < t < TAP1 + .9
    STK.location = (1.5, -.1, 1.17 + 1.6 * (1 - k)) if vis else HIDE
    if vis:
        a = TAP0 if t < CUT(1) else TAP1; STK.location.z += 4 * (1 - ease(t, a - .75, .4)) + 4 * ease(t, a + .5, .35)
    # 工房の職人
    AB.rotation_euler = (.12, 0, .06 * math.sin(t * 5)); AB.location.z = .03 * abs(math.sin(t * 6)); AF.set(t, ph=1)
    i = next((i for i, d in enumerate(DROP) if t < d + .02), 5); q = FP[i].location.z if FP[i].location.z > -5 else 1.0
    tx = (0, .5, -.3, -.55, .1, 0)[i]
    HAND[0].location = (XC - 1.15, -.75, .85) if p == "C" else HIDE
    HAND[1].location = (XC + tx, -1.0, 1.65 + q) if p == "C" else HIDE
    if p == "C" and t > DROP[5] + .1: HAND[1].location = (XC + 1.25, -.6, 1.5 + .15 * math.sin(t * 14))
    # 旅行者
    show = CUT(4) <= t < CUT(5) or CUT(6) <= t < LOOPT
    if show and t < CUT(5):
        q = keyed(t, [(S[4] + D[4] * .36, (.35, -1.3)), (SMILE, (.6, -1.25))]); r = keyed(t, [(S[4] + D[4] * .36, (.62, 0)), (SMILE, (-.5, 0))])[0]
        T1.location = (XB + q[0], q[1], 0); T1B.rotation_euler = (0, .1 * math.sin(t * 5) * (t < SMILE), r); T1B.location.z = hop(t, SMILE + .1) + hop(t, SMILE + .6) + hop(t, SMILE + 1.2, .4, .2)
        T1F.set(t, sad=t < SMILE - .1, ph=2); u = ease(t, SMILE - .2, .3); T1H.location = mix((.42, -.42, 1.05), (-.75, -.25, 1.15), u)
    elif show:
        q = keyed(t, [(CUT(6), (.7, -.9)), (S[6] + .6, (.7, -.9)), (LOOPT, (1.7, .5))]); w = 1 if t > S[6] + .6 else 0
        T1.location = (XB + q[0], q[1], abs(math.sin(t * 11)) * .15); T1B.rotation_euler = (0, .08 * math.sin(t * 11), .3); T1B.location.z = 0; T1F.set(t); T1H.location = (-.5, -.3, 1.2)
    else: T1.location = HIDE
    T1.scale = (1.12,) * 3
    for i, e in enumerate(NOREN): e.rotation_euler = (-.08 - .06 * math.sin(t * 2.5 + i * .8) - .7 * ease(t, LOOPT - .7, .5) * (p == "B" and t > S[6]), 0, 0)
    for i, e in enumerate(LAMP): e.rotation_euler = (0, .06 * math.sin(t * 2 + i), 0)

run(update, dict(real=(-1.25, 0, 1.6), fake=(1.25, 0, 1.6), clink=(1.5, -.2, 1.3), menu=(XB + 2.05, -.4, 2.3), man=(XB + .35, -1.3, 2.4), man2=(XB + .5, -1.25, 2.4), win=(XB - 1.35, .7, 2.5), c1=(-1.25, 1.6, 1.8), c10=(1.25, 1.6, 2.9)))
