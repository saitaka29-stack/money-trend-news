"""ニュース速報風。スタジオのくじ券キャスター→100円が3本のコインの塔に分かれる→当たっていたのは街→2000万枚の中の1枚"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
X1, X2, X3 = 26.0, 52.0, 92.0                             # コインの塔・街・くじの海
W_, NAVY, RED, GOLD, RIM = mat("FFFFFF", .4, coat=.2), mat("1E2E5C", .5), mat("E5262F", .4, coat=.3), mat("FFC629", .25, .4, .08), mat("E89B0C", .3, .4)
BLUE, GREEN, GREY, PNK, SKY = mat("2F7BF6", .4, coat=.3), mat("2FBF71", .5), mat("9AA3B8", .5), mat("FF8FB1", .45, coat=.3), mat("8FD8FF", .9)
WOOD, BLK, CREAM = mat("B9773F", .5), mat("20222E", .4), mat("FFF4DA", .5)

def tick(c, k=1, arms=True):
    """くじ券のキャラ"""
    r = empty(); b = empty((0, 0, 0), r); w, h = 1.05, 1.5
    pts = [(-w, 0), (w, 0), (w, h * .8), (w - .16, h), (w, h * 1.2), (w, 2 * h), (-w, 2 * h), (-w, h * 1.2), (-w + .16, h), (-w, h * .8)]
    prism(pts, .3, (0, 0, 0), c, b, .05); box((1.75, .08, 2.6), (0, -.15, h), CREAM, b, .05); box((1.75, .1, .5), (0, -.17, 2.5), RED, b, .03); text("くじ", .4, (0, -.24, 2.5), W_, b)
    f = Face(b, 0, -.2, 1.6, 1.5); text("0123", .34, (0, -.21, .75), NAVY, b); a = []
    if arms:
        for q in (-1, 1): e = empty((q * 1.05, -.1, 1.35), b); ball(.18, (q * .14, 0, -.2), c, e, (1, 1, 1.6)); ball(.17, (q * .2, 0, -.5), W_, e); a.append(e)
    r.scale = (k,) * 3; return r, b, f, a
# ---------- スタジオ ----------
box((230, 60, .4), (70, 10, -.2), mat("35508F", .5), bevel=0)
box((16, .2, 16), (0, 5, 8), mat("16357A", .7), bevel=0)
for i in range(9): box((.12, .1, 16), (-6 + i * 1.5, 4.85, 8), mat("2F62C9", .6, emit=.35), bevel=0)
box((5.6, .2, 3.6), (0, 4.4, 5.6), mat("0E2352", .5), bevel=.1); box((5.3, .1, 3.3), (0, 4.28, 5.6), mat("2D6BE0", .5, emit=.5), bevel=.05); GL = empty((0, 4.0, 5.6))
ball(1.25, (0, 0, 0), mat("6FC3FF", .4, emit=.4), GL, seg=32)
for i in range(5): ball(.55, (1.0 * math.cos(i * 1.26), .9 * math.sin(i * 1.26), .7 * math.sin(i * 2.1)), mat("49C77B", .5, emit=.25), GL, (1, 1, .8))
box((5.4, 1.5, 1.35), (0, -.6, .68), W_, bevel=.12); box((5.0, .1, .8), (0, -1.38, .65), BLUE, bevel=.05); text("NEWS", .7, (0, -1.46, .63), W_); box((5.7, 1.8, .16), (0, -.6, 1.42), RED, bevel=.05)
CAST, CB, CF, CA = tick(PNK, 1.12); MIC = empty((.95, -1.0, 1.5)); cyl(.04, .7, (0, 0, .35), BLK, MIC); ball(.17, (0, 0, .78), BLK, MIC, (1, 1, 1.2)); cyl(.2, .06, (0, 0, .02), BLK, MIC)
for i, z in enumerate((0, .07)): box((1.1 - i * .1, .7, .05), (-1.3, -.9, 1.53 + z), W_, bevel=.01).rotation_euler = (0, 0, .2 * i)
# ---------- コインの塔（100円＝100枚） ----------
box((16, .2, 16), (X1, 5, 8), mat("FFD466", .9), bevel=0)
def coinmesh(m1, m2):
    a = cyl(.72, .078, HIDE, m1, None, .015, v=32); return a.data, a.modifiers[0]
ME = [cyl(.72, .078, HIDE, m, None, 0, v=32).data for m in (GOLD, mat("5DD39E", .3, .2), mat("B8BFD0", .3, .3))]
ME2 = [cyl(.72, .078, HIDE, m, None, 0, v=32).data for m in (RIM, mat("35A873", .3, .2), mat("8A93A8", .3, .3))]
NUM = [47, 37, 16]; TX = [X1 - 1.95, X1, X1 + 1.95]; TW = []; BF = []
for j, n in enumerate(NUM):
    box((1.7, 1.7, .9), (TX[j], 0, .45), (RED, GREEN, NAVY)[j], bevel=.12); BF.append(Face(None, TX[j], -.88, .5, 1.2)); col = []
    for i in range(n):
        o = bpy.data.objects.new("c", (ME if i % 2 else ME2)[j]); sc.collection.objects.link(o); col.append(o)
    TW.append(col)
# ---------- 街 ----------
box((26, .2, 18), (X2, 8, 9), SKY, bevel=0); box((26, 16, .1), (X2, 1, 0), mat("7ED07A", .9), bevel=0)
TOWN = []
def bld(x, y, w, h, c, roof=None, k=1.4):
    r = empty((X2 + x, y, 0)); box((w, 1.4, h), (0, 0, h / 2), c, r, .1)
    if roof: prism([(-w * .62, h), (w * .62, h), (0, h + .95)], 1.6, (0, 0, 0), roof, r, .05)
    f = Face(r, 0, -.72, h * .55, k); TOWN.append((r, f)); return r
a = bld(-1.95, 1.2, 1.9, 2.0, W_, RED); b_ = bld(.2, 2.4, 2.4, 3.6, CREAM, None, 1.7); box((2.6, 1.5, .25), (0, 0, 3.65), BLUE, b_); text("がっこう", .42, (0, -.76, 3.05), NAVY, b_); bld(2.3, 1.4, 1.7, 1.7, mat("FFB36B", .5), BLUE, 1.2)
for x, y, s in ((-3.3, 3, 1.1), (-1.1, 3.6, 1.2), (3.3, 3.2, 1.2), (1.35, .3, .7)):
    e = empty((X2 + x, y, 0)); cyl(.13 * s, 1.2 * s, (0, 0, .6 * s), WOOD, e); [ball(.6 * s, (dx * s, 0, z * s), GREEN, e, seg=20) for dx, z in ((0, 1.9), (-.4, 1.45), (.4, 1.45))]
box((26, 1.9, .06), (X2, -1.3, .04), mat("57B8F5", .15, coat=1), bevel=0)      # 川と橋
BR = empty((X2 - .2, -1.3, 0)); arc = [(1.9 * math.cos(math.pi * i / 16), .25 + 1.05 * math.sin(math.pi * i / 16)) for i in range(17)]
BA = prism(arc + [(x * .82, z * .72) for x, z in arc[::-1]], 1.3, (0, 0, 0), RED, BR, 0); BF2 = Face(BR, 0, -.68, 1.12, .75, cheeks=False)
for o in (BA,):
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.shade_flat()
SL = empty((X2 - 3.0, -.0, 0)); box((.5, .5, 1.3), (0, 0, .65), BLUE, SL)
CF_ = [box((.2, .03, .13), HIDE, (RED, GOLD, BLUE, PNK, GREEN)[i % 5], bevel=0) for i in range(60)]
# ---------- くじの海 ----------
box((90, 90, .2), (X3, 25, -.15), mat("3E4A73", .9), bevel=0)
bm = bmesh.new()
for i in range(-22, 23):
    for j in range(-5, 60):
        if i == 0 and j == 0: continue
        m_ = bmesh.ops.create_cube(bm, size=1); v = m_["verts"]; bmesh.ops.scale(bm, vec=(1.0, .62, .06), verts=v); bmesh.ops.rotate(bm, verts=v, matrix=__import__("mathutils").Matrix.Rotation(random.uniform(-.12, .12), 3, "Z")); bmesh.ops.translate(bm, vec=(i * 1.22, j * .86, .03), verts=v)
me = bpy.data.meshes.new("sea"); bm.to_mesh(me); bm.free(); SEA = bpy.data.objects.new("sea", me); sc.collection.objects.link(SEA); SEA.location = (X3, 0, 0); me.materials.append(mat("C3CBE0", .6))
ONE, OB, OF, OA = tick(GOLD, .5)

area((-4, -10, 12), (0, 0, 3), 5, 1150, (1, .96, .9)); area((6, -11, 6), (0, 0, 3), 5, 620, (.9, .95, 1)); area((0, 2, 14), (0, 0, 3), 5, 300, (1, .95, .85))
RIG = empty()
for o in list(sc.collection.objects):
    if o.type == "LIGHT": o.parent = RIG
s0, d0, s1, d1, s2, d2, s3, d3, s4, d4, s5, d5, s6, d6 = [v for p in zip(S, D) for v in p]
CUT = [s1 - .2, s3 - .15, s4 - .18, s5 - .18, s6 - .18]
HIT = s3 + d3 * .72; BYE = s6 + d6 * .66
FILL = [(s1 + .05, d1 * .8), (s2 + .05, d2 * .45), (s2 + d2 * .6, d2 * .3)]
json.dump(dict(cut=CUT, hit=HIT, bye=BYE, fill=FILL), open(f"{W}/events.json", "w"))
def put(o, on, p): o.location = p if on else HIDE

def update(t):
    n = sum(t >= c for c in CUT); u = t - ([0] + CUT)[n]; X = [0, X1, X2, X1, X3, 0][n]
    e = ease(t, END - .6, .6)
    if n in (0, 5): z = mix((.25 * min(u, 3.5),), (0,), e if n else 0)[0]; tg, ps = (0, 0, 2.35), (0, -13.2 + z, 3.3)
    elif n == 1: q = ease(t, s1, d1 + d2); tg, ps = (X1, 0, 1.9 + .3 * q), (X1, -13.6 - .4 * q, 3.7)
    elif n == 2: q = ease(t, HIT - .1, .35); tg, ps = (X2, 0, 1.9 - .1 * q), (X2, -12.4 - 1.8 * q, 3.4 + .8 * q)
    elif n == 3: q = ease(t, s4 - .1, 1.2); tg, ps = (X1 - 1.3 * q, 0, 2.2 - .1 * q), (X1 - 1.0 * q, -14.0 + 1.0 * q, 3.7)
    else: q = ease(t, s5 + .1, d5 * .85); tg, ps = (X3, 1.0 - 1.0 * q, .6 - 1.3 * q), (X3, -6.5 - 4 * q, 3.6 + 10 * q)
    look(tg, ps); RIG.location.x = X
    # キャスター
    put(CAST, n in (0, 5), (0, .75, .55 + .05 * math.sin(t * 4))); bow = .55 * math.sin(math.pi * cl((t - BYE - .5) / .9)) if n == 5 else 0
    CB.rotation_euler = (bow, .04 * math.sin((t - (END if n == 5 else 0)) * 3), 0); CF.set(t, ph=1); GL.rotation_euler = (0, 0, t * .8)
    pt = ease(t, .15, .25) * (1 - ease(t, s0 + d0 * .9, .3)) if n == 0 else ease(t, s6 + d6 * .3, .3) * (1 - ease(t, BYE, .3)) if n == 5 else 0
    CA[1].rotation_euler = (0, -(2.2 * pt + .15 * math.sin(t * 12) * pt), 0); CA[0].rotation_euler = (0, .25 + .1 * math.sin(t * 5), 0)
    # コインの塔
    for j, (col, (a, d)) in enumerate(zip(TW, FILL)):
        for i, o in enumerate(col):
            q = ease(t, a + d * i / len(col), .18); on = n in (1, 3) and q > 0; dim = 0
            put(o, on, (TX[j] + .035 * math.sin(i * 2.3 + j), .03 * math.cos(i * 1.7), .94 + i * .08 + 5 * (1 - q) + (.05 * abs(math.sin(t * 6 + i * .12)) if n == 3 and j == 0 else 0)))
        BF[j].set(t, n == 3 and j == 2, j)
    # 街
    for i, (r, f) in enumerate(TOWN): r.location.z = hop(t, HIT + .1 + i * .09, .45, .7) + hop(t, HIT + .75 + i * .09, .4, .4); f.set(t, ph=i); r.scale = (1, 1, 1 + .02 * math.sin(t * 5 + i))
    BF2.set(t, ph=2); BR.location.z = hop(t, HIT + .3, .4, .25)
    for i, o in enumerate(CF_):
        v = t - HIT - .02 * (i % 9); g = i * 2.4; put(o, n == 2 and v > 0, (X2 + 3.4 * math.sin(g * 1.7) + .3 * math.sin(v * 5 + i), -3 + 2 * math.cos(g), 6.8 - 2.0 * v + (i % 11) * .42)); o.rotation_euler = (v * 6 + i, i, v * 4)
    # 1枚だけの金のくじ
    put(ONE, n == 4, (X3, 0, .02 + .1 * abs(math.sin(t * 5)))); OF.set(t); ONE.rotation_euler = (-.6 * ease(t, s5 + .1, d5 * .85) if n == 4 else 0, 0, 0); ONE.scale = (.5 + .5 * ease(t, s5 + .3, d5 * .7),) * 3
    for q, a in zip((-1, 1), OA): a.rotation_euler = (0, -q * (2.3 + .3 * math.sin(t * 10)), 0)
run(update, dict(c0=lambda: (TX[0], 0, 4.85), c1=lambda: (TX[1], 0, 4.05), c2=lambda: (TX[2], 0, 2.4), one=lambda: (X3, 0, 3.2)))
