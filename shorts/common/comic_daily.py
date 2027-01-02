"""漫画ショートの部品その8（54〜56で使用）：チャックの持ち手とチャック、文字ブロック、リベット、ジーンズ、ポケット、特許の紙、封筒、電球、ピザ、小さなイス、たわむフタ"""
from comic_world import *
DN, DK_, ST_ = "3E6DB5", "2C4F8C", "FFB13D"
def rrect(w, h, r=.3, n=6):
    """角の丸い四角の点（xz平面、中心が原点）"""
    p = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for i in range(n + 1): a = math.radians(a0 + 90 * i / n); p.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    return p[::-1]
class Tab(Thing):
    """チャックの持ち手。本物のロゴには似せず、丸い文字で書く"""
    def __init__(s, txt="YKK", c="FFC93C"):
        m = M(c); s.base(1.0, m, hz=1.1, r=.19, fx=.4); b = s.b; prism(rrect(2.0, 2.7, .5), .5, (0, 0, 1.45), m, b, .1); prism(rrect(1.3, .95, .35), .75, (0, 0, 3.0), M("E0A21E"), b, .1); torus(.3, .1, (0, -.05, 2.72), M("8E99AB"), b)
        s.f = SFace(b, 0, -.29, 1.95, 1.5); text(txt, .8, (0, -.29, .78), M("1A1420"), b)
class Zipper:
    """縦のチャック。zs=持ち手の高さ、gap=上の開き具合。下は閉じ、上はV字に開く"""
    def __init__(s, n=26, h=.42, w=7, c=DN):
        s.n, s.h, s.L = n, h, []; 
        for i in range(n):
            for q in (-1, 1):
                e = empty(); box((w, .2, h), (q * (w / 2 + .22), .1, 0), M(c), e, 0); box((.12, .24, h), (q * .55, .06, 0), M(ST_), e, 0); box((.42, .3, h * .5), (q * .14, -.12, q * h * .24), M("FFD86B"), e, .04); [o.data.shade_flat() for o in e.children]; s.L.append((i, q, e))
    def put(s, x, y, zs, gap=.5, k=1, z0=-3.5):
        for i, q, e in s.L:
            z = i * s.h * k; u = max(0, z + z0 - zs); e.location = (x + q * min(gap * u, 9), y, z + z0); e.scale = (k,) * 3
    def off(s):
        for _, _, e in s.L: e.location = HIDE
class Block(Thing):
    def __init__(s, ch, c):
        m = M(c); s.base(.95, m, hz=.9, r=.18, fx=.4); box((1.8, 1.1, 2.7), (0, 0, 1.4), m, s.b, .22); s.f = SFace(s.b, 0, -.58, 2.2, 1.4); text(ch, 1.45, (0, -.58, .98), M("FFFFFF"), s.b)
class Rivet(Thing):
    def __init__(s, c="E08A4A"):
        m = M(c); s.base(1.15, m, hz=.95, r=.19, fx=.42); b = s.b; cyl(1.15, .35, (0, 0, 1.3), m, b, .1, (math.pi / 2, 0, 0)); cyl(.95, .5, (0, -.03, 1.3), M("F5B27A"), b, .1, (math.pi / 2, 0, 0)); s.f = SFace(b, 0, -.33, 1.38, 1.6); ball(.1, (-.55, -.27, 1.85), M("FFFFFF"), b, (1.5, .3, .8), 14)
class Jeans(Thing):
    """顔つきのジーンズ。torn=破れて当て布つき"""
    def __init__(s, c=DN, torn=False, rivets=True):
        m = M(c); s.base(1.0, m, hz=1.9, r=.17, fx=.62); b = s.b; prism([(-1.1, .1), (-.22, .1), (-.02, 1.5), (.02, 1.5), (.22, .1), (1.1, .1), (.95, 2.9), (-.95, 2.9)], .8, (0, 0, 0), m, b, .08); box((2.02, .9, .32), (0, 0, 2.85), M(DK_), b, .05); s.f = SFace(b, 0, -.44, 2.08, 1.35)
        for q in (-1, 1):
            line([(q * .42, -.44, 2.68), (q * .5, -.44, 2.5), (q * .88, -.44, 2.42)], .025, M(ST_), b); line([(q * .95, -.43, .25), (q * .85, -.43, 1.5)], .02, M(ST_), b)
            if rivets: [cyl(.075, .1, (q * x, -.45, z), M("E08A4A"), b, 0, (math.pi / 2, 0, 0), 16) for x, z in ((.38, 2.66), (.9, 2.36))]
        if torn:
            box((.55, .1, .5), (.62, -.44, .8), M("FFB13D"), b, .02).rotation_euler = (0, .2, 0); prism([(-.9, 1.25), (-.35, 1.35), (-.6, 1.05)], .06, (0, -.43, 0), M("FFD2A6"), b, 0)
class Pocket:
    """大きなポケット。rip=0〜1 で右上がはがれる。r=リベットの出具合"""
    def __init__(s):
        o = s.o = empty(); box((16, .3, 14), (0, .4, 3), M(DN), o, 0); s.p = empty((0, 0, 0), o); pts = [(-1.9, 4.9), (-1.9, 1.7), (0, .7), (1.9, 1.7), (1.9, 4.9)]; prism(pts, .3, (0, 0, 0), M("5585D0"), s.p, .05)
        q = [(-1.7, 4.6), (-1.7, 1.83), (0, .95), (1.7, 1.83), (1.7, 4.6)]; [line([tuple((a + (b - a) * u for a, b in zip((x0, z0), (x1, z1)))) and (x0 + (x1 - x0) * u, -.18, z0 + (z1 - z0) * u) for u in (v + .15, v + .8)], .04, M(ST_), s.p) for (x0, z0), (x1, z1) in zip(q, q[1:]) for v in ()]
        for (x0, z0), (x1, z1) in zip(q, q[1:]):
            n = max(3, int(math.hypot(x1 - x0, z1 - z0) / .38))
            for i in range(n): u, v = i / n, (i + .6) / n; line([(x0 + (x1 - x0) * u, -.18, z0 + (z1 - z0) * u), (x0 + (x1 - x0) * v, -.18, z0 + (z1 - z0) * v)], .08, M(ST_), s.p)
        s.f = SFace(s.p, 0, -.18, 3.2, 2.2); s.r = []
        for x in (-1.65, 1.65): e = empty((x, -.2, 4.6), s.p); cyl(.34, .2, (0, 0, 0), M("E08A4A"), e, .05, (math.pi / 2, 0, 0)); cyl(.2, .3, (0, 0, 0), M("F5B27A"), e, .04, (math.pi / 2, 0, 0)); s.r.append(e)
        s.hole = prism([(.3, 5.0), (2.2, 5.3), (2.4, 2.9), (1.5, 3.9)], .1, (0, .22, 0), M("1A1420"), o, 0)
    def put(s, loc, t, mode="", rip=0, r=(0, 0)):
        s.o.location = loc; s.p.rotation_euler = (0, .2 * rip, 0); s.p.location = (-.3 * rip, 0, -.55 * rip); s.hole.hide_render = rip < .05; s.f.set(t, mode)
        for e, u in zip(s.r, r): e.location.y = -.2 - 7 * (1 - u); e.scale = (1 + 1.2 * (1 - u),) * 3; [setattr(c, "hide_render", u <= .01) for c in e.children]
class Paper:
    """特許の紙（架空）。大きな字は立体、細かい字は線"""
    def __init__(s, txt="特許", sub=None, size=1.0):
        o = s.o = empty(); box((2.9, .1, 3.7), (0, 0, 0), M("B5713A"), o, .03); box((2.6, .14, 3.4), (0, 0, 0), M("FFF6DC"), o, .02); text(txt, size, (0, -.1, .85), M("1A1420"), o)
        if sub: text(sub, .62, (0, -.1, -.05), M("D8324A"), o)
        for i in range(3): box((1.9 - .3 * (i == 2), .06, .07), (0, -.06, -.55 - .27 * i), M("B9A98A"), o, 0)
        cyl(.34, .12, (.85, -.1, -1.25), M("FF3B3B"), o, .03, (math.pi / 2, 0, 0)); [box((.16, .06, .5), (.85 + q * .14, -.07, -1.6), M("D8324A"), o, 0) for q in (-1, 1)]
    def put(s, loc, k=1, rot=0, turn=0): s.o.location = loc; s.o.scale = (max(.001, k),) * 3; s.o.rotation_euler = (0, rot, turn)
class Mail:
    def __init__(s):
        o = s.o = empty(); box((2.2, .16, 1.4), (0, 0, 0), M("FFFFFF"), o, .04); line([(-1.05, -.1, .65), (0, -.1, -.1), (1.05, -.1, .65)], .035, M("1A1420"), o); cyl(.2, .1, (0, -.12, -.08), M("FF3B3B"), o, .02, (math.pi / 2, 0, 0))
    def put(s, loc, k=1, rot=0): s.o.location = loc; s.o.scale = (max(.001, k),) * 3; s.o.rotation_euler = (0, rot, 0)
def bulb():
    e = empty(); ball(.5, (0, 0, .2), M("FFE03A"), e, seg=28); cyl(.25, .4, (0, 0, -.42), M("8E99AB"), e, .05); [cyl(.045, .35, (.85 * math.sin(a), 0, .2 + .85 * math.cos(a)), M("FF9A00"), e, 0, (0, a, 0), 10) for a in (-1.5, -.75, 0, .75, 1.5)]; return e
class Bag_(Thing):
    """お金の袋"""
    def __init__(s, c="C98A3D"):
        m = M(c); s.base(.95, m, hz=.8, r=.17, fx=.4); ball(1.0, (0, 0, .95), m, s.b, (1, .8, .95), 32); cyl(.36, .3, (0, 0, 1.95), M("8A4B2A"), s.b, .05); cone(.3, .55, .4, (0, 0, 2.25), m, s.b); s.f = SFace(s.b, 0, -.78, 1.05, 1.4); cyl(.2, .1, (.0, -.72, .42), M("FFD23F"), s.b, .02, (math.pi / 2, 0, 0))
class Pizza:
    """寝かせたピザ（上面に顔）。mess=くずれたピザ"""
    def __init__(s, mess=False):
        o = s.o = empty(); cyl(2.35, .34, (0, 0, .17), M("D98A3D"), o, .12, v=56); cyl(2.05, .2, (0, 0, .3), M("FFCF3F"), o, .06, v=56); rng_ = random.Random(3)
        for x, y, r in ((-1.3, .6, .36), (-.55, 1.35, .33), (.75, 1.3, .36), (1.45, .35, .34), (-1.55, -.5, .3), (1.3, -.95, .32), (0, -1.65, .3)):
            q = (rng_.uniform(-.5, .5), rng_.uniform(-.5, .5)) if mess else (0, 0); c = cyl(r, .1, (x + q[0], y + q[1], .44), M("E0483C"), o, .03, v=28)
            if mess: c.rotation_euler = (rng_.uniform(-.5, .5), rng_.uniform(-.5, .5), 0)
        if mess: [ball(r, (x, y, .36), M(k), o, (1, .8, .3), 20) for x, y, r, k in ((-.5, .5, .8, "FFE27A"), (.9, .1, .65, "FFB347"), (.1, -.9, .7, "FFE27A"), (2.2, -.8, .5, "FFCF3F"), (-2.3, .5, .45, "FFCF3F"))]
        h = s.h = empty((0, -.75, .5), o); h.rotation_euler = (-1.4, 0, 0); s.f = SFace(h, 0, 0, 0, 2.3)
    def put(s, loc, t, mode="", k=1, rot=0, turn=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, turn); s.f.set(t, mode)
class Stool(Thing):
    """ピザの真ん中の小さなイス（3本足）"""
    def __init__(s):
        m = M("FFFFFF"); s.base(.95, m, hz=1.35, r=.17, fx=.0); b = s.b; cyl(1.0, .75, (0, 0, 1.55), m, b, .14); s.f = SFace(b, 0, -.98, 1.52, 1.5)
        for a in (-.6, .6, 2.8): x, y = .62 * math.sin(a), -.62 * math.cos(a); line([(x, y, 1.2), (x * 1.25, y * 1.25, -.1)], .13, m, b)
        [setattr(f, "scale", (.001,) * 3) for f in s.l.ft]
    def put(s, *a, tilt=0, **k): super().put(*a, **k); s.o.rotation_euler.x = -tilt
class Lid:
    """箱のフタ（天井）。sag でまん中がたわむ"""
    def __init__(s, w=6.0, d=4.6, c="C98A4B", n=24):
        s.w = w; o = s.o = empty(); vs, fs = [], []
        for i in range(n + 1): x = -w / 2 + w * i / n; vs += [(x, -d / 2, 0), (x, d / 2, 0), (x, d / 2, .8), (x, -d / 2, .8)]
        for i in range(n): a, b = 4 * i, 4 * i + 4; fs += [(a + j, b + j, b + (j + 1) % 4, a + (j + 1) % 4) for j in range(4)]
        fs += [(0, 3, 2, 1)[::-1], tuple(4 * n + j for j in (0, 1, 2, 3))]; me = s.me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update(); s.v0 = vs; q = bpy.data.objects.new("l", me); sc.collection.objects.link(q); q.parent = o; me.materials.append(M(c)); s.q = q
        bpy.context.view_layer.objects.active = q; bpy.ops.object.select_all(action="DESELECT"); q.select_set(True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT")
        s.h = empty((0, -d / 2, .4), o); s.f = SFace(s.h, 0, -.04, .06, 1.9)
    def put(s, loc, t, mode="", sag=0, rot=0, tilt=0):
        s.o.location = loc; s.o.rotation_euler = (tilt, rot, 0); g = lambda x: -sag * max(0, math.cos(math.pi * x / s.w)) ** 1.3
        for v, p in zip(s.q.data.vertices, s.v0): v.co = (p[0], p[1], p[2] + g(p[0]))
        s.q.data.update(); s.h.location.z = .4 - sag; s.f.set(t, mode)
def boxbase(x, z=0, c="C98A4B", w=6.0, d=4.6): e = empty((x, 0, z)); box((w, d, .3), (0, 0, .15), M(c), e, .03); [box((.2, d, .7), (q * (w / 2 - .1), 0, .4), M("B5763A"), e, .02) for q in (-1, 1)]; box((w, .2, .7), (0, d / 2 - .1, .4), M("B5763A"), e, .02); return e
def steam_(n=5): return [line([(.16 * math.sin(j * .9), 0, j * .17) for j in range(9)], .09, M("FFFFFF")) for _ in range(n)]
def puffs(L, x, y, z, t, on=1, rise=2.2, w=4):
    for i, o in enumerate(L): u = (t * .9 + i * .37) % 1; o.location = (x + (i - (len(L) - 1) / 2) * w / len(L), y, z + rise * u) if on else HIDE; o.scale = (1, 1, .5 + .6 * math.sin(math.pi * u))
