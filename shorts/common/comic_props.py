"""漫画ショートの小物：コイン、ピザ、スマホ、ハート、お店"""
from comic import *
from comic_cast import *
GO, GO2 = M("FFC21A"), M("E08A00")
class Coin:
    """顔つきコイン"""
    def __init__(s, r=1.0, c=GO, c2=GO2):
        s.r = r; s.o = empty(HIDE); s.b = empty((0, 0, r), s.o); cyl(r, .34 * r, (0, 0, 0), c2, s.b, .05, (math.pi / 2, 0, 0), 48); cyl(r * .84, .06, (0, -.17 * r, 0), c, s.b, .01, (math.pi / 2, 0, 0), 48)
        s.f = Face(s.b, 0, -.24 * r, .05 * r, 1.5 * r); s.h = [ball(.16 * r, (0, 0, 0), M("FFF1C9"), s.b) for _ in (0, 1)]
    def put(s, loc, t, k=1, sad=False, rot=0, up=0, arm=0):
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.b.location.z = s.r + up + .05 * abs(math.sin(t * 7)); s.f.set(t, sad)
        for q, h in zip((-1, 1), s.h): h.location = (q * 1.1 * s.r, -.15, (-.25 + 1.0 * arm + .08 * math.sin(t * 20 + q) * arm) * s.r)
    def off(s): s.o.location = HIDE
def clone(o):
    c = o.copy(); sc.collection.objects.link(c); c.location = HIDE; return c
def coins(n, r=.3, h=.1):
    a = cyl(r, h, HIDE, GO, None, .02, v=20); cyl(r * .62, h + .03, (0, 0, 0), GO2, a, 0, v=16); out = [a]
    for _ in range(n - 1):
        c = clone(a); k = a.children[0].copy(); sc.collection.objects.link(k); k.parent = c; out.append(c)
    return out
class Pizza:
    def __init__(s, r=1.1):
        s.o = empty(HIDE); q = (math.pi / 2, 0, 0); cyl(r, .28, (0, 0, r), M("D98A35"), s.o, .1, q, 48); cyl(r * .85, .1, (0, -.14, r), M("FFD95C"), s.o, .02, q, 48)
        for a in (.5, 1.35, 2.3, 3.4, 4.1, 5.0, 5.8): cyl(r * .17, .06, (.62 * r * math.cos(a), -.2, r + .62 * r * math.sin(a)), M("E0402F"), s.o, .01, q, 20)
        s.f = Face(s.o, 0, -.24, r * 1.0, 1.35 * r)
    def put(s, loc, t, k=1, rot=0, sad=False): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
    def off(s): s.o.location = HIDE
def heart(r, d, m):
    p = [(r * math.sin(q) ** 3, r / 16 * (13 * math.cos(q) - 5 * math.cos(2 * q) - 2 * math.cos(3 * q) - math.cos(4 * q))) for q in (2 * math.pi * i / 36 for i in range(36))]
    return prism(p[::-1], d, HIDE, m, None, .06)
class Hearts:
    def __init__(s, n=8): s.h = [heart(.3, .16, M("FF4D6D")) for _ in range(n)]
    def off(s):
        for h in s.h: h.location = HIDE
    def put(s, t, t0, c, r=2.2, up=2.6):
        for i, h in enumerate(s.h):
            v = (t - t0) * .8 - i / len(s.h)
            if v < 0: h.location = HIDE; continue
            u = v % 1; h.location = (c[0] + (i * 3 % 8 / 3.5 - 1) * r + .2 * math.sin(t * 4 + i), c[1] - .3 * (i % 2), c[2] + up * u); h.scale = (max(.01, math.sin(math.pi * u) * 1.3),) * 3
class Phone:
    """顔つきスマホ。足もとが原点"""
    def __init__(s, c="22B8A6"):
        s.o = empty(HIDE); box((1.7, .3, 3.1), (0, 0, 1.75), M(c), s.o, .14); box((1.46, .06, 2.7), (0, -.16, 1.75), M("E9FBFF"), s.o, .02); box((.5, .05, .09), (0, -.2, 2.93), M("26314F"), s.o, .02)
        s.f = Face(s.o, 0, -.24, 1.95, 1.9); s.h = [ball(.19, (0, 0, 0), M(c), s.o) for _ in (0, 1)]; [ball(.2, (q * .45, -.05, .12), M("26314F"), s.o, (1, 1.4, .8)) for q in (-1, 1)]
    def put(s, loc, t, k=1, rot=0, arm=0, sad=False, sq=0, hands=None):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
        for q, h in zip((-1, 1), s.h): h.location = (q * 1.05, -.2, 1.3 + arm * (1.2 + .1 * math.sin(t * 20 + q)))
        if hands:
            for h, p in zip(s.h, hands): h.location = p
    def off(s): s.o.location = HIDE
class Shop:
    """顔つきのお店。kind: bag card bank trip"""
    def __init__(s, kind, c, c2):
        s.o = empty(HIDE); W_ = M("FFFFFF"); box((2.3, 1.6, 2.1), (0, 0, 1.05), M(c2), s.o, .06)
        for i in range(6): box((.42, .75, .16), (-1.05 + .42 * i, -.95, 2.1), M(c) if i % 2 == 0 else W_, s.o, .03).rotation_euler = (.45, 0, 0)
        box((2.6, 1.8, .22), (0, 0, 2.35), M(c), s.o, .06); s.f = Face(s.o, 0, -.84, 1.15, 1.45); g = s.g = empty((0, -.3, 2.5), s.o)
        if kind == "bag": box((.95, .5, .9), (0, 0, .45), M("FF7A59"), g, .06); line([(.27 * math.cos(a), -.05, .9 + .42 * math.sin(a)) for a in (math.pi * i / 12 for i in range(13))], .06, M("8A3A22"), g)
        if kind == "card": box((1.5, .12, .95), (0, 0, .58), M("FFC21A"), g, .05); box((1.5, .05, .2), (0, -.07, .78), M("3A2A18"), g, 0); box((.3, .05, .22), (-.45, -.07, .42), W_, g, .01)
        if kind == "bank":
            box((1.5, .7, .14), (0, 0, .07), W_, g, .02); [cyl(.1, .6, (x, -.1, .42), W_, g, .01, v=16) for x in (-.54, -.18, .18, .54)]; prism([(-.9, 0), (.9, 0), (0, .5)], .7, (0, 0, .73), M(c), g, .03)
        if kind == "trip": box((1.25, .5, .9), (0, 0, .52), M("FFB400"), g, .1); box((1.27, .52, .12), (0, 0, .52), M("7A4A12"), g, .02); line([(-.25, 0, .95), (-.25, 0, 1.2), (.25, 0, 1.2), (.25, 0, .95)], .05, M("7A4A12"), g)
    def put(s, loc, t, k=1, sq=0, turn=0):
        s.o.location = loc; s.o.scale = (max(.01, k * (1 + sq * .5)),) * 2 + (max(.01, k * (1 - sq)),); s.o.rotation_euler = (0, 0, turn); s.f.set(t); s.g.location.z = 2.5 + .12 * abs(math.sin(t * 6))
    def off(s): s.o.location = HIDE
def floor(x, c): box((18, 14, .3), (x, -2, -.15), M(c), bevel=0)
def squash(q, a=.16): return a * math.exp(-q * 6) * abs(math.cos(q * 15)) if q > 0 else 0
