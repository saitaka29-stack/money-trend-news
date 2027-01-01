"""漫画ショートの部品その7（49〜51で使用）：ドラム缶、街のビル、船、クレーン、ヤシ、腕時計、空のショーケース、蛇口、バッグ、群衆"""
from comic_shop import *
INKW = "F4F0FA"
def torus(R_, r, loc, m, parent=None, rot=(math.pi / 2, 0, 0), sc_=(1, 1, 1)):
    vs = [((R_ + r * math.cos(b)) * math.cos(a), (R_ + r * math.cos(b)) * math.sin(a), r * math.sin(b)) for a in [math.pi * i / 24 for i in range(48)] for b in [math.pi * j / 6 for j in range(12)]]
    fs = [(12 * i + j, 12 * ((i + 1) % 48) + j, 12 * ((i + 1) % 48) + (j + 1) % 12, 12 * i + (j + 1) % 12) for i in range(48) for j in range(12)]
    me = bpy.data.meshes.new("t"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("t", me); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; fin(o, m, parent); o.scale = sc_; return o
class Barrel(Thing):
    def __init__(s, c="E0483C", label="石油"):
        m = M(c); d = M("7A1F2B"); s.base(.95, m, hz=.95, r=.18, fx=.4); b = s.b; cyl(.88, 2.2, (0, 0, 1.2), m, b, .06); [cyl(.94, .13, (0, 0, z), d, b, .04) for z in (.16, .86, 2.24)]; cyl(.2, .1, (.4, -.2, 2.36), M("FFD23F"), b)
        s.f = SFace(b, 0, -.92, 1.6, 1.6); text(label, .5, (0, -.93, .5), M("FFFFFF"), b)
class Tower:
    """顔つきのビル。top: 0=とがった塔 1=丸屋根 2=段々"""
    def __init__(s, w=1.3, h=4, c="FFC93C", win="FFF3B8", top=0, k=1.4, face=True):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); m = M(c); box((w, w * .9, h), (0, 0, h / 2), m, b, .06); y = -w * .45 - .02; n = max(2, int(w / .42))
        for j in range(int((h - 1.9) / .55) if face else int(h / .55)):
            [box((.2, .05, .3), ((i - (n - 1) / 2) * w / (n + .3), y, .4 + j * .55), M(win), b, 0) for i in range(n)]
        if top == 0: box((w * .7, w * .6, .7), (0, 0, h + .3), m, b, .05); cone(w * .28, .02, 1.5, (0, 0, h + 1.35), m, b, 20, 0)
        elif top == 1: ball(w * .5, (0, 0, h), m, b, (1, .9, 1)); cyl(.04, .8, (0, 0, h + w * .5 + .2), M("FF5A5F"), b, 0)
        else: box((w * .7, w * .6, .5), (0, 0, h + .2), m, b, .05); box((w * .4, w * .4, .5), (0, 0, h + .6), m, b, .05)
        s.f = SFace(b, 0, y - .03, h - .85, k) if face else None
    def put(s, loc, t, mode="", k=1, g=1, sq=0, rot=0, ph=0):
        s.o.location = loc if g > .02 else HIDE; s.o.scale = (k * (1 + sq * .4), k, k * max(.02, g) * (1 - sq)); s.o.rotation_euler = (0, rot, 0)
        if s.f: s.f.set(t, mode, ph)
class Ship:
    def __init__(s, c="3A5BD9"):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); prism([(-2.1, 0), (1.9, 0), (2.7, 1.35), (-2.4, 1.35)], 1.5, (0, 0, 0), M(c), b, .1); box((5.0, 1.56, .16), (.1, 0, 1.3), M("FFFFFF"), b, .03); box((.8, 1.2, 1.7), (-1.7, 0, 2.1), M("FFFFFF"), b, .06); box((.5, .06, .3), (-1.7, -.63, 2.5), M("6CC3F5"), b, 0)
        for i in range(6): box((.98, 1.2, .6), (-.6 + 1.05 * (i % 3), 0, 1.7 + .62 * (i // 3)), M(("FF5A5F", "FFD23F", "2EC4B6", "FF8A3D", "8338EC", "FF7BAC")[i]), b, .03)
        s.f = SFace(b, .3, -.78, .75, 1.7, M(INKW))
    def put(s, loc, t, mode="", k=1): s.o.location = (loc[0], loc[1], loc[2] + .08 * math.sin(t * 4)); s.o.scale = (k,) * 3; s.o.rotation_euler = (0, .04 * math.sin(t * 3), 0); s.f.set(t, mode)
class Crane:
    """港のクレーン。hook(z) で荷物の高さ"""
    def __init__(s, c="FF7A1A"):
        s.o = empty(); m = M(c); [box((.24, .24, 4.6), (q * .85, y, 2.3), m, s.o, .04) for q in (-1, 1) for y in (-.5, .5)]; box((2.2, 1.4, .8), (0, 0, 4.6), m, s.o, .1); box((5.6, .4, .3), (-1.2, 0, 5.15), m, s.o, .05); line([(1.0, 0, 6.2), (-3.8, 0, 5.3)], .05, M("2A2438"), s.o); box((.3, .3, 1.2), (1.0, 0, 5.7), m, s.o, .04)
        s.f = SFace(s.o, 0, -.74, 4.65, 1.5); s.c = empty((-3, 0, 3), s.o); box((1.1, .8, .65), (0, 0, 0), M("2EC4B6"), s.c, .04); s.w = box((.05, .05, 1), (0, 0, .8), M("2A2438"), s.c, 0)
    def put(s, loc, t, mode="", k=1, z=3, g=1): s.o.location = loc if g > .02 else HIDE; s.o.scale = (k, k, k * max(.02, g)); s.f.set(t, mode); s.c.location = (-3, 0, z); L = 5.0 - z - .3; s.w.scale = (1, 1, L); s.w.location = (0, 0, .3 + L / 2)
def palm(x, y=.8, k=1):
    e = empty((x, y, 0)); e.scale = (k,) * 3; line([(.25 * math.sin(i * .35), 0, i * .42) for i in range(8)], .14, M("A8703C"), e); g = M("35A65A")
    for i in range(7):
        q = i * 2 * math.pi / 7; l = ball(.5, (.16 + .7 * math.cos(q), .7 * math.sin(q), 2.95 - .1 * (i % 2)), g, e, (1.55, .42, .16), 16); l.rotation_euler = (0, .45, q)
    return e
class Watch(Thing):
    """架空の腕時計（特定のブランドに似せない）"""
    def __init__(s, dial="1E8E8A", c="D5DCE8", strap="7A4A2A", small=False):
        m = M(c); st = M(strap); s.base(1.12, m, hz=1.25, r=.17, fx=.4); b = s.b
        for q in (-1, 1): box((1.0, .3, 1.0), (0, .05, 1.5 + q * 1.35), st, b, .1); box((.7, .34, .08), (0, .05, 1.5 + q * 1.62), M("FFE3B0"), b, .01)
        cyl(1.12, .55, (0, 0, 1.5), m, b, .1, (math.pi / 2, 0, 0)); cyl(.93, .6, (0, -.02, 1.5), M(dial), b, .02, (math.pi / 2, 0, 0)); cyl(.13, .22, (1.2, 0, 1.75), m, b, .03, (0, math.pi / 2, 0), 16)
        for i in range(0 if small else 12): a = i * math.pi / 6; o = box((.07, .06, .17), (.8 * math.sin(a), -.33, 1.5 + .8 * math.cos(a)), M("FFFFFF"), b, 0); o.rotation_euler = (0, a, 0)
        s.f = SFace(b, 0, -.36, 1.55, 1.6, M(INKW))
class Case_:
    """ガラスのショーケース。中は台だけ"""
    def __init__(s, c="3B2A4A"):
        s.o = empty(); m = M(c); box((5.2, 1.7, 1.5), (0, 0, .75), m, s.o, .1); box((5.3, 1.8, .12), (0, 0, 1.52), M("FFD23F"), s.o, .02); [box((.1, .1, 1.7), (q * 2.55, y, 2.4), M("FFD23F"), s.o, 0) for q in (-1, 1) for y in (-.8, .8)]; box((5.3, 1.8, .12), (0, 0, 3.25), M("FFD23F"), s.o, .02); box((5.0, .06, 1.7), (0, .8, 2.4), M("E8F6FF"), s.o, 0)
        s.cu = [cyl(.42, .5, (x, 0, 1.8), M("C23B4B"), s.o, .1) for x in (-1.6, 0, 1.6)]; s.f = SFace(s.o, 0, -.89, .8, 1.9, M(INKW))
    def put(s, loc, t, mode="", k=1, sq=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .3), k, k * (1 - sq)); s.f.set(t, mode)
class Tap:
    """蛇口。口は (0,-.2,0) の高さ z=0"""
    def __init__(s, c="AEB9CC"):
        s.o = empty(); m = M(c); box((2.6, 1.0, .95), (.9, 0, 1.35), m, s.o, .3); box((.85, .9, 1.3), (0, 0, .75), m, s.o, .2); cyl(.5, .25, (0, 0, .1), M("8E99AB"), s.o, .04); cyl(.14, .8, (.9, 0, 2.1), M("8E99AB"), s.o); s.h = empty((.9, 0, 2.55), s.o); box((1.9, .3, .3), (0, 0, 0), M("FF3B3B"), s.h, .12); s.f = SFace(s.o, 1.0, -.53, 1.4, 1.5)
    def put(s, loc, t, mode="grin", k=1, a=0): s.o.location = loc; s.o.scale = (k,) * 3; s.h.rotation_euler = (0, 0, a); s.f.set(t, mode)
class Bag(Thing):
    """ハンドバッグ。fancy=飾りつき（s.d が外せる飾り）"""
    def __init__(s, c="D8324A", dk="8E1F33", fancy=True):
        m, k, g = M(c), M(dk), M("FFD23F"); s.base(1.2, m, hz=.85, r=.18, fx=.45); b = s.b; prism([(-1.2, 0), (1.2, 0), (.98, 1.75), (-.98, 1.75)], .9, (0, 0, .1), m, b, .14); torus(.55, .09, (0, 0, 1.9), k, b, sc_=(1, 1.25, 1)); s.f = SFace(b, 0, -.5, .98, 1.55); s.d = []
        if fancy:
            for x in (-.95, .95):
                e = empty((x, -.5, .35), b); ball(.13, (0, 0, 0), g, e, seg=14); s.d.append(e)
            e = empty((0, -.52, 1.62), b); box((1.9, .12, .3), (0, 0, 0), k, e, .04); box((.42, .14, .36), (0, -.04, 0), g, e, .04); s.d.append(e)
            e = empty((.85, -.6, 1.45), b); line([(0, 0, 0), (.08, 0, -.4)], .03, g, e); ball(.2, (.08, 0, -.55), M("FF7BAC"), e, seg=16); s.d.append(e)
        s.p0 = [tuple(e.location) for e in s.d]
    def strip(s, t, ts):
        for i, (e, p) in enumerate(zip(s.d, s.p0)):
            u = t - ts[i % len(ts)]
            if u < 0: e.location = p; e.rotation_euler = (0, 0, 0)
            else: v = (-1 if p[0] < 0 else 1) * (2 + .6 * i); e.location = (p[0] + v * u, p[1] - 1.5 * u, p[2] + 6 * u - 9 * u * u); e.rotation_euler = (u * 7, u * 9, 0)
def joined(parts):
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(); o.location = HIDE; return o.data
def small(i):
    c, h = M(CL[i % 6]), M(HR[i % 6]); p = [ball(.36, (0, 0, .5), c, None, (1, .85, 1.1), 16), ball(.37, (0, 0, 1.08), M(SKIN[i % 5]), seg=16), ball(.38, (0, .15, 1.2), h, None, (1, 1, .85), 16)]
    return joined(p + [ball(.065, (q * .15, -.35, 1.08), EYE, seg=8) for q in (-1, 1)] + [ball(.1, (q * .42, -.05, 1.35), M(SKIN[i % 5]), seg=8) for q in (-1, 1)])
class Crowd:
    def __init__(s, n):
        me = [small(i) for i in range(6)]; s.i = []
        for j in range(n): o = bpy.data.objects.new("i", me[j * 5 % 6]); sc.collection.objects.link(o); o.location = HIDE; s.i.append(o)
    def put(s, pos, t, k=1, h=.25, sp=7):
        for j, o in enumerate(s.i):
            if j < len(pos): x, y = pos[j]; o.location = (x, y, h * abs(math.sin(t * sp + j * 1.7))); o.scale = (k,) * 3
            else: o.location = HIDE
def flow(t, x0, items, t0, y=-.35, z=.86, sp=2.3, rate=1.5, k=.6, show=None):
    """ベルトの上を1つずつ進む。返り値=機械の下がり具合。show(i, x) で右半分だけ見せるなど"""
    u = max(0, t - t0) * rate; n = int(u); f = u - n; mv = (n + ease(f, .4, .6)) * sp; L = len(items) * sp
    for i, p in enumerate(items):
        x = (i * sp + mv + L / 2) % L - L / 2; p.put((x0 + x, y, z if show is None or show(x) else -60), t, "", k, ph=i, bob=0)
    return math.sin(math.pi * cl(f / .4))
def zoom(t, a, b, d0, d1): return d0 + (d1 - d0) * ease(t, a, b - a)
