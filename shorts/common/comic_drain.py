"""漫画ショートの部品その11（140・141で使用）：大渦、空になった湖、掘削やぐら、塩の鉱山、ヘルメット、水しぶき、ティーバッグ"""
from comic_brand import *
import comic_daily
from comic_daily import Paper, Mail, bulb, steam_, puffs
def mesh(vs, fs, mats, idx, parent=None, smooth=True):
    me = bpy.data.meshes.new("g"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("g", me); sc.collection.objects.link(o); o.parent = parent
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set("material_index", idx); me.polygons.foreach_set("use_smooth", [smooth] * len(fs)); return o
def disc(f, r0, r1, nr, na, mats, pick, parent=None):
    """同心円の面。f(r)=高さ、pick(r, 角度)=色の番号"""
    rs = [r0 * (r1 / r0) ** (i / nr) for i in range(nr + 1)]; vs = [(r * math.cos(2 * math.pi * j / na), r * math.sin(2 * math.pi * j / na), f(r)) for r in rs for j in range(na)]; fs, ix = [], []
    for i in range(nr):
        for j in range(na): a, b = i * na + j, i * na + (j + 1) % na; fs.append((a, a + na, b + na, b)); ix.append(pick((rs[i] + rs[i + 1]) / 2, 2 * math.pi * (j + .5) / na))
    return mesh(vs, fs, mats, ix, parent)
class Whirl:
    """上から見る大渦。put(loc, t, dep=深さ)、on(r, 角度)=水面の位置"""
    R_ = 5.2
    def __init__(s):
        s.o = empty(); s.w = empty((0, 0, 0), s.o)
        def pick(r, a): u = (a * 4 / (2 * math.pi) + 2.6 * math.log(r)) % 1; return 2 if u < .13 else 0 if u < .55 else 1
        s.m = disc(lambda r: -math.exp(-r / 1.35), .12, 5.2, 46, 144, [M("2C86DC"), M("55B4F4"), M("FFFFFF")], pick, s.w)
    def put(s, loc, t, dep=3.5, sp=3.2): s.loc, s.dep = loc, dep; s.o.location = loc; s.w.rotation_euler = (0, 0, t * sp); s.w.scale = (1, 1, max(.02, dep))
    def on(s, r, a): return s.loc[0] + r * math.cos(a), s.loc[1] + r * math.sin(a), s.loc[2] - s.dep * math.exp(-r / 1.35)
def shore(x):
    """湖のまわりの岸と木"""
    g = disc(lambda r: .25, 5.0, 16, 6, 96, [M("8FD08A"), M("F2DDA0")], lambda r, a: 1 if r < 6 else 0); g.location = (x, 0, 0)
    for a, k in ((.5, .8), (.95, 1.0), (1.35, .75), (1.8, .95), (2.2, .8), (2.65, .9)): p = Pine(); p.o.location = (x + 7.0 * math.cos(a), 6.6 * math.sin(a), .2); p.o.scale = (k * .75,) * 3
class Basin:
    """水がなくなった湖の底。まん中に黒い穴"""
    def __init__(s):
        s.o = empty(); disc(lambda r: -2.3 * max(0, 1 - (r / 5.2) ** 2), .8, 5.2, 14, 96, [M("B98A5A"), M("A5774A")], lambda r, a: 1 if int(r * 1.6) % 2 else 0, s.o); disc(lambda r: -2.25, .02, .85, 3, 48, [M("1A1420")], lambda r, a: 0, s.o)
        for x, y in ((-2.2, 1.6), (2.6, .6), (-2.7, -1.0), (1.5, -2.2)): line([(x - .3, y, -1.4), (x, y + .1, -1.3), (x + .35, y - .1, -1.4)], .05, M("7A5230"), s.o)
class Rig(Thing):
    """石油を掘るやぐらくん"""
    def __init__(s, c="FF7A1A"):
        m, g = M(c), M("5B6478"); s.base(1.2, m, hz=1.0, r=.19, fx=.5); b = s.b; box((2.2, 1.5, 1.5), (0, 0, 1.0), m, b, .12); s.f = SFace(b, 0, -.79, 1.1, 1.7); H = 6.0; L = lambda q, y, u: (q * (.95 - .68 * u), y * (.6 - .4 * u), 1.7 + (H - 1.7) * u)
        for q in (-1, 1):
            for y in (-1, 1): line([L(q, y, 0), L(q, y, 1)], .09, g, b)
        for i in range(4): u, v = i / 4, (i + 1) / 4; line([L(-1, -1, u), L(1, -1, v)], .05, g, b); line([L(1, -1, u), L(-1, -1, v)], .05, g, b); line([L(-1, -1, v), L(1, -1, v)], .06, g, b)
        box((.9, .7, .35), (0, 0, H + .1), M("FFD23F"), b, .05); ball(.16, (0, 0, H + .45), M("FF3B3B"), b); s.p = cyl(.12, 4.6, (0, 0, 3.8), M("AEB9CC"), b)
class Drill:
    """天井から出てくるドリルの先。put の位置は先端"""
    def __init__(s):
        s.o = empty(); cyl(.3, 8, (0, 0, 5.0), M("8E99AB"), s.o); o = cone(.02, .62, 1.1, (0, 0, .55), M("AEB9CC"), s.o, 28, 0); s.r = empty((0, 0, 0), s.o)
        for j in range(5): line([(r * math.cos(a), r * math.sin(a), z) for r, a, z in ((.06 + .56 * (i / 20), i / 20 * 2.2 + j * 1.257, 1.08 * i / 20) for i in range(21))], .06, M("5B6478"), s.r)
    def put(s, loc, t): s.o.location = loc; s.r.rotation_euler = (0, 0, t * 16)
def helmet(p, c="FFD23F"):
    e = empty((0, .02, 1.74), p.b); dome(.6, .52, (0, 0, 0), M(c), e); cyl(.68, .08, (0, -.05, .02), M(c), e, .02); cyl(.15, .14, (0, -.58, .22), M("FFFFFF"), e, .02, (math.pi / 2, 0, 0)); return p
def saltmine(x):
    """塩の鉱山の部屋（白い壁と柱、平らな天井 z=5.6）"""
    floor(x, "F3F1FA"); box((16, .4, 9), (x, 3.4, 4), M("DCE3F5"), bevel=0); c = box((16, 8, 3.4), (x, .2, 7.3), M("B9C4E2"), bevel=0); c.visible_shadow = False
    for q in (-1, 1): box((1.5, 1.5, 5.8), (x + q * 3.5, 1.6, 2.8), M("FFFFFF"), None, .1)
    for i, (a, b, r) in enumerate(((-2.2, 4.4, .5), (1.9, 3.2, .4), (.2, 4.7, .35), (-1.3, 1.6, .4), (2.5, 1.2, .3))): o = box((r, .1, r), (x + a, 3.18, b), M("FFFFFF"), None, 0); o.rotation_euler = (0, .785, 0)
    for a, k in ((-2.5, .55), (2.6, .65), (1.9, .4)): o = box((k, k, k), (x + a, .9, k / 2), M("FFFFFF"), None, .04); o.rotation_euler = (0, 0, a)
class Splash:
    """水しぶき。go(t, 始まり, 位置, 強さ)"""
    def __init__(s, n=14, c="58C4FF"): s.d = [drop(1.6, c) for _ in range(n)]; s.o = empty()
    def go(s, t, a, p, v=6.5, w=2.6, loop=0, r=.2):
        n = len(s.d)
        for i, o in enumerate(s.d):
            u = t - a - (.03 * (i % 3) if not loop else loop * i / n)
            if loop and u > 0: u %= loop
            q = (i - (n - 1) / 2) / n * 2; z = p[2] + v * (1.05 - .45 * abs(q)) * (.72 + .33 * (i * .618 % 1)) * u - 7.5 * u * u; o.location = (p[0] + q * r + q * w * (.7 + .5 * (i * .381 % 1)) * u, p[1] - .6 * u, z) if u > 0 and z > p[2] - 1.5 else HIDE
def wipe(*a):
    for o in a:
        if isinstance(o, (list, tuple)): wipe(*o)
        elif isinstance(o, Splash): wipe(*o.d)
        else: gone(o)
class TeaBag(Thing):
    """ティーバッグくん。gauze=ガーゼ（網目つき）"""
    def __init__(s, c="FBDCE8", gauze=False, cord=3.2):
        m = M("FFF9E6" if gauze else c); s.base(1.1, m, hz=1.0, r=.17, fx=.45); b = s.b; prism([(-1.0, .1), (1.0, .1), (1.08, 1.9), (.55, 2.65), (-.55, 2.65), (-1.08, 1.9)], .8, (0, 0, 0), m, b, .14); box((1.2, .9, .3), (0, 0, 2.6), M("E0B04A" if gauze else "D77FA0"), b, .05)
        prism([(-.8, .25), (.8, .25), (.84, .8), (.3, .95), (-.2, .78), (-.84, .9)], .12, (0, -.42, 0), M("9A5B2A"), b, .03); [ball(.07, (x, -.5, z), M("5E3416"), b, (1.6, .5, .8), 10) for x, z in ((-.5, .5), (-.1, .42), (.35, .6), (.6, .4))]
        if gauze:
            for i in range(5): box((.05, .02, 1.2), (-.84 + .42 * i, -.395, 1.55), M("EBDDB0"), b, 0)
            for i in range(4): box((1.95, .02, .05), (0, -.395, 1.1 + .34 * i), M("EBDDB0"), b, 0)
        s.f = SFace(b, 0, -.46, 1.6, 1.5); s.c = line([(0, 0, 2.7), (0, 0, 2.7 + cord)], .035, M("1A1420"), b)
        if cord: s.t = empty((0, -.05, 2.7 + cord), b); box((.75, .1, .8), (0, 0, 0), M("3E9B57"), s.t, .05); ball(.2, (0, -.06, 0), M("FFFFFF"), s.t, (1, .3, 1.3), 14)
class Teapot(Thing):
    def __init__(s, c="3A86FF"):
        m = M(c); s.base(1.35, m, hz=.8, r=.17, fx=.5); b = s.b; ball(1.3, (0, 0, 1.25), m, b, (1, .85, .88), 36); cyl(.85, .14, (0, 0, 2.3), M("FFFFFF"), b, .04); cyl(.72, .06, (0, 0, 2.38), M("BFE9FF"), b, 0); torus(.5, .13, (1.5, 0, 1.35), m, b); cone(.26, .15, 1.3, (-1.5, 0, 1.6), m, b, 20).rotation_euler = (0, -.7, 0); s.f = SFace(b, 0, -1.1, 1.3, 1.6)
class Chart:
    """顔つきの地図（湖・鉱山・掘る場所の×印）"""
    def __init__(s, c="F7EDCF"):
        o = s.o = empty(); box((4.6, .12, 3.4), (0, 0, 1.7), M(c), o, .03); ball(.6, (-1.45, -.05, 2.65), M("6CC3F5"), o, (1.15, .06, .75), 28); ball(.5, (1.5, -.05, 2.75), M("BFE3A8"), o, (1.2, .06, .7), 28)
        for i in range(5): box((.26, .05, .09), (-1.55 + .52 * i, -.08, .72 - .09 * (i % 2)), M("E86A5A"), o, 0)
        for a in (.785, -.785): box((.75, .08, .17), (1.35, -.1, .62), M("E0262F"), o, .02).rotation_euler = (0, a, 0)
        s.f = SFace(o, 0, -.16, 1.75, 2.3)
    def put(s, loc, k=1, rot=0): s.o.location = loc; s.o.scale = (max(.001, k),) * 3; s.o.rotation_euler = (0, rot, 0)
def tilt(o, a=-.8): o.o.rotation_euler.x = a
