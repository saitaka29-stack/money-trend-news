"""写実寄りの場面の共通部品：ノード、かすみ、夕焼け空、小物を画面に固定する台（05・06で使用。見た目の元は04）"""
from kit import *
import numpy as np
from types import SimpleNamespace as NS
FONT, BRUSH = f"{W}/ShipporiMincho-ExtraBold.ttf", f"{W}/YujiSyuku-Regular.ttf"
class N:
    """ノードを短く書くための道具"""
    def __init__(s, tree): s.t = tree
    def n(s, kind, **k):
        x = s.t.nodes.new("ShaderNode" + kind)
        for a, b in k.items(): setattr(x, a, b)
        return x
    def put(s, sock, v):
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        else: sock.default_value = v
    def m(s, op, *a):
        x = s.n("Math", operation=op)
        for i, v in enumerate(a): s.put(x.inputs[i], v)
        return x.outputs[0]
    def mix(s, f, a, b):
        x = s.n("Mix", data_type="RGBA")
        for i, v in ((0, f), (6, a), (7, b)): s.put(x.inputs[i], srgb(v) if isinstance(v, str) else v)
        return x.outputs[2]
    def ramp(s, v, stops):
        x = s.n("ValToRGB"); e = x.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (p, c) in zip(e, stops): q.position = p; q.color = srgb(c) if isinstance(c, str) else (c, c, c, 1)
        s.put(x.inputs[0], v); return x.outputs[0]
    def noise(s, vec, scale, detail=2, w=None, rough=.55):
        x = s.n("TexNoise"); x.noise_dimensions = "4D" if w is not None else "3D"
        s.put(x.inputs["Vector"], vec); x.inputs["Scale"].default_value = scale; x.inputs["Detail"].default_value = detail; x.inputs["Roughness"].default_value = rough
        if w is not None: s.put(x.inputs["W"], w)
        return x.outputs[0]
    def scale(s, vec, v):
        x = s.n("VectorMath", operation="MULTIPLY"); s.put(x.inputs[0], vec); x.inputs[1].default_value = v; return x.outputs[0]

TIME = []; VAL = {}
def pos(q): return q.n("NewGeometry").outputs["Position"]
def sep(q, v): x = q.n("SeparateXYZ"); q.t.links.new(v, x.inputs[0]); return x.outputs
def tm(q): v = q.n("Value").outputs[0]; TIME.append(v); return v
def val(q, name): v = q.n("Value").outputs[0]; VAL.setdefault(name, []).append(v); return v
def setval(**k):
    for a, b in k.items():
        for v in VAL[a]: v.default_value = b
def settime(t):
    for v in TIME: v.default_value = t
FOG = NS(col="B98FA6", k=.0034)
def new(name, build, fog=True):
    """素材を作る。fog=True なら遠くほど空気の色に溶ける"""
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); q = N(t); sh = build(q)
    if fog:
        f = q.m("SUBTRACT", 1, q.m("EXPONENT", q.m("MULTIPLY", q.n("CameraData").outputs["View Distance"], -FOG.k)))
        e = q.n("Emission"); e.inputs[0].default_value = srgb(FOG.col); x = q.n("MixShader"); q.put(x.inputs[0], f); t.links.new(sh, x.inputs[1]); t.links.new(e.outputs[0], x.inputs[2]); sh = x.outputs[0]
    t.links.new(sh, q.n("OutputMaterial").inputs[0]); return m
def pbr(q, col, rough=.6, metal=0, bump=None, bs=.3, bd=.05, emit=None, es=0, spec=None):
    b = q.n("BsdfPrincipled"); i = b.inputs
    q.put(i["Base Color"], srgb(col) if isinstance(col, str) else col); q.put(i["Roughness"], rough); i["Metallic"].default_value = metal
    if spec is not None: i["Specular IOR Level"].default_value = spec
    if emit is not None: q.put(i["Emission Color"], srgb(emit) if isinstance(emit, str) else emit); q.put(i["Emission Strength"], es)
    if bump is not None:
        x = q.n("Bump"); x.inputs["Strength"].default_value = bs; x.inputs["Distance"].default_value = bd; q.put(x.inputs["Height"], bump); q.t.links.new(x.outputs[0], i["Normal"])
    return b.outputs[0]
def plain(name, col, rough=.6, **k): return new(name, lambda q: pbr(q, col, rough, **k))
def wood(name, a, b, sc_=(7, 7, .7), rough=.6): return new(name, lambda q: (lambda n: pbr(q, q.mix(n, a, b), rough, bump=n, bs=.35))(q.noise(q.scale(pos(q), sc_), 2.5, 2)))
def glow(name, col, key, k=1.): return new(name, lambda q: (lambda e: (q.put(e.inputs[0], srgb(col)), q.put(e.inputs[1], q.m("MULTIPLY", val(q, key), k)), e.outputs[0])[-1])(q.n("Emission")), fog=False)
def kanji(s, size, loc, m, parent=None, font=None, extrude=.008, rot=(math.pi / 2, 0, 0)):
    """1文字ずつ縦に並べた立体文字"""
    out = []
    for i, ch in enumerate(s):
        cu = bpy.data.curves.new("t", "FONT"); cu.body = ch; cu.size = size; cu.extrude = extrude; cu.align_x = cu.align_y = "CENTER"; cu.font = bpy.data.fonts.load(font or FONT, check_existing=True)
        o = bpy.data.objects.new("t", cu); sc.collection.objects.link(o); cu.materials.append(m); o.location = (loc[0], loc[1], loc[2] - i * size * .98); o.rotation_euler = rot; o.parent = parent; out.append(o)
    return out
def setv(o, x, y, z): o.data.vertices.foreach_set("co", np.stack([x, y, z], -1).astype(np.float32).ravel()); o.data.update()
def hide(objs, h):
    for o in objs: o.hide_render = h
def tree_objs(root): return [o for o in root.children_recursive]
# 画面に固定する台：x=右, z=上, -y=手前。カメラから DEP の距離に置く
rig = empty(); stand = empty((0, 0, -10), rig); stand.rotation_euler = (-math.pi / 2, 0, 0)
def look2(tg, ps, lens=50):
    look(tg, ps); cd.lens = lens; rig.location = cam.location; rig.rotation_euler = cam.rotation_euler; s = 50 / lens; stand.scale = (s, s, 1)
def shot(t, shots):
    """[(開始, [(時刻, 注視点, カメラ位置), ...], レンズ), ...]"""
    a, ks, ln = [x for x in shots if t >= x[0] - 1e-6][-1]
    look2(keyed(t, [(u, b) for u, b, _ in ks]), keyed(t, [(u, c) for u, _, c in ks]), ln)
def sky(stops, cloud="FFF1DC", puff="EE8E8C", power=.95, sun=None):
    """夕焼け・朝焼けの空。sun=(方向, 色) で太陽のにじみを足す（強さは setval(sunglow=)）"""
    wt = wd.node_tree; q = N(wt); d = q.n("TexCoord").outputs["Generated"]; s = sep(q, d); z = s[2]
    base = q.ramp(q.m("MULTIPLY", z, 1.6), stops); pl = q.n("CombineXYZ"); den = q.m("ADD", q.m("MAXIMUM", z, 0), .13)
    for i in (0, 1): q.put(pl.inputs[i], q.m("DIVIDE", s[i], den))
    cz = val(q, "skyw"); ci = q.ramp(q.noise(q.scale(pl.outputs[0], (.5, 2.3, 1)), 1.1, 5, cz, .62), [(.47, 0.), (.75, 1.)])
    c = q.mix(q.m("MULTIPLY", q.m("MULTIPLY", ci, .75), q.ramp(z, [(.01, 0.), (.08, 1.)])), base, cloud)
    pk = q.m("MULTIPLY", q.ramp(q.noise(q.scale(d, (3.2, 3.2, 12)), 1.5, 5, cz, .5), [(.6, 0.), (.68, 1.)]), q.ramp(z, [(.03, 0.), (.09, 1.), (.3, 1.), (.42, 0.)]))
    c = q.mix(q.m("MULTIPLY", pk, .85), c, puff)
    if sun:
        dt = q.n("VectorMath", operation="DOT_PRODUCT"); q.put(dt.inputs[0], d); dt.inputs[1].default_value = Vector(sun[0]).normalized(); k = q.m("MAXIMUM", dt.outputs["Value"], 0)
        g = q.m("ADD", q.m("MULTIPLY", q.m("POWER", k, 60), .55), q.m("ADD", q.m("MULTIPLY", q.m("POWER", k, 900), .8), q.m("MULTIPLY", q.m("GREATER_THAN", k, .99965), 3)))
        a = q.n("Mix", data_type="RGBA", blend_type="ADD"); q.put(a.inputs[0], q.m("MULTIPLY", g, val(q, "sunglow"))); q.put(a.inputs[6], c); a.inputs[7].default_value = srgb(sun[1]); a.clamp_result = False; a.clamp_factor = False; c = a.outputs[2]
    wt.links.new(c, bg.inputs[0]); bg.inputs[1].default_value = power
def sunlamp(direction, energy, col, angle=.05):
    su = bpy.data.lights.new("sun", "SUN"); su.energy = energy; su.color = col; su.angle = angle; o = bpy.data.objects.new("sun", su); sc.collection.objects.link(o); o.rotation_euler = Vector(direction).to_track_quat("-Z", "Y").to_euler(); return su
def mesh(name, v, f, m, parent=None, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, p)) for p in v], [], f); me.update(); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    me.materials.append(m); o.parent = parent
    if smooth: me.shade_smooth()
    return o
def grid(nx, ny): return [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)]
def curve(x): return .0032 * x * x * (1 + .13 * abs(x))          # 横木のそり
def beam(L, y0, y1, z0, z1, m, parent, slant=.25, bevel=.03, n=33):
    """左右にそり上がる横木"""
    v = []; f = []
    for i in range(n):
        u = -1 + 2 * i / (n - 1)
        for y, z, s in ((y0, z0, 0), (y1, z0, 0), (y1, z1, slant), (y0, z1, slant)): x = u * (L / 2 + s); v.append((x, y, z + curve(x)))
    for i in range(n - 1):
        a = i * 4; f += [(a + k, a + 4 + k, a + 4 + (k + 1) % 4, a + (k + 1) % 4) for k in range(4)]
    f += [(0, 1, 2, 3), tuple((n - 1) * 4 + k for k in (3, 2, 1, 0))]
    o = mesh("beam", v, f, m, parent, False)
    if bevel: d = o.modifiers.new("b", "BEVEL"); d.width = bevel; d.segments = 2; d.limit_method = "ANGLE"
    return o
def ridge(y, x0, x1, H, seed, peaks, m):
    nx, ny = 150, 22; rg = np.random.default_rng(seed); X_ = np.linspace(x0, x1, nx); v = []; ph = rg.uniform(0, 6.28, 12)
    for j in range(ny):
        for i, x in enumerate(X_):
            w = j / (ny - 1) * 2 - 1; e = max(0, 1 - abs(2 * i / (nx - 1) - 1) ** 3)
            h = sum(p * math.exp(-((x - c) / s) ** 2) for c, s, p in peaks) + .05 * sum(math.sin(x * f + ph[k] + j * .6) / (1 + k * .5) for k, f in enumerate((.09, .17, .31, .55, .9, 1.4)))
            h2 = H * max(0, h) * e * max(0, 1 - abs(w) ** 1.5) * (1 + .07 * math.sin(x * .7 + j * 2.1 + ph[7])); v.append((x, y + w * 28, h2 - .6))
    mesh("ridge", v, grid(nx, ny), m)
# ---------- 速い基本形（物が千個を超えると標準の作成命令は極端に遅い。同じ形は使い回す） ----------
_g = {}
def _put(key, make, m, loc, parent, bevel=0, rot=(0, 0, 0), smooth=True):
    key = (*key, m.name)
    if key not in _g:
        v, f = make(); me = bpy.data.meshes.new("g"); me.from_pydata(v, [], f); me.update(); me.materials.append(m)
        if smooth: me.shade_smooth()
        _g[key] = me
    o = bpy.data.objects.new("g", _g[key]); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.parent = parent
    if bevel: d = o.modifiers.new("b", "BEVEL"); d.width = bevel; d.segments = 2; d.limit_method = "ANGLE"
    return o
def box(size, loc, m, parent=None, bevel=.04):
    def mk():
        a, b, c = (x / 2 for x in size); v = [(x * a, y * b, z * c) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
        return v, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    return _put(("b", *size), mk, m, loc, parent, bevel, smooth=bool(bevel))
def cyl(r, h, loc, m, parent=None, bevel=.02, rot=(0, 0, 0), v=32):
    def mk():
        p = [(r * math.cos(2 * math.pi * i / v), r * math.sin(2 * math.pi * i / v), z) for z in (-h / 2, h / 2) for i in range(v)]
        return p, [(i, (i + 1) % v, v + (i + 1) % v, v + i) for i in range(v)] + [tuple(range(v - 1, -1, -1)), tuple(range(v, 2 * v))]
    o = _put(("c", r, h, v), mk, m, loc, parent, bevel, rot)
    if not bevel: o.data.shade_auto_smooth(angle=.8) if hasattr(o.data, "shade_auto_smooth") else None
    return o
def ball(r, loc, m, parent=None, scale=(1, 1, 1), seg=24):
    def mk():
        n = seg // 2; p = [(0, 0, r)] + [(r * math.sin(math.pi * j / n) * math.cos(2 * math.pi * i / seg), r * math.sin(math.pi * j / n) * math.sin(2 * math.pi * i / seg), r * math.cos(math.pi * j / n)) for j in range(1, n) for i in range(seg)] + [(0, 0, -r)]
        f = [(0, 1 + i, 1 + (i + 1) % seg) for i in range(seg)] + [(1 + j * seg + i, 1 + (j + 1) * seg + i, 1 + (j + 1) * seg + (i + 1) % seg, 1 + j * seg + (i + 1) % seg) for j in range(n - 2) for i in range(seg)]
        q = 1 + (n - 2) * seg; return p, f + [(q + i, len(p) - 1, q + (i + 1) % seg) for i in range(seg)]
    o = _put(("s", r, seg), mk, m, loc, parent); o.scale = scale; return o
