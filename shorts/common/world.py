"""05以降の共通部品：カット割り、場所ごとの光、人、コイン、傘など。使い方は 05_fountain/scene.py"""
from kit import *
EN = os.path.basename(os.path.normpath(W)) == "en"     # 作業フォルダの名前が en なら海外版
at = lambda i, k: S[i] + D[i] * k
V3 = Vector
def torus(R, r, loc, m, parent=None, rot=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_torus_add(location=loc, rotation=rot, major_radius=R, minor_radius=r, major_segments=40, minor_segments=12); o = bpy.context.object; o.scale = scale; return fin(o, m, parent)
def cone(r1, r2, h, loc, m, parent=None, bevel=.03, rot=(0, 0, 0), v=40):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, location=loc, vertices=v, rotation=rot); return fin(bpy.context.object, m, parent, bevel)
GOLD, GOLD2 = mat("FFC21A", .28, coat=.6, emit=.12), mat("FFDE59", .3, coat=.5, emit=.15)
PAPER, DARK, WOOD, SKIN = mat("FFFFFF", .5), mat("3A2230", .6), mat("B9713F", .5, coat=.2), mat("FFCF9E", .5)
def shut(f):
    for e in f.eyes: e.scale = (1.25, .5, .2)
def wide(f):
    for e in f.eyes: e.scale = (1.25, .5, 1.5)
def coin(r_=.5, parent=None, face=True):
    r = empty(parent=parent); q = (math.pi / 2, 0, 0); cyl(r_, .17, (0, 0, 0), GOLD, r, .05, q); cyl(r_ * .8, .2, (0, 0, 0), GOLD2, r, .02, q)
    return (r, Face(r, 0, -.12, .06, r_ * 1.75)) if face else r
def join(objs):
    """親なしの部品を1つにまとめる（たくさん並べる物用）"""
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); bpy.ops.object.transform_apply(); return bpy.context.object
def dup(o, parent=None):
    n = o.copy(); sc.collection.objects.link(n); n.parent = parent; return n
_sc = []
def scoin(parent=None):
    if not _sc: _sc.append(join([cyl(.24, .1, (0, 0, 0), GOLD, None, .025, v=24), cyl(.17, .115, (0, 0, 0), GOLD2, None, .01, v=24)])); _sc[0].location = HIDE
    return dup(_sc[0], parent)
def person(shirt, hair="5B3A29", parent=None, skin="FFCF9E"):
    r = empty(parent=parent); s = mat(skin, .5); ball(.42, (0, 0, .5), mat(shirt, .5), r, (1, .85, 1.15), 32); ball(.42, (0, 0, 1.2), s, r, seg=32)
    ball(.45, (0, .07, 1.3), mat(hair, .6), r, (1, .97, .92), 32)
    for q in (-1, 1): ball(.14, (q * .19, -.05, .09), mat("22304F", .5), r, (1, 1.4, .7)); ball(.13, (q * .43, -.12, .62), s, r)
    return r, Face(r, 0, -.385, 1.18, .95)
def house(parent, wall, awn, sign, y=0, w=3.7, sz=.56):
    r = empty((0, y, 0), parent); box((w, 2.2, 3.0), (0, 0, 1.5), mat(wall, .5), r, .12); box((1.15, .1, 1.05), (0, -1.09, .52), DARK, r, .04)
    for q in (-1, 1): box((.14, .2, 1.15), (q * .62, -1.12, .57), WOOD, r, .03)
    box((1.4, .2, .14), (0, -1.12, 1.14), WOOD, r, .03)
    for i in range(7): box((w * .152, 1.0, .13), ((i - 3) * w * .152, -1.35, 2.86), mat(awn, .4, coat=.4) if i % 2 == 0 else PAPER, r, .05).rotation_euler = (.42, 0, 0)
    if sign: box((2.6, .3, .74), (0, -.6, 3.47), mat("3F9BFF", .4, coat=.3), r, .1); text(sign, sz, (0, -.78, 3.47), PAPER, r)
    return r, Face(r, 0, -1.16, 1.9, 1.75)
def calendar(parent):
    r = empty(parent=parent); box((1.7, .12, 1.6), (0, .02, .82), PAPER, r, .05); box((1.72, .16, .4), (0, 0, 1.46), mat("FF4F6D", .4, coat=.4), r, .05)
    p = empty((0, -.1, 1.28), r); box((1.6, .02, 1.15), (0, 0, -.58), PAPER, p, .005); return r, p
def room(x, floor, wall, wy=12, disc=None, emit=0):
    r = empty((x, 0, 0)); box((60, 60, .3), (0, 8, -.15), mat(floor, .8), r, 0); box((60, .3, 40), (0, wy, 10), mat(wall, .8, emit=emit), r, 0)
    if disc: cyl(4.6, .08, (0, 1.0, .02), mat(disc, .8), r, .02)
    return r
def arc(a, b, k, h): return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k + h * 4 * k * (1 - k))
def wob(t, a, f=20, d=7): return math.exp(-(t - a) * d) * math.sin((t - a) * f) if t > a else 0
def stage(shots, looks, body, anchors):
    """shots=[(開始, 終了, 場所x, (注視, 位置), (注視, 位置))]  looks={場所x: (空の色, 強さ, 主光, 色, 補助光, 色)}"""
    L = []
    for a in (((-4, -5, 8), (0, 0, 0), 4), ((5, -3, 7), (0, 1, 0), 4)): area(*a, 100, (1, 1, 1)); L.append((sc.collection.objects[-1], a[0]))
    tr = lambda x, c: tuple((p[0] + x, p[1], p[2]) for p in c)
    def update(t):
        i, s = next(((i, s) for i, s in enumerate(shots) if s[0] <= t < s[1]), (len(shots) - 1, shots[-1])); x = s[2]; k = ease(t, s[0], s[1] - s[0])
        a, b = tr(x, s[3]), tr(x, s[4]); look(mix(a[0], b[0], k), mix(a[1], b[1], k)); g = looks[x]
        bg.inputs[0].default_value = (*g[0], 1); bg.inputs[1].default_value = g[1]
        for (o, p), e, c in zip(L, (g[2], g[4]), (g[3], g[5])): o.location = (p[0] + x, p[1], p[2]); o.data.energy = e; o.data.color = c
        body(t, i, x)
    run(update, anchors)
DAY = ((.8, .88, 1), .6, 760, (1, .95, .88), 400, (.88, .94, 1))
