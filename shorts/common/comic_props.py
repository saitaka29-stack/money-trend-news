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
