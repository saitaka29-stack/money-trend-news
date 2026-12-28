"""07〜09で使う部品：舞台の切り替え（stage/shots）、人、氷、船、波、ヤシ、パイナップル、ニンジン。
場所ごとに stage(i) を作り、物はその子にして手前の座標で置く。照明は映っている場所へ動かすので、場所を増やしても重くならない。"""
from kit import *
NAVY, DARK, GOLD, SKIN = mat("22304F", .5), mat("1A2138", .6), mat("FFBE1A", .22, .85), mat("FFD9B3", .5)
WOOD, WOOD2, STEEL = mat("A9673A", .7), mat("7A4526", .7), mat("C5CEDC", .3, .6)
GLOW, YEL, RED = mat("FFF2C2", .4, emit=1.2), mat("FFE03A", .4, emit=1.4), mat("E5383B", .35, coat=.4)
GAP = 80
def stage(i): return empty((GAP * i, 0, 0))
def at(i, p): return (GAP * i + p[0], p[1], p[2])
RIG = empty()
def lamp(loc, target, size, power, col):
    l = bpy.data.lights.new("a", "AREA"); l.size = size; l.energy = power; l.color = col
    o = bpy.data.objects.new("a", l); sc.collection.objects.link(o); o.location = loc; o.parent = RIG
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return l
KEY = lamp((-5, -9, 11), (0, 0, 1.5), 4, 1150, (1, .93, .84)); FILL = lamp((7, -8, 5), (0, 0, 1.5), 5, 500, (.84, .91, 1))
def shot(t, shots):
    """[(開始, 場所, (見る点, カメラ), (見る点, カメラ)), ...] ひとつの場面の間、ゆっくり動く。戻り値=場所の番号"""
    n = max(i for i, s in enumerate(shots) if i == 0 or t >= s[0]); a, st, c0, c1 = shots[n]
    b = shots[n + 1][0] if n + 1 < len(shots) else END; u = cl((t - a) / (b - a)); u = u * (2 - u)
    look(at(st, mix(c0[0], c1[0], u)), at(st, mix(c0[1], c1[1], u))); RIG.location = (GAP * st, 0, 0); return n
def wall(p, col, y=9, emit=.5): return box((60, .2, 46), (0, y, 8), mat(col, .9, emit=emit), p, 0)
def floor(p, col, rough=.8): return box((60, 40, .3), (0, 4, -.15), mat(col, rough), p, 0)
def alpha(col, a, rough=.08):
    m = bpy.data.materials.new("al"); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs
    b["Base Color"].default_value = srgb(col); b["Alpha"].default_value = a; b["Roughness"].default_value = rough; return m
def mesh(vs, fs, m, parent=None, loc=(0, 0, 0)):
    me = bpy.data.meshes.new("m"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("m", me); sc.collection.objects.link(o); o.location = loc
    return fin(o, m, parent)
def tube(rings, m, parent=None, loc=(0, 0, 0), n=28, cap=True):
    """rings = [(中心x, 高さz, 半径), ...]"""
    vs = [(x + r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for x, z, r in rings for k in range(n)]
    fs = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(len(rings) - 1) for k in range(n)]
    if cap: fs += [tuple(range(n - 1, -1, -1)), tuple(range((len(rings) - 1) * n, len(rings) * n))]
    return mesh(vs, fs, m, parent, loc)
def spikes(items, m, parent=None, n=5):
    """トゲや葉をまとめて1つの形にする。items = [(根元, 向き, 半径, 長さ), ...]"""
    vs, fs = [], []
    for p, d, r, h in items:
        p, d = Vector(p), Vector(d).normalized(); u = d.orthogonal().normalized(); v = d.cross(u); b = len(vs)
        vs += [tuple(p + (u * math.cos(2 * math.pi * k / n) + v * math.sin(2 * math.pi * k / n)) * r) for k in range(n)] + [tuple(p + d * h)]
        fs += [(b + k, b + (k + 1) % n, b + n) for k in range(n)]
    o = mesh(vs, fs, m, parent); o.data.shade_flat(); return o
def star(m=YEL, parent=None, k=1):
    r = empty(parent=parent); prism([(math.sin(math.pi * i / 4) * (.3 if i % 2 == 0 else .09) * k, math.cos(math.pi * i / 4) * (.3 if i % 2 == 0 else .09) * k) for i in range(8)], .08 * k, (0, 0, 0), m, r, .01); return r
def put(o, loc, s=None, rot=None):
    o.location = loc
    if s is not None: o.scale = (max(.001, s),) * 3 if not isinstance(s, tuple) else s
    if rot is not None: o.rotation_euler = rot
def person(p, shirt, hat=None, col="4A3226", girl=False):
    """hat: None=髪 / cap / straw / top / chef。戻り値=(本体, 顔, 両手)。身長約1.9、-y向き"""
    r = empty(parent=p); ball(.5, (0, 0, .6), mat(shirt, .5), r, (1, .85, 1.2), 32); ball(.46, (0, 0, 1.42), SKIN, r, seg=32); h = mat(col, .6)
    ball(.475, (0, .06, 1.56), h, r, (1, .97, .78), 32)
    if girl: [ball(.17, (q * .46, .1, 1.35), h, r, (1, 1, 1.5)) for q in (-1, 1)]
    if hat == "straw": cyl(.72, .06, (0, .02, 1.72), mat("E9BE5B", .7), r); ball(.42, (0, .02, 1.76), mat("E9BE5B", .7), r, (1, 1, .75))
    if hat == "top": cyl(.62, .06, (0, .02, 1.78), DARK, r); cyl(.4, .62, (0, .02, 2.1), DARK, r, .03); cyl(.41, .12, (0, .02, 1.88), RED, r, .01)
    if hat == "cap": ball(.48, (0, .03, 1.6), mat(col, .5), r, (1, 1, .74), 32); box((.6, .3, .07), (0, -.42, 1.66), mat(col, .5), r, .03)
    if hat == "chef": cyl(.36, .3, (0, .02, 1.9), WHITE, r, .03); ball(.42, (0, .02, 2.15), WHITE, r, (1, 1, .6))
    hands = [ball(.14, (q * .56, -.14, .78), SKIN, r) for q in (-1, 1)]
    for q in (-1, 1): ball(.17, (q * .22, -.06, .1), NAVY, r, (1, 1.4, .7))
    return r, Face(r, 0, -.42, 1.34, 1.0), hands
def icecube(p, face=True, hat=False):
    r = empty(parent=p); m = mat("BFE8FF", .08, coat=1, emit=.22); box((1, 1, 1), (0, 0, .5), m, r, .15)
    w = mat("F4FCFF", .2, emit=.5); box((.05, .03, .34), (-.33, -.5, .68), w, r, .01).rotation_euler = (0, .5, 0); box((.05, .03, .18), (-.22, -.5, .74), w, r, .01).rotation_euler = (0, .5, 0)
    f = Face(r, 0, -.5, .5, .95) if face else None; h = None
    if hat:
        h = empty((0, 0, 1), r); cyl(.36, .2, (0, 0, .08), NAVY, h, .03); ball(.44, (0, 0, .24), WHITE, h, (1, 1, .42), 32); box((.5, .3, .05), (0, -.36, .02), DARK, h, .02); cyl(.09, .05, (0, -.37, .13), GOLD, h, .01, (math.pi / 2, 0, 0))
    return (r, f, h) if hat else (r, f)
def waves(p, rows=7, cols=("2F8FD6", "3FA3E6", "2A82C6"), y0=-3.2, dy=1.15, z=0):
    out = []
    for j in range(rows):
        n = 160; w = 34; pts = [(-w / 2 + w * i / n, .2 * math.sin(2 * math.pi * i / 10)) for i in range(n + 1)] + [(w / 2, -2.2), (-w / 2, -2.2)]
        out.append(prism(pts, dy + .1, (0, y0 + j * dy, z + j * .05), mat(cols[j % len(cols)], .35, coat=.4), p, 0))
    return out
def wave_move(ws, t, z=0):
    for j, w in enumerate(ws): w.location.x = (t * (.5 if j % 2 else -.5) + j * .7) % 2.125 - 1; w.location.z = z + j * .05 + .06 * math.sin(t * 2.2 + j)
def ship(p, steam=False):
    r = empty(parent=p); h = mat("33415F" if steam else "A9562F", .5); prism([(-2.5, 1.25), (-2.2, .1), (-1.7, -.55), (1.6, -.55), (2.3, .2), (2.9, 1.45), (1.9, 1.1), (-1.6, 1.0)], 1.7, (0, 0, 0), h, r, .08)
    prism([(-2.38, .55), (-2.32, .38), (2.42, .38), (2.52, .55)], 1.74, (0, 0, 0), mat("FFF3DC", .5), r, .01)
    if steam:
        for x in (-1.5, -.75): cyl(.24, 1.7, (x, .35, 1.9), RED, r, .02); cyl(.25, .25, (x, .35, 2.65), DARK, r, .02)
    else:
        for x, k in ((-1.45, .85), (1.6, .75)):
            cyl(.07, 4.1 * k, (x, .45, 1 + 2.05 * k), WOOD2, r, .01); s = mat("FFF7E8", .8)
            prism([(-.85 * k, 0), (.85 * k, 0), (.65 * k, 1.35 * k), (-.65 * k, 1.35 * k)], .08, (x, .3, 1.75), s, r, .03); prism([(-.62 * k, 0), (.62 * k, 0), (.4 * k, .95 * k), (-.4 * k, .95 * k)], .08, (x, .3, 1.85 + 1.4 * k), s, r, .03)
        prism([(0, 0), (.6, .16), (0, .34)], .05, (-1.45, .45, 4.35), RED, r, .01)
    return r
def palm(p, loc, k=1, lean=.7):
    r = empty(loc, p); r.scale = (k,) * 3; line([(lean * (i / 8) ** 2, 0, 3.4 * i / 8) for i in range(9)], .15, mat("9A6B43", .8), r); g = mat("35A85A", .6)
    for i in range(8):
        a = 2 * math.pi * i / 8; e = empty((lean, 0, 3.45), r); e.rotation_euler = (0, .38, a); ball(.8, (.72, 0, 0), g, e, (1, .26, .09))
    for q in (-1, 1): ball(.17, (lean + q * .17, -.18, 3.22), WOOD2, r)
    return r
def pineapple(p, face=True, crown=False):
    """高さ約2.3。根元が原点"""
    r = empty(parent=p); ball(.64, (0, 0, .8), mat("F6B21B", .45, coat=.3), r, (1, 1, 1.25), 36); it = []
    for j in range(1, 9):
        th = math.pi * j / 9; n = max(4, round(13 * math.sin(th)))
        for i in range(n):
            a = 2 * math.pi * (i + .5 * (j % 2)) / n; d = (math.sin(th) * math.cos(a), math.sin(th) * math.sin(a), math.cos(th))
            if face and d[1] < -.45 and -.42 < d[2] < .42: continue
            it.append(((.62 * d[0], .62 * d[1], .8 + .775 * d[2]), d, .11, .1))
    spikes(it, mat("D9820F", .5), r, 4); L = []
    for ring, (n, tilt, h) in enumerate(((9, .95, .62), (8, .6, .8), (6, .3, .95), (3, .1, 1.05))):
        for i in range(n): a = 2 * math.pi * (i + ring * .37) / n; L.append(((.13 * math.cos(a), .13 * math.sin(a), 1.5), (math.sin(tilt) * math.cos(a), math.sin(tilt) * math.sin(a), math.cos(tilt)), .13, h))
    spikes(L, mat("2FA35B", .5), r, 4); f = Face(r, 0, -.6, .84, 1.05) if face else None; c = None
    if crown:
        c = empty((0, 0, 2.02), r); n = 40; vs = [(.42 * math.cos(2 * math.pi * k / n), .42 * math.sin(2 * math.pi * k / n), 0) for k in range(n)] + [(.5 * math.cos(2 * math.pi * k / n), .5 * math.sin(2 * math.pi * k / n), .28 + .3 * abs(((k % 8) / 4) - 1)) for k in range(n)]
        o = mesh(vs, [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)], GOLD, c); d = o.modifiers.new("s", "SOLIDIFY"); d.thickness = .06
        for i in range(5): a = 2 * math.pi * i / 5 - math.pi / 2; ball(.075, (.51 * math.cos(a), .51 * math.sin(a), .62), RED, c, seg=12)
    return (r, f, c) if crown else (r, f)
ORANGE = mat("FF8420", .4, coat=.3)
def carrot(p, bend=0, broken=False, face=True, k=1):
    """葉が上、先が下。高さ約2（葉を除く）。先が原点"""
    r = empty(parent=p); N_ = 16; R = []
    for i in range(N_ + 1):
        u = i / N_
        if broken and u < .42: continue
        q = .05 + .43 * u ** .62 if u < .93 else .47 * math.sqrt(max(.02, 1 - ((u - .93) / .075) ** 2)); R.append((bend * math.sin(math.pi * u * 1.25), 2 * u, q))
    tube(R, ORANGE, r); g = []; tx = R[-1][0]; lm = mat("3DAA4B", .6)
    for i in range(9): a = 2 * math.pi * i / 9; g.append(((tx, 0, 1.95), (.45 * math.cos(a), .45 * math.sin(a), 1), .1, .75 + .2 * (i % 2)))
    spikes(g, lm, r, 5); dk = mat("D9640F", .6)
    for z, q in ((.75, -1), (1.05, 1), (1.72, -1)):
        if not (broken and z < 1): j = min(range(len(R)), key=lambda i: abs(R[i][1] - z)); x, _, a = R[j]; box((.2, .05, .035), (x + q * a * .55, -a * .84, z), dk, r, .01)
    j = min(range(len(R)), key=lambda i: abs(R[i][1] - 1.42)); f = Face(r, R[j][0], -R[j][2] + .02, 1.42, .82) if face else None; r.scale = (k,) * 3; return r, f
def mini(p, face=True):
    """ベビーキャロット。高さ約1.1、底が原点"""
    r = empty(parent=p); R = [(0, .55 + .55 * math.sin(a), .3 * max(.03, math.cos(a)) ** .42) for a in (math.pi * (i / 16 - .5) for i in range(17))]; tube(R, ORANGE, r); return r, (Face(r, 0, -.27, .66, .72) if face else None)
def pack(r):
    c = bpy.data.collections.new("k")
    for o in [r, *r.children_recursive]:
        for q in list(o.users_collection): q.objects.unlink(o)
        c.objects.link(o)
    r.parent = None; return c
def inst(c, p, loc=(0, 0, 0)): o = empty(loc, p); o.instance_type = "COLLECTION"; o.instance_collection = c; return o
def cloud(p, loc, k=1):
    m = mat("FFFFFF", .8, emit=.55); [ball(.6 * k * s, (loc[0] + dx * k, loc[1], loc[2] + dz * k), m, p, (1, .5, .8)) for dx, dz, s in ((-.7, 0, .8), (0, .2, 1.15), (.75, 0, .9))]
