"""漫画ショートの場面側で使う道具：声の句に合わせた時刻・床・小物"""
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
CUT = [s - .12 for s in S] + [END]
def at(i, ja, en):
    """i番目の文の、句の位置（1.5 = 2つめの句のまん中）の時刻"""
    q = ja if JA else en; p = P[i]; j = int(q)
    return S[i] + (p[-1][1] if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j))
def events(**k): json.dump(dict(cut=CUT, **k), open(f"{W}/events.json", "w"))
def floor(x, c): box((18, 13, .3), (x, -2.5, -.15), M(c), bevel=0)
_all = []
def hide(*o): _all.extend(o)
def clear():
    for o in _all: (o.off() if hasattr(o, "off") else setattr(o, "location", HIDE))
def damp(q, a=.16, k=6, w=15): return a * math.exp(-q * k) * abs(math.cos(q * w)) if q > 0 else 0          # つぶれて戻る
def shake(q, a=.12): return a * math.exp(-q * 5) * math.sin(q * 60) if q > 0 else 0
def ring(R_, r, loc, m, par=None, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, location=loc, rotation=rot); return fin(bpy.context.object, m, par)
def crown(par, z, k=1):
    e = empty((0, 0, z), par); e.scale = (k,) * 3; g = M("FFD23F"); cyl(.42, .22, (0, 0, .1), g, e)
    for i in range(6): q = i * math.pi / 3 + .52; bpy.ops.mesh.primitive_cone_add(radius1=.17, depth=.42, location=(.33 * math.cos(q), .33 * math.sin(q), .36), vertices=14); fin(bpy.context.object, g, e); ball(.075, (.33 * math.cos(q), .33 * math.sin(q), .6), M("FF4D6D"), e, seg=12)
    return e
class Shards:
    """飛び散る破片"""
    def __init__(s, cols, n=14, r=.55):
        g = random.Random(7); s.p = []
        for i in range(n):
            q = sorted(g.uniform(0, 6.28) for _ in range(4)); o = prism([(r * g.uniform(.6, 1.1) * math.cos(a), r * g.uniform(.6, 1.1) * math.sin(a)) for a in (0, 1.4 + .3 * q[0] / 6, 2.9, 4.4)], .08, HIDE, M(cols[i % len(cols)]), None, 0)
            a = 6.28 * i / n + g.uniform(-.2, .2); s.p.append((o, (math.cos(a) * g.uniform(3, 6), g.uniform(-3, -.5), 1.5 + math.sin(a) * g.uniform(3, 6)), g.uniform(-9, 9)))
        hide(*[o for o, *_ in s.p])
    def put(s, c, q, k=1):
        for o, v, w in s.p:
            if 0 <= q < 1.6: o.location = (c[0] + v[0] * q * k, c[1] + v[1] * q * k, c[2] + v[2] * q * k - 5 * q * q); o.rotation_euler = (w * q * .6, w * q, w * q)
def drops(n, m, r=.09, sc_=(1, 1, 1.5)):
    o = [ball(r, HIDE, m, None, sc_, 14) for _ in range(n)]; hide(*o); return o
def sweat(ds, t, c, k=1, sp=1.6):
    """汗・涙が左右に飛ぶ"""
    for i, d in enumerate(ds):
        u = (t * sp + i / len(ds)) % 1; q = -1 if i % 2 else 1; d.location = (c[0] + q * (.45 + .75 * u) * k, c[1] - .2, c[2] + (.9 * u - 1.5 * u * u) * k)
class Coins:
    """金貨の群れ。rain=降る、burst=はじける、arc=AからBへ次々に飛ぶ"""
    def __init__(s, n=12, r=.26):
        s.c = []
        for _ in range(n): e = empty(HIDE); cyl(r, .1, (0, 0, 0), M("FFC21F"), e, rot=(math.pi / 2, 0, 0), v=20); cyl(r * .66, .12, (0, 0, 0), M("FFE98A"), e, rot=(math.pi / 2, 0, 0), v=20); s.c.append(e)
        hide(*s.c)
    def _r(s, i, t): s.c[i].rotation_euler = (0, 0, t * 6 + i)
    def rain(s, t, t0, c, w=3, h=6, v=.8):
        for i in range(len(s.c)):
            u = (t - t0) * v - i / len(s.c)
            if u > 0: s.c[i].location = (c[0] + ((i * 7 % len(s.c)) / (len(s.c) - 1) - .5) * 2 * w, c[1] - .5 * (i % 3), c[2] + h * (1 - u % 1)); s._r(i, t)
    def burst(s, t, t0, c, k=1, g=9):
        q = t - t0
        for i in range(len(s.c)):
            a = 6.28 * i / len(s.c) + .2
            if 0 <= q < 1.5: s.c[i].location = (c[0] + math.cos(a) * 3.4 * q * k, c[1] - .6 * q, c[2] + (4.6 + 1.8 * math.sin(a * 3)) * q * k - g / 2 * q * q); s._r(i, t)
    def arc(s, t, t0, a, b, h=1.5, v=1.3, n=None):
        n = n or len(s.c)
        for i in range(n):
            u = (t - t0) * v - i / n
            if u > 0: u %= 1; p = mix(a, b, u); s.c[i].location = (p[0], p[1], p[2] + h * math.sin(math.pi * u)); s._r(i, t)
def heart(r, d, loc, m, par=None):
    pts = [(r * math.sin(q) ** 3, r / 16 * (13 * math.cos(q) - 5 * math.cos(2 * q) - 2 * math.cos(3 * q) - math.cos(4 * q))) for q in (2 * math.pi * i / 36 for i in range(36))]
    return prism(pts[::-1], d, loc, m, par, .06)
class Hearts:
    def __init__(s, n=8): s.h = [heart(.3, .16, HIDE, M("FF4D6D")) for _ in range(n)]; hide(*s.h)
    def put(s, t, t0, c, r=2.2, up=2.6):
        for i, h in enumerate(s.h):
            v = (t - t0) * .7 - i / len(s.h)
            if v > 0: u = v % 1; h.location = (c[0] + (i * 3 % 8 / 3.5 - 1) * r * .75 + .2 * math.sin(t * 4 + i), c[1] - .3 * (i % 2), c[2] + up * u); h.scale = (max(.01, math.sin(math.pi * u) * 1.25),) * 3; h.rotation_euler = (0, .3 * math.sin(t * 5 + i), 0)
