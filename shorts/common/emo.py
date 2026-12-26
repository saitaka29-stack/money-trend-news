"""しっとり系の部品：時間で変わる空、海、星、にじむ光、家・木・人。kit.py に足して使う（from emo import *）"""
from kit import *
from kit import _m
import bmesh

def glow(col, e=3):
    """光って見えるが、まわりを照らさない素材（ノイズが出ず速い）"""
    k = ("g", col, e)
    if k in _m: return _m[k]
    m = mat(col, .5, 0, e, 1e-4 * (1 + len(_m))); m.cycles.emission_sampling = "NONE"; _m[k] = m; return m
def strength(m, e): next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = e

# ---------- 空 ----------
nt = wd.node_tree; N_, L_ = nt.nodes, nt.links
tc, sp, rp, lp = N_.new("ShaderNodeTexCoord"), N_.new("ShaderNodeSeparateXYZ"), N_.new("ShaderNodeValToRGB"), N_.new("ShaderNodeLightPath")
bg2, mx, mm = N_.new("ShaderNodeBackground"), N_.new("ShaderNodeMixShader"), N_.new("ShaderNodeMath"); mm.operation = "MAXIMUM"
L_.new(tc.outputs["Generated"], sp.inputs[0]); L_.new(sp.outputs[2], rp.inputs[0]); L_.new(rp.outputs[0], bg2.inputs[0])
L_.new(lp.outputs["Is Camera Ray"], mm.inputs[0]); L_.new(lp.outputs["Is Glossy Ray"], mm.inputs[1]); L_.new(mm.outputs[0], mx.inputs[0])
L_.new(bg.outputs[0], mx.inputs[1]); L_.new(bg2.outputs[0], mx.inputs[2]); L_.new(mx.outputs[0], next(n for n in N_ if n.type == "OUTPUT_WORLD").inputs[0])
cr = rp.color_ramp; cr.elements[0].position = 0; cr.elements[1].position = .62
for p in (.09, .27): cr.elements.new(p)
sun_l = bpy.data.lights.new("s", "SUN"); sun_l.angle = .15; sun_o = bpy.data.objects.new("s", sun_l); sc.collection.objects.link(sun_o)
fill_l = bpy.data.lights.new("s", "SUN"); fill_l.angle = .6; fill_o = bpy.data.objects.new("s", fill_l); sc.collection.objects.link(fill_o); fill_o.rotation_euler = (.75, 0, -.45)
# 色4つ（水平線→天頂）、環境光(色,強さ)、逆光(色,強さ)、手前の光(色,強さ)、星
SKY = dict(
    sunset=(("FFC98A", "FF8E72", "A45C9A", "2E2A66"), ("8E78C8", .55), ("FFB070", 3.2), ("FFD2B0", 1.7), .35),
    night=(("35508F", "223A78", "141F52", "070B26"), ("4A62B8", .5), ("9DB8FF", 1.7), ("C4D0FF", 1.5), 1),
    dawn=(("FFE3B8", "FFB7A6", "9CA6DC", "4A6BB8"), ("A9B4E8", .7), ("FFD9A0", 3.0), ("FFE6D8", 1.8), .1),
    dusk=(("8F6BB0", "4F4C9C", "232A6C", "0A0F33"), ("6A6CC8", .5), ("C8A8FF", 1.4), ("FFD8C8", 1.0), 1),
    sepia=(("C98B55", "8A5A48", "3F2C3C", "17121F"), ("9A7468", .42), ("FFC890", 1.6), ("FFD9B0", 1.0), .7))
def _pal(k):
    c, a, s, f, st = SKY[k]
    return [srgb(x) for x in c] + [srgb(a[0]), srgb(s[0]), srgb(f[0]), (a[1], s[1], f[1], st)]
def _stars():
    bm = bmesh.new(); rr = random.Random(7)
    for _ in range(420):
        a, z = rr.uniform(0, 2 * math.pi), rr.uniform(.05, .95); q = math.sqrt(1 - z * z); r = rr.choice((.12, .16, .24))
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r, matrix=__import__("mathutils").Matrix.Translation((180 * q * math.cos(a), 180 * q * math.sin(a), 180 * z)))
    me = bpy.data.meshes.new("st"); bm.to_mesh(me); o = bpy.data.objects.new("st", me); sc.collection.objects.link(o); return o
STARM = glow("DDE6FF", 1.6); STARS = _stars(); STARS.data.materials.append(STARM); STARS.visible_shadow = STARS.visible_diffuse = False
def sky(t, keys):
    """keys = [(時刻, 名前, かける秒), ...]"""
    p = _pal(keys[0][1])
    for a, n, d in keys[1:]:
        e = ease(t, a, d)
        if e > 0: p = [mix(x, y, e) for x, y in zip(p, _pal(n))]
    for e, c in zip(cr.elements, p): e.color = c
    bg.inputs[0].default_value = p[4]; bg.inputs[1].default_value = p[7][0]
    sun_l.color = p[5][:3]; sun_l.energy = p[7][1]; fill_l.color = p[6][:3]; fill_l.energy = p[7][2]
    sun_o.rotation_euler = (-1.15, 0, .5); STARS.location = cam.location; STARS.hide_render = p[7][3] < .05; strength(STARM, 1.6 * p[7][3])

# ---------- 場所の部品 ----------
def water(col="123A5E", size=600, loc=(0, 0, 0), rough=.1, bump=.35, scale=.55):
    m = mat(col, rough); nn, ll = m.node_tree.nodes, m.node_tree.links; b = next(n for n in nn if n.type == "BSDF_PRINCIPLED")
    c, mp, nz, bp = nn.new("ShaderNodeTexCoord"), nn.new("ShaderNodeMapping"), nn.new("ShaderNodeTexNoise"), nn.new("ShaderNodeBump")
    nz.noise_dimensions = "4D"; nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 2; mp.inputs["Scale"].default_value = (1, 2.2, 1)
    bp.inputs["Strength"].default_value = bump
    ll.new(c.outputs["Object"], mp.inputs[0]); ll.new(mp.outputs[0], nz.inputs["Vector"]); ll.new(nz.outputs[0], bp.inputs["Height"]); ll.new(bp.outputs[0], b.inputs["Normal"])
    bpy.ops.mesh.primitive_plane_add(size=size, location=loc); o = bpy.context.object; o.data.materials.append(m)
    def step(w, shift=0): nz.inputs["W"].default_value = w * .5; mp.inputs["Location"].default_value[0] = shift
    return o, step
def bulb(loc, col, e, parent=None, r=.2):
    l = bpy.data.lights.new("p", "POINT"); l.energy = e; l.color = srgb(col)[:3]; l.shadow_soft_size = r
    o = bpy.data.objects.new("p", l); sc.collection.objects.link(o); o.location = loc; o.parent = parent; o.visible_glossy = False; return o
def hill(r, loc, m, sc_=(1, 1, .5), parent=None): return ball(r, loc, m, parent, sc_, 40)
def cone(r, h, loc, m, parent=None, v=20, r2=0):
    return cyl(r, h, loc, m, parent, .03, v=v, r2=r2)
TREES = [mat(c, .8) for c in ("2F6B57", "3B7F5E", "28594F")]; TRUNK = mat("6B4636", .8)
def tree(x, y, z=0, k=1, parent=None):
    q = empty((x, y, z), parent); m = random.choice(TREES); cyl(.09 * k, .5 * k, (0, 0, .25 * k), TRUNK, q, v=10)
    for i in range(3): cone((.62 - i * .14) * k, .75 * k, (0, 0, (.7 + i * .42) * k), m, q, 14)
    return q
WIN = glow("FFD27A", 2.4)
def house(x, y, z=0, k=1, wall="F6E3CB", roof="C65B4B", face=False, parent=None, rot=0):
    """窓が光る小さな家。-y が正面"""
    q = empty((x, y, z), parent); q.scale = (k,) * 3; q.rotation_euler.z = rot
    box((1.5, 1.3, 1.1), (0, 0, .55), mat(wall, .7), q, .06); prism([(-1, 0), (1, 0), (0, .85)], 1.6, (0, 0, 1.08), mat(roof, .6), q, .07)
    box((.2, .2, .5), (.45, .2, 1.8), mat("8A5A4B", .7), q)
    if face: return q, Face(q, 0, -.67, .72, 1.1)
    for u in (-.38, .38): box((.36, .05, .4), (u, -.65, .62), WIN, q, .03); box((.03, .06, .4), (u, -.67, .62), TRUNK, q, 0)
    return q
def person(shirt, hair="3A2A22", k=1, bun=False, parent=None):
    """丸い人。戻り値=(全体, 体, 顔, 足)"""
    q = empty((0, 0, 0), parent); q.scale = (k,) * 3; b = empty((0, 0, 0), q); sk, h = mat("FFCF9E", .5), mat(hair, .6)
    ball(.5, (0, 0, .62), mat(shirt, .5), b, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), sk, b, seg=32); ball(.5, (0, .07, 1.56), h, b, (1, .97, .92), 32)
    if bun: ball(.22, (0, .1, 2.08), h, b)
    f = Face(b, 0, -.43, 1.42, 1.05); ft = [ball(.17, (s * .22, -.05, .1), mat("22304F", .5), q, (1, 1.4, .7)) for s in (-1, 1)]
    return q, b, f, ft
def walk(p, t, w=1, ph=0):
    q, b, f, ft = p; s = t * 9 + ph; b.location.z = abs(math.sin(s)) * .12 * w; b.rotation_euler.y = .06 * math.sin(s) * w; f.set(t, ph=ph)
    for i, o in enumerate(ft): o.location.z = .1 + .14 * max(0, math.sin(s + i * math.pi)) * w
def dots(n, r, m):
    out = []
    for _ in range(n): o = ball(r, HIDE, m, seg=10); o.visible_shadow = o.visible_diffuse = False; out.append(o)
    return out
def bez(a, b, h, s): p = mix(a, b, s); return (p[0], p[1], p[2] + h * 4 * s * (1 - s))
