"""漫画ショートの部品その6（43〜45で使用）：顔つきの店、重り、裏返る看板、ナン、牛乳パック、四角いゼリー菓子、充填機、カップ、ソファ"""
from comic_shock import *
def tri(r, y, loc, m, parent=None): return prism([(-r, 0), (r, 0), (0, r)], y, loc, m, parent, .04)
class Flip:
    """くるっと裏返る看板。u=0 表, 1 裏"""
    def __init__(s, a, b, size, w, h, ca="FFFFFF", cb="FFD23F", ta="1A1420", tb="1A1420"):
        s.o = empty(); s.i = empty((0, 0, 0), s.o); box((w + .18, .2, h + .18), (0, 0, 0), M("1A1420"), s.i, .05)
        for y, r, x, c, tc in ((-1, 0, a, ca, ta), (1, math.pi, b, cb, tb)):
            e = empty((0, 0, 0), s.i); e.rotation_euler = (0, 0, r); box((w, .06, h), (0, -.12, 0), M(c), e, .02); text(x, size, (0, -.18, 0), M(tc), e)
    def put(s, loc, u=0, k=1, rot=0): s.o.location = loc; s.o.scale = (max(.001, k),) * 3; s.o.rotation_euler = (0, rot, 0); s.i.rotation_euler = (0, 0, math.pi * u)
class Shop:
    """正面に顔がある小さな店。sign は屋根の上の看板（文字 or Flip）"""
    def __init__(s, wall="FFE9C7", aw="FF7A1A", sign="カレー", sc="FFD23F", tc="C2261C", size=.8):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); box((3.6, 2.2, 2.9), (0, 0, 1.45), M(wall), b, .1); box((3.9, 2.5, .22), (0, 0, 2.95), M("8A4B2A"), b, .06)
        for i in range(6): box((.62, .95, .14), (-1.55 + .62 * i, -1.45, 2.42), M(aw if i % 2 == 0 else "FFFFFF"), b, .03).rotation_euler = (.42, 0, 0)
        box((.95, .1, 1.35), (1.1, -1.12, .68), M("8A4B2A"), b, .04); box((.7, .12, .7), (1.1, -1.14, .92), M("BFE9FF"), b, .02); ball(.07, (.78, -1.22, .55), M("FFD23F"), b, seg=12)
        s.f = SFace(b, -.55, -1.14, 1.35, 1.75); s.s = None
        if isinstance(sign, str): s.s = Sign(sign, size, 3.0, 1.05, sc, tc); s.s.o.parent = b; s.s.put((0, -.6, 3.65))
        elif sign: sign.o.parent = b; s.s = sign; sign.put((0, -.6, 3.65))
        s.sh = [box((3.0, .08, .17), (0, -1.2, .16 + .2 * i), M("AEB4C6" if i % 2 else "C9CEDC"), b, .01) for i in range(0)]
    def put(s, loc, t, mode="", k=1, sq=0, rot=0, turn=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .55), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, mode)
class Weight:
    """鉄の重り（顔つき）"""
    def __init__(s, c="4A4660"):
        s.o = empty(); prism([(-1.05, 0), (1.05, 0), (.72, 1.35), (-.72, 1.35)], 1.2, (0, 0, 0), M(c), s.o, .1)
        bpy.ops.mesh.primitive_torus_add(major_radius=.32, minor_radius=.1, location=(0, 0, 1.6), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, M(c), s.o); s.f = SFace(s.o, 0, -.63, .72, 1.25, M("F4F0FA"))
    def put(s, loc, t, mode="grin", k=1, rot=0, sq=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, mode)
class Naan(Thing):
    def __init__(s):
        m = M("F2C26B"); s.base(1.15, m, hz=.95, r=.2, fx=.45); pts = []
        for i in range(40):
            q = 2 * math.pi * i / 40; r = 1.15 + .06 * math.sin(q * 5); pts.append((r * math.cos(q) * (1 - .3 * max(0, math.sin(q)) ** 1.5), 1.35 + (1.15 if math.sin(q) < 0 else 2.1) * math.sin(q)))
        prism(pts[::-1], .5, (0, 0, 0), m, s.b, .16); [ball(r, (x, -.24, z), M("C98235"), s.b, (1.25, .22, .85), 16) for r, x, z in ((.2, -.5, 2.35), (.15, .35, 2.75), (.16, .68, 1.95), (.13, -.8, .8), (.15, .72, .75), (.1, 0, 3.1))]; s.f = SFace(s.b, 0, -.3, 1.6, 1.7)
class Pack(Thing):
    """牛乳パック。lid(a) で屋根が飛ぶ"""
    def __init__(s, c="3A86FF", label=None):
        m = M("FFFFFF"); s.base(.8, m, hz=.95, r=.17, fx=.36); b = s.b; box((1.5, 1.4, 2.2), (0, 0, 1.12), m, b, .06); box((1.54, 1.44, .42), (0, 0, .3), M(c), b, .05); box((1.54, 1.44, .16), (0, 0, 2.08), M(c), b, .03)
        s.r = empty((0, 0, 2.22), b); tri(.75, 1.4, (0, 0, 0), m, s.r).scale = (1, 1, .85); box((.16, 1.42, .42), (0, 0, .72), M(c), s.r, .03); s.f = SFace(b, 0, -.74, 1.3, 1.45)
        if label: text(label, .42, (0, -.78, .3), M("FFFFFF"), b)
    def lid(s, a, t=0): s.r.location = (1.6 * a, 0, 2.22 + 3.4 * a - 1.2 * a * a); s.r.rotation_euler = (0, 3.2 * a, 0)
class Jelly(Thing):
    """四角いぷるぷる（水ようかん・杏仁豆腐・プリン）"""
    def __init__(s, c="7A2E3A", hi="A8505C", top=None, ink=None):
        m = M(c); s.base(.78, m, hz=.8, r=.17, fx=.36); box((1.45, 1.3, 1.75), (0, 0, .92), m, s.b, .2); box((.16, .06, .8), (-.55, -.65, 1.2), M(hi), s.b, .03)
        if top: ball(.8, (0, 0, 1.72), M(top), s.b, (.88, .8, .2), 28)
        s.f = SFace(s.b, 0, -.69, 1.02, 1.4, ink)
class Filler:
    """充填機。ノズルが下がり、ベルトの上に容器が流れる"""
    def __init__(s, c="35B58C", new=False):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); m = M(c); box((3.4, 1.5, 2.3), (0, .5, 4.35), m, b, .2); [box((.42, .5, 3.6), (q * 1.95, .7, 1.8), M("8E99AB"), b, .06) for q in (-1, 1)]; box((4.4, 1.1, .3), (0, .5, 3.15), M("6B7890"), b, .05)
        s.n = empty((0, -.1, 2.95), b); cyl(.3, .5, (0, 0, 0), M("AEB9CC"), s.n); cone(.12, .3, .35, (0, 0, -.38), M("AEB9CC"), s.n); s.f = SFace(b, -.35, -.29, 4.4, 1.9); [ball(.13, (1.2, -.28, 4.9 - .4 * i), M(k), b, seg=14) for i, k in enumerate(("FF4D4D", "FFD23F", "7CFF9B"))]
        cyl(.22, .9, (-1.0, .7, 5.85), M("6B7890"), b)
        if new: [ball(.12, (x, -.4, z), M("FFF6A8"), b, seg=10) for x, z in ((-1.5, 5.4), (1.55, 5.45), (1.55, 3.4))]
    def put(s, loc, t, mode="", k=1, dip=0, sq=0, rot=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.n.location.z = 2.95 - .3 * dip; s.f.set(t, mode)
def belt(x, w=13):
    box((w, 1.6, .28), (x, -.1, .72), M("3A3F55"), bevel=.08); [cyl(.2, 1.62, (x - w / 2 + .5 + i * .9, -.1, .42), M("8E99AB"), None, .02, (math.pi / 2, 0, 0), 18) for i in range(int(w / .9))]
class Cup(Thing):
    def __init__(s, c="FFFFFF", rim="E0483C", drink="5A2E1A"):
        m = M(c); s.base(1.0, m, hz=.85, r=.18, fx=.42); b = s.b; cone(.72, 1.02, 1.5, (0, 0, .85), m, b, 44, .06); cyl(1.03, .16, (0, 0, 1.6), M(rim), b, .04); s.d = cyl(.88, .06, (0, 0, 1.69), M(drink), b, 0)
        bpy.ops.mesh.primitive_torus_add(major_radius=.4, minor_radius=.12, location=(1.12, 0, .95), rotation=(math.pi / 2, 0, 0)); s.hd = fin(bpy.context.object, m, b); s.f = SFace(b, 0, -.93, .95, 1.55); s.st = [line([(.12 * math.sin(j * .9), 0, j * .13) for j in range(8)], .08, M("FFFFFF"), b) for _ in range(3)]
    def steam(s, t, on=True):
        for i, o in enumerate(s.st): o.location = ((i - 1) * .4, 0, 1.9 + .12 * math.sin(t * 4 + i)); o.hide_render = not on
class Tea(Thing):
    """湯のみ"""
    def __init__(s): m = M("5FA777"); s.base(.72, m, hz=.7, r=.15, fx=.32); cyl(.68, 1.35, (0, 0, .75), m, s.b, .12); cyl(.7, .14, (0, 0, 1.38), M("F3F0DC"), s.b, .03); cyl(.58, .05, (0, 0, 1.46), M("B9D65C"), s.b, 0); s.f = SFace(s.b, 0, -.7, .85, 1.15)
def sofa(x, y=.6, c="C23B4B", w=3.4, z=0):
    e = empty((x, y, z)); m, d = M(c), M("8E2436"); box((w, .55, 2.0), (0, .4, 1.15), m, e, .22); box((w, 1.35, .6), (0, -.3, .5), m, e, .2); [box((.5, 1.5, 1.15), (q * (w / 2 + .1), -.25, .68), d, e, .2) for q in (-1, 1)]; return e
def table(x, y=-1, h=.95, r=.8): e = empty((x, y, 0)); cyl(r, .13, (0, 0, h), M("B5713A"), e, .04); cyl(.1, h, (0, 0, h / 2), M("6B4226"), e); cyl(.42, .08, (0, 0, .05), M("6B4226"), e); return e
def lamp(x, y=.8, k=1): e = empty((x, y, 0)); e.scale = (k,) * 3; cyl(.07, 3.2, (0, 0, 1.6), M("6B4226"), e); cyl(.4, .1, (0, 0, .05), M("6B4226"), e); cone(.75, .42, .85, (0, 0, 3.4), M("FFD88A"), e); return e
def chair(x, y=-.6, k=1): e = empty((x, y, 0)); e.scale = (k,) * 3; box((.85, .8, .14), (0, 0, .7), M("B5713A"), e, .04); box((.85, .12, .95), (0, .36, 1.2), M("B5713A"), e, .04); [box((.1, .1, .7), (a * .35, b * .32, .35), M("6B4226"), e, 0) for a in (-1, 1) for b in (-1, 1)]; return e
def hat(p, k=1):
    """コック帽"""
    e = empty((0, .03, 1.95), p.b); e.scale = (k,) * 3; cyl(.42, .4, (0, 0, .15), M("FFFFFF"), e, .03); [ball(.27, (.27 * math.cos(q), .27 * math.sin(q), .45), M("FFFFFF"), e, seg=16) for q in (0, 1.26, 2.5, 3.8, 5.0)]; ball(.3, (0, 0, .55), M("FFFFFF"), e, seg=16)
def fly(t, a, p, v, g=9.8, spin=6):
    """a秒から放物線で飛ぶ。返り値=(位置, 回転)"""
    u = max(0, t - a); return (p[0] + v[0] * u, p[1] + v[1] * u, p[2] + v[2] * u - g / 2 * u * u), spin * u
