"""1兆円の札束タワー。1cm → 1m → 1km → 10km と、同じ札束を身近な物と比べていく"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

P1, P2, BAND, RED = mat("F7E2A0", .55), mat("E8C667", .55), mat("FFFFFF", .4), mat("FF4D5E", .4)
GRASS, STEM = mat("7FCB6B", .9), mat("8A5A3C", .8)
sun(); paint = sky(); mixc = lambda a, b, k: mix(srgb(a), srgb(b), k)

def dup(o, loc, parent):
    q = o.copy(); sc.collection.objects.link(q); q.parent = parent; q.location = loc; return q
def tower(w, d, h, n, parent, z0=0):
    """札束を n 個積む。底が z0"""
    r = empty((0, 0, z0), parent); b = [box((w, d, h * .93), (0, 0, h / 2), m, r, h * .12) for m in (P1, P2)]
    s = box((w * .2, d * 1.03, h * .95), (0, 0, h / 2), BAND, r, h * .05); c = box((w * .05, d * 1.05, h * .955), (0, 0, h / 2), RED, r, 0)
    for i in range(1, n):
        x = random.uniform(-.025, .025) * w; z = h * (i + .5)
        for q in (b[i % 2], s, c): dup(q, (x, 0, z), r)
    b[1].location = (0, 0, h / 2); b[1].scale = (.98, .98, .98)
    return r
def hero(parent, k=1):
    """札束くん（底が原点）"""
    r = empty(parent=parent); r.scale = (k,) * 3
    box((2.3, 1.1, .95), (0, 0, .475), P1, r, .1); box((2.34, 1.14, .1), (0, 0, .8), P2, r, .03); box((2.34, 1.14, .1), (0, 0, .15), P2, r, .03)
    for x in (-.86, .86): box((.2, 1.16, .97), (x, 0, .475), BAND, r, .03); box((.06, 1.18, .975), (x, 0, .475), RED, r, 0)
    return r, Face(r, 0, -.58, .55, 1.0)
def tree(x, y, k, parent):
    cyl(.12 * k, .8 * k, (x, y, .4 * k), STEM, parent, v=12); ball(.55 * k, (x, y, 1.2 * k), mat("4DAF5B", .9), parent, (1, 1, 1.1), 16)
def stage(x, ground):
    r = empty((x, 0, 0)); box((160, 160, .4), (0, 40, -.2), ground, r, 0); return r

# ---------- A：空まで続くタワー（最初と最後） ----------
A0 = stage(0, GRASS); H = .42; N = 150; ZT = .95 + H * N
HA, FA = hero(A0); TA = tower(2.2, 1.05, H, N, A0, .95); HB, FB = hero(A0, 1.05)
for x, y, k in ((-6, 9, 2), (5.5, 7, 1.6), (8, 14, 2.4), (-10, 18, 2.6), (3.6, 13, 1.7), (-3.8, 15, 2)): tree(x, y, k, A0)
for i in range(26):
    z = 11 + i * 2.1; q = -1 if i % 2 else 1
    cloud((q * random.uniform(2.6, 5), random.choice((-2.5, 2, 5)), z), random.uniform(.8, 1.7), A0)
SM = empty((-2.5, -2.6, 0), A0); tower(.5, .24, .028, 14, SM)       # 1億円（小さい）

# ---------- B：1センチ ----------
B0 = empty((300, 0, 0)); box((80, 60, .4), (0, 15, -.2), mat("E9A66B", .6), B0, 0)
for i in range(-6, 7): box((.03, 60, .01), (i * 1.7, 15, .002), mat("D48F55", .6), B0, 0)
BB = empty((0, 0, 0), B0); box((3.8, 1.8, .25), (0, 0, .125), P1, BB, .03)
for z in (.05, .1, .15, .2): box((3.82, 1.82, .012), (0, 0, z), P2, BB, 0)
box((.5, 1.84, .27), (0, 0, .13), BAND, BB, .02); box((.12, 1.86, .275), (0, 0, .13), RED, BB, 0)
EB = []
for q in (-1, 1):
    e = empty((q * .38, -.55, .36), BB); ball(.27, (0, 0, 0), BAND, e); ball(.17, (0, -.14, .04), EYE, e); ball(.05, (-.05, -.29, .11), WHITE, e, seg=10); EB.append(e)
RU = empty((-2.35, -.3, 0), B0); box((.62, .12, 1.8), (0, .08, .9), mat("3AA8FF", .3, coat=.5), RU, .03)
for i in range(1, 7): box((.34, .04, .035), (.13, 0, i * .25), BAND, RU, 0); text(str(i), .19, (-.17, 0, i * .25), BAND, RU)
cyl(.09, 1.7, (2.9, -.5, .1), mat("FF6F91", .4), B0, .02, (math.pi / 2, 0, .5), 6); 

# ---------- C：1メートル（1単位＝40cm） ----------
C0_ = stage(600, GRASS); TC = tower(.5, .24, .025, 100, C0_)
KID = Person("FF7F11", "3B2A20", parent=C0_)
HC, FC = hero(C0_, .3)
for x, y, k in ((-3.4, 6, 2), (3.4, 7, 2.2), (-6, 12, 2.6), (6.5, 11, 2.2), (0, 14, 2.4)): tree(x, y, k, C0_)
cloud((-3, 16, 9), 1.5, C0_); cloud((4, 18, 11), 1.8, C0_)

# ---------- D：1キロ（1単位＝100m） ----------
D0 = stage(900, mat("9ADBC0", .9)); TD = tower(.9, .45, .2, 50, D0); HD, FD = hero(D0, .5)
BL = [mat(c, .6) for c in ("FFFFFF", "CFE4F7", "FFD9C7", "BFD0E8", "F3EFD9")]
for i in range(70):
    x, y = random.uniform(-7, 7), random.uniform(-.8, 12)
    if abs(x) < .95 and y < 1.5 or 1.2 < x < 3.4 and y < 1.6: continue
    h = random.uniform(.25, 1.5); w = random.uniform(.4, .75); box((w, w, h), (x, y, h / 2), random.choice(BL), D0, .03)
def tokyo(x, y):
    r = empty((x, y, 0), D0); o, w = mat("FF5533", .45), BAND
    wd_ = lambda z: .62 * (1 - z / 3.33) ** 1.7 + .03; zs = [0, .35, .7, 1.05, 1.5, 1.95, 2.4]
    for i, (a, b) in enumerate(zip(zs, zs[1:])):
        m = w if i in (3, 5) else o; p, q = wd_(a), wd_(b); c = ((-1, -1), (1, -1), (1, 1), (-1, 1))
        for k in range(4):
            u, v = c[k], c[(k + 1) % 4]
            line([(u[0] * p, u[1] * p, a), (u[0] * q, u[1] * q, b)], .035, m, r); line([(u[0] * q, u[1] * q, b), (v[0] * q, v[1] * q, b)], .02, m, r)
            line([(u[0] * p, u[1] * p, a), (v[0] * q, v[1] * q, b)], .016, m, r)
    box((.52, .52, .16), (0, 0, 1.5), w, r, .03); box((.3, .3, .12), (0, 0, 2.42), w, r, .03)
    line([(0, 0, 2.4), (0, 0, 3.0)], .045, o, r); line([(0, 0, 3.0), (0, 0, 3.33)], .025, w, r); return r
TK = tokyo(2.3, 0)
cloud((-4, 9, 8.5), 1.3, D0); cloud((4.6, 11, 11), 1.5, D0); cloud((-3.4, 10, 13), 1, D0)

# ---------- E：10キロ（1単位＝1km） ----------
E0 = stage(1200, mat("8FD08A", .9)); TE = tower(.8, .4, .2, 50, E0); HE, FE = hero(E0, .46)
def mountain(x, h, r, snow, col, jag, parent, k):
    """頂上が y=0 にある山。snow=雪の始まる高さの割合"""
    rs = random.Random(k); n, m = 40, 22; vs = [(0, 0, h)]; fs = []
    ph = [rs.uniform(0, 6) for _ in range(5)]
    for j in range(1, m + 1):
        u = j / m
        for i in range(n):
            a = 2 * math.pi * i / n; w = sum(math.sin(a * q + ph[q - 3] + u * 5) for q in (3, 5, 7)) / 3
            R_ = r * u * (1 + jag * w); z = h * (1 - u) ** (1.35 if jag < .1 else 1.0) + jag * h * .22 * math.sin(a * 6 + ph[4] + j * 1.3) * u * (1 - u) * 2
            vs.append((R_ * math.cos(a), R_ * math.sin(a), z if j < m else -.05))
    fs += [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)]
    for j in range(m - 1):
        for i in range(n): p, q = 1 + j * n, 1 + (j + 1) * n; fs.append((p + i, q + i, q + (i + 1) % n, p + (i + 1) % n))
    me = bpy.data.meshes.new("m"); me.from_pydata(vs, [], fs); me.materials.append(mat(col, .9)); me.materials.append(mat("FFFFFF", .7, emit=.1)); me.update()
    for f in me.polygons: f.material_index = int(f.center.z > h * (snow + .07 * math.sin(math.atan2(f.center.y, f.center.x) * 7))); f.use_smooth = jag < .1
    o = bpy.data.objects.new("m", me); sc.collection.objects.link(o); o.location = (x, 0, 0); o.parent = parent; return o
MF_ = mountain(-2.45, 3.776, 1.9, .68, "4E7FC4", .03, E0, 1); ME = mountain(2.35, 8.849, 1.75, .5, "7C86A6", .22, E0, 2)
FF, FV = Face(E0, -2.45, -1.12, 1.35, .9), Face(E0, 2.35, -1.1, 3.4, 1.0)
for x, y, z, k in ((-3.6, -1.6, 2.3, .4), (3.9, -1.6, 5.2, .5), (-3.4, 4, 6.8, .8), (3.8, 5, 10.8, .8), (1.2, -1.9, 1.5, .35)): cloud((x, y, z), k, E0)
PL = empty((0, 0, 0), E0); w = mat("FFFFFF", .3, coat=.4); ball(.2, (0, 0, 0), w, PL, (3, 1, 1)); prism([(-.2, 0), (.2, 0), (.05, .04), (-.15, .04)], 1.5, (0, 0, -.03), mat("3A86FF", .4), PL, .01); prism([(.35, .1), (.58, .1), (.62, .42), (.5, .42)], .06, (0, 0, 0), mat("3A86FF", .4), PL, .01)

# ---------- 時間割 ----------
a3, a4 = S[3] + .1, S[4] + .15; G3, G4 = D[3] * .62, D[4] * .82
UP = S[0] + 1.0; TOP = S[5] + D[5] * .33; FALL = S[6] + D[6] * .36; LAND = S[6] + D[6] * .84
HOME = ((0, 0, 3.0), (-2.6, -10.6, 1.5)); HI = ((0, 0, 46), (-2.6, -10.6, 42)); PEAK = ((0, 0, ZT + 1.2), (-1.6, -8.6, ZT + 2.4))
NEAR = ((-2.0, -2.6, .75), (-2.9, -7.4, .9))
CUT = [S[1] - .16, S[2] - .16, S[3] - .16, S[4] - .16, S[5] - .16]
STG = [A0, B0, C0_, D0, E0, A0]; now = [None]
def km(t): return 10 * ease(t, a3, G3)                                      # D の高さ
KEYS = [(a4, 0), (a4 + G4 * .4, 3.776), (a4 + G4 * .72, 8.849), (a4 + G4, 10)]   # 名前を呼ぶ時に追い越す
def ek(t):
    if t <= a4: return 0
    for (a, p), (b, q) in zip(KEYS, KEYS[1:]):
        if t < b: return p + (q - p) * (t - a) / (b - a)
    return 10
json.dump(dict(up=UP, cut=CUT, top=TOP, fall=FALL, land=LAND, drop=S[1] + .28, a3=a3, g3=G3, a4=a4, g4=G4, keys=[k[0] for k in KEYS],
    m1=[2.5 * ease(f / FPS, S[2], 1.3) / 2.5 for f in range(T["frames"])], m3=[km(f / FPS) * 100 for f in range(T["frames"])], m4=[ek(f / FPS) * 1000 for f in range(T["frames"])]), open(f"{W}/events.json", "w"))

def update(t):
    n = sum(t >= c for c in CUT); s = STG[n]
    if now[0] is not s:
        for q in {id(x): x for x in STG}.values(): show(q, q is s)
        now[0] = s
    if s is A0:
        if n == 0: c = cams(t, HOME, [(UP, CUT[0] - UP + .5, HI)])
        else: c = cams(t, NEAR, [(S[5] + D[5] * .22, D[5] * .5, PEAK), (FALL, LAND - FALL, HOME)])
        look(*c); q = cl(c[1][2] / 55); paint(mixc("3FA9F5", "0B2A6F", q), mixc("DDF3FF", "6FB4F2", q))
        thud = hop(t, LAND, .35, .3); sq = 1 - .12 * abs(math.sin((t if n == 0 else t - END) * math.pi / .5)) * (t < UP + .3 or t > LAND) - .15 * thud
        HA.scale = (2 - sq, 1, sq); FA.set(t, sad=True); TA.location.z = .95 * sq + thud
        HB.location = (0, 0, ZT + hop(t, S[6], .4, .5) + hop(t, S[6] + .5, .4, .5)); FB.set(t)
        SM.location.z = 0 if n and t < FALL + .4 else -5
        for o in SM.children_recursive: o.hide_render = SM.location.z < 0
    elif s is B0:
        e = cl((t - CUT[0]) / .4); z = 5 * (1 - e * e) + hop(t, CUT[0] + .4, .25, .35)
        BB.location.z = z; look(*cams(t, ((299.75, 0, .75), (300.1, -11.2, 4.4)), [(S[1] + D[1] * .42, .7, ((298.45, -.2, .6), (298.9, -6.6, 1.7)))]))
        paint(srgb("FFE9C9"), srgb("FFE9C9"))
        for i, q in enumerate(EB): q.scale = (1, 1, .12 if (t + .3) % 1.7 < .12 else 1 + .1 * hop(t, S[1] + 1.4, .3, 1))
        RU.location.z = -2 + 2 * back(t, S[1] + .55, .4) if t > S[1] + .5 else -3
    elif s is C0_:
        z = 2.5 * ease(t, S[2], 1.3); TC.location.z = z - 2.5; HC.location = (0, 0, z); FC.set(t)
        KID.set(t, (1.35, 0, hop(t, S[2] + D[2] * .5, .35, .4) + hop(t, S[2] + D[2] * .75, .35, .4)), -.35, k=1.3)
        look(*cams(t, ((600.5, 0, 1.6), (599.6, -8.2, 1.5)), [(S[2] + .2, D[2], ((600.55, 0, 1.75), (601.2, -10.2, 2.1)))])); paint(srgb("58B7F7"), srgb("E4F6FF"))
    elif s is D0:
        z = km(t); TD.location.z = z - 10; HD.location = (0, 0, z); FD.set(t, ph=1)
        look(*cams(t, ((900.9, 0, 2.0), (899.4, -10, 3.2)), [(a3 + .1, G3, ((900.5, 0, 5.2), (899, -18.5, 6.2)))])); paint(srgb("3FA3F2"), srgb("D8F1FF"))
        TK.rotation_euler = (0, .06 * math.sin(t * 16) * (S[3] + D[3] * .55 < t < S[3] + D[3] * .8), 0)
    else:
        z = ek(t); TE.location.z = z - 10; HE.location = (0, 0, z + hop(t, KEYS[3][0], .4, .5)); FE.set(t, ph=2)
        FF.set(t, t > KEYS[1][0]); FV.set(t, t > KEYS[2][0], 1)
        look(*cams(t, ((1200, 0, 3.6), (1199.6, -14.5, 3.4)), [(a4 + G4 * .15, G4 * .7, ((1200, 0, 5.9), (1199.6, -19.5, 6.4)))])); paint(srgb("2F8DEB"), srgb("CFEDFF"))
        PL.location = (4.3 - 2.6 * (t - KEYS[2][0]), 1.6, 10.7)

run(update, dict(sm=(-2.5, -2.6, .9), tc=lambda t: (600, 0, 2.5 * ease(t, S[2], 1.3) + .3), kid=(601.35, 0, 2.9), cm=(298.4, -.3, .27), td=lambda t: (900, 0, km(t) + .5), tk=(902.3, 0, 3.4),
    te=lambda t: (1200, 0, ek(t) + .45), fuji=(1197.55, 0, 3.9), eve=(1202.35, 0, 8.95), pl=lambda t: (1200 + 4.3 - 2.6 * (t - KEYS[2][0]), 1.6, 10.7)))
