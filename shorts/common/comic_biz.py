"""漫画ショートの部品その5（36〜38で使用）：シルクハットの社長、電球くん、表彰台、フキダシ用の煙"""
from comic_fun import *
def boss(i, c="2B2F4A", hat="1C1A28", tache=True, tie="E0263C"):
    """シルクハットと背広の社長"""
    p = Emo(i); ball(.515, (0, .01, .62), M(c), p.b, (1, .86, 1.1), 32); box((.3, .1, .5), (0, -.41, .78), M("FFFFFF"), p.b, .04); box((.12, .12, .42), (0, -.44, .74), M(tie), p.b, .03)
    cyl(.44, .62, (0, .05, 2.2), M(hat), p.b, .05); cyl(.7, .08, (0, .05, 1.9), M(hat), p.b, .02); cyl(.455, .13, (0, .05, 2.02), M(tie), p.b, 0)
    if tache: [ball(.14, (q * .14, -.52, 1.27), M("3A2A22"), p.b, (1.4, .5, .5), 14) for q in (-1, 1)]
    return p
def lathe(pts, m, parent=None, n=56):
    """(半径, 高さ) の線をぐるっと回した、なめらかな形"""
    vs = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in pts for i in range(n)]
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pts) - 1) for i in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); return fin(o, m, parent)
def noshadow(*a):
    for o in a: o.visible_shadow = False
class Bulb:
    """電球くん。lit=光っている"""
    def __init__(s):
        s.o = empty(); s.g = []
        pr = [(math.sin(a), 2.3 - math.cos(a)) for a in (math.pi * (.27 + .73 * i / 26) for i in range(27))]; pr = [(.5, 1.12), (.53, 1.25), (.6, 1.4)] + pr
        for c in ("FFE55C", "C3C8D6"): g = lathe(pr, M(c), s.o); noshadow(g); s.g.append([g])
        [cyl(.52 - .03 * j, .17, (0, 0, 1.12 - .19 * j), M("8E99AB" if j % 2 else "D5DBE6"), s.o, .04) for j in range(4)]; cyl(.25, .16, (0, 0, .4), M("2A2438"), s.o, .04)
        s.f = Face(s.o, 0, -.95, 2.25, 1.75); noshadow(*s.f.eyes, *s.f.m); s.h = [ball(.2, (q * 1.2, -.2, 1.5), M("FFFFFF"), s.o) for q in (-1, 1)]; s.ft = [ball(.2, (q * .32, -.1, .16), M("2A2438"), s.o, (1, 1.4, .75)) for q in (-1, 1)]
        s.r = empty((0, .4, 2.3), s.o)
        for i in range(12): a = math.pi * i / 6; e = box((.13, .1, .5 if i % 2 else .8), (1.62 * math.sin(a), 0, 1.62 * math.cos(a)), M("FF9A1F"), s.r, .03); e.rotation_euler = (0, a, 0)
    def put(s, loc, t, k=1, lit=True, sad=False, sq=0, rot=0, up=0, ray=1, hands=None):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
        for j, g in enumerate(s.g):
            for o in g: o.hide_render = (j == 0) != lit
        s.r.scale = (max(.001, ray * (1 + .07 * math.sin(t * 14))) if lit else .001,) * 3; s.r.rotation_euler = (0, t * .9, 0)
        for q, h in zip((-1, 1), s.h): h.location = (q * (1.15 + .1 * up), -.3, 1.45 + 1.1 * up + .12 * up * math.sin(t * 20 + q))
        if hands:
            for h, p in zip(s.h, hands): h.location = p
        return s
class Smoke:
    """ぽわっと広がって消える煙"""
    def __init__(s, c="FFFFFF", n=8): s.b = [ball(.4, HIDE, M(c), seg=16) for _ in range(n)]
    def off(s):
        for b in s.b: b.location = HIDE
    def put(s, c, t, t0, r=2.0, d=.55):
        u = (t - t0) / d
        if not 0 < u < 1: return s.off()
        for i, b in enumerate(s.b): a = 2 * math.pi * i / len(s.b); q = 1 - (1 - u) ** 3; b.location = (c[0] + r * q * math.cos(a), c[1], c[2] + r * .7 * q * math.sin(a)); b.scale = (vis(1.3 * math.sin(math.pi * u ** .6)),) * 3
def podium(x, y=0, z=0, c="FFD23F", w=2.8, h=1.1):
    e = empty((x, y, z)); box((w, 1.9, h), (0, 0, h / 2), M(c), e, .08); box((w + .3, 2.1, .22), (0, 0, h), M("FFFFFF"), e, .06); return e
def vis(x): return x if x > .24 else .0001     # 小さすぎる粒は黒い点に見えるので消す
