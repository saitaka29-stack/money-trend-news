"""漫画版で使い回す追加キャラ：馬、観客、星、硬貨の山（toon.py の部品で作る）"""
from toon import *
def mouth_down(mug, dy, dz):
    """表情の口だけを鼻先へずらす（馬・ブタのように鼻が出たキャラ用）"""
    bpy.context.view_layer.update()
    for g in mug.g.values():
        for o in g.children:
            b = [o.matrix_basis @ Vector(c) for c in o.bound_box]; x = sum(c[0] for c in b) / 8; z = sum(c[2] for c in b) / 8
            if abs(x) < .05 and z < -.08: o.location = o.location + Vector((0, dy, dz))
class Horse:
    """2.3頭身の馬。-y向き、足元が原点、高さ約2.2"""
    def __init__(s, col, mane=BLK, acc=None, jockey=None, nose=WHT):
        s.r = empty(); s.b = empty((0, 0, 0), s.r); ball(.5, (0, .42, .98), col, s.b, (.88, 1.35, .85), 28)
        o = cyl(.25, .7, (0, -.16, 1.3), col, s.b, 0, (.5, 0, 0), 24)
        s.h = empty((0, -.42, 1.45), s.b); ball(.47, (0, 0, .2), col, s.h, (.95, .9, 1), 32); ball(.33, (0, -.3, -.02), nose, s.h, (1.12, .75, .8), 28)
        with thin(0): [ball(.035, (q * .12, -.535, .07), BLK, s.h, (1, .4, 1.2), 10) for q in (-1, 1)]
        s.f = Mug(s.h, -.44, .33, 1.05); mouth_down(s.f, -.13, -.19)
        for q in (-1, 1):
            o = prism([(-.1, 0), (.1, 0), (0, .34)], .1, (q * .26, .03, .6), col, s.h, .02); o.rotation_euler[1] = q * .25
        for x, z, k in ((0, .7, .2), (-.13, .62, .15), (.14, .62, .15)): ball(k, (x, -.2, z), mane, s.h, (1, .9, .9), 16)
        for y, z, k in ((.22, .58, .2), (.36, .3, .2), (.44, .02, .19)): ball(k, (0, y, z), mane, s.h, (.7, 1, 1.1), 16)
        s.t = empty((0, 1.05, 1.15), s.b); ball(.17, (0, .12, -.22), mane, s.t, (.8, .9, 2), 16)
        if acc:
            cyl(.475, .1, (0, 0, .47), acc, s.h, .01, v=32); prism([(0, 0), (.2, .13), (.2, -.13)], .07, (.36, -.18, .58), acc, s.h, .02); prism([(0, 0), (-.2, -.13), (-.2, .13)], .07, (.36, -.18, .58), acc, s.h, .02)
            ball(.52, (0, .42, 1.0), acc, s.b, (.9, .62, .87), 28)
        s.j = None
        if jockey: s.j = Guy(jockey, "cap", extra=jockey); s.j.r.parent = s.b; s.j.r.location = (0, .38, 1.22); s.j.r.scale = (.7,) * 3
        s.l = [Limb(s.r, .1, col, BLK, .13) for _ in range(4)]; s.pose()
    def pose(s, run=None, face="calm", dz=0, nod=0, tilt=0, lift=0):
        s.f.set(face); s.b.location[2] = dz; s.b.rotation_euler = (0, tilt, 0); s.h.rotation_euler = (nod, 0, 0)
        s.t.rotation_euler = (.35 * math.sin((run or 0) * 1.0) + (.6 if run is not None else 0), 0, 0)
        for i, l in enumerate(s.l):
            q, f = (-1, 1)[i % 2], i < 2; y = -.05 if f else .85; p = None if run is None else run + (0 if f else 2.4) + (i % 2) * .7
            a = (q * .24, y, .75 + dz); b = (q * .25, y, .12) if p is None else (q * .25, y - .42 * math.sin(p), .16 + .26 * max(0, math.cos(p)))
            if lift and f: b = (q * .25, y - .3, .12 + lift)
            l.set(a, b)
class Fan:
    """軽い観客。両手を上げて応援する"""
    def __init__(s, coat, hair=BLK, i=0):
        s.r = empty(); s.b = empty((0, 0, 0), s.r)
        ball(.42, (0, 0, 1.1), SKIN, s.b, seg=20); ball(.45, (0, .1, 1.2), hair, s.b, (1, .9, .9), 20)
        bpy.ops.mesh.primitive_cone_add(radius1=.36, radius2=.2, depth=.8, location=(0, 0, .4), vertices=20); fin(bpy.context.object, coat, s.b, .02)
        for q in (-1, 1): o = cyl(.075, .6, (q * .42, 0, .98), coat, s.b, 0, (0, q * .55, 0), 10); ball(.11, (q * .58, 0, 1.27), SKIN, s.b, seg=10)
        with thin(0):
            for q in (-1, 1): arc(q * .16, -.42, 1.1, .065, .07, .1, 3.04, .02, s.b, n=6)
            prism([(.1 * math.cos(math.pi * (1 + i / 8)), .13 * math.sin(math.pi * (1 + i / 8))) for i in range(9)], .02, (0, -.415, 1.0), BLK, s.b, 0)
def star(r, m, parent=None, loc=(0, 0, 0), d=.12):
    return prism([((r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5), (r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5)) for i in range(10)][::-1], d, loc, m, parent, .02)
def disc(m, dark, r=.3, sym="$"):
    g = empty(); cyl(r, .09, (0, 0, 0), m, g, .015, (math.pi / 2, 0, 0), 24)
    with thin(0): arc(0, -.048, 0, r * .8, r * .8, 0, 2 * math.pi, .012, g, dark, 20); text(sym, r * 1.1, (0, -.055, 0), dark, g)
    return g
