"""「夕焼けの海」シリーズの共通の世界（04〜06）：空・海・富士山・堤防・人の後ろ姿。
kit.py の上に重ねて使う。空と山は発光で描き、海は本当に映り込む。場面(Shot)ごとに物の出し入れとカメラを切り替える。"""
from kit import *
from kit import _m
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import mathutils
FD = os.environ.get("FRAMES", "f")      # 下見は FRAMES=pv のように別フォルダへ
TMP = f"{W}/tex"; os.makedirs(TMP, exist_ok=True)
FONT = f"{W}/../ShipporiMincho-Bold.ttf"
rnd = random.Random(7)

# ---------- ノードの小道具 ----------
class N:
    """数式のようにノードをつなぐ"""
    def __init__(s, tree): s.t = tree
    def new(s, typ, **kw):
        n = s.t.nodes.new(typ)
        for k, v in kw.items(): setattr(n, k, v)
        return n
    def put(s, sock, v):
        if hasattr(v, "is_output"): s.t.links.new(v, sock)
        else: sock.default_value = v
    def math(s, op, a, b=0., c=0., clamp=False):
        n = s.new("ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b, c)): s.put(n.inputs[i], v)
        return n.outputs[0]
    def ramp(s, f, stops, mode="LINEAR"):
        n = s.new("ShaderNodeValToRGB"); e = n.color_ramp; e.interpolation = mode
        while len(e.elements) < len(stops): e.elements.new(.5)
        for q, (p, c) in zip(e.elements, stops): q.position = p; q.color = srgb(c) if isinstance(c, str) else (c, c, c, 1)
        s.put(n.inputs[0], f); return n.outputs[0]
    def mix(s, f, a, b):
        n = s.new("ShaderNodeMix", data_type="RGBA"); q = [i for i in n.inputs if i.enabled]
        s.put(q[0], f); s.put(q[1], srgb(a) if isinstance(a, str) else a); s.put(q[2], srgb(b) if isinstance(b, str) else b)
        return next(o for o in n.outputs if o.enabled)
    def noise(s, vec, scale=5., detail=3., w=None, rough=.5):
        n = s.new("ShaderNodeTexNoise", noise_dimensions="4D" if w is not None else "3D")
        s.put(n.inputs["Vector"], vec); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; n.inputs["Roughness"].default_value = rough
        if w is not None: s.put(n.inputs["W"], w)
        return n.outputs[0]
    def xyz(s, v): n = s.new("ShaderNodeSeparateXYZ"); s.put(n.inputs[0], v); return n.outputs
    def vec(s, x, y, z):
        n = s.new("ShaderNodeCombineXYZ")
        for i, v in enumerate((x, y, z)): s.put(n.inputs[i], v)
        return n.outputs[0]
NIGHT, CLOCK = [], []       # 夜の度合いと時刻を受け取るノード
def knob(n, box): v = n.new("ShaderNodeValue"); box.append(v); return v.outputs[0]

# ---------- 空 ----------
n = N(wd.node_tree); d = n.xyz(n.new("ShaderNodeTexCoord").outputs["Generated"])
el = n.math("ABSOLUTE", d[2]); ni = knob(n, NIGHT); ck = knob(n, CLOCK)
day = n.ramp(el, [(0, "8E86B4"), (.03, "B98BA8"), (.075, "E39C93"), (.14, "F3B777"), (.24, "F2D08C"), (.40, "D9D2B4"), (.60, "A9BBC8"), (.95, "7898BA")])
ngt = n.ramp(el, [(0, "4A3F6E"), (.05, "4B3C72"), (.16, "2F2F63"), (.4, "171E47"), (.9, "0B1230")])
q = n.math("ADD", el, .16); px, py = n.math("DIVIDE", d[0], q), n.math("DIVIDE", d[1], q)
drift = n.math("MULTIPLY", ck, .012)
st = n.noise(n.vec(n.math("ADD", n.math("MULTIPLY", px, .55), drift), n.math("MULTIPLY", py, 2.6), 3.1), 1.5, 6, rough=.62)
st = n.math("MULTIPLY", n.ramp(st, [(.46, 0.), (.72, 1.)]), n.ramp(el, [(.05, 0.), (.2, .75), (.7, .5)]))
day = n.mix(st, day, "FFF0D2")
pf = n.noise(n.vec(n.math("ADD", n.math("MULTIPLY", px, 1.0), drift), n.math("MULTIPLY", el, 13.), 9.7), 2.3, 5, rough=.55)
pf = n.math("MULTIPLY", n.ramp(pf, [(.60, 0.), (.67, 1.)]), n.ramp(el, [(.06, 0.), (.1, .85), (.38, .7), (.5, 0.)]))
day = n.mix(pf, day, "E58C8E")
star = n.new("ShaderNodeTexVoronoi"); n.put(star.inputs["Vector"], n.new("ShaderNodeTexCoord").outputs["Generated"]); star.inputs["Scale"].default_value = 95
sp = n.math("MULTIPLY", n.ramp(star.outputs["Distance"], [(.035, 1.), (.09, 0.)]), n.ramp(el, [(.1, 0.), (.3, 1.)]))
ngt = n.mix(sp, n.mix(n.math("MULTIPLY", st, .25), ngt, "5A5590"), "FFF6E0")
dsk = n.ramp(el, [(0, "9A6A9C"), (.04, "C97E94"), (.10, "DE8A78"), (.18, "B77F92"), (.32, "71669A"), (.55, "3D4580"), (.95, "20295C")])
dsk = n.mix(n.math("MULTIPLY", st, .35), dsk, "E9A9A0"); dsk = n.mix(n.math("MULTIPLY", pf, .7), dsk, "A85F86")
a1, a2 = n.math("MULTIPLY", ni, 2., clamp=True), n.math("SUBTRACT", n.math("MULTIPLY", ni, 2.), 1., clamp=True)     # 0=夕焼け .5=夕闇 1=夜
n.t.links.new(n.mix(a2, n.mix(a1, day, dsk), ngt), bg.inputs[0]); bg.inputs[1].default_value = 1.
wd.cycles.sampling_method = "MANUAL"; wd.cycles.sample_map_resolution = 256

# ---------- 素材 ----------
def emit_mat(name, build):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); q = N(t)
    e = q.new("ShaderNodeEmission"); o = q.new("ShaderNodeOutputMaterial"); t.links.new(e.outputs[0], o.inputs[0])
    build(q, e); return m
def rough(col, col2, scale=3., bump=.3, r=.8, coat=0):
    """むらと凹凸のある素材（コンクリート、木、岩など）"""
    k = ("rough", col, col2, scale, bump, r)
    if k in _m: return _m[k]
    m = bpy.data.materials.new("r" + col); m.use_nodes = True; q = N(m.node_tree)
    b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED"); p = q.new("ShaderNodeNewGeometry").outputs["Position"]
    f = q.noise(p, scale, 5, rough=.6); m.node_tree.links.new(q.mix(q.ramp(f, [(.35, 0.), (.65, 1.)]), col, col2), b.inputs["Base Color"])
    u = q.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; q.put(u.inputs["Height"], q.noise(p, scale * 4, 4)); m.node_tree.links.new(u.outputs[0], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = r; b.inputs["Coat Weight"].default_value = coat
    _m[k] = m; return m
def glow(col, power=1.):
    """明るさを後から変えられる光る素材。.v に強さを入れる"""
    m = emit_mat("g" + col, lambda q, e: (q.put(e.inputs[0], srgb(col)), q.put(e.inputs[1], power)))
    return m
def setglow(m, v): next(x for x in m.node_tree.nodes if x.type == "EMISSION").inputs[1].default_value = v
def picmat(img, name, emit=.75, alpha=False):
    p = f"{TMP}/{name}.png"; img.save(p); m = bpy.data.materials.new(name); m.use_nodes = True; q = N(m.node_tree); t = m.node_tree
    b = next(x for x in t.nodes if x.type == "BSDF_PRINCIPLED"); i = q.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(p)
    t.links.new(i.outputs[0], b.inputs["Base Color"]); t.links.new(i.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit; b.inputs["Roughness"].default_value = .4
    if alpha: t.links.new(i.outputs[1], b.inputs["Alpha"])
    m["b"] = 1; return m
def setpic(m, v): next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = v
def card(w, h, m, parent=None, loc=(0, 0, 0)):
    """-y を向いた1枚の板"""
    me = bpy.data.meshes.new("card"); me.from_pydata([(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for l, c in zip(uv.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
    o = bpy.data.objects.new("card", me); sc.collection.objects.link(o); me.materials.append(m); o.parent = parent; o.location = loc; return o
def mincho(s, size): return ImageFont.truetype(FONT, size)
def sign(s, w, h, fg="#F6E7C4", bgc=None, vertical=False, pad=.8, res=220):
    """明朝体の看板画像"""
    X, Y = int(w * res), int(h * res); im = Image.new("RGBA", (X, Y), bgc or (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    if vertical:
        z = int(min(X * pad, Y * pad / len(s))); f = mincho(s, z)
        for i, c in enumerate(s): dr.text((X / 2, Y / 2 + (i - (len(s) - 1) / 2) * z * 1.06), c, font=f, fill=fg, anchor="mm")
    else:
        z = int(min(Y * pad, X * pad / max(1, mincho(s, 100).getlength(s) / 100))); dr.text((X / 2, Y / 2), s, font=mincho(s, z), fill=fg, anchor="mm")
    return im

# ---------- 海・富士山・堤防 ----------
def sea():
    me = bpy.data.meshes.new("sea"); me.from_pydata([(-3000, -60, 0), (3000, -60, 0), (3000, 3000, 0), (-3000, 3000, 0)], [], [(0, 1, 2, 3)])
    o = bpy.data.objects.new("sea", me); sc.collection.objects.link(o)
    m = bpy.data.materials.new("sea"); m.use_nodes = True; t = m.node_tree; q = N(t); t.nodes.clear()
    pos = q.new("ShaderNodeNewGeometry").outputs["Position"]; x, y, z = q.xyz(pos); c = knob(q, CLOCK); nt = knob(q, NIGHT)
    def wave(sx, sy, speed, det): return q.noise(q.vec(q.math("MULTIPLY", x, sx), q.math("ADD", q.math("MULTIPLY", y, sy), q.math("MULTIPLY", c, speed * sy)), 0.), 1., det, w=q.math("MULTIPLY", c, speed))
    h = q.math("ADD", q.math("MULTIPLY", wave(.22, .5, .32, 2.), 1.), q.math("MULTIPLY", wave(.9, 2.4, .5, 3.), .28))
    far = q.math("MULTIPLY", y, 1 / 160, clamp=True)
    u = q.new("ShaderNodeBump"); u.inputs["Distance"].default_value = .55; q.put(u.inputs["Strength"], q.math("SUBTRACT", .62, q.math("MULTIPLY", far, .42))); q.put(u.inputs["Height"], h)
    dif = q.new("ShaderNodeBsdfDiffuse"); q.put(dif.inputs[0], q.mix(q.ramp(h, [(.45, 0.), (.95, 1.)]), "3F4E54", "7E7F78"))
    gl = q.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = .09; q.put(gl.inputs[0], (.92, .92, .92, 1))
    fr = q.new("ShaderNodeFresnel"); fr.inputs[0].default_value = 1.34
    for s_ in (dif, gl, fr): t.links.new(u.outputs[0], s_.inputs["Normal"])
    a = q.new("ShaderNodeMixShader"); q.put(a.inputs[0], q.math("ADD", q.math("MULTIPLY", fr.outputs[0], .85), .16, clamp=True)); t.links.new(dif.outputs[0], a.inputs[1]); t.links.new(gl.outputs[0], a.inputs[2])
    hz = q.new("ShaderNodeEmission"); q.put(hz.inputs[0], q.mix(nt, "8A82A8", "3A3462"))
    b = q.new("ShaderNodeMixShader"); q.put(b.inputs[0], q.ramp(q.math("MULTIPLY", y, 1 / 1400, clamp=True), [(.12, 0.), (.75, .85)])); t.links.new(a.outputs[0], b.inputs[1]); t.links.new(hz.outputs[0], b.inputs[2])
    out = q.new("ShaderNodeOutputMaterial"); t.links.new(b.outputs[0], out.inputs[0]); me.materials.append(m); return o
SEA = sea()
def fuji(loc=(0, 900, -2), R=330, H=118):
    nr, na = 70, 160; vs, fs = [], []
    for i in range(nr + 1):
        r = i / nr
        for j in range(na):
            a = 2 * math.pi * j / na; rid = mathutils.noise.fractal(Vector((math.cos(a) * 5, math.sin(a) * 5, r * 1.3)), .8, 2., 5)
            rr = max(r, .055); h = H * ((1 - rr) ** 2.15 * 1.12 + .0) + rid * 5.5 * min(1, r * 6) * (1 - r)
            if r < .055: h -= 2.2 * (1 - r / .055) - .8 * rid
            vs.append((math.cos(a) * r * R, math.sin(a) * r * R, h))
    for i in range(nr):
        for j in range(na): k = (j + 1) % na; fs.append((i*na+j, (i+1)*na+j, (i+1)*na+k, i*na+k))
    me = bpy.data.meshes.new("fuji"); me.from_pydata(vs, [], fs); me.update(); me.shade_smooth()
    o = bpy.data.objects.new("fuji", me); sc.collection.objects.link(o); o.location = loc
    def build(q, e):
        g = q.new("ShaderNodeNewGeometry"); x, y, z = q.xyz(g.outputs["Position"]); hh = q.math("MULTIPLY", z, 1 / H, clamp=True)
        dot = q.new("ShaderNodeVectorMath", operation="DOT_PRODUCT"); q.put(dot.inputs[0], g.outputs["Normal"]); dot.inputs[1].default_value = (-.72, -.5, .45)
        sh = q.ramp(dot.outputs["Value"], [(.1, 0.), (.95, 1.)])
        wob = q.math("ADD", hh, q.math("MULTIPLY", q.math("SUBTRACT", q.noise(g.outputs["Position"], .05, 6, rough=.65), .5), .34))
        rock = q.mix(sh, "4E4F86", "7A6E9E"); snow = q.mix(sh, "A989AE", "F6B8A6")
        c = q.mix(q.ramp(wob, [(.60, 0.), (.74, 1.)]), rock, snow); c = q.mix(q.ramp(hh, [(0., .92), (.42, 0.)]), c, "8F88B6")
        nc = q.mix(q.ramp(wob, [(.60, 0.), (.74, 1.)]), "23244F", "5C5C90"); nc = q.mix(q.ramp(hh, [(0., .9), (.4, 0.)]), nc, "463C6C")
        q.put(e.inputs[0], q.mix(knob(q, NIGHT), c, nc))
    me.materials.append(emit_mat("fuji", build)); return o
FUJI = fuji()
def hills():
    m = emit_mat("hill", lambda q, e: q.put(e.inputs[0], q.mix(knob(q, NIGHT), "8580AE", "372F5C")))
    for s_, y, a, sd in ((1, 1050, 26, 1), (1, 990, 15, 5)):
        pts = [(-900 + i * 12, y, max(0, a * (.55 + mathutils.noise.fractal(Vector((i * .045 + sd, sd, 0)), .9, 2, 4)))) for i in range(151)]
        vs = pts + [(p[0], y, -5) for p in pts]; me = bpy.data.meshes.new("h"); me.from_pydata(vs, [], [(i, i+1, i+152, i+151) for i in range(150)])
        o = bpy.data.objects.new("h", me); sc.collection.objects.link(o); me.materials.append(m)
hills()
def inst(o, loc, rot=(0, 0, 0), s=1, parent=None):
    p = o.copy(); sc.collection.objects.link(p); p.location = loc; p.rotation_euler = rot; p.scale = (s,) * 3 if not isinstance(s, tuple) else s; p.parent = parent; return p
def lump(m, seed, amp=.35, sub=3, freq=1.6):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub, radius=1, location=HIDE); o = bpy.context.object
    for v in o.data.vertices: v.co *= 1 + amp * mathutils.noise.fractal(v.co * freq + Vector((seed * 7, 0, 0)), .8, 2, 4)
    o.data.materials.append(m); o.data.shade_smooth(); return o
ROCK = [lump(rough("3A3634", "6A6058", 1.2, .6, .7), i, .45, 2) for i in range(4)]
def leafy(seed, cols):
    """葉っぱの板をたくさん貼った茂み"""
    r = random.Random(seed); vs, fs = [], []
    for i in range(1500):
        d = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized(); rad = (.72 + .3 * r.random()) * (1 + .45 * mathutils.noise.fractal(d * 2 + Vector((seed, 0, 0)), .8, 2, 3)); p = d * rad
        a = Vector((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized(); b = a.cross(d).normalized(); z = .05 + .05 * r.random(); k = len(vs)
        vs += [p - a * z, p + b * z * .6, p + a * z, p - b * z * .6]; fs.append((k, k+1, k+2, k+3))
    me = bpy.data.meshes.new("leaf"); me.from_pydata(vs, [], fs); o = bpy.data.objects.new("leaf", me); sc.collection.objects.link(o); o.location = HIDE
    for c in cols: me.materials.append(mat(c, .7))
    for p in me.polygons: p.material_index = r.randrange(len(cols))
    return o
BUSH = [leafy(i, ("2E4326", "3F5A2D", "24371F", "56683A")) for i in range(3)] + [leafy(9, ("C98A9A", "B7707F", "8E5A5E", "5A5A3A"))]
LAMP = glow("FFE3B0", .9)
WALLM = rough("77706A", "8F877D", .7, .35, .85)
def shore(side=1, x0=17, y0=42):
    """右（左）奥へ続く堤防・岩・木・照明塔"""
    r = random.Random(3); g = empty()
    for i in range(16):
        y = y0 + i * 9; x = x0 + i * 2.2; box((3.4, 9.6, 3.4), (side * (x + 2), y, 1.5), WALLM, g, .08).rotation_euler.z = -side * .24
        box((3.8, 9.6, .3), (side * (x + 2), y, 3.3), rough("8F877D", "A39B8F", .7, .3, .85), g, .05).rotation_euler.z = -side * .24
        for k in range(15): inst(r.choice(ROCK), (side * (x - .6 - 2.4 * r.random()), y + r.uniform(-4.6, 4.6), r.uniform(-.2, .75)), [r.uniform(0, 6) for _ in "123"], r.uniform(.45, 1.05), g)
        for k in range(5): z = r.uniform(1.7, 3.6); inst(BUSH[3] if r.random() < .16 else r.choice(BUSH[:3]), (side * (x + 5 + 5 * r.random()), y + r.uniform(-4, 4), 3.2 + z * .45), (0, 0, r.uniform(0, 6)), z, g)
        if i % 3 == 1:
            cyl(.13, 11, (side * (x + 5), y, 8.5), mat("4A4650", .6), g, 0, v=8); box((2.2, .2, .2), (side * (x + 5), y, 14), mat("4A4650", .6), g, 0)
            for k in (-.8, 0, .8): box((.55, .3, .4), (side * (x + 5) + k, y - .1, 14.35), LAMP, g, 0)
    return g

# ---------- 後ろ姿のふたり ----------
def friend(x, y, z, hair="2A1E1C", bob=True, skirt=True, parent=None, lean=0.):
    """堤防に腰かけた後ろ姿（カメラは背中側）"""
    r = empty((x, y, z), parent); SK, SH, NV, HA = mat("E9B898", .6), rough("F2EEE6", "E8E4E0", 9, .1, .8), mat("252C48", .8), mat(hair, .42, coat=.15)
    r.rotation_euler.y = lean
    prism([(-.17, 0), (.17, 0), (.2, .3), (.23, .5), (.16, .57), (-.16, .57), (-.23, .5), (-.2, .3)], .24, (0, 0, .06), SH, r, .07)
    cyl(.055, .14, (0, .0, .67), SK, r, 0, v=16)
    ball(.125, (0, .015, .82), SK, r, (.92, 1, 1.12), 24); ball(.145, (0, -.012, .85), HA, r, (.98, 1, 1.08), 24)
    if bob: ball(.158, (0, -.012, .775), HA, r, (1.0, .9, 1.28), 24)
    prism([(-.24, 0), (.24, 0), (.19, .17), (-.19, .17)], .34, (0, .05, -.04), NV, r, .05)
    if skirt: prism([(-.15, .43), (.15, .43), (.12, .56), (-.12, .56)], .05, (0, -.125, .06), NV, r, .01)
    for q in (-1, 1):
        a = line([(q * .215, 0, .53), (q * .27, -.05, .3), (q * .29, -.03, .02)], .045, SK, r); line([(q * .205, 0, .55), (q * .255, -.035, .37)], .062, SH, r)
        line([(q * .09, .1, .03), (q * .1, .42, .02), (q * .1, .5, -.38)], .065, SK, r); box((.09, .22, .08), (q * .1, .55, -.42), mat("2B2422", .4), r, .03)
    return r

# ---------- 光 ----------
sl = bpy.data.lights.new("sun", "SUN"); sl.energy = 2.6; sl.angle = .09; sl.color = (1, .74, .52)
SUN = bpy.data.objects.new("sun", sl); sc.collection.objects.link(SUN); SUN.rotation_euler = Vector((.62, .72, -.36)).to_track_quat("-Z", "Y").to_euler()
def lamp(loc, power, col=(1, .9, .75), size=.3, parent=None):
    l = bpy.data.lights.new("p", "POINT"); l.energy = power; l.color = col; l.shadow_soft_size = size
    o = bpy.data.objects.new("p", l); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o

COIN = mat("E9B44C", .28, metal=.85)
def coin(r=.22, parent=None, m=None):
    g = empty(parent=parent); cyl(r, r * .2, (0, 0, 0), m or COIN, g, r * .04, (math.pi / 2, 0, 0), 32); cyl(r * .72, r * .23, (0, 0, 0), mat("F6D27A", .35, metal=.7), g, r * .02, (math.pi / 2, 0, 0), 32); return g
class Fireworks:
    """shells: (秒, x, y, 高さ, 半径, 色1, 色2)。光の筋を毎コマ作り直す。海にも映る"""
    def __init__(s, shells, n=150, parent=None, dx=0):
        shells = [(q[0], q[1] + dx, *q[2:]) for q in shells]
        s.shells, s.n = shells, n; s.mats = {}; s.me = bpy.data.meshes.new("fw"); s.o = bpy.data.objects.new("fw", s.me); sc.collection.objects.link(s.o); s.o.parent = parent
        for q in shells:
            for c in q[5:7]:
                if c not in s.mats: s.mats[c] = len(s.mats); s.me.materials.append(glow(c, 2.6))
        s.mats["_"] = len(s.mats); s.me.materials.append(glow("FFF1CF", 2.2)); s.l = lamp((0, 0, 20), 0, (1, .8, .6), 2, parent)
    def set(s, t):
        vs, fs, ms = [], [], []; e = 0; lp = None; C = cam.location
        def streak(a, b, w, m):
            d = (b - a); v = d.cross((a + b) / 2 - C)
            if v.length < 1e-6 or d.length < 1e-6: return
            v = v.normalized() * w; k = len(vs); vs.extend((a - v * .25, a + v * .25, b + v, b - v)); fs.append((k, k+1, k+2, k+3)); ms.append(m)
        for i, (t0, x, y, z, R_, c1, c2) in enumerate(s.shells):
            u = t - t0; ctr = Vector((x, y, z))
            if -1.0 < u < 0:
                h = lambda q: z * (1 - (max(0, -q)) ** 2.0); a = Vector((x + .15 * math.sin(u * 9), y, h(u - .16))); streak(a, Vector((x + .15 * math.sin(u * 9 + .4), y, h(u))), R_ * .013, s.mats["_"])
            if 0 <= u < 2.4:
                r = random.Random(i * 31 + 5); pos = lambda q, d, k: ctr + d * R_ * k * (1 - math.exp(-2.6 * max(0, q))) - Vector((0, 0, R_ * .13 * max(0, q) ** 2))
                fade = cl((2.4 - u) / 1.5)
                for j in range(s.n):
                    zz = r.uniform(-1, 1); an = r.uniform(0, 6.283); q = math.sqrt(1 - zz * zz); d = Vector((q * math.cos(an), q * math.sin(an), zz)); inner = j % 3 == 0; k = .52 if inner else r.uniform(.94, 1.03)
                    if r.random() > fade * 1.25: continue
                    if u > 1.3 and math.sin(t * 40 + j * 2.1) < -.2: continue
                    streak(pos(u - .32 * (.4 + fade), d, k), pos(u, d, k), R_ * .0125 * (.45 + .55 * fade), s.mats[c2 if inner else c1])
                p = math.exp(-u * 1.7) * min(1, u * 12 + .3)
                if p > e: e = p; lp = ctr
        m = s.me; m.clear_geometry(); m.from_pydata(vs, [], fs)
        if ms: m.polygons.foreach_set("material_index", ms)
        m.update(); s.l.data.energy = 60000 * e
        if lp: s.l.location = (lp.x * .5, lp.y * .45, lp.z)
        return e

# ---------- 場面の切り替え ----------
def tree(o):
    out = [o]
    for c in o.children: out += tree(c)
    return out
class Shots:
    """[(開始秒, グループの列, (注視点, 位置)の始まり, 終わり), ...] カメラは場面の間ゆっくり動き続ける"""
    def __init__(s, shots, groups):
        s.shots = shots; s.cur = None; s.objs = {k: tree(g) for k, g in groups.items()}
    def at(s, t):
        i = max(k for k, v in enumerate(s.shots) if v[0] <= t + 1e-6); a = s.shots[i]; e = s.shots[i + 1][0] if i + 1 < len(s.shots) else END
        return i, cl((t - a[0]) / (e - a[0])), t - a[0]
    def set(s, t):
        i, u, dt = s.at(t); a = s.shots[i]
        if s.cur != i:
            for k, g in s.objs.items():
                for o in g: o.hide_render = k not in a[1]
            s.cur = i
        k = u * .8 + .2 * (u * u * (3 - 2 * u)); tg, ps = mix(a[2][0], a[3][0], k), mix(a[2][1], a[3][1], k)
        tg = (tg[0], tg[1], tg[2] + .11 * math.dist(tg, ps))      # 上に字幕の空を残すため、少し見上げる
        look(tg, (ps[0], ps[1], ps[2] + .018 * math.sin(t * 1.3))); cd.lens = a[4] if len(a) > 4 else 32
        return i, u, dt
def tick(t, night=0., sun=None):
    for v in CLOCK: v.outputs[0].default_value = t
    for v in NIGHT:
        if abs(v.outputs[0].default_value - night) > 1e-4: v.outputs[0].default_value = night
    sl.energy = 2.6 * (1 - night) ** 1.5 + .1; bg.inputs[1].default_value = 1. - .1 * night

def go(update, anchors=None):
    """anchors: 名前→時刻tでの位置を返す関数"""
    r = sc.render; r.engine = "CYCLES"; r.resolution_x = RX; r.resolution_y = RX * 16 // 9; r.use_persistent_data = True
    c = sc.cycles; c.samples = 8; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transparent_max_bounces = 8; c.use_light_tree = False
    c.use_denoising = True; c.denoising_prefilter = "FAST"; c.denoising_quality = "BALANCED"; c.use_adaptive_sampling = False
    c.sample_clamp_indirect = 3; c.seed = 1; c.caustics_reflective = c.caustics_refractive = False; cd.clip_end = 5000
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; r.image_settings.file_format = "PNG"; r.image_settings.compression = 15
    for f in range(A, min(B, T["frames"]), STEP):
        p = f"{W}/{FD}/{f:04d}.png"
        if os.path.exists(p) and "--skip" in sys.argv: continue
        update(f / FPS); r.filepath = p; bpy.ops.render.render(write_still=True)
