"""海に立つ大鳥居。写実寄り・24fps。z=0 が海面、BED が海の底。
FRONT より手前の海と地面を消すと、横から見た断面図になる。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
import numpy as np
BED = -2.6
FONT = f"{W}/ShipporiMincho-ExtraBold.ttf"

# ---------- かすみ（空気と水中）を全素材に重ねる ----------
FG = bpy.data.node_groups.new("fog", "ShaderNodeTree")
FG.interface.new_socket("S", in_out="INPUT", socket_type="NodeSocketShader"); FG.interface.new_socket("W", in_out="INPUT", socket_type="NodeSocketFloat"); FG.interface.new_socket("S", in_out="OUTPUT", socket_type="NodeSocketShader")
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
g = N(FG); gi, go = FG.nodes.new("NodeGroupInput"), FG.nodes.new("NodeGroupOutput")
def val(): return g.n("Value").outputs[0]
V_UNDER, V_FRONT = val(), val()
vd = g.n("CameraData").outputs["View Distance"]; px = g.n("SeparateXYZ"); g.t.links.new(g.n("NewGeometry").outputs["Position"], px.inputs[0])
under = g.m("MULTIPLY", g.m("LESS_THAN", px.outputs[2], .0), gi.outputs[1])     # 海面そのものには水中のかすみをかけない
wd_ = g.m("ADD", g.m("MULTIPLY", vd, V_UNDER), g.m("MULTIPLY", g.m("MAXIMUM", g.m("SUBTRACT", px.outputs[1], V_FRONT), 0), g.m("SUBTRACT", 1, V_UNDER)))
ex = g.m("ADD", g.m("MULTIPLY", g.m("MULTIPLY", vd, .0034), g.m("SUBTRACT", 1, under)), g.m("MULTIPLY", g.m("MULTIPLY", wd_, .062), under))
fac = g.m("SUBTRACT", 1, g.m("EXPONENT", g.m("MULTIPLY", ex, -1)))
em = g.n("Emission"); g.put(em.inputs[0], g.mix(under, "B98FA6", "256F7C"))
mx = g.n("MixShader"); g.put(mx.inputs[0], fac); g.t.links.new(gi.outputs[0], mx.inputs[1]); g.t.links.new(em.outputs[0], mx.inputs[2]); g.t.links.new(mx.outputs[0], go.inputs[0])

def new(name, build, fog=True):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); q = N(t)
    sh = build(q); o = q.n("OutputMaterial")
    if fog: f = q.n("Group", node_tree=FG); t.links.new(sh, f.inputs[0]); q.put(f.inputs[1], q.n("NewGeometry").outputs["Backfacing"] if name == "sea" else 1.); sh = f.outputs[0]
    t.links.new(sh, o.inputs[0]); return m
def pos(q): return q.n("NewGeometry").outputs["Position"]
def pbr(q, col, rough=.6, metal=0, bump=None, bs=.3, bd=.05, emit=None, es=0, spec=None):
    b = q.n("BsdfPrincipled"); i = b.inputs
    q.put(i["Base Color"], srgb(col) if isinstance(col, str) else col); q.put(i["Roughness"], rough); i["Metallic"].default_value = metal
    if spec is not None: i["Specular IOR Level"].default_value = spec
    if emit is not None: q.put(i["Emission Color"], srgb(emit) if isinstance(emit, str) else emit); q.put(i["Emission Strength"], es)
    if bump is not None:
        x = q.n("Bump"); x.inputs["Strength"].default_value = bs; x.inputs["Distance"].default_value = bd; q.put(x.inputs["Height"], bump); q.t.links.new(x.outputs[0], i["Normal"])
    return b.outputs[0]
TIME = []          # 時刻を入れるノード
def tm(q): v = q.n("Value").outputs[0]; TIME.append(v); return v
def caustic(q, p):
    """水底にゆれる光の網（軽いノイズの尾根を使う）"""
    v = q.noise(q.scale(p, (1, 1, .25)), 1.5, 0, q.m("MULTIPLY", tm(q), .55))
    return q.m("MULTIPLY", q.m("POWER", q.m("MAXIMUM", 0, q.m("SUBTRACT", 1, q.m("ABSOLUTE", q.m("MULTIPLY", q.m("SUBTRACT", v, .5), 5)))), 5), 1.)
def lacquer(q):
    p = pos(q); z = q.n("SeparateXYZ"); q.t.links.new(p, z.inputs[0]); n = q.noise(q.scale(p, (3, 3, .5)), 1.4, 2); fine = q.noise(q.scale(p, (9, 9, .8)), 2, 3)
    red = q.mix(fine, "9C1806", "D23614")
    wear = q.m("ADD", z.outputs[2], q.m("MULTIPLY", q.m("SUBTRACT", n, .5), 1.5))
    k = q.ramp(q.m("DIVIDE", q.m("ADD", wear, 2.6), 5), [(.5, 1.), (.72, 0.)])
    low = q.mix(q.ramp(q.noise(p, 7, 2), [(.42, 0.), (.62, 1.)]), "33261D", "5F5040")
    c = q.mix(k, red, low)
    un = q.m("LESS_THAN", z.outputs[2], -.05)
    return pbr(q, c, q.m("ADD", .38, q.m("MULTIPLY", k, .45)), bump=q.m("ADD", fine, q.m("MULTIPLY", q.noise(p, 9, 3), k)), bs=.35, bd=.04, emit="9FE8DC", es=q.m("MULTIPLY", q.m("MULTIPLY", caustic(q, p), un), .16))
RED = new("lacquer", lacquer)
BARK = new("bark", lambda q: pbr(q, q.mix(q.noise(q.scale(pos(q), (1, 6, 14)), 3, 3), "2A211C", "5B4A3E"), .85, bump=q.noise(q.scale(pos(q), (1, 6, 14)), 3, 3), bs=.6))
DARK = new("dark", lambda q: pbr(q, "1C1613", .35)); GOLD = new("gold", lambda q: pbr(q, "E0AE4A", .3, 1, emit="E0AE4A", es=.25))
COPPER = new("copper", lambda q: pbr(q, q.mix(q.noise(pos(q), 2), "4F7F6C", "86AC94"), .6))
WOODIN = new("woodin", lambda q: pbr(q, "4A3020", .8))
HOT = []           # 見えない部分を光らせる強さ
def hot(q): v = q.n("Value").outputs[0]; HOT.append(v); return v
def stone(q):
    r = q.n("ObjectInfo").outputs["Random"]; n = q.noise(pos(q), 6, 2)
    return pbr(q, q.mix(n, q.mix(r, "6F6A66", "A79C8E"), q.mix(r, "9A948C", "D8CDBB")), .75, bump=n, bs=.4, emit="FFB45A", es=q.m("MULTIPLY", hot(q), .32))
STONE = new("stone", stone)
SLAB = new("slab", lambda q: pbr(q, q.mix(q.noise(pos(q), 5, 2), "77736C", "B5B0A4"), .8, bump=q.noise(pos(q), 8, 2), emit="9FE8DC", es=q.m("MULTIPLY", caustic(q, pos(q)), .5)))
PINE = new("pine", lambda q: pbr(q, q.mix(q.noise(q.scale(pos(q), (7, 7, .7)), 2.5, 2), "7A4C2A", "D29A5C"), .7, bump=q.noise(q.scale(pos(q), (7, 7, .7)), 2.5, 2), bs=.5, emit="FFA545", es=q.m("MULTIPLY", hot(q), .34)))
RING = new("ring", lambda q: (lambda e: (e.inputs[0].__setattr__("default_value", srgb("FFD27A")), q.put(e.inputs[1], hot(q)), e.outputs[0])[-1])(q.n("Emission")), fog=False)
def sand(q):
    p = pos(q); n = q.noise(p, 1.2, 2); rip = q.noise(q.scale(p, (.6, 3.2, 1)), 1.6, 2)
    return pbr(q, q.mix(n, "8E8468", "CFC39C"), .95, bump=rip, bs=.6, bd=.15, emit="A8F0E0", es=q.m("MULTIPLY", caustic(q, p), .75))
SAND = new("sand", sand)
def earth(q):
    p = pos(q); z = q.n("SeparateXYZ"); q.t.links.new(p, z.inputs[0]); w = q.m("ADD", z.outputs[2], q.m("MULTIPLY", q.noise(q.scale(p, (.35, 1, 1)), 1, 3), .9))
    c = q.ramp(q.m("DIVIDE", q.m("ADD", w, 16), 14), [(0, "2B2220"), (.35, "3E3029"), (.42, "54402F"), (.62, "5E4934"), (.68, "7B6243"), (.88, "88704E"), (.95, "A8966E")])
    gr = q.noise(p, 9, 2); return pbr(q, q.mix(q.m("MULTIPLY", gr, .55), c, "1E1714"), .95, bump=gr, bs=.7, bd=.08, spec=.1)
EARTH = new("earth", earth)
SEE = []           # 水面を下から見たときの透け具合
def see(q): v = q.n("Value").outputs[0]; SEE.append(v); return v
def sea(q):
    p = pos(q); t = tm(q)
    h = q.m("ADD", q.noise(q.scale(p, (.8, 1.7, 1)), .9, 2, q.m("MULTIPLY", t, .35)), q.m("MULTIPLY", q.noise(q.scale(p, (1, 2.2, 1)), 3.6, 1, q.m("MULTIPLY", t, .7)), .3))
    top = pbr(q, "2B4145", .09, bump=h, bs=.75, bd=.28)
    low = q.n("Emission"); q.put(low.inputs[0], q.mix(q.ramp(h, [(.5, 0.), (.85, 1.)]), "2F8C94", "D9FFF0")); low.inputs[1].default_value = .9
    tr = q.n("MixShader"); q.put(tr.inputs[0], see(q)); q.t.links.new(low.outputs[0], tr.inputs[1]); q.t.links.new(q.n("BsdfTransparent").outputs[0], tr.inputs[2])
    m = q.n("MixShader"); q.t.links.new(q.n("NewGeometry").outputs["Backfacing"], m.inputs[0]); q.t.links.new(top, m.inputs[1]); q.t.links.new(tr.outputs[0], m.inputs[2]); return m.outputs[0]
SEA = new("sea", sea)
def glass(q):
    a = q.n("BsdfTransparent"); a.inputs[0].default_value = (.62, .87, .88, 1); b = q.n("Emission"); b.inputs[0].default_value = srgb("3B929B"); b.inputs[1].default_value = .8
    m = q.n("MixShader"); m.inputs[0].default_value = .2; q.t.links.new(a.outputs[0], m.inputs[1]); q.t.links.new(b.outputs[0], m.inputs[2]); return m.outputs[0]
GLASS = new("glass", glass, fog=False)
def hill(q):
    n = q.noise(pos(q), .5, 2); return pbr(q, q.mix(q.ramp(n, [(.35, 0.), (.65, 1.)]), "101A16", "3C4A30"), .95, bump=n, bs=1, bd=1.2, spec=.1)
HILL = new("hill", hill)
OPEN = []          # 横木の前板を消す半径
def board(q):
    p = pos(q); s = q.n("SeparateXYZ"); q.t.links.new(p, s.inputs[0]); v = q.n("Value").outputs[0]; OPEN.append(v)
    d = q.m("SUBTRACT", q.m("ADD", q.m("ABSOLUTE", s.outputs[0]), q.m("MULTIPLY", q.noise(p, 2.5, 3), .5)), v)
    e = q.n("Emission"); e.inputs[0].default_value = srgb("FFC765"); e.inputs[1].default_value = 2.2
    a = q.n("MixShader"); q.put(a.inputs[0], q.m("LESS_THAN", d, .09)); q.t.links.new(lacquer(q), a.inputs[1]); q.t.links.new(e.outputs[0], a.inputs[2])
    b = q.n("MixShader"); q.put(b.inputs[0], q.m("LESS_THAN", d, 0)); q.t.links.new(a.outputs[0], b.inputs[1]); q.t.links.new(q.n("BsdfTransparent").outputs[0], b.inputs[2]); return b.outputs[0]
BOARD = new("board", board)

# ---------- 形 ----------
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
def trunk(x0, y0, x1, y1, z0, z1, r0, r1, m, parent, wob=.05, seed=0):
    """自然木のような、少しゆらいだ柱"""
    nz, na = 28, 36; v = []; rg = np.random.default_rng(seed); ph = rg.uniform(0, 6.28, 6)
    for i in range(nz):
        u = i / (nz - 1); r = r0 + (r1 - r0) * u + .16 * r0 * math.exp(-u * 14)
        for k in range(na):
            a = 2 * math.pi * k / na; q = r * (1 + wob * (math.sin(3 * a + ph[0] + u * 3) * .5 + math.sin(2 * a + ph[1] - u * 5) * .5 + .6 * math.sin(u * 9 + ph[2] + a)))
            v.append((x0 + (x1 - x0) * u + q * math.cos(a), y0 + (y1 - y0) * u + q * math.sin(a), z0 + (z1 - z0) * u))
    f = [(j * na + k, j * na + (k + 1) % na, (j + 1) * na + (k + 1) % na, (j + 1) * na + k) for j in range(nz - 1) for k in range(na)] + [tuple(range(na - 1, -1, -1)), tuple((nz - 1) * na + k for k in range(na))]
    return mesh("trunk", v, f, m, parent)
tor = empty(); PX, SY = 3.45, 1.75
rings = []
for q in (-1, 1):
    trunk(q * PX, 0, q * (PX - .22), 0, BED, 6.75, .66, .5, RED, tor, seed=q + 5)
    for s in (-1, 1):
        x, y = q * PX, s * SY
        trunk(x, y, x - q * .05, y - s * .12, BED, 3.35, .33, .27, RED, tor, .03, q * 3 + s + 9)
        box((.86, .86, .1), (x - q * .05, y - s * .12, 3.42), DARK, tor, .02)
        bpy.ops.mesh.primitive_cone_add(vertices=4, radius1=.78, radius2=.1, depth=.42, location=(x - q * .05, y - s * .12, 3.68), rotation=(0, 0, math.pi / 4)); c = bpy.context.object; c.data.materials.append(BARK); c.parent = tor
    for z in (.95, 2.55):
        box((.24, 4.5, .36), (q * PX, 0, z), RED, tor, .03)
        for s in (-1, 1): box((.3, .07, .42), (q * PX, s * 2.27, z), COPPER, tor, .02)
box((9.7, .42, .74), (0, 0, 4.75), RED, tor, .04)
for q in (-1, 1): box((.08, .5, .84), (q * 4.88, 0, 4.75), COPPER, tor, .02); box((.55, .56, .2), (q * 3.95, 0, 5.2), RED, tor, .02)
# 島木（中が空の箱）と笠木、檜皮の屋根
Z0, Z1 = 6.55, 7.5; HD = .56
beam(12.6, .46, HD, Z0, Z1, RED, tor); beam(12.6, -.46, .46, Z0, Z0 + .09, WOODIN, tor); beam(12.6, -.46, .46, Z1 - .08, Z1, WOODIN, tor); beam(12.5, .40, .46, Z0, Z1, WOODIN, tor)
for q in (-1, 1): e = box((.1, 1.06, .95), (q * 6.38, 0, (Z0 + Z1) / 2 + curve(6.35)), RED, tor, .02)
bd_ = beam(12.6, -HD, -.46, Z0, Z1, BOARD, tor, bevel=0)
beam(13.6, -.74, .74, Z1 + .02, Z1 + .34, RED, tor, .35); beam(14.3, -1.0, 1.0, Z1 + .36, Z1 + .46, DARK, tor, .3)
rf = []; n = 41
for i in range(n):
    x = (-1 + 2 * i / (n - 1)) * 7.45
    for y, z in ((-1.15, .48), (-1.15, .58), (0, 1.1), (1.15, .58), (1.15, .48)): rf.append((x, y, Z1 + z + curve(x)))
mesh("roof", rf, [(i * 5 + k, i * 5 + 5 + k, i * 5 + 5 + (k + 1) % 5, i * 5 + (k + 1) % 5) for i in range(n - 1) for k in range(5)] + [(0, 1, 2, 3, 4), tuple((n - 1) * 5 + k for k in (4, 3, 2, 1, 0))], BARK, tor, False)
box((14.6, .3, .2), (0, 0, -60), BARK)
# 額
box((1.02, .16, 1.5), (0, -.5, 5.86), GOLD, tor, .03); box((.84, .1, 1.32), (0, -.56, 5.86), DARK, tor, .01)
for k, ch in enumerate("嚴島神社"):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = ch; cu.size = .33; cu.extrude = .008; cu.align_x = cu.align_y = "CENTER"; cu.font = bpy.data.fonts.load(FONT, check_existing=True)
    o = bpy.data.objects.new("t", cu); sc.collection.objects.link(o); cu.materials.append(GOLD); o.location = (0, -.625, 6.33 - k * .315); o.rotation_euler = (math.pi / 2, 0, 0); o.parent = tor
# 重しの石
rocks = []
for k in range(5):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1, location=HIDE); o = bpy.context.object; rg = np.random.default_rng(k); a = rg.normal(size=(5, 3)) * 1.3
    for v in o.data.vertices: c = np.array(v.co); v.co = tuple(c * (1 + .09 * float(np.sin(a @ c * 1.6 + k).sum()) / 1.6) * (1, .85, .8))
    o.data.materials.append(STONE); o.data.shade_smooth(); rocks.append(o.data); o.hide_render = True
for row in range(4):
    for i in range(48):
        x = -6.05 + i * .2575 + (row % 2) * .13 + random.uniform(-.03, .03)
        for y in (-.31, -.05):
            o = bpy.data.objects.new("s", random.choice(rocks)); sc.collection.objects.link(o); o.parent = tor; r = random.uniform(.125, .155)
            o.location = (x, y + random.uniform(-.03, .03), Z0 + .2 + row * .185 + curve(x) + random.uniform(-.02, .02)); o.scale = (r, r, r); o.rotation_euler = [random.uniform(0, 6) for _ in "xyz"]
# 敷石・接地の光・杭
piles = []; CUT = -2.35
for q in (-1, 1):
    for y, r in ((0, .66), (-SY, .33), (SY, .33)):
        cyl(r * 1.75, .3, (q * PX, y, BED - .15), SLAB, bevel=.05)
        bpy.ops.mesh.primitive_torus_add(major_radius=r * 1.24, minor_radius=.013, major_segments=48, minor_segments=6, location=(q * PX, y, BED + .025)); o = bpy.context.object; o.data.materials.append(RING); rings.append(o)
    box((2.6, .5, .32), (q * PX, CUT - .02, BED - .2), SLAB, None, .05)
    for i in range(12):
        h = 1.35 + random.uniform(-.1, .1)
        e = empty((q * PX - 1.155 + i * .21, CUT - .03 - .04 * (i % 2), BED - .36)); trunk(0, 0, 0, 0, -h, 0, .085, .095, PINE, e, .05, i + 20)
        bpy.ops.mesh.primitive_cone_add(vertices=20, radius1=.0, radius2=.088, depth=.28, location=(0, 0, -h - .13)); c = bpy.context.object; c.data.materials.append(PINE); c.data.shade_smooth(); c.parent = e; piles.append(e)
# 海・海底・断面。y方向は FRONT で切る
xs = np.sign(np.linspace(-1, 1, 121)) * (np.abs(np.linspace(-1, 1, 121)) ** 2.6 * 330 + np.abs(np.linspace(-1, 1, 121)) * 16)
u = np.linspace(-1, 1, 141); ys = np.sign(u) * (np.abs(u) ** 3 * 380 + np.abs(u) * 26)
XX, YY = np.meshgrid(xs, ys); FC = grid(len(xs), len(ys))
flat = lambda: [(0, 0, 0)] * XX.size
seao, bedo = mesh("sea", flat(), FC, SEA), mesh("bed", flat(), FC, SAND)
strip = grid(len(xs), 2); face, dirt = mesh("face", [(0, 0, 0)] * (2 * len(xs)), strip, GLASS), mesh("dirt", [(0, 0, 0)] * (2 * len(xs)), strip, EARTH, None, False)
for o in (seao, face): o.visible_shadow = False; o.visible_diffuse = False
def wave(x, y, t, a):
    d = np.exp(-(np.hypot(x, y) / 90) ** 2)
    return a * d * (.5 * np.sin(.55 * y + .16 * x + 1.5 * t) + .3 * np.sin(.9 * y - .5 * x + 2.1 * t + 1) + .2 * np.sin(1.7 * y + .9 * x + 2.9 * t + 2) + .12 * np.sin(2.6 * x - 1.2 * y + 3.4 * t))
def bedz(x, y): return BED + .12 * np.sin(.7 * x + 1) * np.sin(.5 * y) * np.clip((np.hypot(np.abs(x) - PX, y) - 2.6) / 3, 0, 1)
def setv(o, x, y, z): o.data.vertices.foreach_set("co", np.stack([x, y, z], -1).astype(np.float32).ravel()); o.data.update()
def water(t, front, a):
    y = np.maximum(YY, front); setv(seao, XX, y, wave(XX, y, t, a)); setv(bedo, XX, y, bedz(XX, y))
    f = np.full_like(xs, front); hid = front < -50; zt = wave(xs, f, t, a); zb = bedz(xs, f)
    setv(face, np.r_[xs, xs], np.r_[f, f], np.r_[zb, zt]); setv(dirt, np.r_[xs, xs], np.r_[f, f], np.r_[zb * 0 - 40, zb]); face.hide_render = dirt.hide_render = hid
# 遠くの島なみ
def ridge(y, x0, x1, H, seed, peaks):
    nx, ny = 150, 22; rg = np.random.default_rng(seed); X_ = np.linspace(x0, x1, nx); v = []; ph = rg.uniform(0, 6.28, 12)
    for j in range(ny):
        for i, x in enumerate(X_):
            w = j / (ny - 1) * 2 - 1; e = max(0, 1 - abs(2 * i / (nx - 1) - 1) ** 3)
            h = sum(p * math.exp(-((x - c) / s) ** 2) for c, s, p in peaks) + .05 * sum(math.sin(x * f + ph[k] + j * .6) / (1 + k * .5) for k, f in enumerate((.09, .17, .31, .55, .9, 1.4)))
            h2 = H * max(0, h) * e * max(0, 1 - abs(w) ** 1.5) * (1 + .07 * math.sin(x * .7 + j * 2.1 + ph[7])); v.append((x, y + w * 28, h2 - .6))
    mesh("ridge", v, grid(nx, ny), HILL)
ridge(150, -150, 45, 23, 1, [(-62, 26, .75), (-30, 15, 1.0), (-98, 24, .6), (0, 20, .42)])
ridge(250, -90, 260, 30, 2, [(45, 34, .8), (90, 30, .95), (150, 45, .7), (0, 30, .4)])
ridge(95, 24, 95, 9, 3, [(48, 12, .9), (68, 14, 1.0)])

# 右奥の岩場と木
ROCK = new("rock", lambda q: pbr(q, q.mix(q.noise(pos(q), 1.6, 2), "2B2624", "7C6F66"), .9, bump=q.noise(pos(q), 2.5, 2), bs=.8, bd=.2))
LEAF = new("leaf", lambda q: pbr(q, q.mix(q.noise(pos(q), 2.2, 2), "0F1A10", "50602C"), .9, bump=q.noise(pos(q), 3, 2), bs=1, bd=.5, spec=.1))
for i in range(420):
    o = bpy.data.objects.new("r", random.choice(rocks).copy()); sc.collection.objects.link(o); o.data.materials.clear(); u_ = random.random()
    top = i % 5 < 3; o.data.materials.append(LEAF if top else ROCK); r = random.uniform(.28, .75) if top else random.uniform(.45, 1.1)
    o.location = (10.5 + 17 * u_ + random.uniform(-.5, .5), 44 + random.uniform(-2, 2) + (2 if top else 0), (.7 + random.random() * (1 + u_ * 3.2) if top else random.uniform(-.4, .5) + u_ * .9)); o.scale = (r, r, r); o.rotation_euler = [random.uniform(0, 6) for _ in "xyz"]

# ---------- 空と光 ----------
wt = wd.node_tree; q = N(wt); d = q.n("TexCoord").outputs["Generated"]; s = q.n("SeparateXYZ"); wt.links.new(d, s.inputs[0]); z = s.outputs[2]
sky = q.ramp(q.m("MULTIPLY", z, 1.6), [(0, "B27A9C"), (.05, "DE8F86"), (.13, "F3B777"), (.26, "F2D79C"), (.45, "C3CCC8"), (.75, "86A3BD"), (1, "6A8BB0")])
pl = q.n("CombineXYZ"); den = q.m("ADD", z, .13)
for i in (0, 1): q.put(pl.inputs[i], q.m("DIVIDE", s.outputs[i], den))
cz = q.n("Value").outputs[0]
ci = q.ramp(q.noise(q.scale(pl.outputs[0], (.5, 2.3, 1)), 1.1, 5, cz, .62), [(.47, 0.), (.75, 1.)])
c1 = q.mix(q.m("MULTIPLY", ci, .75), sky, "FFF1DC")
pk = q.m("MULTIPLY", q.ramp(q.noise(q.scale(d, (3.2, 3.2, 12)), 1.5, 5, cz, .5), [(.6, 0.), (.68, 1.)]), q.ramp(z, [(.03, 0.), (.09, 1.), (.3, 1.), (.42, 0.)]))
V_SEA = q.n("Value").outputs[0]
wt.links.new(q.mix(q.m("MULTIPLY", V_SEA, q.m("LESS_THAN", q.m("ABSOLUTE", z), .12)), q.mix(q.m("MULTIPLY", pk, .85), c1, "EE8E8C"), "256F7C"), bg.inputs[0]); bg.inputs[1].default_value = .95
V_SKY = bg.inputs[1]
su = bpy.data.lights.new("sun", "SUN"); su.energy = 2.9; su.color = (1, .78, .55); su.angle = .05; so = bpy.data.objects.new("sun", su); sc.collection.objects.link(so)
so.rotation_euler = Vector((.62, .75, -.42)).to_track_quat("-Z", "Y").to_euler()

# ---------- カメラと動き ----------
c0, d0 = S[0], D[0]
HOME = ((0, 0, 5.3), (0, -33, 2.1)); DEEP = -120.
EV = dict(dive=c0 + d0 * .58, lift=S[1] + D[1] * .52, land=S[1] + D[1] * .86, open=S[3] + D[3] * .3, piles=S[4] + D[4] * .22, home=S[6] + D[6] * .45, splash=S[2] - .12)
json.dump(EV, open(f"{W}/events.json", "w"))
SHOTS = [   # (開始, [(時刻, 注視点, カメラ位置), ...])
    (0, [(0, *HOME), (EV["dive"], (0, 0, 4.6), (0, -28.5, 1.7)), (S[1] - .25, (2.7, 0, -1.55), (.6, -9.2, -1.5)), (S[1] + D[1] * .5, (3.2, 0, -1.6), (1.9, -7.6, -1.75)), (S[2], (3.3, 0, -1.55), (2.8, -7.4, -1.7))]),
    (EV["splash"], [(EV["splash"], (.2, 0, 4.4), (-8.5, -19.5, .95)), (S[3] - .3, (.2, 0, 4.7), (-5.5, -20.5, 1.2)), (S[3] + D[3] * .4, (2.0, 0, 6.75), (1.4, -11.4, 6.4)), (S[3] + D[3], (2.6, 0, 6.85), (2.3, -10.2, 6.8)),
        (S[4] + .75, (3.05, 0, -3.0), (2.9, -13.8, -2.9)), (S[5] - .2, (3.15, 0, -3.2), (3.1, -12.4, -3.1)), (S[5] + 1.5, (0, 0, -.2), (0, -36.5, 3.4)), (EV["home"], (0, 0, 0), (0, -35.8, 3.4)), (EV["home"] + 2.3, (0, 0, 5.1), (0, -34.2, 2.4)), (END, *HOME)])]
def update(t):
    for v in TIME: v.default_value = t
    ks = [k for a, k in SHOTS if t >= a - 1e-6][-1]; tg, ps = keyed(t, [(a, b) for a, b, _ in ks]), keyed(t, [(a, c) for a, _, c in ks])
    look(tg, ps); un = ps[2] < 0 and t < EV["splash"]
    if t < S[3] + .8 or t > EV["home"] + 1.7: front = DEEP     # 海が画面から外れてから断面に切り替える
    elif t < EV["home"]: front = CUT
    else: front = CUT + (-55 - CUT) * ease(t, EV["home"], 1.7) ** 1.5
    # ループのため、最後の波を最初の波に寄せる
    a = .16 + .34 * ease(t, EV["splash"] - .01, .01) * (1 - ease(t, S[3], 1)); k = ease(t, END - 1.6, 1.6)
    water(t, front, a); 
    if k > 0:
        z1 = wave(XX, np.maximum(YY, front), t, a); z0 = wave(XX, np.maximum(YY, front), t - END, a); setv(seao, XX, np.maximum(YY, front), z1 * (1 - k) + z0 * k)
    V_UNDER.default_value = float(un); V_FRONT.default_value = front if front > -50 else -1000
    if front < -50 and not un: V_FRONT.default_value = -5
    li = .42 * ease(t, EV["lift"], .75) * (1 - cl((t - EV["land"] + .16) / .16) ** 2); tor.location = (0, 0, li)
    tor.rotation_euler = (0, .006 * math.sin(t * 2.2) * li / .42, 0)
    glow = ease(t, S[1] + .1, .4) * (1 - ease(t, S[2] - .5, .3)); hid = ease(t, S[5] + .2, .8) * (1 - ease(t, EV["home"], .8))
    pu = .6 + .4 * math.sin(t * 4.5)
    HOT[0].default_value = max(.25 * ease(t, EV["open"], .8), hid * (1.4 + pu)) * (t > S[3]); HOT[1].default_value = max(.3, hid * (1.4 + pu)); HOT[2].default_value = 3.2 * max(glow, 0) * (.7 + .3 * pu)
    for o in rings: o.hide_render = glow < .02
    OPEN[0].default_value = -2 + 9.4 * ease(t, EV["open"], 1.3) * (1 - ease(t, EV["home"], 1.1)) if t > S[3] else -2
    for i, e in enumerate(piles):
        j = i % 12; p = ease(t, EV["piles"] + j * .13, .3); e.scale = (1, 1, max(.02, p)); e.hide_viewport = False
        for c in e.children: c.hide_render = p < .01
    cz.default_value = .15 * math.sin(2 * math.pi * t / END); V_SEA.default_value = float(un); SEE[0].default_value = .3 if un else .5
    V_SKY.default_value = .75 if un else .95; bg.inputs[1].default_value = V_SKY.default_value
    su.energy = 2.4 if un else 2.9
run(update, {}, samples=int(os.environ.get("SPP", 6)), bounces=2, transparent=4)
