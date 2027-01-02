"""漫画ショートの部品その10（90〜92で使用）：横向きの車（ブレーキランプつき）、正面向きの車、坂くん、パチンコ台、おばけの店、チケットくん、観覧車、面積で見せる箱"""
from comic_market import *
CC = ["FF5A5F", "3A86FF", "FFC93C", "2EC4B6", "8338EC", "FF8A3D"]
class Auto:
    """右（+x）へ走る車。顔は手前（-y）の横腹。brake=0〜1 で後ろの赤いランプが光る"""
    def __init__(s, c="FF5A5F"):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); m = M(c); box((2.7, 1.3, .85), (0, 0, .78), m, b, .2); box((1.55, 1.15, .75), (-.12, 0, 1.45), m, b, .2); box((1.3, 1.2, .42), (-.12, 0, 1.5), M("CFF0FF"), b, .04); box((.1, 1.22, .5), (-.12, 0, 1.5), m, b, 0)
        for x in (-.82, .82): cyl(.36, 1.4, (x, 0, .36), M("2A2438"), s.o, .04, (math.pi / 2, 0, 0), 24); cyl(.16, 1.44, (x, 0, .36), M("E8EDF6"), s.o, 0, (math.pi / 2, 0, 0), 16)
        [ball(.15, (1.33, q * .42, .9), M("FFF3A0"), b, seg=12) for q in (-1, 1)]; s.r = [ball(.2, (-1.35, q * .45, .92), M("FF1F2D"), b, (.7, 1, 1), 14) for q in (-1, 1)]; s.f = SFace(b, .1, -.68, .95, 1.45)
    def put(s, loc, t, mode="", k=1, brake=0, rot=0, turn=0, ph=0, run=1):
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, turn); s.b.location.z = .05 * run * abs(math.sin(t * 17 + ph)); s.b.rotation_euler = (0, .1 * brake, 0); s.f.set(t, mode, ph)
        for o in s.r: u = 1 + 1.1 * brake; o.scale = (.7 * u, u, u)
class Front:
    """こちら（-y）へ向いた車"""
    def __init__(s, c="FF5A5F"):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); m = M(c); box((2.0, 2.7, .95), (0, 0, .85), m, b, .24); box((1.7, 1.6, .85), (0, .3, 1.6), m, b, .24); box((1.45, .1, .5), (0, -.53, 1.65), M("CFF0FF"), b, .04)
        for q in (-1, 1): cyl(.36, .3, (q * .88, -.85, .36), M("2A2438"), b, .04, (0, math.pi / 2, 0), 20); cyl(.19, .1, (q * .78, -1.36, .95), M("FFF3A0"), b, .02, (math.pi / 2, 0, 0), 20)
        box((1.7, .2, .18), (0, -1.33, .48), M("FFFFFF"), b, .05); s.f = SFace(b, 0, -1.4, .98, 1.35)
    def put(s, loc, t, mode="", k=1, ph=0, sq=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .4), k, k * (1 - sq)); s.b.location.z = .05 * abs(math.sin(t * 15 + ph)); s.b.rotation_euler = (0, .03 * math.sin(t * 15 + ph), 0); s.f.set(t, mode, ph)
class Slope:
    """顔つきのゆるい上り坂"""
    def __init__(s, w=7.6, h=1.5, c="5FC08A", base=1.2): s.w, s.h, s.z = w, h, base; s.o = empty(); prism([(-w / 2, 0), (w / 2, 0), (w / 2, base + h), (-w / 2, base)], 3, (0, 0, 0), M(c), s.o, .05); a = math.atan2(h, w); s.a = a; q = box((math.hypot(w, h), 2.6, .12), (0, 0, base + h / 2 + .05), M("5B6075"), s.o, .02); q.rotation_euler = (0, -a, 0); s.f = SFace(s.o, .4, -1.53, 1.0, 2.1)
    def at(s, x): return s.o.location.z + s.z + s.h * (x - s.o.location.x + s.w / 2) / s.w + .1
    def put(s, loc, t, mode="grin"): s.o.location = loc; s.f.set(t, mode)
class Machine(Thing):
    """架空のパチンコ台"""
    def __init__(s, c="FF7BAC"):
        m = M(c); s.base(.95, m, hz=.9, r=.16, fx=.4); b = s.b; box((1.75, .8, 2.9), (0, 0, 1.5), m, b, .12); cyl(.72, .2, (0, -.36, 1.95), M("FFF6D8"), b, .03, (math.pi / 2, 0, 0)); [ball(.055, (.56 * math.cos(a), -.5, 1.95 + .56 * math.sin(a)), M("FFB400"), b, seg=8) for a in [i * math.pi / 5 for i in range(10)]]
        s.f = SFace(b, 0, -.5, 2.0, 1.25); box((1.3, .5, .22), (0, -.5, .85), M("FFD23F"), b, .05); [ball(.09, (-.4 + .2 * i, -.6, 1.0), M("D5DCE8"), b, seg=10) for i in range(5)]; cyl(.16, .2, (.6, -.5, .5), M("8E99AB"), b, .03, (math.pi / 2, 0, 0), 16)
class Ghost(Thing):
    """消えた店のおばけ"""
    def __init__(s):
        m = M("EDF1FF"); s.base(.95, m, hz=1.1, r=.16, fx=-50); b = s.b; ball(1.0, (0, 0, 1.7), m, b, (1, .7, 1), 30); box((2.0, 1.35, 1.1), (0, 0, 1.15), m, b, .15); [ball(.34, (x, 0, .6), m, b, (1, 1.6, 1), 16) for x in (-.66, 0, .66)]
        g = Sign("", .44, 1.3, .62, "FFFFFF", "4B5488"); g.o.parent = b; g.put((0, -.72, .98)); s.f = SFace(b, 0, -.72, 1.85, 1.45)
class Ticket(Thing):
    """架空の入場券"""
    def __init__(s, label="1日券", c="FFD23F", tc="D8324A"):
        m = M(c); s.base(1.5, m, hz=1.0, r=.18, fx=.55); b = s.b; box((2.9, .4, 1.9), (0, 0, 1.2), m, b, .08); box((2.6, .44, 1.6), (0, 0, 1.2), M("FFF6D8"), b, .04); [ball(.2, (q * 1.45, -.02, z), M(tc), b, (1, 1.2, 1), 16) for q in (-1, 1) for z in (.65, 1.2, 1.75)]; text(label, .5, (0, -.27, .72), M(tc), b); s.f = SFace(b, 0, -.28, 1.5, 1.6)
class Wheel:
    """観覧車"""
    def __init__(s, r=2.2, c="FF5A8A"):
        s.r_, s.o = r, empty(); s.w = empty((0, 0, r + .9), s.o); torus(r, .08, (0, 0, 0), M(c), s.w); torus(r * .5, .05, (0, 0, 0), M(c), s.w); [line([(0, 0, 0), (r * math.cos(a), 0, r * math.sin(a))], .05, M("FFFFFF"), s.w) for a in [i * math.pi / 4 for i in range(8)]]; [line([(q * 1.3, .2, 0), (0, .2, r + .9)], .12, M("8E99AB"), s.o) for q in (-1, 1)]; s.g = []
        for i in range(8): e = empty((0, 0, 0), s.o); box((.62, .6, .6), (0, 0, -.25), M(CC[i % 6]), e, .15); s.g.append(e)
        s.f = SFace(s.o, 0, -.35, r + .9, 1.7); ball(.62, (0, 0, r + .9), M("FFD23F"), s.o, (1, .5, 1), 28)
    def put(s, loc, t, mode="", k=1, sp=.5):
        s.o.location = loc; s.o.scale = (k,) * 3; s.w.rotation_euler = (0, -t * sp, 0); s.f.set(t, mode)
        for i, e in enumerate(s.g): a = t * sp + i * math.pi / 4; e.location = (s.r_ * math.cos(a), -.1, s.r_ + .9 + s.r_ * math.sin(a))
def tent(c="FF5A5F", k=1):
    e = empty(); e.scale = (k,) * 3; cyl(1.1, 1.3, (0, 0, .65), M("FFFFFF"), e, .03, v=12); cone(1.4, .03, 1.2, (0, 0, 1.9), M(c), e, 12, 0); cone(.14, .01, .4, (0, 0, 2.65), M("FFD23F"), e, 10, 0); return e
def cross(k=1, c="FF2D3D"):
    e = empty(); e.scale = (k,) * 3
    for a in (-1, 1): box((3.2, .35, .55), (0, 0, 0), M(c), e, .06).rotation_euler = (0, a * math.pi / 4, 0)
    return e
