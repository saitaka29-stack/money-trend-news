"""レストランの星とタイヤ会社。実在のキャラクターやロゴ、本の表紙は使わない"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *
O = lambda k: k * 40.
def at(o, k, x=0, y=0, z=0): o.location = (O(k) + x, y, z)
RUB, HUB, GOLD, GRASS = mat("4A4A5C"), mat("E3E8F2"), mat("FFC21A"), "8EDB7A"
def wheel(R, parent=None, hub=HUB, loc=(0, 0, 0), wd=.3, lugs=16):
    """正面(-y)を向いたタイヤ"""
    e = empty(loc, parent); bpy.ops.mesh.primitive_torus_add(major_radius=R * .76, minor_radius=R * .26, major_segments=40, minor_segments=14, rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.scale = (1, 1, wd / .3 * 1.1); fin(o, RUB, e)
    cyl(R * .56, R * .3, (0, 0, 0), hub, e, .02, (math.pi / 2, 0, 0), 40)
    for i in range(lugs):
        a = 2 * math.pi * i / lugs; b = box((R * .17, R * .5, R * .12), (math.sin(a) * R * 1.0, 0, math.cos(a) * R * 1.0), RUB, e, .02); b.rotation_euler = (0, a, 0)
    return e
class Tire:
    def __init__(s):
        s.r = empty(); s.b = empty((0, 0, 1.5), s.r); s.w = wheel(1.25, s.b); s.f = MFace(s.b, 0, -.24, .02, 1.05); s.h, s.ft = limbs(s.r, 1.5, 1.4, "FFC21A", -.15, .45)
        s.dust = [ell(.25, .12, .1, (x, -.35, z), mat("C9C4B8"), s.b, 14) for x, z in ((-.75, .85), (.6, 1.0), (.95, .5))]
    def set(s, t, mood="happy", up=0, walk=0, dust=False):
        s.f.set(t, mood); w = math.sin(t * 12)
        for i, q in enumerate((-1, 1)): s.h[i].location = (q * (1.5 + .05 * up), -.2, 1.25 + 1.4 * up + .07 * math.sin(t * 7 + i)); s.ft[i].location.z = .15 + .2 * max(0, w * q) * walk
        for d in s.dust: d.hide_render = not dust
def car(col, k=1):
    """昔ふうの車（横向き、右へ走る）"""
    r = empty(); b = empty(parent=r); m = mat(col); r.scale = (k,) * 3
    box((2.7, 1.1, .5), (0, 0, .75), m, b, .1); box((.95, .95, .5), (.85, 0, 1.15), m, b, .12); box((1.3, 1.05, .12), (-.45, 0, 2.15), BLACK, b, .04)
    for x in (-1.0, .1): box((.08, .9, 1.0), (x, 0, 1.6), BLACK, b, 0)
    box((.9, .8, .3), (-.5, 0, 1.12), mat("8A4B2A"), b, .08); ball(.17, (1.42, -.35, 1.15), GOLD, b); ws = [wheel(.45, r, loc=(x, -.6, .45), lugs=10) for x in (-.9, .9)]
    ball(.3, (-.4, -.05, 1.62), mat("FFD2A6"), b); ell(.33, .32, .2, (-.4, 0, 1.78), mat("5B3A29"), b)
    for q in (0, .14): ell(.03, .03, .06, (-.42 + q, -.34, 1.66), BLACK, b, 10)
    return r, b, ws
def book(k=1):
    r = empty(); r.scale = (k,) * 3; box((1.2, .3, 1.6), (0, 0, .8), mat("2E8B7A"), r, .03); box((1.1, .24, 1.62), (.07, 0, .8), W1, r, 0); s = star(.32, (0, -.16, .95), GOLD, r, .08); return r
T0, T1 = Tire(), Tire(); CARS = [car(c, 1) for c in ("FF5A5F", "3A86FF", "FFC21A", "B45CFF")]
# 0: 高級料理
at(R0 := empty(), 0); floor("7A3B5E", R0, 6); cyl(2.3, .3, (0, 0, 1.0), W1, R0, .08, v=64); cyl(.3, 1, (0, 0, .5), GOLD, R0); cyl(1.75, .1, (0, 0, 1.2), mat("DCE6F7"), R0, .03, v=56)
CLO = empty(); bpy.ops.mesh.primitive_uv_sphere_add(radius=1.6, segments=48, ring_count=24); o = bpy.context.object
import bmesh
bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, 1), clear_inner=True); bm.to_mesh(o.data); bm.free(); o.scale = (1, 1, 1.45)
fin(o, mat("C9D3E6"), CLO); ball(.2, (0, 0, 2.45), GOLD, CLO); cyl(1.66, .1, (0, 0, .03), GOLD, CLO, .02, v=56)
HAT = empty(parent=T0.b); cyl(.5, .5, (0, 0, 1.45), W1, HAT, .03); [ball(.32, (x, y, 1.85), W1, HAT) for x, y in ((-.35, 0), (.35, 0), (0, -.15), (0, .2))]
ST = [star(.42, (0, 0, 0), GOLD) for _ in range(12)]
CAND = [empty((q * 1.75, .9, 0), R0) for q in (-1, 1)]
for c in CAND: cyl(.1, 2.6, (0, 0, 1.3), GOLD, c); cyl(.13, .7, (0, 0, 2.9), W1, c); ell(.12, .12, .24, (0, 0, 3.45), mat("FF9A2E"), c)
# 1/4: 田舎道
def country(k):
    r = empty(); at(r, k); floor(GRASS, r, 9); box((16, 2.6, .06), (0, 0, .02), mat("E8CFA0"), r, 0); h = []
    for x, y, rx, rz, c in ((-4, 8, 4, 2.2, "6FCB6B"), (3, 8.4, 4.5, 3, "5FBE66"), (10, 8, 4, 2.2, "6FCB6B")): h.append((ell(rx, 1.4, rz, (x, y, 0), mat(c), r, 40), x))
    tr = []
    for i in range(7):
        e = empty((i * 2.6 - 6, 2.6 + (i % 2), 0), r); cyl(.12, .9, (0, 0, .45), mat("8A5A3B"), e); ball(.62, (0, 0, 1.35), mat("3FAE5A"), e); ball(.42, (0, 0, 1.95), mat("3FAE5A"), e); tr.append(e)
    return r, h, tr
(R1, H1, TR1), (R4, H4, TR4) = country(1), country(4)
CLK = empty((0, -4.0, 0), R4)
# 2: 売れない店
at(R2 := empty(), 2); floor("CFC3E8", R2); box((8, .3, 7), (0, 2.6, 3.4), mat("EADFFB"), R2); STACK = []
for q in (-1, 1):
    for j in range(4):
        w = wheel(.85, R2, loc=(q * 1.95, .9, .32 + j * .5), lugs=12); w.rotation_euler = (math.pi / 2, 0, .3 * j); STACK.append(w)
box((3.2, .2, .1), (0, 2.3, 4.6), mat("8A5A3B"), R2)
for i in range(3): wheel(.5, R2, loc=((i - 1) * 1.15, 2.1, 5.2), lugs=10)
for q in (-1, 1): [line([(q * 3, 2.3, 6), (q * (3 - math.cos(a) * 1.5), 2.3, 6 - math.sin(a) * 1.5)], .015, W1, R2) for a in (.2, .6, 1.0, 1.4)]
FLY = [ball(.05, (0, 0, 0), mat("8A8398"), R2, seg=8) for _ in range(14)]
# 3: 本を配る
at(R3 := empty(), 3); floor("FFE08A", R3)
def wrench():
    r = empty(); g = mat("8E9BB3"); box((.22, .16, 1.1), (0, 0, 0), g, r, .03); cyl(.33, .18, (0, 0, .65), g, r, .02, (math.pi / 2, 0, 0)); box((.22, .3, .34), (0, 0, .85), W1, r, 0); cyl(.22, .18, (0, 0, -.6), g, r, .02, (math.pi / 2, 0, 0)); r.rotation_euler = (0, .5, 0); return r
def bed():
    r = empty(); box((1.5, .7, .25), (0, 0, 0), mat("3A86FF"), r, .06); box((.14, .75, .9), (-.75, 0, .12), mat("8A5A3B"), r, .03); box((.14, .75, .55), (.75, 0, -.05), mat("8A5A3B"), r, .03); box((.4, .6, .2), (-.45, -.02, .2), W1, r, .08); return r
def dish():
    r = empty(); cyl(.55, .1, (0, 0, 0), W1, r, .02, (math.pi / 2, 0, 0)); cyl(.36, .13, (0, 0, 0), mat("FF8A3D"), r, .02, (math.pi / 2, 0, 0)); box((.07, .1, .95), (-.78, 0, 0), mat("8E9BB3"), r, .02); box((.24, .1, .3), (-.78, 0, .42), mat("8E9BB3"), r, .02); box((.12, .1, 1.0), (.78, 0, 0), mat("8E9BB3"), r, .04); return r
ICON = [wrench(), bed(), dish()]; BK = [book(.8) for _ in range(14)]; HOLD = book(1.0)
FAN = [Person("FF5A5F", "5B3A29", "beret", .9), Person("3A86FF", "2B2B3A", "tache", .9), Person("B45CFF", "3A2A55", "long", .9)]
# 5: 2つの台
at(R5 := empty(), 5); floor("BFE9FF", R5); cyl(1.15, .7, (-1.4, 0, .35), mat("2E8B7A"), R5, .05, v=48); cyl(1.15, .7, (1.4, 0, .35), GOLD, R5, .05, v=48); BIG = book(1.25); BF = MFace(BIG, 0, -.2, .45, .55); COIN = [coin() for _ in range(12)]
# 6: 旅先のレストラン
at(R6 := empty(), 6); floor(GRASS, R6, 9); box((16, 2.2, .06), (0, -2.6, .02), mat("E8CFA0"), R6, 0); RE_ = empty((0, 2.2, 0), R6); box((4.4, 1.6, 2.6), (0, 0, 1.3), mat("FFF1DC"), RE_, .04); prism([(-2.6, 0), (2.6, 0), (1.9, 1.1), (-1.9, 1.1)], 2, (0, 0, 2.6), mat("E2583E"), RE_, .04)
box((.95, .1, 1.7), (0, -.82, .85), mat("8A4B2A"), RE_, .04)
for x in (-1.4, 1.4): box((.95, .1, .95), (x, -.82, 1.4), mat("8FD3FF"), RE_, .03); prism([(-.65, 0), (.65, 0), (.5, .3), (-.5, .3)], .5, (x, -.95, 1.95), RED, RE_, .02)
cyl(.95, .16, (0, -.95, 3.35), W1, RE_, .03, (math.pi / 2, 0, 0), 40); star(.7, (0, -1.08, 3.35), GOLD, RE_, .12)
# ---------- 時刻 ----------
LIFT = .3; STAR = S[0] + D[0] * .3; TURN = S[0] + D[0] * .62; PASS = S[1] + D[1] * .22; ALONE = S[1] + D[1] * .62; THUD = S[2] + D[2] * .62
IC = [S[3] + D[3] * f for f in (.12, .24, .36)]; GIVE = S[3] + D[3] * .62; WEAR = S[4] + D[4] * .52; LEFT = S[5] + D[5] * .56; RIGHT = S[5] + D[5] * .8; HERO = S[6] + D[6] * .5; LOOP = END - .36
CUT = [0, S[1] - .12, S[2] - .12, S[3] - .12, S[4] - .12, S[5] - .12, S[6] - .12, LOOP]
json.dump(dict(cut=CUT, lift=LIFT, star=STAR, turn=TURN, pas=PASS, alone=ALONE, thud=THUD, icon=IC, give=GIVE, wear=WEAR, left=LEFT, right=RIGHT, hero=HERO, loop=LOOP), open(f"{W}/events.json", "w"))
def view(k, tg, ps): look((O(k) + tg[0], *tg[1:]), (O(k) + ps[0], *ps[1:]))
SETS = [R0, R1, R2, R3, R4, R5, R6]
def drive(i, k, x, y, t, sp=1.):
    r, b, ws = CARS[i]; at(r, k, x, y); b.location.z = .05 * abs(math.sin(t * 14 + i)); b.rotation_euler = (0, .02 * math.sin(t * 9 + i), 0)
    for w in ws: w.rotation_euler = (0, t * 7 * sp, 0)
def update(t):
    n = shot(t, CUT)
    for i, r in enumerate(SETS): show(r, {7: 0}.get(n, n) == i)
    show(HAT, n in (0, 7))
    for o in (T0.r, T1.r, CLO, *[c[0] for c in CARS], *ST, *ICON, *BK, HOLD, BIG, *COIN, *[p.r for p in FAN]): o.location = HIDE
    for c in CARS: c[0].scale = (1, 1, 1); c[0].rotation_euler = (0, 0, 0)
    for x in (T0, T1): x.r.scale = (1, 1, 1); x.b.rotation_euler = (0, 0, 0); x.b.scale = (1, 1, 1)
    if n in (0, 7):
        g = back(t, LIFT, .35) if n == 0 and t > LIFT else 0; sh = .04 * math.sin(t * 60) if n == 0 and t < LIFT else 0
        CLO.location = (O(0) + sh + 1.5 * g * 0, 0, 1.27 + 6.5 * g); at(T0.r, 0, 0, 0, 1.18 + hop(t, STAR, .4, .45) + (hop(t, TURN, .4, .4) + hop(t, TURN + .5, .4, .4))); T0.r.scale = (.82 if n == 0 else .82,) * 3
        T0.set(t, "shock" if t < LIFT + .5 else "joy" if t > STAR else "happy", up=.9 * ease(t, STAR, .25) if n == 0 else 0)
        if n == 7 or t < LIFT: T0.r.location = HIDE
        for i, s in enumerate(ST[:8]):
            v = back(t, STAR + .05 * i, .3) if n == 0 and t > STAR + .05 * i else 0; a = i * math.pi / 4 + t * .9
            if v: at(s, 0, math.sin(a) * 1.95 * v, .3, 2.6 + math.cos(a) * 2.0 * v); s.scale = (.75 * v,) * 3; s.rotation_euler = (0, 0, t * 3 + i)
        e = ease(t, LIFT, .4) if n == 0 else 0; view(0, mix((0, 0, 2.0), (0, 0, 2.3), e), mix((0, -9.4, 3.3), (0, -10.8, 3.4), e))
    if n == 1:
        for h, x in H1: h.location.x = x
        x = -5.2 + (t - PASS + .5) * 5.0
        if abs(x) < 7: drive(0, 1, x, 0, t)
        at(T1.r, 1, 0, -2.6); T1.set(t, "happy" if t < ALONE else "sad", up=.7 * ease(t, PASS, .3) * (1 - ease(t, ALONE - .3, .3))); T1.r.scale = (.8,) * 3; T1.b.rotation_euler = (0, 0, max(-.6, min(.6, x * .15)) if t < ALONE else .5)
        e = ease(t, ALONE - .1, 1.2); view(1, mix((0, 0, 1.5), (0, 0, 1.7), e), mix((0, -12.0, 3.0), (0, -14.0, 4.4), e))
    if n == 2:
        at(T1.r, 2, 0, -1.0); T1.set(t, "sad", dust=True); T1.b.scale = squash(T1, t, THUD, .25); T1.b.rotation_euler = (0, .06 * math.sin(t * 3), 0)
        for i, f in enumerate(FLY): a = i * 1.7 + t * (.6 + i % 3 * .2); f.location = (math.sin(a) * (1 + i % 4 * .6), -1.5 + math.cos(a * .7), 1.5 + (i * .61 + t * .35) % 4)
        e = ease(t, THUD - .1, .25); view(2, mix((0, 0, 2.3), (0, 0, 1.75), e), mix((0, -12.4, 3.0), (0, -9.4, 2.6), e))
    if n == 3:
        at(T1.r, 3, 0, 0, hop(t, GIVE, .4, .5)); T1.set(t, "happy" if t < GIVE else "joy", up=.35 if t < GIVE else .95)
        if t < GIVE: at(HOLD, 3, 0, -1.35, .0 + hop(t, CUT[3] + .2, .4, .3)); HOLD.scale = (.58,) * 3
        for i, (o, a) in enumerate(zip(ICON, IC)):
            v = back(t, a, .3) if t > a else 0
            if v and t < GIVE + .2: at(o, 3, (-1.5, 0, 1.5)[i], -.3, 3.35 + (.55 if i == 1 else 0) + .08 * math.sin(t * 6 + i)); o.scale = (.95 * v * (1 - ease(t, GIVE, .2)) + .001,) * 3
        for i, o in enumerate(BK):
            v = t - GIVE - .07 * i
            if 0 < v < 1.6: a = (i * 2.399) % 6.28; at(o, 3, math.sin(a) * v * 2.6, -1.2 - v * 1.2, 2.2 + v * 4.6 - 3.0 * v * v); o.rotation_euler = (v * 3, 0, v * (4 if i % 2 else -4)); o.scale = (.55,) * 3
        for i, p in enumerate(FAN): at(p.r, 3, (-1.8, 1.8, 0)[i] * 1.0, (-1.5, -1.5, 9)[i], hop((t + i * .15) % .45, 0, .45, .3) if t > GIVE else 0); p.set(t, "happy" if t < GIVE else "joy", i, .95 * ease(t, GIVE, .2))
        FAN[2].r.location = HIDE
        view(3, (0, 0, 2.0), (0, -12.4, 3.2))
    if n == 4:
        u = t - CUT[4]
        for h, x in H4: h.location.x = (x - u * 1.0 + 8) % 16 - 8
        for i, e in enumerate(TR4): e.location.x = (i * 2.6 - u * 4.5) % 18.2 - 9
        for i in range(4): drive(i, 4, (-1.5, 1.5, -.4, 2.8)[i] + .25 * math.sin(t * 2 + i) + 5 * (1 - ease(u, .12 * i - .1, .5)) * -1, (.7, .5, -.7, 2.0)[i] * 1.0, t, 1.4)
        CARS[3][0].location = HIDE
        for i in range(3): CARS[i][0].scale = (.85,) * 3
        w = ease(t, WEAR, .9); at(T1.r, 4, -.2, -5.2, .12 * abs(math.sin(t * 13))); T1.r.scale = (.66 - .14 * w,) * 3; T1.b.scale = (1, 1, 1); T1.set(t, "happy" if t < WEAR else "shock", up=.2, walk=1); T1.w.rotation_euler = (0, t * 9, 0)
        view(4, (0, 0, 1.0), (0, -13.2, 4.2))
    else: T1.w.rotation_euler = (0, 0, 0)
    if n == 5:
        at(BIG, 5, -1.4, -.1, .7 + hop(t, LEFT, .4, .7)); BF.set(t, "happy" if t < LEFT else "joy"); at(T1.r, 5, 1.4, 0, .7 + hop(t, RIGHT, .4, .6)); T1.r.scale = (.68,) * 3; T1.set(t, "happy" if t < RIGHT else "joy", up=.9 * ease(t, RIGHT, .2))
        for i in range(10):
            v = t - RIGHT - i * .06
            if 0 < v: a = -.8 + (i % 5) * .4; at(COIN[i], 5, 1.4 + math.sin(a) * v * 2.6, -.4, 2.4 + v * 5 - 4.6 * v * v); COIN[i].rotation_euler = (0, 0, t * 6 + i)
        for i, s in enumerate(ST[:6]):
            v = t - LEFT - i * .06
            if 0 < v < 1.4: a = -1 + i * .4; at(s, 5, -1.4 + math.sin(a) * v * 2.4, -.4, 2.6 + v * 4 - 3.4 * v * v); s.scale = (.5,) * 3; s.rotation_euler = (0, 0, t * 5)
        view(5, (0, 0, 2.3), (0, -11.8, 3.2))
    if n == 6:
        u = t - CUT[6]
        for i in range(3):
            x = -4.0 + (u * 4.0 - i * 2.6); drive(i, 6, min(x, 7), -2.4, t); CARS[i][0].scale = (.8,) * 3
        at(T1.r, 6, 0, -5.0 + .0, hop((t - HERO) % .5, 0, .5, .4) if t > HERO else 0); T1.r.scale = (.62,) * 3; T1.set(t, "happy" if t < HERO else "joy", up=.95 * ease(t, HERO, .2))
        for i, s in enumerate(ST):
            v = t - HERO - i * .03
            if 0 < v: a = i * math.pi / 6; at(s, 6, math.sin(a) * v * 4.5, 0, 3.6 + math.cos(a) * v * 4.5); s.scale = (.7,) * 3; s.rotation_euler = (0, 0, t * 5)
        view(6, (0, 0, 1.5), (0, -13.4, 3.8))
A_ = lambda o, dz=0: (lambda: tuple(o.matrix_world.translation + Vector((0, 0, dz))))
run_manga(update, dict(t0=A_(T0.f.root), t1=A_(T1.f.root), i0=A_(ICON[0]), i1=A_(ICON[1]), i2=A_(ICON[2]), car=A_(CARS[0][0], 1.5), book=A_(BIG, 1)))
