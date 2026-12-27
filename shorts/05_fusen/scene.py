"""くっつかない「のり」が、付箋になるまでのドラマ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from drama import *

HEX = ("FFE066", "FF9EB5", "8FE3C0", "9CC9FF", "FFB877", "CBB2FF"); NOTE = [mat(c, .75) for c in HEX]
MINT, CAP, SH, DARK, WOOD, RED = mat("8CF0CC", .15, coat=1, emit=.08), mat("FF8A1F", .35, coat=.6), mat("F6F4EE", .5), mat("1C1B22", .4, coat=.4), mat("B9783F", .5, coat=.2), mat("E3212B", .4, emit=.1)

def glue(k=1):
    """主人公：オレンジのキャップをかぶった、のりのしずく"""
    r = empty(); b = empty((0, 0, 0), r); r.scale = (k,) * 3
    pf = [(0, .01)] + [(.64 * math.sin(a) ** .8 * (1 - .28 * (1 - math.cos(a)) / 2), .56 - .56 * math.cos(a)) for a in [math.pi * i / 16 for i in range(1, 13)]] + [(.27, 1.12), (.22, 1.2), (.2, 1.28)]
    m = 40; vs = [(q * math.cos(2 * math.pi * j / m), .82 * q * math.sin(2 * math.pi * j / m), z) for q, z in pf for j in range(m)]
    fs = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(len(pf) - 1) for j in range(m)]
    me = bpy.data.meshes.new("g"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("g", me); sc.collection.objects.link(o); fin(o, MINT, b)
    cyl(.27, .1, (0, 0, 1.24), CAP, b, .03); cyl(.2, .26, (0, 0, 1.4), CAP, b, .05)
    ball(.07, (-.3, -.36, .92), mat("FFFFFF", .1, emit=.7), b, (1.2, .4, .7), 14)
    for q in (-1, 1): ball(.15, (q * .3, -.12, .06), MINT, b, (1.1, 1.3, .7), 16)
    return r, b, Actor(b, 0, -.5, .6, 1.1)
def note(m, w=.9, face=False):
    """付箋：下の端が少しめくれた紙。原点は上の端の中央"""
    r = empty(); n = 10; vs = []; fs = []
    for i in range(n + 1):
        u = i / n; z = -u * w; y = -.02 - .16 * w * max(0, u - .45) ** 2 * 3
        vs += [(-w / 2, y, z), (w / 2, y, z)]
        if i: fs.append((2 * i - 2, 2 * i - 1, 2 * i + 1, 2 * i))
    me = bpy.data.meshes.new("n"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("n", me); sc.collection.objects.link(o); o.data.materials.append(m)
    d = o.modifiers.new("s", "SOLIDIFY"); d.thickness = .015; o.data.shade_smooth(); o.parent = r
    return (r, Actor(r, 0, -.1, -.46 * w, w * .82)) if face else r

# ---------- 研究所の壁（最初と最後の舞台） ----------
WALL = mat("DCE6F2", .7)
box((20, .2, 14), (0, 1, 5), WALL, bevel=0); box((20, 10, .2), (0, -3.5, -.1), mat("8C6B52", .4, coat=.3), bevel=0)
box((20, .12, .35), (0, .85, .17), SH, bevel=.02)
RIV = []                                                    # 重りを支える、強いのりたち
for i, (x, c) in enumerate(((-1.45, "FF7A45"), (1.45, "4C7DFF"))):
    o = empty((x, .55, 3.15)); m = mat(c, .3, coat=.6)
    ball(.42, (0, 0, 0), m, o, (1.05, .75, 1), 28); f = Actor(o, 0, -.31, .02, .8)
    line([(0, -.1, -.35), (0, -.1, -.85)], .035, DARK, o); prism([(-.42, 0), (.42, 0), (.28, .5), (-.28, .5)], .4, (0, -.12, -1.35), mat("565C6B", .35, .5), o, .05); text("10kg", .24, (0, -.345, -1.13), SH, o)
    RIV.append((o, f))
HERO, HB, HF = glue()
SIGN = empty(); box((1.5, .07, .52), (0, 0, 0), SH, SIGN, .04); box((1.4, .08, .42), (0, -.005, 0), RED, SIGN, .03); text("失敗作", .36, (0, -.06, 0), mat("FFFFFF", .5, emit=.5), SIGN)

# ---------- 1968年の研究室 ----------
X1 = 40
box((14, 12, .2), (X1, 0, -.1), mat("8FA7A0", .4, coat=.2), bevel=0); box((14, .2, 12), (X1, 4, 5), mat("BFD6C8", .8), bevel=0)
box((6, 1.9, 1.1), (X1, 0, .55), WOOD); box((6.2, 2.1, .12), (X1, 0, 1.14), SH)
CAL = empty((X1 - 1.15, 3.8, 5.0)); box((1.7, .1, 1.5), (0, 0, 0), SH, CAL, .04); box((1.7, .12, .4), (0, -.01, .58), RED, CAL, .04); text("1968", .62, (0, -.07, -.16), DARK, CAL)
for z in (3.4, 4.6):
    box((2.4, .6, .08), (X1 + 1.9, 3.6, z), WOOD, bevel=.02)
    for i in range(4): cyl(.17, .5, (X1 + 1.05 + i * .5, 3.5, z + .3), NOTE[(i + int(z)) % 6], bevel=.05, v=20); cyl(.08, .2, (X1 + 1.05 + i * .5, 3.5, z + .62), SH, bevel=.02, v=14)
SCI = Person("FFFFFF", hair="6B4A2F", k=1.75)
for q in (-1, 1): line([(q * .22 + .17 * math.cos(math.pi * i / 10), -.53, 1.4 + .17 * math.sin(math.pi * i / 10)) for i in range(21)], .022, DARK, SCI.b)
line([(-.05, -.53, 1.42), (.05, -.53, 1.42)], .022, DARK, SCI.b)
def beaker(x, y, z, m):
    o = empty((x, y, z)); gl = mat("E8F6FF", .1, coat=1); cyl(.42, .62, (0, 0, .32), m, o, .06); cyl(.46, .1, (0, 0, .05), gl, o, .03); cyl(.46, .1, (0, 0, .72), gl, o, .03)
    for q in (-1, 1): box((.05, .05, .6), (q * .44, 0, .4), gl, o, .01)
    return o
BK = beaker(X1 - .9, -.2, 1.2, mat("3FBF97", .2, coat=.6)); TB = empty(); cyl(.1, .55, (0, 0, 0), mat("FF7A45", .2, coat=.8), TB, .05, v=16)
PUFF = [ball(.3, (0, 0, 0), mat("FFFFFF", .9, emit=.35), seg=16) for _ in range(9)]
WT = empty(); prism([(-.42, 0), (.42, 0), (.28, .5), (-.28, .5)], .4, (0, 0, 0), mat("565C6B", .35, .5), WT, .05); text("10kg", .24, (0, -.225, .22), SH, WT)

# ---------- 物置の棚 ----------
X2 = 80; OW = mat("5B4636", .7)
box((16, .2, 14), (X2, 1.6, 4), mat("3E3A4F", .9), bevel=0)
for z in (.9, 3.95): box((5.4, 1.9, .16), (X2, .5, z), OW, bevel=.03)
for x in (-2.65, 2.65): box((.18, 1.9, 9), (X2 + x, .5, 3), OW, bevel=.03)
box((1.15, 1.0, .95), (X2 - 1.75, .8, 1.46), mat("A9835C", .8), bevel=.03); box((.9, .9, .7), (X2 - 1.8, .8, 2.3), mat("8E6B49", .8), bevel=.03)
box((1.2, 1.0, 1.35), (X2 + 1.75, .9, 1.66), mat("97744F", .8), bevel=.03)
WEB = mat("D9DCE8", .8, emit=.1); w0 = Vector((X2 + 2.5, -.35, 3.85))
for i in range(5):
    a = math.pi + i * math.pi / 8; line([tuple(w0), (w0.x + 1.25 * math.cos(a), w0.y, w0.z + 1.25 * math.sin(a))], .009, WEB)
for r in (.4, .75, 1.08): line([(w0.x + r * math.cos(math.pi + i * math.pi / 8), w0.y, w0.z + r * math.sin(math.pi + i * math.pi / 8)) for i in range(5)], .009, WEB)
DUST = [ball(.03, (0, 0, 0), mat("FFF3D0", .8, emit=.7), seg=8) for _ in range(26)]
CAL2 = empty((X2, -.2, 4.85)); box((1.9, .1, 1.35), (0, 0, 0), SH, CAL2, .04); box((1.9, .12, .32), (0, -.01, .55), RED, CAL2, .04)
YR = [text(str(y), .62, (0, -.07, -.14), DARK, CAL2) for y in (1968, 1969, 1970, 1971, 1972)]
PAGE = [box((1.8, .02, 1.0), (0, 0, 0), SH, bevel=.005) for _ in range(4)]

# ---------- 歌の本 ----------
X3 = 120
box((16, 12, .2), (X3, 0, -.1), mat("9A5B3C", .85), bevel=0); box((16, .2, 14), (X3, 4, 5), mat("F0DCC0", .8), bevel=0)
for x in (-2.1, 0, 2.1):                                    # 光の入る窓
    prism([(-.62, 0), (.62, 0), (.62, 2.2), (.4, 2.75), (0, 3.0), (-.4, 2.75), (-.62, 2.2)], .1, (X3 + x, 3.86, 3.2), mat("FFE9A8", .5, emit=.9), None, .02)
    for z in (3.9, 4.7, 5.4): box((1.3, .14, .06), (X3 + x, 3.8, z), WOOD, bevel=0)
    box((.06, .14, 2.9), (X3 + x, 3.8, 4.6), WOOD, bevel=0)
SING = Person("7A5BC2", hair="4A3226", k=1.8); BOOK = empty()
for q in (-1, 1):
    box((.95, .1, 1.15), (q * .48, .05, 0), mat("27407A", .5), BOOK, .03).rotation_euler = (0, 0, q * .16)
SLIP = [box((.2, .02, .62), (0, 0, 0), NOTE[i], bevel=.005) for i in (0, 1, 3)]
text("♪", .5, (0, -.03, .02), mat("FFD24A", .4, emit=.3), BOOK)

# ---------- 貼って、はがす ----------
X4 = 160
box((16, .2, 14), (X4, 1.2, 4), mat("FFD9A0", .8), bevel=0); box((16, 8, .2), (X4, -2, -.1), WOOD, bevel=0)
PG = empty((X4, .7, 2.7)); box((3.5, .14, 4.6), (0, .05, 0), mat("27407A", .5), PG, .05); box((3.3, .14, 4.4), (0, 0, 0), mat("FFFDF4", .7), PG, .03)
for j in range(5):
    for i in range(3): box((2.7, .02, .02), (0, -.08, 1.6 - j * .8 - i * .13), mat("8A8378", .7), PG, 0)
    for i in range(5): ball(.075, (-1.1 + i * .55 + .1 * (j % 2), -.08, 1.42 - j * .8 + .13 * ((i * 2 + j) % 3)), DARK, PG, (1.25, .4, .9), 12)
SM, SMF = note(NOTE[2], 1.5, True)
G4, G4B, G4F = glue(.9)

# ---------- 付箋 ----------
HN, HNF = note(NOTE[2], 1.9, True); GRID = []
for j in range(7):
    for i in range(5):
        x, z = (i - 2) * .98, 6.35 - j * .95
        if abs(x) < 1.1 and 2.0 < z < 4.5: continue
        GRID.append((note(NOTE[(i * 2 + j * 3) % 6], .82), x + .05 * math.sin(i * 7 + j), z, i, j))
FLIP = empty(); box((2.5, .1, .95), (0, 0, 0), SH, FLIP, .05)
box((2.36, .12, .82), (0, -.005, 0), mat("56607A", .5), FLIP, .04); WK = text("弱み", .6, (0, -.075, 0), mat("FFFFFF", .5, emit=.5), FLIP)
box((2.36, .05, .82), (0, .045, 0), mat("FF8A1F", .5, emit=.2), FLIP, .04); ST = text("強み", .6, (0, .08, 0), mat("FFFFFF", .5, emit=.6), FLIP, (math.pi / 2, 0, math.pi))

# ---------- 光 ----------
L = Lights()
L.area("w", (-3, -7, 8), (0, 0, 2.8), 4, (1, .95, .88)); L.spot("wk", (1.5, -6, 7), (0, .4, 2.6), (1, .95, .85), .5)
L.area("a", (X1 - 3, -6, 8), (X1, 0, 2), 4, (1, .94, .82)); L.area("a2", (X1 + 3, -3, 6), (X1, 1, 2.5), 3, (.8, .92, 1))
L.spot("b", (X2 - 1.5, -5, 7.5), (X2, 0, 1.6), (.6, .7, 1), .7); L.spot("b2", (X2 + 2.2, -4.5, 6.5), (X2, 0, 1.5), (1, .85, .55), .4)
L.area("c", (X3 - 3, -5, 7), (X3, 0, 2.5), 4, (1, .86, .66)); L.spot("c2", (X3 + 2, 3, 7.5), (X3, 0, 2.4), (1, .85, .5), .9)
L.area("d", (X4 - 3, -6, 7.5), (X4, 0, 2.6), 3, (1, .93, .82))

# ---------- 時間 ----------
s, d = S, D
SLIDE = .25; FALL = 1.0; LAND = 1.38; STAMP = s[0] + d[0] * .72
YEAR = s[1] - .15; MIXT = s[1] + d[1] * .42; BOOM = s[1] + d[1] * .57; TRY = s[1] + d[1] * .72; SLIP_T = s[1] + d[1] * .86
YRS = [s[2] + .15 + i * .5 for i in range(4)]
DROPT = s[3] + d[3] * .42; IDEA = s[4] - .1
CUT4 = s[4] + .05; ST1 = CUT4 + .32; PEEL = s[4] + d[4] * .3; ST2 = s[4] + d[4] * .72
BORN = s[5]; TURN = s[5] + d[5] * .66
TAGOFF = s[6] + d[6] * .3
json.dump(dict(fall=FALL, land=LAND, stamp=STAMP, year=YEAR, mix=MIXT, boom=BOOM, tryy=TRY, slip=SLIP_T, yrs=YRS, drop=DROPT, cut4=CUT4, st1=ST1, peel=PEEL, st2=ST2, born=BORN, turn=TURN, off=TAGOFF), open(f"{W}/events.json", "w"))
SH_T = [(0, ((0, .4, 2.75), (0, -8.8, 3.3)), ((0, .4, 2.45), (0, -8.4, 3.0)), STAMP - .4),
        (STAMP - .35, ((0, 0, .95), (.3, -6.4, 1.7)), ((0, 0, .95), (.1, -5.2, 1.5)), s[1] - STAMP),
        (YEAR, ((X1, .5, 2.75), (X1, -9.8, 3.8)), ((X1, .3, 2.45), (X1, -8.8, 3.5)), BOOM - YEAR),
        (BOOM - .05, ((X1 + .3, -.2, 1.95), (X1 + .5, -8.8, 3.0)), ((X1 + .3, -.2, 1.85), (X1 + .4, -8.2, 2.9)), s[2] - BOOM),
        (s[2] - .12, ((X2, 0, 2.75), (X2 - .5, -9.6, 3.2)), ((X2, 0, 2.6), (X2, -8.4, 3.0)), d[2] + .3),
        (s[3] - .1, ((X3, .3, 2.0), (X3, -8.6, 2.9)), ((X3, .2, 1.75), (X3, -7.8, 2.7)), d[3] + .2),
        (CUT4, ((X4, .5, 2.55), (X4 - .6, -8.6, 3.0)), ((X4, .5, 2.55), (X4 + .3, -7.8, 2.9)), s[5] - CUT4),
        (s[5] - .1, ((0, .6, 2.85), (0, -8.2, 3.2)), ((0, .6, 2.85), (0, -9.4, 3.3)), d[5]),
        (s[6] - .1, ((0, .6, 3.3), (0, -7.0, 3.4)), ((0, .6, 2.95), (0, -9.4, 3.3)), d[6] + .7)]
WN = Vector((0, .74, 4.4))                                  # 壁の主人公の付箋

def update(t):
    n = shots(t, SH_T); shake(t, STAMP, .1); shake(t, BOOM, .12); shake(t, LAND, .05); shake(t, SLIP_T + .3, .07)
    for o in (HERO, SIGN, HN, FLIP, SCI.root, WT, TB, *PUFF, *PAGE, *DUST, SING.root, BOOK, *SLIP, SM, G4, *(g[0] for g in GRID)): o.location = HIDE
    for o, f in RIV: o.location.z = 3.15 if n < 2 else -60; f.act(t, "happy", (-.8 if o.location.x > 0 else .8, -.6 * cl((t - FALL) * 3)), ph=o.location.x)
    HERO.rotation_euler = (0, 0, 0); HB.scale = (1 + .02 * math.sin(t * 6), 1, 1 - .02 * math.sin(t * 6)); mood, gaze, cry = "sad", (0, 0), False
    if n == 0:                                           # 壁からはがれ落ちる
        world((.75, .85, 1), .4); L.set(w=620, wk=420)
        a = ease(t, 0, FALL); b = cl((t - FALL) / (LAND - FALL)); z = 2.95 - .45 * a * a - 2.5 * b * b
        HERO.location = (.03 * math.sin(t * 50) * (t < FALL), .32 - .5 * b, max(0, z)); st = a if t < FALL else 1 - b
        HERO.rotation_euler = (-.15 * a * (1 - b), .12 * math.sin(t * 10) * (t < FALL), 0)
        q = cl(1 - (t - LAND) / .3) if t > LAND else 0; HB.scale = (1 - .1 * st + .35 * q, 1, 1 + .22 * st - .4 * q); mood = "shock"
        if t > LAND + .4: mood = "sad"
    elif n == 1:                                         # 失敗作の札
        world((.5, .6, .9), .22); L.set(w=170, wk=620); HERO.location = (0, -.2, 0); u = back(t, STAMP - .2, .2) if t > STAMP - .2 else 0
        SIGN.location = (0, -.98, .23 + 1.6 * (1 - ease(t, STAMP - .2, .2))) if t > STAMP - .2 else HIDE; SIGN.scale = (.8,) * 3; SIGN.rotation_euler = (-.1, -.09, 0)
        q = cl(1 - (t - STAMP) / .3) if t > STAMP else 0; HB.scale = (1 + .2 * q, 1, 1 - .22 * q); cry = t > STAMP + .3; gaze = (0, -.8)
    elif n in (2, 3):                                    # 研究室
        world((.85, .95, .9), .4); L.set(a=640, a2=280); m = ease(t, MIXT - .4, .4); wob = .06 * math.sin(t * 9)
        tb = Vector((X1 - .35 - .35 * m, -.2, 2.55 + .1 * m)); SCI.pose(t, (X1 + .35, 1.5, .35), (Vector((X1 - 1.35, .1, 1.75)) if n == 2 else None, tb if t < BOOM + .3 else None), turn=-.18 if t < BOOM else 0)
        if t < BOOM + .3: TB.location = tb + Vector((-.05, -.12, .1)); TB.rotation_euler = (0, -.5 - 1.3 * m, 0)
        SCI.face.act(t, "happy" if t < BOOM else "shock" if t < SLIP_T + .1 else "sad", (-.7, -.7) if t < TRY else (0, -.8), ph=1)
        BK.location.x = X1 - .9 + (.04 * math.sin(t * 70) if MIXT < t < BOOM else 0)
        for i, o in enumerate(PUFF):
            u = (t - BOOM) / .8
            if 0 < u < 1: a = i * 2.4; o.location = (X1 - .9 + 1.3 * u ** .5 * math.cos(a), -.3 + .4 * math.sin(a), 2.0 + .9 * u + .5 * math.sin(a * 2) * u); o.scale = (1.5 * math.sin(math.pi * u ** .6) + .01,) * 3
        if t > BOOM + .08:                               # 生まれて、重りを持とうとして、はがれる
            j = ease(t, BOOM + .08, .55); HERO.location = Vector((X1 - .9, -.3, 1.5)).lerp(Vector((X1 + .15, -.55, 1.2)), j) + Vector((0, 0, 1.3 * math.sin(math.pi * j)))
            mood = "happy"; gaze = (0, .6); sl = cl((t - SLIP_T) / .3); wz = 1.2
            w0 = Vector((X1 + 1.35, -.75, 1.2 + .5 * ease(t, TRY, .3) * (1 - sl * sl))); WT.location = w0
            if t > TRY: gaze = (.9, 0); HERO.location.x += .32 * ease(t, TRY - .1, .2) * (1 - ease(t, SLIP_T, .3)); HB.scale = (1.14 - .14 * sl, 1, .94 + .06 * sl); mood = "happy" if t < SLIP_T else "shock" if t < SLIP_T + .5 else "sad"; HERO.rotation_euler = (0, -.16 * sl * (t < SLIP_T + .6), 0)
    elif n == 4:                                         # 物置で、何年も
        world((.4, .45, .75), .32); L.set(b=1500, b2=300); HERO.location = (X2, -.1, .98); cry = False; gaze = (.5 * math.sin(t * 1.5), .3); HB.scale = (1.04, 1, .9 + .015 * math.sin(t * 4))
        k = sum(t >= y for y in YRS)
        for i, o in enumerate(YR): o.hide_render = i != k
        for i, o in enumerate(PAGE):
            u = (t - YRS[i]) / .55
            if 0 <= u < 1: o.location = (X2 + 2.4 * u, -.3 - 1.6 * u, 4.75 + .9 * math.sin(u * 2.6) - 1.8 * u * u); o.rotation_euler = (u * 3, u * 2.2, u); o.scale = (1 - .4 * u,) * 3
        for i, o in enumerate(DUST): o.location = (X2 - 2.2 + 4.4 * ((i * .618 + .02 * t) % 1), -.9 + .5 * math.sin(i), 1.2 + 4 * ((i * .37 - .05 * t) % 1))
    elif n == 5:                                         # しおりが落ちる
        world((1, .88, .7), .36); L.set(c=640, c2=520); by = .15; e = t > DROPT
        BOOK.location = (X3, by - .35, 1.42 + .03 * math.sin(t * 3) + .12 * hop(t, DROPT - .12, .25, 1)); BOOK.rotation_euler = (.12, 0, .05 * math.sin(t * 2.5))
        SING.pose(t, (X3, 1.35, 0), (BOOK.location + Vector((-.98, .0, -.1)), BOOK.location + Vector((.98, .0, -.1)))); SING.b.rotation_euler = (0, 0 if e else .05 * math.sin(t * 5), 0)
        SING.face.act(t, "happy" if not e else "shock" if t < DROPT + .6 else "sad", (0, -.2) if not e else (.3 * math.sin(t * 4), -1), ph=1)
        for i, o in enumerate(SLIP):
            u = max(0, t - DROPT - i * .16); p0 = BOOK.location + Vector(((i - 1) * .5, -.12, .5)); z = p0.z - .95 * u - .35 * u * u
            o.location = (p0.x + .5 * math.sin(u * 4.5 + i) * cl(u * 2), p0.y - .55 * cl(u * 1.5), max(.06, z)); o.rotation_euler = (.0 if u == 0 else (1.4 if z < .06 else .5 * math.sin(u * 5)), .8 * math.sin(u * 4.5 + i) * cl(u * 2) * (z > .06), 0)
    elif n == 6:                                         # 貼れて、はがせる
        world((1, .92, .8), .42); L.set(d=820); up = Vector((X4, .54, 3.55)); off = Vector((X4 + .75, -1.3, 3.3))
        p = off.lerp(up, ease(t, ST1 - .3, .3)); r = 0
        pe = ease(t, PEEL, .45); bk = ease(t, ST2 - .28, .28); p = up.lerp(Vector((X4 + .55, -1.25, 3.75)), pe * (1 - bk)); 
        if t < ST1: p = off.lerp(up, ease(t, ST1 - .3, .3))
        if bk > 0: p += Vector((0, 0, -.55 * bk))
        SM.location = p; SM.rotation_euler = (-.28 * pe * (1 - bk) + (.0 if pe * (1 - bk) > 0 else .06 * hop(t, ST1, .3, 1)), .16 * math.sin(math.pi * min(1, pe) * (1 - bk)), 0)
        sq = cl(1 - (t - ST1) / .25) * (t > ST1) + cl(1 - (t - ST2) / .25) * (t > ST2); SM.scale = (1 + .1 * sq, 1, 1 - .1 * sq)
        SMF.act(t, "shock" if t < PEEL else "happy", (0, .3), t > ST2 + .5)
    else:                                                # 付箋になった
        world((1, .95, .88), .42 if n == 7 else .4); L.set(w=640, wk=180)
        for o, x, z, i, j in GRID:
            a = BORN + .1 + .055 * ((i * 3 + j * 5) % 14) + .02 * j; k = back(t, a, .3) if t > a else 0; b = END - .9
            o.location = (x, .82, z) if k > 0 else HIDE; o.scale = (max(.01, k),) * 3; o.rotation_euler = (-.14 * max(0, math.sin((t - s[6]) * 5 - i * .6 - j * .4)) * (n == 8), .05 * math.sin(i * 5 + j * 3), 0)
        HN.location = WN; HN.scale = (max(.01, back(t, BORN - .05, .3)),) * 3 if t < BORN + .3 else (1 + .03 * math.sin(t * 6),) * 3; HN.rotation_euler = (-.04, .03 * math.sin(t * 3), 0)
        if n == 7:
            v = back(t, BORN + d[5] * .34, .35) if t > BORN + d[5] * .34 else 0
            if v: FLIP.location = (0, -.3, 1.95); FLIP.scale = (max(.01, v),) * 3; FLIP.rotation_euler = (0, 0, math.pi * ease(t, TURN - .2, .4))
            HNF.act(t, "happy", (0, -.4 if v else 0))
        else:
            u = max(0, t - TAGOFF); SIGN.scale = (.85,) * 3; SIGN.location = (.25 * u, .35 - 1.2 * cl(u * 2), 2.85 + .5 * u - 6 * u * u) if u < 1 else HIDE; SIGN.rotation_euler = (-.05 - u * 2, -.09 + u * 3, 0)
            HNF.act(t, "sad" if t < TAGOFF else "happy", (0, -.7) if t < TAGOFF else (0, .1), False)
    HF.act(t, mood, gaze, cry)

run(update, dict(sign=(0, -1, .3), hero=(X2, 0, 2.6), sing=(X3, 1, 4.6), note=(0, .8, 4.2), flip=(0, -.3, 2.5)))
