"""夜明けの海の舞台：空・海・富士山・鳥居・岸。 `from umi import *` で kit もまとめて使える"""
from kit import *
from mathutils import noise as mn

def mincho(s, size, loc, m, parent=None, rot=(math.pi / 2, 0, 0), ex=.01):
    o = text(s, size, loc, m, parent, rot)
    o.data.font = bpy.data.fonts.load(f"{W}/ShipporiMincho-ExtraBold.ttf", check_existing=True); o.data.extrude = ex; o.data.space_line = .95
    return o
def vtxt(s, size, loc, m, parent=None): return mincho("\n".join(s), size, loc, m, parent)
def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    return m, nt, next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
def ramp(nt, fac, stops):
    r = nt.nodes.new("ShaderNodeValToRGB"); e = r.color_ramp.elements
    while len(e) < len(stops): e.new(.5)
    for q, (p, c) in zip(e, stops): q.position = p; q.color = srgb(c) if isinstance(c, str) else (c, c, c, 1)
    nt.links.new(fac, r.inputs[0]); return r.outputs[0]
def tex(nt, vec, scale, detail=3, sc_=(1, 1, 1), dist=0, dim="3D"):
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = sc_; nt.links.new(vec, mp.inputs[0])
    n = nt.nodes.new("ShaderNodeTexNoise"); n.noise_dimensions = dim; n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; n.inputs["Distortion"].default_value = dist
    nt.links.new(mp.outputs[0], n.inputs["Vector"]); return n, mp
def cmix(nt, f, a, b):
    m = nt.nodes.new("ShaderNodeMix"); m.data_type = "RGBA"; nt.links.new(f, m.inputs[0]); L = nt.links
    for v, k in ((a, 6), (b, 7)):
        if isinstance(v, str): m.inputs[k].default_value = srgb(v)
        else: L.new(v, m.inputs[k])
    return m.outputs[2]

# ---------- 空 ----------
nt = wd.node_tree; tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Generated"], sp.inputs[0])
sky = ramp(nt, sp.outputs[2], [(0, "6F78A8"), (.035, "A97FA6"), (.075, "E08F86"), (.13, "F0B566"), (.21, "F3D58E"), (.33, "D9D6C4"), (.5, "A9BACB"), (1, "6E8FB8")])
CL1, M1 = tex(nt, tc.outputs["Generated"], 3.2, 6, (1.1, 1, 9), .6); w1 = ramp(nt, CL1.outputs[0], [(.52, 0.), (.72, .6)])
CL2, M2 = tex(nt, tc.outputs["Generated"], 5.5, 5, (1, 1, 3.4), .2); w2 = ramp(nt, CL2.outputs[0], [(.60, 0.), (.66, .85)])
nt.links.new(cmix(nt, w2, cmix(nt, w1, sky, "FFF3DF"), "EE8E93"), bg.inputs[0]); bg.inputs[1].default_value = 1.0
sun = bpy.data.lights.new("s", "SUN"); sun.energy = 2.6; sun.angle = .12; sun.color = (1, .86, .68)
SUN = bpy.data.objects.new("s", sun); sc.collection.objects.link(SUN); SUN.rotation_euler = Vector((.55, .75, -.5)).to_track_quat("-Z", "Y").to_euler()

# ---------- 海 ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 300, 0)); SEA = bpy.context.object; SEA.scale = (1400, 1400, 1)
m, nt, b = nodes("sea"); g = nt.nodes.new("ShaderNodeNewGeometry")
n1, W1 = tex(nt, g.outputs["Position"], .55, 5, (1, 2.4, 1), .5); n2, W2 = tex(nt, g.outputs["Position"], 2.6, 3, (1, 2.0, 1), .3)
ad = nt.nodes.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; nt.links.new(n2.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = .22; nt.links.new(n1.outputs[0], ad.inputs[2])
bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Distance"].default_value = .32; nt.links.new(ad.outputs[0], bp.inputs["Height"])
cdn = nt.nodes.new("ShaderNodeCameraData"); nt.links.new(ramp(nt, (lambda q: (nt.links.new(cdn.outputs["View Distance"], q.inputs[0]), q.inputs.__getitem__(1).__setattr__("default_value", 160), setattr(q, "operation", "DIVIDE"), q.outputs[0])[-1])(nt.nodes.new("ShaderNodeMath")), [(0, .55), (.12, .4), (.45, .05), (1, 0.)]), bp.inputs["Strength"])
nt.links.new(bp.outputs[0], b.inputs["Normal"])
nt.links.new(ramp(nt, n1.outputs[0], [(.3, "4F6C78"), (.6, "66828A"), (.8, "8FA6A6")]), b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .16; b.inputs["IOR"].default_value = 1.33
SEA.data.materials.append(m)
def drift(t):
    """波と雲を動かす"""
    W1.inputs["Location"].default_value = (.12 * t, -.5 * t, .1 * t); W2.inputs["Location"].default_value = (-.3 * t, -.7 * t, .25 * t)
    for q, k in ((M1, .02), (M2, .012)): q.inputs["Location"].default_value = (k * 2 * math.sin(math.pi * t / END), 0, 0)

# ---------- 富士山 ----------
def fuji(loc, H, R, parent=None, z0=0., z1=1., seg=160, rings=50, haze=.55):
    """高さの割合 z0〜z1 の部分だけを作る（切り分け用に底と天面も閉じる）"""
    rad = lambda z: R * (.075 + .925 * (1 - z) ** 1.55)
    vs, fs = [], []
    for j in range(rings + 1):
        z = z0 + (z1 - z0) * j / rings
        for i in range(seg):
            a = 2 * math.pi * i / seg; d = Vector((math.cos(a) * 3.2, math.sin(a) * 3.2, z * .9))
            q = 1 + (mn.fractal(d * 1.6, 1, 2, 4) * .10 + abs(mn.noise(d * 4)) * .05) * min(1, (1 - z) * 6 + .25)
            r = rad(z) * q; dz = (mn.noise(d * 1.4) * .02) if z == 1 else 0
            vs.append((math.cos(a) * r, math.sin(a) * r, (z + dz) * H))
        if j:
            for i in range(seg): k = (i + 1) % seg; p = (j - 1) * seg; fs.append((p + i, p + k, p + seg + k, p + seg + i))
    vs += [(0, 0, z0 * H), (0, 0, (z1 - (.035 if z1 == 1 else 0)) * H)]; c = len(vs) - 2; t = rings * seg
    for i in range(seg): k = (i + 1) % seg; fs += [(k, i, c), (t + i, t + k, c + 1)]
    me = bpy.data.meshes.new("fuji"); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new("fuji", me); sc.collection.objects.link(o); o.location = loc; o.parent = parent
    m, nt, b = nodes("fuji"); tc = nt.nodes.new("ShaderNodeTexCoord"); s = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], s.inputs[0])
    dv = nt.nodes.new("ShaderNodeMath"); dv.operation = "DIVIDE"; dv.inputs[1].default_value = H; nt.links.new(s.outputs[2], dv.inputs[0])
    n, _ = tex(nt, tc.outputs["Object"], 26 / R, 5, (1, 1, .25)); ma = nt.nodes.new("ShaderNodeMath"); ma.operation = "MULTIPLY_ADD"; ma.inputs[1].default_value = .34
    nt.links.new(n.outputs[0], ma.inputs[0]); nt.links.new(dv.outputs[0], ma.inputs[2])      # 雪の縁をぎざぎざに
    rock = ramp(nt, dv.outputs[0], [(0, "9A93B8"), (.22, "666A9C"), (.7, "524D80")]); snow = ramp(nt, ma.outputs[0], [(.80, 0.), (.90, 1.)])
    col = cmix(nt, snow, rock, "FFC2BC"); nt.links.new(col, b.inputs["Base Color"]); nt.links.new(col, b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = haze; b.inputs["Roughness"].default_value = .9
    me.materials.append(m); me.shade_smooth()
    return o

# ---------- 鳥居（柱のあいだ=2*w） ----------
RED, DRED, BLK, GRN, GOLD = mat("D22B14", .38, coat=.25), mat("A81F10", .45), mat("241E1C", .5), mat("5F9A84", .5), mat("E9B646", .3, .6)
def torii(loc=(0, 0, 0), w=2.6, h=6, parent=None, name="", k=1, legs=True):
    r = empty(loc, parent); r.scale = (k,) * 3; bot = mat("4A2A20", .8)
    for s in (-1, 1):
        cyl(.34, h, (s * w, 0, h / 2 - .4), RED, r, .03); cyl(.4, .2, (s * w, 0, h - .5), DRED, r); cyl(.355, .8, (s * w, 0, .0), bot, r)
        if legs:
            for q in (-1, 1):
                y = q * 1.25; cyl(.19, h * .66, (s * w, y, h * .33 - .3), RED, r); cyl(.2, .7, (s * w, y, 0), bot, r)
                bpy.ops.mesh.primitive_cone_add(radius1=.42, radius2=.05, depth=.3, location=(s * w, y, h * .66 - .1), vertices=4, rotation=(0, 0, math.pi / 4)); fin(bpy.context.object, BLK, r, .02)
            for z in (h * .2, h * .5): box((.16, 3.0, .24), (s * w, 0, z), RED, r); [box((.2, .08, .3), (s * w, q * 1.52, z), GRN, r) for q in (-1, 1)]
    box((2 * w + 1.9, .34, .42), (0, 0, h * .74), RED, r); [box((.08, .38, .46), (s * (w + .97), 0, h * .74), GRN, r) for s in (-1, 1)]
    N_ = 16; L = w + 1.75                                        # 反った笠木
    for z, d, th, mt in ((h - .2, .5, .34, RED), (h + .08, .66, .24, DRED), (h + .24, .8, .1, BLK)):
        f = lambda x: .42 * (abs(x) / L) ** 2.4
        P = [(-L + 2 * L * i / N_) for i in range(N_ + 1)]
        prism([(x, f(x)) for x in P] + [(x, f(x) + th) for x in reversed(P)], d, (0, 0, z), mt, r, .02)
    if name: box((.72, .16, 1.25), (0, -.3, h * .87), RED, r, .03); box((.54, .1, 1.05), (0, -.37, h * .87), BLK, r, .02); vtxt(name, .4, (0, -.43, h * .87), GOLD, r)
    return r

# ---------- 右の岸（石垣・木・照明灯・テトラ） ----------
def shore(x=8, y=42, n=70):
    R_ = random.Random(7); r = empty((x, y, 0)); st = mat("6C6660", .9); rk = [mat(c, .9) for c in ("4B4642", "5C554F", "3B3734")]; lf = [mat(c, .95) for c in ("3C5030", "4B5F33", "2D4028", "8A5560")]
    box((40, 1, 2.2), (20, 2, 1.1), st, r, .05)
    for i in range(n):
        o = ball(R_.uniform(.35, .75), (R_.uniform(-1.5, 24), R_.uniform(-.6, 1.4), R_.uniform(0, .5)), R_.choice(rk), r, (1, R_.uniform(.7, 1.2), R_.uniform(.6, .9)), 6); o.data.shade_flat()
    for i in range(46):
        o = ball(R_.uniform(.7, 1.5), (R_.uniform(.5, 26), R_.uniform(2.5, 5), 2 + R_.uniform(.1, 1.7)), R_.choice(lf[:3] * 3 + lf[3:]), r, (1.2, 1, .8), 28)
        d = o.modifiers.new("d", "DISPLACE"); tx = bpy.data.textures.new("n", "CLOUDS"); tx.noise_scale = .35; d.texture = tx; d.strength = .7
    for i in (2.5, 6, 10, 15): cyl(.05, 7, (i, 3, 5), BLK, r, 0, v=8); box((.9, .1, .12), (i, 3, 8.4), BLK, r, .01); box((.7, .1, .1), (i, 3, 8.0), BLK, r, .01)
    return r

# ---------- 小さな登場人物 ----------
def person(col, k=1, hair="3B2A22"):
    r = empty(); b = empty((0, 0, 0), r); sk = mat("FFCF9E", .5)
    ball(.24, (0, 0, .3), mat(col, .6), b, (1, .85, 1.25), 16); ball(.25, (0, 0, .75), sk, b, seg=16); ball(.265, (0, .045, .81), mat(hair, .6), b, (1, .95, .9), 16)
    f = Face(b, 0, -.23, .73, .5, cheeks=False); r.scale = (k,) * 3
    return r, b, f
def glow(col="FFE9A8", e=2.5): return mat(col, .5, emit=e)
