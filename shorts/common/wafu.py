"""和風の風景部品：夕焼け空・海・鳥居・富士山・雲・人。 kit の上に重ねて使う（from wafu import *）"""
from kit import *
SHU, SHUD, KURO = mat("D9331C", .32, coat=.4), mat("A92412", .4), mat("1B1718", .5)
KIN = mat("E8B63A", .28, metal=.7, emit=.12)

def _nodes(tree):
    n, l = tree.nodes, tree.links
    def new(t, **k):
        o = n.new(t)
        for a, v in k.items(): setattr(o, a, v)
        return o
    def m(op, a, b=0.):
        o = new("ShaderNodeMath", operation=op)
        for i, v in enumerate((a, b)):
            if isinstance(v, (int, float)): o.inputs[i].default_value = v
            else: l.new(v, o.inputs[i])
        return o.outputs[0]
    return n, l, new, m
def _ramp(o, stops):
    r = o.color_ramp
    for i, (p, c) in enumerate(stops):
        e = r.elements[i] if i < 2 else r.elements.new(p)
        e.position = p; e.color = srgb(c)

def sky(stops, strength=.8, cloud="FFF1D6", amount=.55):
    """stops: [(高さ0〜1, 色)] 0=水平線 1=約40度上。すじ雲つき"""
    n, l, new, m = _nodes(wd.node_tree)
    g = new("ShaderNodeTexCoord"); s = new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Generated"], s.inputs[0])
    z = m("MAXIMUM", s.outputs[2], .0)
    r = new("ShaderNodeValToRGB"); l.new(m("DIVIDE", z, .64), r.inputs[0]); _ramp(r, stops)
    c = new("ShaderNodeCombineXYZ"); h = m("ADD", z, .12)
    l.new(m("DIVIDE", s.outputs[0], h), c.inputs[0]); l.new(m("MULTIPLY", m("DIVIDE", s.outputs[1], h), 2.6), c.inputs[1])
    t = new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.1; t.inputs["Detail"].default_value = 5; t.inputs["Distortion"].default_value = .6
    l.new(c.outputs[0], t.inputs["Vector"])
    f = m("MULTIPLY", m("MINIMUM", m("MAXIMUM", m("MULTIPLY", m("SUBTRACT", t.outputs[0], .5), 5.), 0), 1), amount)
    f = m("MULTIPLY", f, m("MINIMUM", m("MULTIPLY", z, 8.), 1))
    x = new("ShaderNodeMix", data_type="RGBA"); l.new(f, x.inputs[0]); l.new(r.outputs[0], x.inputs[6]); x.inputs[7].default_value = srgb(cloud)
    l.new(x.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = strength

DUSK = [(0, "F08A8C"), (.12, "F8AE7E"), (.32, "FAD28C"), (.6, "D9CDB8"), (1, "8FB0CE")]
DAWN = [(0, "FFB36B"), (.1, "FF9A78"), (.28, "E58CA6"), (.6, "8D8CC8"), (1, "4C69AE")]
SUMMER = [(0, "D8F1FA"), (.15, "A5DDF5"), (.5, "56B4EA"), (1, "2280D0")]

def sun(ang, power, col, soft=.12):
    d = bpy.data.lights.new("s", "SUN"); d.energy = power; d.color = col; d.angle = soft
    o = bpy.data.objects.new("s", d); sc.collection.objects.link(o); o.rotation_euler = ang; return o

class Sea:
    def __init__(s, col="2E5E68", z=0, rough=.09, size=700, bump=.35):
        bpy.ops.mesh.primitive_plane_add(size=size, location=(0, size * .3, z)); o = s.o = bpy.context.object
        a = bpy.data.materials.new("sea"); a.use_nodes = True; n, l, new, m = _nodes(a.node_tree)
        p = next(x for x in n if x.type == "BSDF_PRINCIPLED"); p.inputs["Base Color"].default_value = srgb(col); p.inputs["Roughness"].default_value = rough
        g = new("ShaderNodeNewGeometry"); mp = new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (.55, 1.3, 1); l.new(g.outputs["Position"], mp.inputs[0])
        s.n = []; prev = None
        for sca, st in ((.55, bump), (2.3, bump * .35)):
            t = new("ShaderNodeTexNoise", noise_dimensions="4D"); t.inputs["Scale"].default_value = sca; t.inputs["Detail"].default_value = 2
            l.new(mp.outputs[0], t.inputs["Vector"]); s.n.append(t.inputs["W"])
            b = new("ShaderNodeBump"); b.inputs["Strength"].default_value = st; b.inputs["Distance"].default_value = .5
            l.new(t.outputs[0], b.inputs["Height"])
            if prev: l.new(prev.outputs[0], b.inputs["Normal"])
            prev = b
        l.new(prev.outputs[0], p.inputs["Normal"]); o.data.materials.append(a)
    def set(s, t):
        for k, w in enumerate(s.n): w.default_value = t * (.35 + .3 * k)

def torii(loc=(0, 0, 0), k=1, plaque="", detail=True):
    """両部鳥居。幅約7・高さ約8（k=1）。海から立つ"""
    r = empty(loc); r.scale = (k,) * 3
    def beam(w, z, h, d, m, up):
        n = 16; top, bot = [], []
        for i in range(n + 1):
            x = (i / n * 2 - 1); c = up * abs(x) ** 3; top.append((x * w * 1.02, z + h + c)); bot.append((x * w * .985, z + c))
        o = prism(bot + top[::-1], d, (0, 0, 0), m, r, .03); return o
    for q in (-1, 1):
        cyl(.34, 8, (q * 2.35, 0, 2.6), SHU, r, .03).rotation_euler = (0, -q * .035, 0)
        cyl(.4, .9, (q * 2.46, 0, -.1), mat("3A2A26", .8), r, .05)
        cyl(.42, .22, (q * 2.2, 0, 6.5), SHU, r, .05)
        if detail:
            for y in (-1.15, 1.15):
                cyl(.2, 5, (q * 2.5, y, 1.3), SHU, r); cyl(.23, .8, (q * 2.5, y, -.1), mat("3A2A26", .8), r)
                bpy.ops.mesh.primitive_cone_add(radius1=.42, depth=.34, location=(q * 2.5, y, 3.95), vertices=4, rotation=(0, 0, math.pi / 4)); fin(bpy.context.object, KURO, r, .02)
            for z in (1.5, 3.1): box((.16, 2.9, .26), (q * 2.45, 0, z), SHU, r, .02)
    box((6.3, .3, .46), (0, 0, 5.1), SHU, r, .03)
    beam(3.7, 6.6, .42, .62, SHU, .42); beam(4.05, 7.02, .34, .8, SHUD, .55); beam(4.15, 7.36, .14, .98, KURO, .6)
    if plaque:
        box((1.02, .16, 1.5), (0, -.3, 5.95), KIN, r, .03); box((.84, .16, 1.3), (0, -.34, 5.95), KURO, r, .02)
        n = len(plaque)
        for i, ch in enumerate(plaque): text(ch, 1.15 / n, (0, -.44, 5.95 + (n / 2 - i - .5) * 1.2 / n), KIN, r)
    return r

def fuji(loc=(0, 95, -1), R=42, H=17, snow="FFD9CF", top="B98AA8", base="8F86B4", glow=.36, crater=.055, snowline=.62, seg=160, zig=.13):
    """glow=霞で自ら光って見える割合"""
    vs, fs, rings = [], [], 40; rnd = random.Random(7)
    ph = [(rnd.randint(5, 40), rnd.random() * 6.3, rnd.random()) for _ in range(14)]
    for i in range(rings + 1):
        u = i / rings; rr = crater + (1 - crater) * u; h = (1 - u) ** 1.75 * .82 + (1 - u) * .18
        for j in range(seg):
            a = 2 * math.pi * j / seg; w = sum(b * math.sin(f * a + p) for f, p, b in ph) / 14
            rad = R * rr * (1 + .1 * w * min(1, u * 5) * (1 - u * .5)); vs.append((rad * math.cos(a), rad * math.sin(a), H * h + H * .012 * w * (i < 3)))
    for i in range(rings):
        for j in range(seg):
            k = (j + 1) % seg; fs.append((i * seg + j, (i + 1) * seg + j, (i + 1) * seg + k, i * seg + k))
    c = len(vs); vs.append((0, 0, H * .97)); fs += [(c, j, (j + 1) % seg) for j in range(seg)]
    me = bpy.data.meshes.new("f"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("f", me); sc.collection.objects.link(o); o.location = loc
    a = bpy.data.materials.new("fuji"); a.use_nodes = True; n, l, new, m = _nodes(a.node_tree)
    p = next(x for x in n if x.type == "BSDF_PRINCIPLED"); g = new("ShaderNodeTexCoord"); s = new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Object"], s.inputs[0])
    ang = m("ARCTAN2", s.outputs[1], s.outputs[0]); v = new("ShaderNodeCombineXYZ"); l.new(m("MULTIPLY", ang, 7.), v.inputs[0]); l.new(m("DIVIDE", s.outputs[2], H), v.inputs[1])
    t = new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 1.6; t.inputs["Detail"].default_value = 4; l.new(v.outputs[0], t.inputs["Vector"])
    z = m("DIVIDE", s.outputs[2], H); f = m("ADD", z, m("MULTIPLY", m("SUBTRACT", t.outputs[0], .5), zig * 5))
    r = new("ShaderNodeValToRGB"); l.new(f, r.inputs[0]); _ramp(r, [(0, base), (snowline - .06, top), (snowline, snow), (1, snow)])
    l.new(r.outputs[0], p.inputs["Base Color"]); l.new(r.outputs[0], p.inputs["Emission Color"]); p.inputs["Emission Strength"].default_value = glow; p.inputs["Roughness"].default_value = .9
    p.inputs["Specular IOR Level"].default_value = 0
    me.materials.append(a); me.shade_smooth(); return o

def kumo(loc, k=1, col="F58F92", emit=.45, seed=0, parent=None, flat=.42):
    """もくもく雲"""
    r = empty(loc, parent); r.scale = (k,) * 3; rnd = random.Random(seed); m = mat(col, .9, emit=emit)
    for i in range(9):
        x = (i / 8 * 2 - 1) * 1.7; s = (1 - (x / 2.3) ** 2) * (.55 + .3 * rnd.random())
        o = ball(s, (x, rnd.uniform(-.3, .3), s * flat * .8), m, r, (1.25, 1, flat * 1.5), 20); o.visible_shadow = False
    return r
def rocks(loc, n=9, spread=1.5, seed=1, k=1):
    r = empty(loc); rnd = random.Random(seed); m = mat("4A4247", .9)
    for i in range(n):
        o = ball(rnd.uniform(.3, .7) * k, (rnd.uniform(-1, 1) * spread, rnd.uniform(-1, 1) * spread * .5, 0), m, r, (1.2, 1, .8), 8); o.data.shade_flat(); o.rotation_euler = (rnd.random(), rnd.random(), rnd.random() * 6)
    return r

class Splash:
    """水しぶき：t0に (x,y) で上がる"""
    def __init__(s, n=46, r=1.2, up=7, seed=3, size=.16):
        rnd = random.Random(seed); m = mat("F4FBFF", .15, emit=.35); s.p = []
        for i in range(n):
            a = rnd.random() * 6.283; v = rnd.uniform(.35, 1); s.p.append((ball(size * rnd.uniform(.5, 1.5), HIDE, m, seg=10), a, r * rnd.uniform(.5, 1), rnd.uniform(.4, 1.5) * r, up * v))
        s.ring = []
        for _ in range(2):
            bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.05, major_segments=48, minor_segments=6); s.ring.append(fin(bpy.context.object, m))
    def set(s, t, t0, x, y, z=0):
        d = t - t0
        for o, a, r, h, v in s.p:
            zz = v * d - 6 * d * d; o.location = (x + math.cos(a) * (r + h * d), y + math.sin(a) * (r + h * d), z + zz) if d >= 0 and zz > -.2 else HIDE
        for i, o in enumerate(s.ring):
            u = d - i * .22; o.location = (x, y, z) if 0 < u < 1.3 else HIDE; w = .8 + 2 * max(u, 0); f = max(.01, 1 - u / 1.3); o.scale = (w, w, f)

def hito(body, hair="2B2022", style="short", k=1, skin="FFD0A3"):
    """人。根元の空, 体の空, 顔 を返す。styleは short / bun / mage / eboshi"""
    r = empty(); b = empty((0, 0, 0), r); r.scale = (k,) * 3; h = mat(hair, .5); sk = mat(skin, .5); c = mat(body, .6)
    ball(.5, (0, 0, .6), c, b, (1, .85, 1.2), 28); ball(.47, (0, 0, 1.45), sk, b, seg=28)
    for q in (-1, 1): ball(.15, (q * .5, -.12, .72), c, b, (1, 1, 1.7)).rotation_euler = (0, -q * .5, 0); ball(.1, (q * .6, -.18, .5), sk, b); ball(.16, (q * .2, -.05, .08), mat("33292B", .6), r, (1, 1.4, .7))
    if style == "mage":
        ball(.485, (0, .08, 1.5), h, b, (1, .95, .8), 28); cyl(.09, .5, (0, .05, 1.98), h, b, .04, (math.pi / 2, 0, 0)); ball(.3, (0, -.2, 1.76), sk, b, (1, .8, .5))
    elif style == "eboshi":
        ball(.49, (0, .1, 1.5), h, b, (1, .92, .85), 28); ball(.27, (0, .08, 2.05), KURO, b, (.9, 1, 1.55)); cyl(.3, .08, (0, .06, 1.86), KURO, b)
    else:
        ball(.5, (0, .08, 1.57), h, b, (1, .97, .9), 28)
        if style == "bun": ball(.2, (0, .12, 2.08), h, b)
    f = Face(b, 0, -.43, 1.4, 1.0); return r, b, f
def walk(b, t, w=1): b.location.z = abs(math.sin(t * 11)) * .13 * w; b.rotation_euler.y = .08 * math.sin(t * 11) * w
