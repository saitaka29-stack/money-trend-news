"""漫画ショートの追加部品：ギョッとした目、怒りまゆ、歯車、腕、声の時刻"""
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
def _q(i, q):
    j = int(q); p = P[i]; return p[-1][1] if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j)
def tt(i, ja, en, k=0):
    """i文目の、句番号.割合 の時刻（日本語, 英語）"""
    return S[i] + _q(i, ja if JA else en) + k
def floor(x, c, w=16, y=-2.5): return box((w, 15, .3), (x, y, -.15), M(c), bevel=0)
class Gyo:
    """白目に点の、ギョッとした目。on で出す"""
    def __init__(s, parent, y=-.47, z=1.47, k=1.1):
        s.o = empty((0, y, z), parent)
        for q in (-1, 1): ball(.175 * k, (q * .21 * k, -.03, 0), WHITE, s.o, (1, .5, 1.15)); ball(.045 * k, (q * .21 * k, -.13 * k, 0), EYE, s.o, seg=12)
    def on(s, v): s.o.scale = (1, 1, 1) if v else (.001,) * 3
class Brow:
    """怒りまゆ"""
    def __init__(s, parent, y=-.5, z=1.62, k=1.1, r=.035):
        s.o = empty((0, y, z), parent); [line([(q * .08 * k, -.04, -.03 * k), (q * .34 * k, 0, .1 * k)], r * k, EYE, s.o) for q in (-1, 1)]
    def on(s, v): s.o.scale = (1, 1, 1) if v else (.001,) * 3
def gear(r, n, col, parent=None, d=.16):
    """正面（-y）を向いた歯車"""
    o = empty((0, 0, 0), parent); c = M(col); cyl(r, d, (0, 0, 0), c, o, rot=(math.pi / 2, 0, 0)); cyl(r * .32, d * 1.3, (0, 0, 0), M("5A4632"), o, rot=(math.pi / 2, 0, 0), v=20)
    for i in range(n):
        q = 2 * math.pi * i / n; b = box((r * .34, d, r * .34), (r * 1.08 * math.cos(q), 0, r * 1.08 * math.sin(q)), c, o, .02); b.rotation_euler = (0, -q, 0)
    return o
class Limb:
    """2点をつなぐ腕"""
    def __init__(s, r, m): s.o = cyl(r, 1, (0, 0, 0), m, None, 0, v=20)
    def put(s, a, b):
        a, b = Vector(a), Vector(b); d = b - a; s.o.location = (a + b) / 2; s.o.scale = (1, 1, max(.01, d.length)); s.o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
class Tears:
    def __init__(s, parent, z=1.35, n=6): s.z = z; s.b = [ball(.075, (0, 0, -60), M("7FE0FF"), parent, (1, .6, 1.5), 14) for _ in range(n)]
    def set(s, t, v=True):
        for i, b in enumerate(s.b): u = (t * 1.5 + i * .37) % 1; q = -1 if i % 2 else 1; b.location = (q * (.3 + .5 * u), -.55, s.z - .5 * u + .55 * math.sin(math.pi * u)) if v else HIDE
def joined(parts):
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(); o.location = HIDE; return o.data
def inst(me, loc=HIDE): o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = loc; return o
def small(i):
    """群衆用の小さい人（1つの形にまとめて軽くする）"""
    c, h = M(CL[i % 6]), M(HR[i % 6]); p = [ball(.36, (0, 0, .5), c, None, (1, .85, 1.1), 16), ball(.37, (0, 0, 1.08), M(SKIN[i % 5]), seg=16), ball(.38, (0, .15, 1.2), h, None, (1, 1, .85), 16)]
    return joined(p + [ball(.065, (q * .15, -.35, 1.08), EYE, seg=8) for q in (-1, 1)])
def torus(r, r2, loc, m, parent=None, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=r2, location=loc, rotation=rot); return fin(bpy.context.object, m, parent)
def shk(t, a, g=.1, d=5): q = t - a; return g * math.exp(-q * d) * math.sin(q * 60) if q > 0 else 0
def dress(p, i, m):
    """服の色を変える（Person(i) の体の素材を差しかえる）"""
    for o in p.b.children:
        if o.type == "MESH" and o.data.materials and o.data.materials[0] == M(CL[i % 6]): o.data.materials[0] = m
