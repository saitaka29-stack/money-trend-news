"""もしラーメン一杯100円なら：看板が100円に → 大行列 → 材料300円 → 売るほど赤字で店主がやせる → 家賃と人件費がドスン → 売上と利益 → 適正価格で笑顔"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from cast import *

WOOD, DARK, CREAM, RED = mat("B5713A", .6), mat("6E3F22", .6), mat("FFF4DC", .6), mat("E5383B", .45)
SOUP, NOOD = mat("C9772B", .25, coat=.6), mat("FFD978", .5)
# ---- 夜の屋台 ----
box((90, .2, 60), (0, 14, 12), mat("35327A", 1, emit=.15), bevel=0); box((90, 44, .4), (0, 0, -.2), mat("6C6FA8", .9), bevel=0)
for i in range(26): ball(.07 + .05 * (i % 3), (random.uniform(-7, 7), 13.5, random.uniform(6.5, 17)), mat("FFF3B0", .5, emit=2), seg=8)
ball(1.1, (3.6, 13, 12.5), mat("FFE88A", .6, emit=.9))
for i, (x, h) in enumerate(((-7, 4), (-4.4, 5.4), (4.6, 4.8), (7.2, 3.6))):
    box((2.4, 2, h), (x, 9, h / 2), mat(("4B4A9C", "57519F")[i % 2], .8), bevel=.06)
    for a in (-.5, .5):
        for b in range(int(h) - 1): box((.5, .1, .5), (x + a, 7.98, 1 + b), mat("FFD97A" if (i + b + (a > 0)) % 3 else "6A66B5", .5, emit=.7 if (i + b + (a > 0)) % 3 else 0))
box((4.9, 1.2, 1.15), (0, 1.5, .575), WOOD); box((5.1, 1.4, .12), (0, 1.45, 1.2), CREAM)
for i in range(9): box((.04, .06, 1.0), (-2.2 + i * .55, .88, .57), DARK, bevel=0)
for x in (-2.35, 2.35): cyl(.09, 4.4, (x, 1.9, 2.2), DARK)
box((5.5, 2.4, .2), (0, 1.7, 4.5), RED, bevel=.06); box((5.5, .1, .6), (0, .5, 4.2), RED, bevel=.03); text("ラーメン", .52, (0, .42, 4.2), WHITE)
box((4.8, .1, 3.3), (0, 2.6, 2.7), mat("9A5B33", .8)); 
LAN = []
for x in (-2.55, 2.55): e = empty((x, .25, 4.05)); LAN.append(e); ball(.34, (0, 0, -.45), mat("FF5A3C", .5, emit=.9), e, (1, 1, 1.2)); cyl(.16, .1, (0, 0, -.02), DARK, e); cyl(.16, .1, (0, 0, -.88), DARK, e)
SB = empty((0, .35, 5.35)); box((2.9, .16, 1.15), (0, 0, 0), CREAM, SB, .08); PR = signs(["900円", "100円"], .78, (0, -.1, 0), mat("E5162F", .5), SB)
for x in (-1.1, 1.1): box((.1, .1, .5), (x, .1, -.6), DARK, SB)

def bowl(k=1, face=True, top=True):
    r = empty(); prism_ = [(.32, 0), (.38, .08), (.62, .38), (.68, .58)]
    cu = [(a, z) for a, z in prism_]; n = 28; vs = [(a * math.cos(6.2832 * i / n), a * math.sin(6.2832 * i / n), z) for a, z in cu for i in range(n)] + [(0, 0, 0)]
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)] + [(len(vs) - 1, (i + 1) % n, i) for i in range(n)]
    me = bpy.data.meshes.new("b"); me.from_pydata(vs, [], fs); o = bpy.data.objects.new("b", me); sc.collection.objects.link(o); fin(o, mat("F04A3E", .3, coat=.6), r)
    bpy.ops.mesh.primitive_torus_add(major_radius=.68, minor_radius=.035, location=(0, 0, .58), major_segments=28, minor_segments=8); fin(bpy.context.object, WHITE, r)
    cyl(.66, .04, (0, 0, .5), SOUP, r, 0)
    if top: tops(r)
    r.scale = (k,) * 3; return r, Face(r, 0, -.58, .3, .85, WHITE if 0 else EYE) if face else None
def egg(p, l): e = empty(l, p); ball(.17, (0, 0, 0), WHITE, e, (1, 1, .55), 16); ball(.09, (0, 0, .055), mat("FFA51F", .4), e, (1, 1, .6), 12); return e
def pork(p, l): e = empty(l, p); cyl(.24, .07, (0, 0, 0), mat("C98263", .5), e, .02); cyl(.12, .08, (0, 0, .002), mat("EBC0A6", .5), e, .02); return e
def naru(p, l): e = empty(l, p); cyl(.15, .06, (0, 0, 0), WHITE, e, .02); cyl(.07, .07, (0, 0, .002), mat("FF7FA5", .5), e, .01); return e
def noodle(p, l):
    e = empty(l, p)
    for j in range(7): line([(.42 * math.cos(a * .5 + j) * (.4 + j * .09), .42 * math.sin(a * .5 + j) * (.4 + j * .09), .03 * math.sin(a + j)) for a in range(13)], .032, NOOD, e)
    return e
def nori(p, l): e = empty(l, p); box((.34, .03, .42), (0, 0, .1), mat("173021", .6), e, .005); return e
def tops(r): noodle(r, (0, 0, .54)); pork(r, (-.22, -.12, .6)); egg(r, (.24, -.14, .6)); naru(r, (.02, -.36, .59)); nori(r, (.12, .4, .66))

HERO, HF = bowl(1.0); MINI = [bowl(.72, False)[0] for _ in range(1)]; MINI += [dup(MINI[0]) for _ in range(4)]
OWN = Person("FFFFFF", "2A1B14", "24407A", 1.12); box((.8, .1, .14), (0, -.4, 1.72), WHITE, OWN.b, .04)
CU = [Person(a, h, k=.9) for a, h in (("3A86FF", "2A1B14"), ("FF6B81", "5B3A29"), ("FFB400", "1F1A17"), ("8338EC", "8A5A2B"), ("FF7F11", "3B2A20"), ("2EC4B6", "2A1B14"), ("7BC950", "5B3A29"), ("F2C14E", "2A1B14"))]
FLY = [coin("100")[0] for _ in range(1)]; FLY += [dup(FLY[0]) for _ in range(19)]
def block(s, col, w=1.7):
    r = empty(); box((w, .9, .95), (0, 0, .48), mat(col, .45), r, .1); text(s, .4, (0, -.47, .3), WHITE, r); return r, Face(r, 0, -.46, .72, .75, WHITE, False)
RENT, RFc = block("家賃", "5B5FC7"); LAB, LFc = block("人件費", "2EA86B")
# ---- 材料（x=120）----
X3 = 120; box((40, .2, 40), (X3, 5, 4), mat("FFC94D", .9), bevel=0); box((40, 44, .4), (X3, 0, -.2), mat("F2A93B", .8), bevel=0)
B3 = bowl(1.75, True, False); ING = [f(None, (0, 0, 0)) for f in (noodle, pork, egg, naru, nori)]
IP = [(0, 3.0, 2.3), (-1.55, 3.9, 2.2), (1.55, 3.9, 2.4), (-1.0, 5.15, 2.2), (1.0, 5.15, 1.9)]
C3 = [coin("100", True)[0] for _ in range(4)]
# ---- 売上と利益（x=240）----
X5 = 240; box((40, .2, 40), (X5, 5, 4), mat("7FD1C7", .9), bevel=0); box((40, 44, .4), (X5, 0, -.2), mat("58B5AA", .8), bevel=0)
def slab(s, col, h):
    r = empty(); box((2.5, 1, h - .04), (0, 0, h / 2), mat(col, .45), r, .06); text(s, min(.44, h * .8), (0, -.52, h / 2), WHITE, r); return r
SL = [slab("利益", "FFB000", .5), slab("家賃など", "5B5FC7", 1.15), slab("人件費", "2EA86B", 1.35), slab("材料", "E5383B", 1.5)]; SZ = [0, .5, 1.65, 3.0]
GEM = Face(SL[0], -.88, -.52, .3, .6, EYE, False); GEM2 = Face(SL[0], .88, -.52, .3, .6, EYE, False)

for X, p in ((0, 1.0), (X3, 1.0), (X5, 1.0)): area((X - 5, -9, 13), (X, 0, 2), 5, 1450 * p, (1, .93, .82)); area((X + 7, -8, 8), (X, 0, 2), 5, 750 * p, (.86, .9, 1))
area((0, .6, 4.3), (0, 1.8, 1), 2.5, 130, (1, .85, .6))
C0 = ((0, .3, 4.3), (0, -10.6, 4.5)); C1 = ((0, -.6, 2.9), (0, -15.6, 6.6)); C3_ = ((0, 1, 2.8), (0, -9.6, 3.5)); C4 = ((0, 1, 3.3), (0, -10.6, 3.6))
FLIP = .42; IT = [S[2] + .25 + i * .22 for i in range(5)]; CT = [S[2] + D[2] * .52 + i * .22 for i in range(3)]
SALE = [S[3] + .15 + (D[3] * .98 - .15) * (i / 9) ** .8 for i in range(10)]; DR = [S[4] + D[4] * q for q in (.24, .48)]
CUT = [S[5] + D[5] * q for q in (.44, .52, .60)]; GOOD = S[6] + D[6] * .52; HOME = S[6] + D[6] * .66
json.dump(dict(flip=FLIP, ing=IT, coins=CT, sales=SALE, drop=DR, cut=CUT, good=GOOD, queue=[S[0] + D[0] * .5 + i * .2 for i in range(8)]), open(f"{W}/events.json", "w"))
LINE = [(-1.7, -.9), (-.55, -1.2), (.6, -.9), (1.75, -1.3), (-2.2, -2.7), (-.95, -3.0), (.35, -2.7), (1.6, -3.1)]

def update(t):
    if S[2] - .17 <= t < S[3] - .17: look((X3, 0, 2.7), (X3, -11.6, 4.6))
    elif S[5] - .17 <= t < S[6] - .17: look((X5, 0, 2.7), (X5 - .5, -12.2, 3.6))
    elif t < S[3]: look(*cams(t, C0, [(S[0] + D[0] * .42, 1.0, C1)]))
    elif t < S[5]: look(*cams(t, C3_, [(S[4] - .1, .5, C4)]))
    else: look(*cams(t, C4, [(HOME, .9, C0)]))
    tt = t if t < END / 2 else t - END
    # 看板
    cheap = FLIP <= t < GOOD; a = FLIP if t < GOOD else GOOD; x = cl((t - a) / .3); PR(1 if cheap else 0, 1 + .5 * (1 - x) * (t >= a))
    SB.location.z = 5.35 + hop(t, a, .35, .25); SB.rotation_euler = (0, .12 * math.sin((t - a) * 38) * (1 - x) * (t >= a), 0)
    for i, l in enumerate(LAN): l.rotation_euler = (0, .1 * math.sin(tt * 3 + i), 0)
    # 店主：売るほどやせていく
    thin = sum(ease(t, q + .2, .2) for q in SALE) / 10 * (1 - max(0, back(t, GOOD + .1, .4)))
    sq = .12 * (hop(t, DR[0] + .22, .3, 1) + hop(t, DR[1] + .22, .3, 1)); busy = S[1] - .3 < t < S[2]
    sad = S[3] + D[3] * .3 < t < GOOD; OWN.put(tt, (0, 2.0, .35), 0, .8 if busy else 0, 1 if t > GOOD + .2 and t < HOME + 1 else 0, sad, 0, 1 - .5 * thin, 1.12 - sq - .1 * thin)
    # 主役の一杯
    ho = (1.5, 1.15, 1.26 + .05 * abs(math.sin(tt * 5)) + hop(t, FLIP, .35, .3) + hop(t, GOOD + .1, .4, .35)); HERO.location = ho; HERO.scale = (1.0,) * 3; HF.set(tt, S[3] < t < GOOD, 1)
    HERO.rotation_euler = (0, .05 * math.sin(tt * 6), 0)
    # 行列
    for i, c in enumerate(CU):
        a = S[0] + D[0] * .5 + i * .2; e = ease(t, a, .7); g = ease(t, GOOD + .2 + i * .06, .9) if i in (3, 4, 5, 6, 7) else 0; bye = ease(t, END - 1.15 + i * .08, .75) if i < 3 else 0; g = max(g, bye); x, y = LINE[i]; s = -1 if x < 0 else 1
        if t < a or g >= 1 or not (t < S[2] or S[3] - .2 < t < S[5] or t > S[6] - .2): c.put(t, None); continue
        ox = (4.5 if t < S[3] - .2 else 0) * s * (1 - e) + 4.8 * s * g; tight = S[3] - .2 < t < S[5] or t > S[6] - .2
        if tight: x = x * 1.0 if i > 3 else x * 1.32
        w = 1 if e < 1 or g > 0 else 0; c.put(t, (x + ox, y, 0), 0, w, (1 - w) * (.55 if t < S[4] else .35 if t < GOOD else .8), False, i)
    # 出前のように飛ぶどんぶり
    for i, m in enumerate(MINI):
        u = ((t - S[1]) * 1.1 + i / 5) % 1; j = int((t - S[1]) * 1.1 + i / 5) + i; tx, ty = LINE[(j * 3 + i) % 4]
        on = S[1] + .7 < t < S[2] - .15; m.scale = (.72 * min(1, u * 6),) * 3; m.location = (tx * u ** .5 * 1.15, 1.3 + (ty - 1.3) * u, 1.4 + 1.1 * u + 2.0 * math.sin(math.pi * u)) if on else HIDE; m.rotation_euler = (0, 6.28 * u, 0)
    # お金：1枚入って、3枚飛んでいく
    for k, c in enumerate(FLY):
        c.location = HIDE; c.scale = (.8,) * 3
        i, q = k % 5, k // 5
        for n, s in enumerate(SALE):
            if n % 5 != i or not 0 <= t - s < .75: continue
            if q == 0:
                u = cl((t - s) / .3)
                if u < 1: c.location = (-1.9 + 1.5 * u, .4, 1.5 + 1.2 * math.sin(math.pi * u) + .6 * u)
            else:
                u = cl((t - s - .15) / .6)
                if 0 < u < 1: c.location = (.35 + (q - 1) * .3 + 2.3 * u * (q * .55), .1, 2.2 + (1.0 + q * .5) * math.sin(math.pi * u * .62) + 1.6 * u); c.scale = (.8 * (1 - .4 * u),) * 3
            c.rotation_euler = (0, 0, t * 14)
    # 家賃と人件費が店主の頭にドスン
    for i, (r, f) in enumerate((( RENT, RFc), (LAB, LFc))):
        e = cl((t - DR[i]) / .22) ** 2; on = DR[i] < t < S[5]; r.location = (0, 1.3, 2.25 + .75 * i + 5 * (1 - e) + (hop(t, DR[1] + .22, .2, .1) if i == 0 else 0)) if on else HIDE; r.scale = (.76,) * 3; f.set(t, False, i)
        r.rotation_euler = (0, .05 * math.sin(t * 16 + i) * e, 0)
    # 材料
    B3[0].location = (X3, 0, 1.2); B3[1].set(t); B3[0].rotation_euler = (0, .04 * math.sin(t * 6), 0)
    for i, (o, p) in enumerate(zip(ING, IP)):
        k = back(t, IT[i], .35) if t > IT[i] else 0; o.scale = (max(.001, p[2] * k),) * 3; o.location = (X3 + p[0] * k, -.2, 2.0 + (p[1] + .15 - 2.0) * k + .08 * math.sin(t * 4 + i)); o.rotation_euler = (1.05, 0, .3 * math.sin(t * 2.5 + i))
    for i, c in enumerate(C3):
        on = i < 3 and t > CT[i]; c.location = (X3 + (i - 1) * 1.15, -1.7, .62 + 4 * (1 - ease(t, CT[i], .22)) + hop(t, CT[i] + .22, .3, .2)) if on else HIDE; c.scale = (1.2,) * 3
    # 売上から費用を引くと
    for i, (r, z) in enumerate(zip(SL, SZ)):
        a = S[5] - .1 + i * .09; y = z + 5 * (1 - ease(t, a, .28)); x = 0
        if i:
            q = CUT[3 - i]; u = max(0, t - q); x = 7 * ease(t, q, .4) * (1 if i % 2 else -1); y += 1.2 * math.sin(math.pi * cl(u / .45)); r.rotation_euler = (0, 1.2 * ease(t, q, .4) * (1 if i % 2 else -1), 0)
        else:
            q = ease(t, CUT[2] + .3, .4); y += 1.3 * q + hop(t, CUT[2] + .7, .35, .3); r.scale = (1 + .55 * q,) * 3
        r.location = (X5 + x, 0, y) if t > a else HIDE
    GEM.set(t); GEM2.set(t)

run(update, dict(sign=(0, .3, 6.1), own=(0, 1.6, 3.4), bill=(X3, 0, 6.2), bar=(X5, -.5, 4.7), gem=(X5, -.5, 2.6), coin3=(X3, -1.7, 1.4)))
