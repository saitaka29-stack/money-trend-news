"""屋根を外した新幹線を斜め上から。散らかった車内 → 1両に1人ずつ配置 → いっせいに清掃 → 発車"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

BODY, SH, DARK = mat("E9F0FB", .3, coat=.6), mat("FFFFFF", .4), mat("1B2436", .15, coat=1)
BLUE, SEAT, SEAT2 = mat("2F7BFF", .3, coat=.6), mat("3F6FD8", .6), mat("2E55B0", .6)
CC = ["FF5A5F", "FFB400", "2EC4B6"]; COL = [mat(c, .45, coat=.3) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB", "FF7F11")]
CARL, NC = 5.9, 3; ROWS = 4
def dup(o, loc, parent=None):
    n = o.copy(); sc.collection.objects.link(n); n.location = loc; n.parent = parent; return n

TR = empty()          # 列車全体
# 線路とホーム
box((80, 120, .3), (0, 30, -1.5), mat("9CCB86", .9), bevel=0); box((6.4, 120, .1), (0, 30, -1.3), mat("B9AE9F", .95), bevel=0)
for q in (-1.4, 1.4): box((.16, 120, .2), (q, 30, -1.15), mat("8C93A3", .3, metal=.6), bevel=0)
SL = box((4.6, .5, .12), (0, -9, -1.2), mat("8A6E58", .9), bevel=.02)
for i in range(1, 60): dup(SL, (0, -9 + i * 1.3, -1.2))
box((9, 120, 1.3), (7.8, 30, -.75), mat("D9DEE8", .7), bevel=.04); box((.35, 120, .03), (4.0, 30, -.08), mat("FFD21F", .6), bevel=0)
# 顔のある先頭
def nose():
    n, mseg = 18, 28; vs, fs = [], []
    for i in range(n + 1):
        u = i / n; w = 2.45 * (1 - u ** 2.5) ** .55 if u < 1 else 0; h = .5 + 1.9 * (.5 + .5 * math.cos(math.pi * min(1, u * 1.08))); h *= (1 - u ** 14) ** .5 if u < 1 else 0
        for j in range(mseg):
            a = 2 * math.pi * j / mseg; c, s = math.cos(a), math.sin(a); p = .62
            x = w * math.copysign(abs(c) ** p, c); z = math.copysign(abs(s) ** p, s)
            vs.append((x, -5.4 * u, .95 + (h * z * .78 if z > 0 else 1.35 * z * (1 - u ** 6))))
    for i in range(n):
        for j in range(mseg): a, b = i * mseg + j, i * mseg + (j + 1) % mseg; fs.append((a, b, b + mseg, a + mseg))
    fs.append(tuple(range(mseg)))
    me = bpy.data.meshes.new("n"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("n", me); sc.collection.objects.link(o)
    o.data.materials.append(BODY); o.data.materials.append(BLUE); o.data.shade_smooth(); o.parent = TR
    for q, f in enumerate(o.data.polygons): f.material_index = int(q % mseg in (0, mseg // 2 - 1))
    return o
NOSE = nose()
bpy.context.view_layer.update()
def onnose(x, y):
    ok, p, nn, _ = NOSE.ray_cast(Vector((x, y, 10)), Vector((0, 0, -1))); return p, (nn if nn.z > 0 else -nn)
def patch(x0, x1, y0, y1, m, lift=.03, n=16, r=.35):
    """先頭の表面に貼りつく板（窓・帯）"""
    vs, fs = [], []
    for i in range(n + 1):
        for j in range(n + 1):
            u, v = i / n * 2 - 1, j / n * 2 - 1; k = 1 - r * (v * v) * .5
            p, nn = onnose((x0 + x1) / 2 + (x1 - x0) / 2 * u * k, (y0 + y1) / 2 + (y1 - y0) / 2 * v * (1 - r * u * u * .5)); vs.append(p + nn * lift)
    for i in range(n):
        for j in range(n): a = i * (n + 1) + j; fs.append((a, a + n + 1, a + n + 2, a + 1))
    me = bpy.data.meshes.new("w"); me.from_pydata([tuple(v) for v in vs], [], fs); me.update(); o = bpy.data.objects.new("w", me); sc.collection.objects.link(o); return fin(o, m, TR)
patch(-1.4, 1.4, -2.35, -1.0, DARK)
FP, FN = onnose(0, -4.0); FE = empty(tuple(FP), TR); FE.rotation_euler = (-.72, 0, 0)
TF = Face(FE, 0, -.1, .12, 2.5)
TEAR = [ball(.13, HIDE, mat("6CC8FF", .1, coat=1), FE, (1, .6, 1.3), 16) for _ in (0, 1)]
# 車両（屋根なし）
FLOOR, FLASH = [], []
WINM = mat("9FD8FF", .15, coat=1)
def car(k):
    y0 = .05 + k * (CARL + .35); c = empty((0, y0, 0), TR)
    box((4.7, CARL, .25), (0, CARL / 2, -.12), mat("C9D3E4", .6), c, .03); FLOOR.append(box((.95, CARL - .3, .03), (-.35, CARL / 2, .02), mat(CC[k], .6), c, 0))
    for q in (-1, 1):
        box((.2, CARL, 1.15), (q * 2.35, CARL / 2, .35), BODY, c, .07); box((.23, CARL, .17), (q * 2.36, CARL / 2, .12), BLUE, c, .02)
        for j in range(6): box((.24, .62, .38), (q * 2.355, .75 + j * 1.13, .58), WINM, c, .08)
    for y in (.06, CARL - .06): 
        for x, w in ((-1.6, 1.5), (1.25, 2.2)): box((w, .12, 1.3), (x, y, .6), SH, c, .03)
    if k: cyl(.5, .4, (0, -.17, -.1), DARK, c, rot=(math.pi / 2, 0, 0))
    return c, y0
CARS = [car(k) for k in range(NC)]
# 座席（まとめて回る：窓側2席と3席）
def unit(n):
    r = empty(HIDE); parts = []
    for i in range(n):
        x = (i - (n - 1) / 2) * .54
        parts += [box((.48, .5, .22), (x, -.03, .34), SEAT, r, .07), box((.48, .16, .78), (x, .24, .72), SEAT, r, .07), box((.4, .19, .24), (x, .235, 1.03), SH, r, .05)]
    box((n * .54, .4, .2), (0, 0, .12), SEAT2, r, .04); return r
SEATS = []; U2, U3 = unit(2), unit(3)
def cl_unit(u, loc, par):
    r = empty(loc, par)
    for ch in u.children: n = dup(ch, ch.location, r)
    return r
for k, (c, y0) in enumerate(CARS):
    for j in range(ROWS):
        y = (1.75 if k == 0 else 1.05) + j * (1.12 if k == 0 else 1.2)
        for u, x in ((U2, -1.6), (U3, 1.25)):
            if k == 0 and x < 0 and j >= ROWS - 2: continue   # トイレの場所
            SEATS.append((cl_unit(u, (x, y, 0), c), k, j, y))
# トイレ
def toilet():
    r = empty(); w = mat("FFFFFF", .2, coat=.8); cyl(.3, .5, (0, 0, .25), w, r); ball(.42, (0, -.06, .55), w, r, (1, 1.1, .5)); cyl(.34, .06, (0, -.08, .7), mat("8FD3FF", .2, coat=.6), r)
    box((.72, .26, .75), (0, .36, .95), w, r, .09); return r, Face(r, 0, .2, 1.02, .8)
TOI, TOF = toilet(); TOI.parent = CARS[0][0]
WC = box((1.4, 2.3, .03), (-1.58, 4.55, .02), mat('A070F0', .6), CARS[0][0], 0); box((1.4, .1, .9), (-1.58, 3.38, .45), SH, CARS[0][0], .03)
# ゴミ
def junk(i):
    r = empty(); m = COL[i % 7]; k = i % 4
    if k == 0: cyl(.13, .42, (0, 0, .13), m, r, rot=(0, math.pi / 2, 0), v=16); cyl(.06, .14, (.27, 0, .13), SH, r, rot=(0, math.pi / 2, 0), v=12)
    elif k == 1: ball(.19, (0, 0, .17), SH, r, (1, .85, .8), 7)
    elif k == 2: box((.42, .32, .13), (0, 0, .08), m, r, .03); box((.34, .25, .05), (0, 0, .15), SH, r, .02)
    else: cyl(.13, .3, (0, 0, .15), m, r, v=16); cyl(.02, .3, (.04, 0, .4), SH, r, v=8)
    return r
JUNK = []
for k, (c, y0) in enumerate(CARS):
    for i in range(17):
        a = i % 3 if k else (i % 2) * 2; x = (-.35 + random.uniform(-.36, .36)) if a == 0 else random.choice((-1.87, -1.33)) if a == 1 else random.choice((.71, 1.25, 1.79))
        if k == 0 and x < -1: x = 1.25
        if a: j = random.randrange(ROWS); y = (1.75 if k == 0 else 1.05) + j * (1.12 if k == 0 else 1.2) - .1; z = .46
        else: y = .5 + random.random() * (CARL - 1); z = .04
        r = junk(i + k * 3); r.parent = c; JUNK.append((r, (x, y, z), y0 + y, random.uniform(0, 6)))
DIRT = []
for k, (c, y0) in enumerate(CARS):
    for i in range(6): y = .5 + i * .95; DIRT.append((cyl(.17 + .06 * (i % 3), .02, HIDE, mat("7A5638", .9), c, bevel=.004, v=14), (-.35 + .3 * math.sin(i * 2.4), y, .045), y0 + y))
# 人
def crew(col, tool):
    p = person("2F7BFF", col, k=1.0); r, b, f, ft, h = p; box((.5, .12, .3), (0, -.42, .72), mat(col, .5), b, .05)
    if tool == "broom":
        cyl(.035, 1.5, (.55, -.3, .85), mat("C98B55", .5), b, v=12); prism([(-.25, 0), (.25, 0), (.09, .35), (-.09, .35)], .2, (.55, -.3, -.12), mat("FFD21F", .7), b, .03)
    else:
        cyl(.035, .9, (.55, -.3, .95), SH, b, v=12); ball(.2, (.55, -.3, .5), mat("8FD3FF", .7), b, seg=14)
    return p
CREW = [crew(c, "broom") for c in CC] + [crew("8338EC", "brush")]
PAX = [person(c, None, h, .95) for c, h in (("FF5A5F", "5B3A29"), ("2EC4B6", "2B2A3A"), ("FFB400", "8A4B2A"), ("8338EC", "5B3A29"), ("FF8FAB", "2B2A3A"), ("7BC950", "5B3A29"), ("FF7F11", "2B2A3A"), ("3A86FF", "8A4B2A"))]
STAR = []
for i in range(26):
    r = empty(); g = mat("FFF07A", .4, emit=2.0)
    for a in (0, math.pi / 2): prism([(-.3, 0), (0, .07), (.3, 0), (0, -.07)], .05, (0, 0, 0), g, r, 0).rotation_euler = (0, a, 0)
    STAR.append((r, random.uniform(-2.2, 2.2), .6 + i * 21 / 26, random.uniform(1.3, 1.9), random.random() * 6))

area((-9, -12, 20), (0, 4, 0), 6, 2700, (1, .95, .88)); area((10, 4, 18), (0, 10, 0), 6, 1500, (.88, .94, 1)); area((-6, 18, 18), (0, 20, 0), 6, 1500, (1, .97, .92))

C0 = ((0, -1.6, .2), (0, -14.2, 9.6)); PLAT = ((1.7, 2.6, 0), (3.2, -13, 14.5)); IN = ((-.1, 2.3, .2), (-.1, -5.6, 11.2)); ALL = ((0, 5.2, 0), (0, -9.5, 23.5)); RUN = ((0, 4.6, 0), (0, -8.5, 20.5)); END_ = ((.9, 1.6, 0), (1.5, -13.5, 14.5))
a6, d6 = S[6], D[6]; GO = S[5] - .05; DONE = a6 + d6 * .44; BYE = a6 + d6 * .74; NEXT = END - .95
MOVES = [(S[1] - .35, .8, PLAT), (S[3] - .3, .7, IN), (S[4] - .2, .9, ALL), (GO, .9, RUN), (DONE - .1, .9, END_), (NEXT - .05, .95, C0)]
KEY3 = [S[3] + D[3] * q for q in (.02, .17, .33, .46)]
DROP = [S[4] + D[4] * q for q in (.22, .38, .54, .7)]
def clean_at(y):   # 各車両の持ち場を同時に進む
    return GO + .35 + (DONE - GO - .75) * ((y - .05) % (CARL + .35)) / CARL
json.dump(dict(go=GO, done=DONE, bye=BYE, next=NEXT, key=KEY3, drop=DROP), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES)); nxt = t >= NEXT; clean = t >= DONE and not nxt
    x = cl((t - BYE) / 1.25); TR.location.y = 60 * (1 - back(t, NEXT - .15, .95) * .0 - ease(t, NEXT - .1, .9)) if nxt else 55 * x * x * x
    TR.location.z = .04 * abs(math.sin(t * 8)) if t < S[1] or clean else 0
    TF.set(t, sad=not clean)
    for i, o in enumerate(TEAR):
        u = (t * .9 + i * .5) % 1; o.location = ((-1, 1)[i] * .62, -.16, -.1 - .75 * u) if t < S[1] + .2 or nxt else HIDE
    # 座席・ゴミ・床
    for i, (r, k, j, y) in enumerate(SEATS):
        u = clean_at(CARS[k][1] + y); g = ease(t, u, .45) if not nxt else 0; r.rotation_euler.z = math.pi * g
        r.location.z = .25 * math.sin(math.pi * g) + hop(t, KEY3[1] + j * .07, .38, .35)
    TOI.location = (-1.72, 5.0, .05 + hop(t, KEY3[3], .4, .5) + hop(t, KEY3[3] + .42, .35, .3)); TOF.set(t, sad=not clean, ph=1)
    for i, (r, p, y, a) in enumerate(JUNK):
        g = ease(t, clean_at(y) - .12, .3) if not nxt else 0; s = max(.001, 1 - g)
        r.location = (mix(p, (-.35, p[1] - .3, .9), g)[0], p[1] - .3 * g, p[2] + .9 * g + hop(t, KEY3[0] + (i % 5) * .04, .4, .55)); r.scale = (s * 1.15,) * 3; r.rotation_euler = (0, 0, a + 5 * g)
    for i, (o, p, y) in enumerate(DIRT):
        g = ease(t, clean_at(y), .2) if not nxt else 0; q = 1 + .5 * hop(t, KEY3[2], .5, 1); o.location = p; o.scale = (max(.001, 1 - g) * q,) * 2 + (1,)
    for k, o in enumerate(FLOOR): o.location.z = .02 if DROP[k] - .05 < t < DONE + .4 else -.06
    # 清掃の人
    for i, (r, b, f, ft, h) in enumerate(CREW):
        y0 = CARS[min(i, 2) if i < 3 else 0][1]; d = DROP[i]; fall = 7 * (1 - ease(t, d - .3, .38)); f.set(t, ph=i); w = GO + .35 < t < DONE - .4 and i < 3
        if i < 3:
            y = y0 + .9 + (CARL - 1.3) * cl((t - GO - .35) / (DONE - GO - .75)); pos = (-.35, y, .05)
        else: pos = (-1.35, 3.95, .05)
        e = ease(t, DONE - .05, .65); bow = ease(t, BYE - .75, .3) * (1 - ease(t, BYE + .25, .35)); out = ease(t, NEXT - .2, .5)
        pos = mix(pos, (4.75, -1.6 + i * 1.55, -.1), e); r.location = (pos[0] + 7 * out, pos[1], pos[2] + fall * (e == 0) + 1.6 * math.sin(math.pi * e)) if t > d - .3 and out < 1 else HIDE
        r.scale = (1.2,) * 3; b.rotation_euler = (.55 * bow, .16 * math.sin(t * 15) if w or (i == 3 and GO < t < DONE) else 0, -.75 * e + (.5 * math.sin(t * 12) if w else 0)); b.location.z = .13 * abs(math.sin(t * 14)) if w else hop(t, d + .1, .35, .25)
        for q, o in enumerate(ft): o.location.z = .1 + (.16 * max(0, math.sin(t * 14 + q * math.pi)) if w else 0)
    # 降りるお客さん
    for i, (r, b, f, ft, h) in enumerate(PAX):
        s = S[1] + .15 + i * .55; g = ease(t, s, .7); y = 1.0 + (i % 4) * 1.7; go = cl((t - s - .7) / 2.6)
        r.location = (-.2 + 4.9 * g + 5.5 * go, y - 1.0 * go, .1 + 1.3 * math.sin(math.pi * g) - .2 * g + (.14 * abs(math.sin(t * 11 + i)) if g == 1 else 0)) if s < t < s + 3.3 and t < S[3] + .3 else HIDE
        b.rotation_euler = (0, .07 * math.sin(t * 11), .9 * g); f.set(t, ph=i)
    # きらきら
    for i, (r, x, y, z, a) in enumerate(STAR):
        on = (DONE - .15 < t < BYE + 1.1) or (GO + .8 < t < DONE and y < 21 and t > clean_at(y) + .2); k = max(.001, math.sin(t * 5 + a)) if on else .001
        r.location = (x, y + TR.location.y, z) if on else HIDE; r.scale = (1.35 * k,) * 3; r.rotation_euler = (-.7, 0, 0)

yc = [CARS[k][1] + CARL * .5 for k in range(3)]
run(update, dict(junk=(-.2, 3.4, .9), seat=(1.5, 4.7, 1.3), floor=(-.35, 1.5, .1), toilet=(-1.6, 5.2, 1.7), car0=(1.3, yc[0], 1.2), car1=(1.3, yc[1], 1.2), car2=(1.3, yc[2], 1.2), wc=(-1.7, 4.4, 1.8)))
