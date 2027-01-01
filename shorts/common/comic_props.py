"""漫画ショートの小道具：手・しぶき・お札・床など（comic_cast.py の上に重ねて使う）"""
from comic_cast import *
W_ = M("FFFFFF")
def floor(x, c, d=13): box((18, d, .3), (x, 4 - d / 2, -.15), M(c), bevel=0)
def punch(t, t0, a=.16, f=15, d=6): q = t - t0; return a * math.exp(-q * d) * abs(math.cos(q * f)) if q > 0 else 0
def shake(t, t0, a=.12): q = t - t0; return a * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0
class Splash:
    """しぶき。t0 から飛び散る。rep=くり返す間隔"""
    def __init__(s, n, col, r=.16, seed=1):
        s.r = random.Random(seed); s.b = [(ball(1, HIDE, M(col), seg=14), s.r.uniform(-1, 1), s.r.uniform(.5, 1), s.r.uniform(-1, .2), s.r.random(), r * s.r.uniform(.6, 1.5)) for _ in range(n)]
    def off(s): [b[0].__setattr__("location", HIDE) for b in s.b]
    def put(s, t, t0, c, vx=4, vz=7, g=13, life=1.1, rep=True, vy=2):
        for o, a, b, y, ph, r in s.b:
            u = t - t0 - (ph * life if rep else ph * .12)
            if u < 0 or (not rep and u > life): o.location = HIDE; continue
            u = u % life; z = c[2] + vz * b * u - g * u * u / 2
            o.location = (c[0] + vx * a * u, c[1] + vy * y * u, z) if z > .05 else HIDE; k = r * (1 - .4 * u / life); o.scale = (k, k, k * 1.25)
class Hand:
    """物を横からにぎる大きな手。q=-1 左, 1 右"""
    def __init__(s, q, sk="FFCFA0", sleeve="3A86FF"):
        s.q = q; s.o = empty(); m = M(sk); ball(.62, (q * .5, 0, 0), m, s.o, (.95, .85, 1.15), 28)
        for i in range(4): ball(.2, (q * (.02 + .05 * abs(i - 1.3)), -.62, .48 - i * .33), m, s.o, (2.1, 1.0, .92), 20)
        ball(.23, (q * .12, -.45, .84), m, s.o, (1.0, 1, 1.5), 20).rotation_euler = (0, -q * .7, 0)
        e = empty((q * .8, .05, -.1), s.o); e.rotation_euler = (0, q * (math.pi / 2 + .35), 0); cyl(.36, 1.4, (0, 0, .5), m, e, 0); cyl(.52, 2.6, (0, 0, 2.1), M(sleeve), e, .08); cyl(.57, .25, (0, 0, .85), W_, e, .05)
    def put(s, loc, k=1, rot=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0)
    def off(s): s.o.location = HIDE
class Bills:
    """架空のお札の束（本物の図柄は使わない）"""
    def __init__(s, n, seed=2):
        s.r = random.Random(seed); s.o = []
        for i in range(n):
            e = empty(HIDE); box((1.0, .55, .26), (0, 0, 0), M("8FD694"), e, .03); box((.26, .57, .28), (0, 0, 0), M("FFE9A8"), e, .02); s.o.append((e, [s.r.random() for _ in range(5)]))
    def off(s): [e.__setattr__("location", HIDE) for e, _ in s.o]
def label(s, size, loc, col, parent=None, rot=(math.pi / 2, 0, 0)): return text(s, size, loc, M(col), parent, rot)
