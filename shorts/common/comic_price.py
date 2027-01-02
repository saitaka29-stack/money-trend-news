"""漫画ショートの部品その12（220〜222で使用）：ベッドくん、ホテルの断面、ホテルくん、鍵、スーツケース、ほうき、家くん、土地くん、虫めがね、缶くん、麦くん、豆くん、コインの塔、シーソー"""
from comic_drain import *
class Bed(Thing):
    """ベッドくん。messy=掃除前のぐちゃぐちゃ"""
    def __init__(s, c="3A86FF", messy=False):
        m = M(c); s.base(1.2, M("FFFFFF"), hz=.95, r=.17, fx=.7); b = s.b; box((2.5, .25, 2.3), (0, .75, 1.3), M("9A6236"), b, .12); box((2.4, 1.5, .5), (0, 0, .4), M("FFFFFF"), b, .12); box((2.46, 1.3, .95), (0, -.2, .78), m, b, .2)
        p = box((1.7, .5, .85), (0, .35, 1.65), M("FFFFFF"), b, .24); s.f = SFace(b, 0, -.88, .88, 1.5)
        if messy:
            p.rotation_euler = (0, .5, 0); p.location.x = .45
            for x, z, c2, r in ((-.95, 1.35, "FFD23F", .4), (.95, .25, "9BE07A", -.5), (-.5, 1.5, "FF9A4D", .9)): box((.5, .4, .3), (x, -.55, z), M(c2), b, .1).rotation_euler = (0, r, .3)
            for x, z in ((-1.15, 2.2), (1.2, 2.0)): line([(x + .12 * math.sin(j * 1.2), -.3, z + j * .11) for j in range(7)], .045, M("7A8A4B"), b)
class Rooms:
    """断面で見えるホテル。rows×3部屋。lit(i) で明かり"""
    def __init__(s, rows=2, w=2.05, h=2.0, sign="HOTEL", c="E9E2F7"):
        o = s.o = empty(); W_ = w * 3; H = h * rows; box((W_ + .4, .2, H + .2), (0, 1.0, H / 2), M(c), o, .03); s.d = []; s.l = []; s.c = []
        for r in range(rows):
            for i in range(3):
                p = ((i - 1) * w, .86, h * r + h / 2); s.c.append(((i - 1) * w, 0, h * r + .12)); s.d.append(box((w - .15, .1, h - .15), p, M("4A4478"), o, 0)); s.l.append(box((w - .15, .1, h - .15), p, M("FFE9A0"), o, 0)); box((.5, .06, .6), (p[0] + .5, .78, p[2] + .35), M("8FA6E8"), o, 0)
        for r in range(rows + 1): box((W_ + .35, 2.0, .16), (0, 0, h * r), M("B5713A"), o, .03)
        for i in range(4): box((.16, 2.0, H), ((i - 1.5) * w, 0, H / 2), M("B5713A"), o, .03)
        if sign: s.g = Sign(sign, .62, 3.2, .85, "D8324A", "FFFFFF"); s.g.o.parent = o; s.g.put((0, -.6, H + .6))
    def put(s, loc, k=1, lit=()):
        s.o.location = loc; s.o.scale = (k,) * 3
        for i, (d, l) in enumerate(zip(s.d, s.l)): d.hide_render = i in lit; l.hide_render = i not in lit
class Hotel(Thing):
    """ホテルくん"""
    def __init__(s, c="FFE3C2", roof="D8324A"):
        m = M(c); s.base(1.15, m, hz=1.3, r=.19, fx=.5); b = s.b; box((2.2, 1.4, 3.3), (0, 0, 1.75), m, b, .1); box((2.45, 1.6, .24), (0, 0, 3.45), M(roof), b, .05)
        g = Sign("HOTEL", .42, 1.75, .6, roof, "FFFFFF"); g.o.parent = b; g.put((0, -.3, 3.95)); [box((.36, .06, .38), (x, -.72, z), M("4A4478" if (i + j) % 2 else "FFD23F"), b, 0) for i, x in enumerate((-.7, 0, .7)) for j, z in enumerate((2.95,))]
        box((.7, .08, .8), (0, -.72, .5), M("8A4B2A"), b, .03); s.f = SFace(b, 0, -.73, 1.95, 1.75)
def key(k=1, c="FFD23F"):
    """横長の鍵（中心が原点）"""
    e = empty(); e.scale = (k,) * 3; m = M(c); torus(.5, .15, (-1.0, 0, 0), m, e); cyl(.14, 2.0, (.45, 0, 0), m, e, .02, (0, math.pi / 2, 0)); [box((.2, .2, .45), (x, 0, -.25), m, e, .03) for x in (.95, 1.3)]; return e
def suitcase(c="2EC4B6", k=1):
    e = empty(); e.scale = (k,) * 3; box((1.0, .55, 1.25), (0, 0, .78), M(c), e, .14); [box((.09, .6, 1.1), (x, 0, .78), M("FFFFFF"), e, .02) for x in (-.25, .25)]; line([(-.25, 0, 1.4), (-.25, 0, 1.85), (.25, 0, 1.85), (.25, 0, 1.4)], .05, M("2A2438"), e); [ball(.1, (x, 0, .1), M("2A2438"), e, seg=12) for x in (-.35, .35)]; return e
def broom(k=1): e = empty(); e.scale = (k,) * 3; cyl(.07, 2.4, (0, 0, 1.5), M("C47F3A"), e, v=14); cone(.5, .16, .7, (0, 0, .25), M("FFD23F"), e, 18); return e
class Home(Thing):
    """家くん。gold=5億円の豪邸"""
    def __init__(s, c="FFE9C7", roof="E0583C", gold=False):
        m = M("FFD23F" if gold else c); r = M("E08A1E" if gold else roof); s.base(1.0, m, hz=.75, r=.16, fx=.42); b = s.b; box((1.9, 1.3, 1.6), (0, 0, .9), m, b, .06); prism([(-1.25, 0), (1.25, 0), (0, 1.15)], 1.6, (0, 0, 1.68), r, b, .06); box((.3, .3, .7), (.62, .1, 2.35), r, b, .03); s.f = SFace(b, 0, -.68, 1.02, 1.5)
        if gold: [cyl(.13, 1.5, (x, -.72, .88), M("FFFFFF"), b, .02) for x in (-.85, .85)]; crown(b, (0, 0, 2.75), 1.1)
class Land(Thing):
    """土地くん（芝生つきの四角い土）"""
    def __init__(s): m = M("A8703C"); s.base(1.6, m, hz=.6, r=.17, fx=.7); b = s.b; box((3.0, 1.6, 1.15), (0, 0, .72), m, b, .1); box((3.1, 1.7, .32), (0, 0, 1.36), M("6DBB74"), b, .08); [cone(.1, .01, .4, (x, -.5, 1.7), M("3E9B57"), b, 10, 0) for x in (-1.2, -.75, .8, 1.25)]; s.f = SFace(b, 0, -.82, .78, 1.5)
def lens(k=1): e = empty(); e.scale = (k,) * 3; torus(1.0, .16, (0, 0, 0), M("2A2438"), e); cyl(.94, .04, (0, .05, 0), M("CFF0FF"), e, 0, (math.pi / 2, 0, 0)); o = cyl(.17, 1.5, (1.25, 0, -1.25), M("D8324A"), e, .05); o.rotation_euler = (0, -math.pi / 4, 0); return e
class Can(Thing):
    """缶くん（架空の銘柄）。foam=泡"""
    def __init__(s, lab="ビール", c="FFC93C", band="FFFFFF", size=.5, foam=False):
        m = M(c); g = M("C9D4E4"); s.base(1.0, m, hz=1.1, r=.18, fx=.4); b = s.b; cyl(.95, 2.3, (0, 0, 1.3), m, b, .05); cyl(.86, 2.62, (0, 0, 1.3), g, b, .08); cyl(.97, .78, (0, 0, .72), M(band), b, .02); text(lab, size, (0, -1.0, .72), M("1A1420"), b); box((.4, .25, .07), (0, -.2, 2.66), M("8E99AB"), b, .03); s.f = SFace(b, 0, -.95, 1.72, 1.6)
        if foam: [ball(r, (x, y, 2.72), M("FFFFFF"), b, seg=20) for r, x, y in ((.45, 0, -.1), (.36, .52, -.05), (.36, -.52, -.05), (.3, .2, -.5), (.3, -.28, -.5))]
class Mugi(Thing):
    """麦くん"""
    def __init__(s):
        m = M("F2B632"); s.base(.55, m, hz=.75, r=.13, fx=.22); b = s.b; cyl(.07, 1.0, (0, .1, .55), M("8DB34A"), b, 0); ball(.52, (0, 0, 1.0), m, b, (1, .85, 1.1), 26)
        for j in range(3): [setattr(ball(.24, (q * (.3 - .05 * j), 0, 1.55 + .33 * j), m, b, (.8, .7, 1.25), 16), "rotation_euler", (0, q * .45, 0)) for q in (-1, 1)]
        ball(.23, (0, 0, 2.55), m, b, (.8, .7, 1.3), 16); [line([(q * .2, 0, 2.2), (q * .5, 0, 3.0)], .03, M("D99A1E"), b) for q in (-1, 0, 1)]; s.f = SFace(b, 0, -.44, 1.02, 1.05)
class Pea(Thing):
    """エンドウ豆くん"""
    def __init__(s): m = M("8AD05A"); s.base(.75, m, hz=.7, r=.14, fx=.28); ball(.78, (0, 0, .9), m, s.b, (1, .9, 1), 32); line([(0, 0, 1.6), (.1, 0, 1.9), (.35, 0, 2.05)], .07, M("3E9B57"), s.b); [ball(.28, (.1 + q * .3, 0, 1.82), M("4FAE5B"), s.b, (1.3, .6, .45), 16) for q in (-1, 1)]; s.f = SFace(s.b, 0, -.68, .95, 1.35)
class Stack:
    """コインの塔。h 枚まで見せる（小数で伸びる）"""
    def __init__(s, n=12, r=.62, dz=.24): s.o = empty(); s.dz = dz; s.c = [cyl(r, dz * .86, (0, 0, dz * (i + .5)), M("FFD23F" if i % 2 else "FFB400"), s.o, .03, v=28) for i in range(n)]
    def put(s, loc, h, t=0):
        s.o.location = loc
        for i, c in enumerate(s.c): on = i < h; c.location = (.05 * math.sin(i * 2.1), 0, s.dz * (min(i, h) + .5)) if on else (0, 0, -60)
class Seesaw:
    """a>0 で右が下がる。end(q) = 板の端の位置"""
    def __init__(s, c="8338EC", w=6.0): s.o = empty(); s.w = w; prism([(-.8, 0), (.8, 0), (0, 1.3)], 1.0, (0, 0, 0), M("FF5A5F"), s.o, .06); s.p = empty((0, 0, 1.35), s.o); box((w, 1.2, .22), (0, 0, 0), M(c), s.p, .06)
    def put(s, loc, a): s.loc, s.a = loc, a; s.o.location = loc; s.p.rotation_euler = (0, a, 0)
    def end(s, q, f=.38): x = q * s.w * f; return s.loc[0] + x * math.cos(s.a), s.loc[1], s.loc[2] + 1.47 - x * math.sin(s.a)
