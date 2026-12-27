"""夕暮れの海・鳥居・富士山のセット（04・05で使用）。1単位=1m。kit.py の部品の上に作る。
使い方: シーン側で from sea import * → update(t) を書く → film(update, anchors)"""
import numpy as np
from kit import *
import kit
r3 = np.random.default_rng(7)
SC = f"{W}/ShipporiMincho-ExtraBold.ttf"

# ---------- 空（正距円筒の絵を計算で描く） ----------
def vnoise(h, w, fx, fy, seed, octv=5):
    g = np.random.default_rng(seed); out = np.zeros((h, w)); a = 1; tot = 0
    for o in range(octv):
        nx, ny = max(2, int(fx * 2 ** o)), max(2, int(fy * 2 ** o)); G = g.random((ny + 1, nx)); G = np.concatenate([G, G[:, :1]], 1)
        x = np.linspace(0, nx, w, endpoint=False); y = np.linspace(0, ny, h, endpoint=False)
        xi, yi = x.astype(int), y.astype(int); u, v = x - xi, y - yi; u, v = u * u * (3 - 2 * u), (v * v * (3 - 2 * v))[:, None]
        out += a * ((G[yi][:, xi] * (1 - u) + G[yi][:, xi + 1] * u) * (1 - v) + (G[yi + 1][:, xi] * (1 - u) + G[yi + 1][:, xi + 1] * u) * v); tot += a; a *= .5
    return out / tot
def lin(h): return np.array(srgb(h)[:3])
def sm(x, a, b): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)
def sky_image(w=4096, h=2048):
    el = (np.arange(h) + .5) / h * 180 - 90; az = (np.arange(w) + .5) / w * 360 - 180
    keys = [(-90, "4A4A5E"), (-1, "6E6C92"), (0, "8C82AC"), (2, "C98BA4"), (5, "F0A078"), (10, "F8BE72"), (17, "F5D592"), (27, "D9D3BC"), (42, "A2B4C4"), (90, "6885A8")]
    C = np.stack([lin(c) for _, c in keys]); K = [k for k, _ in keys]
    im = np.stack([np.interp(el, K, C[:, i]) for i in range(3)], -1)[:, None, :].repeat(w, 1)
    E_ = el[:, None]
    ci = vnoise(h, w, 9, 60, 1, 6); ci2 = vnoise(h, w, 5, 24, 2, 4)            # 横に流れる筋雲
    m = (sm(ci, .5, .72) * sm(ci2, .42, .66) * sm(E_, 3, 12) * .75)[..., None]
    im = im * (1 - m) + np.where(E_[..., None] < 18, lin("FFE6BE"), lin("F4F1EC")) * m
    pu = vnoise(h, w, 34, 40, 3, 5); pu2 = vnoise(h, w, 13, 26, 9, 2)                     # 桃色のちぎれ雲
    m = (sm(pu * .62 + pu2 * .38, .585, .67) * sm(E_, 3.5, 7) * (1 - sm(E_, 24, 40)) * .85)[..., None]
    im = im * (1 - m) + (lin("D9788C") + (lin("FFC09A") - lin("D9788C")) * sm(pu * .5 + ci2 * .5, .42, .66)[..., None]) * m
    lo = (sm(vnoise(h, w, 7, 90, 5, 4), .5, .7) * sm(E_, .5, 2) * (1 - sm(E_, 5, 9)) * .55)[..., None]
    im = im * (1 - lo) + lin("9A7FB0") * lo
    im *= (1 + .35 * np.exp(-(np.minimum(abs(az - 0), 360) / 50) ** 2))[None, :, None] * 1.0
    px = np.ones((h, w, 4), np.float32); px[..., :3] = im
    i = bpy.data.images.new("sky", w, h, float_buffer=True); i.colorspace_settings.name = "Linear Rec.709"; i.pixels.foreach_set(px.ravel()); i.pack(); return i
N_ = wd.node_tree.nodes; L_ = wd.node_tree.links
_tx = N_.new("ShaderNodeTexEnvironment"); _tx.image = sky_image()
_mp = N_.new("ShaderNodeMapping"); _mp.inputs["Rotation"].default_value = (0, 0, math.radians(90)); _co = N_.new("ShaderNodeTexCoord")
L_.new(_co.outputs["Generated"], _mp.inputs[0]); L_.new(_mp.outputs[0], _tx.inputs[0]); L_.new(_tx.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 1.0
wd.cycles.sampling_method = "MANUAL"; wd.cycles.sample_map_resolution = 512
_s = bpy.data.lights.new("sun", "SUN"); _s.energy = 2.3; _s.angle = .06; _s.color = (1, .80, .60)
_so = bpy.data.objects.new("sun", _s); sc.collection.objects.link(_so); _so.rotation_euler = Vector((.62, .72, -.34)).to_track_quat("-Z", "Y").to_euler()

class NT:
    """ノードを短く書くための道具"""
    def __init__(s, name): s.m = bpy.data.materials.new(name); s.m.use_nodes = True; s.t = s.m.node_tree; s.p = next(n for n in s.t.nodes if n.type == "BSDF_PRINCIPLED"); s.o = next(n for n in s.t.nodes if n.type == "OUTPUT_MATERIAL")
    def n(s, k, *a, **kw):
        x = s.t.nodes.new("ShaderNode" + k)
        for q, v in kw.items(): setattr(x, q, v)
        for i, v in enumerate(a): s.put(v, x.inputs[i])
        return x
    def put(s, v, i):
        if v is None: return
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, i)
        else: i.default_value = v
    def math(s, op, a, b=0., c=None, clamp=False): return s.n("Math", a, b, c, operation=op, use_clamp=clamp).outputs[0]
    def noise(s, vec, scale, detail=3, w=None):
        x = s.t.nodes.new("ShaderNodeTexNoise"); x.noise_dimensions = "4D" if w is not None else "3D"; s.put(vec, x.inputs["Vector"]); s.put(w, x.inputs["W"]) if w is not None else 0
        x.inputs["Scale"].default_value = scale; x.inputs["Detail"].default_value = detail; return x.outputs[0]
    def step(s, v, a, b): x = s.n("MapRange", v, a, b, 0., 1., interpolation_type="SMOOTHSTEP"); return x.outputs[0]
    def mix(s, f, a, b):
        x = s.t.nodes.new("ShaderNodeMix"); x.data_type = "RGBA"; q = [i for i in x.inputs if i.enabled]; s.put(f, q[0]); s.put(a, q[1]); s.put(b, q[2]); return [o for o in x.outputs if o.enabled][0]
    def val(s, v=0.): x = s.t.nodes.new("ShaderNodeValue"); x.outputs[0].default_value = v; return x.outputs[0]
    def xyz(s): g = s.n("NewGeometry"); x = s.n("SeparateXYZ", g.outputs["Position"]); return g.outputs["Position"], x.outputs

# ---------- 海 ----------
def _grid():
    v = [0.]; d = .55
    while v[-1] < 26000: v.append(v[-1] + d); d *= 1.0 if v[-1] < 34 else 1.055
    v = np.array(v); return np.concatenate([-v[:0:-1], v])
_gx = _grid(); _n = len(_gx); XX, YY = np.meshgrid(_gx, _gx - 8); XF, YF = XX.ravel(), YY.ravel()
_i = np.arange(_n * _n).reshape(_n, _n); _q = np.stack([_i[:-1, :-1], _i[:-1, 1:], _i[1:, 1:], _i[1:, :-1]], -1).reshape(-1, 4)
_me = bpy.data.meshes.new("sea"); _me.from_pydata(np.stack([XF, YF, XF * 0], -1).tolist(), [], _q.tolist()); SEA = bpy.data.objects.new("sea", _me); sc.collection.objects.link(SEA)
_wv = []
for k in range(26):
    L = 1.7 * 1.135 ** k; a = r3.normal(-1.35, .55); _wv.append((2 * math.pi / L, a, .0075 * L ** .95, r3.random() * 6.28))
_dist = np.hypot(XF, YF + 8); _fade = 1 / (1 + (_dist / 70) ** 2)
def sea_z(x, y, t, fade=1): return sum(A_ * np.sin(k * (x * math.cos(a) + y * math.sin(a)) - math.sqrt(9.8 * k) * t * .8 + p) for k, a, A_, p in _wv) * fade
RIP = []        # 波紋 [(時刻, x, y, 強さ)]
s = NT("sea"); P, X3 = s.xyz(); SEA_W, SEA_R, SEA_ON = s.val(), s.val(0), s.val(0)
cd_ = s.n("CameraData").outputs["View Distance"]
flat = s.n("VectorMath", P, (1, .55, 1), operation="MULTIPLY").outputs[0]
h = s.math("ADD", s.math("MULTIPLY", s.noise(flat, 1.5, 4, SEA_W), .30), s.math("MULTIPLY", s.noise(flat, .16, 3, SEA_W), 1.6))
bump = s.n("Bump"); s.put(h, bump.inputs["Height"]); bump.inputs["Distance"].default_value = .55
s.put(s.n("MapRange", cd_, 10., 900., .55, .10).outputs[0], bump.inputs["Strength"]); s.put(bump.outputs[0], s.p.inputs["Normal"])
rad = s.math("POWER", s.math("ADD", s.math("POWER", X3[0], 2.), s.math("POWER", X3[1], 2.)), .5)
wob = s.math("MULTIPLY", s.math("SUBTRACT", s.noise(P, .05, 3), .5), 40.)
dd = s.math("SUBTRACT", SEA_R, s.math("ADD", rad, wob)); gold = s.math("MULTIPLY", s.step(dd, -14., 10.), SEA_ON)
rim = s.math("MULTIPLY", s.math("MULTIPLY", s.step(dd, -14., 0.), s.math("SUBTRACT", 1., s.step(dd, 0., 45.))), SEA_ON)
spark = s.math("MULTIPLY", s.step(s.noise(flat, 9., 2, SEA_W), .66, .74), gold)
s.put(s.mix(gold, srgb("26383F"), srgb("F2A01C")), s.p.inputs["Base Color"]); s.put(s.math("MULTIPLY", gold, .96), s.p.inputs["Metallic"])
s.p.inputs["Roughness"].default_value = .17; s.p.inputs["IOR"].default_value = 1.333
s.put(srgb("FFB52E"), s.p.inputs["Emission Color"]); s.put(s.math("ADD", s.math("MULTIPLY", gold, .035), s.math("ADD", s.math("MULTIPLY", rim, .45), s.math("MULTIPLY", spark, 3.))), s.p.inputs["Emission Strength"])
hz = s.math("MULTIPLY", s.step(cd_, 250., 6500.), .93); em = s.n("Emission", srgb("857CA6"), 1.)      # 水平線のかすみ
s.t.links.new(s.n("MixShader", hz, s.p.outputs[0], em.outputs[0]).outputs[0], s.o.inputs[0]); _me.materials.append(s.m); _me.shade_smooth()
def sea(t, gold_r=0, on=1.):
    """gold_r=金色に染まる半径(m)"""
    z = sea_z(XF, YF, t, _fade)
    for a, x, y, g in RIP:
        u = t - a
        if 0 < u < 4: d = np.hypot(XF - x, YF - y); z = z + g * np.exp(-u * 1.1) * np.exp(-((d - u * 9) / 3.2) ** 2) * np.cos((d - u * 9) * 1.6)
    _me.vertices.foreach_set("co", np.stack([XF, YF, z], -1).astype(np.float32).ravel()); _me.update()
    SEA_W.default_value = t * .45; SEA_R.default_value = gold_r; SEA_ON.default_value = on if gold_r > 0 else 0

# ---------- 富士山（遠いので光る絵として描く） ----------
def fuji(x=1500, y=15000, H=2350, R0=9500):
    nr, na = 90, 360; r = np.linspace(0, 1, nr); a = np.linspace(0, 2 * math.pi, na, endpoint=False)
    prof = np.clip(1.16 * np.exp(-3.35 * r) - .045, 0, None); prof = np.minimum(prof, .935 + .0 * r)
    g = np.random.default_rng(5); rid = sum(np.sin(a * k + g.random() * 6.28) / k ** .55 for k in (5, 7, 11, 17, 23, 31, 43, 61)); rid /= abs(rid).max()
    vs = []
    for i in range(nr):
        for j in range(na):
            w_ = .045 * rid[j] * min(1, r[i] * 9) * (1 - r[i]); vs.append((r[i] * R0 * math.cos(a[j]), r[i] * R0 * math.sin(a[j]), H * max(0, prof[i] + w_ * prof[i] * 1.6 + (.012 * math.sin(a[j] * 3 + 1) if i < 5 else 0))))
    fs = [(i * na + j, i * na + (j + 1) % na, (i + 1) * na + (j + 1) % na, (i + 1) * na + j) for i in range(nr - 1) for j in range(na)]
    me = bpy.data.meshes.new("fuji"); me.from_pydata(vs, [], fs); me.shade_smooth(); o = bpy.data.objects.new("fuji", me); sc.collection.objects.link(o); o.location = (x, y, -10)
    s = NT("fuji"); P, X3 = s.xyz(); hh = s.math("DIVIDE", X3[2], H); g = s.n("NewGeometry").outputs["Normal"]
    lit = s.n("VectorMath", g, tuple(Vector((-.75, -.55, .35)).normalized()), operation="DOT_PRODUCT").outputs["Value"]
    nz = s.math("SUBTRACT", s.noise(s.n("VectorMath", P, (.004, .004, .0011), operation="MULTIPLY").outputs[0], 1., 5), .5)
    snow = s.step(s.math("ADD", hh, s.math("MULTIPLY", nz, .55)), .56, .70)
    rock = s.mix(s.step(lit, -.1, .75), srgb("4F5590"), srgb("7C6EA6")); sn = s.mix(s.step(lit, -.05, .7), srgb("B58BB0"), srgb("FFC4B0"))
    c = s.mix(snow, rock, sn); c = s.mix(s.math("MULTIPLY", s.math("SUBTRACT", 1., s.step(hh, .0, .42)), .85), c, srgb("8C82AC"))
    s.t.links.new(s.n("Emission", c, 1.).outputs[0], s.o.inputs[0]); me.materials.append(s.m); return o
FUJI = fuji()

# ---------- 鳥居（高さ16.6m） ----------
def paint(name, col, dark, rust=False):
    s = NT(name); P, X3 = s.xyz(); nz = s.noise(s.n("VectorMath", P, (1, 1, .22), operation="MULTIPLY").outputs[0], 1.6, 5)
    c = s.mix(s.step(nz, .35, .75), srgb(col), srgb(dark))
    if rust:
        k = s.math("ADD", X3[2], s.math("MULTIPLY", s.math("SUBTRACT", nz, .5), -2.6)); c = s.mix(s.step(k, 1.4, 2.5), srgb("54382A"), c); c = s.mix(s.step(k, .3, .9), srgb("2B241E"), c)
    s.put(c, s.p.inputs["Base Color"]); s.p.inputs["Roughness"].default_value = .42; b = s.n("Bump"); s.put(nz, b.inputs["Height"]); b.inputs["Strength"].default_value = .12; s.put(b.outputs[0], s.p.inputs["Normal"]); return s.m
RED, REDP, BLK, GRN = paint("red", "D6301A", "AE2212"), paint("redp", "D6301A", "AE2212", True), mat("1E1B1C", .45), mat("5E7F72", .6)
def gold_mat(name="gold", rough=.16, emit=.10, bars=0.):
    s = NT(name); s.p.inputs["Base Color"].default_value = srgb("FFB92E"); s.p.inputs["Metallic"].default_value = 1; s.p.inputs["Roughness"].default_value = rough
    s.p.inputs["Emission Color"].default_value = srgb("FF9C12"); s.p.inputs["Emission Strength"].default_value = emit; return s.m
GOLD = gold_mat(); GLOWG = mat("FFC23A", .4, emit=3.5)
def torii(parent=None):
    T0 = empty(parent=parent)
    def pil(x, y, r, h, lean=0, m=REDP):
        bpy.ops.mesh.primitive_cone_add(radius1=r * 1.12, radius2=r * .88, depth=h + 3, location=(x + lean * .5, y, (h - 3) / 2), vertices=48); o = fin(bpy.context.object, m, T0); o.rotation_euler = (0, math.atan2(lean, h), 0); return o
    for q in (-1, 1):
        pil(q * 5.6, 0, .82, 13.4, -q * .55); cyl(1.12, .5, (q * 5.0, 0, 13.0), RED, T0, .12)
        for y in (-3.6, 3.6):
            pil(q * 6.0, y, .46, 8.8, -q * .15); cyl(.62, .25, (q * 5.85, y, 8.8), BLK, T0, .05)
            bpy.ops.mesh.primitive_cone_add(radius1=1.05, radius2=.12, depth=.75, location=(q * 5.85, y, 9.25), vertices=4, rotation=(0, 0, math.pi / 4)); o = fin(bpy.context.object, BLK, T0); o.data.shade_flat()
        for z in (3.7, 7.0):
            box((.36, 9.2, .62), (q * 5.75, 0, z), RED, T0, .05)
            for y in (-4.4, 4.4): box((.42, .3, .7), (q * 5.75, y, z), GRN, T0, .03)
    box((15.6, .55, 1.05), (0, 0, 10.7), RED, T0, .05)
    for q in (-1, 1): box((.3, .62, 1.12), (q * 7.9, 0, 10.7), GRN, T0, .03)
    def beam(hw, y, z0, z1, up, m, slope=.0):
        n = 24; vs = []; fs = []
        for i in range(n + 1):
            u = i / n * 2 - 1; c = up * abs(u) ** 2.4; x = u * hw
            vs += [(x - .0, -y, z0 + c), (x, y, z0 + c), (x + u * slope, y, z1 + c), (x + u * slope, -y, z1 + c)]
        for i in range(n):
            a = i * 4
            for k in range(4): fs.append((a + k, a + (k + 1) % 4, a + 4 + (k + 1) % 4, a + 4 + k))
        fs += [(3, 2, 1, 0), (n * 4, n * 4 + 1, n * 4 + 2, n * 4 + 3)]
        me = bpy.data.meshes.new("b"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("b", me); sc.collection.objects.link(o); fin(o, m, T0, .05); return o
    beam(9.6, .62, 13.25, 14.15, 1.0, RED, .15); beam(10.9, .85, 14.15, 15.05, 1.15, RED, .35); beam(11.5, 1.45, 15.05, 15.42, 1.18, BLK, .15)
    box((1.5, .3, 2.1), (0, -.72, 12.05), RED, T0, .05); box((1.14, .12, 1.74), (0, -.9, 12.05), BLK, T0, .02); box((.4, .5, 1.9), (0, 0, 12.0), RED, T0)
    f = text("金", 1.15, (0, -.98, 12.0), GOLD, T0); f.data.font = bpy.data.fonts.load(SC, check_existing=True); return T0
TORII = torii()

# ---------- 右手の岸 ----------
def rockmesh(seed):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1); o = bpy.context.object; g = np.random.default_rng(seed)
    for v in o.data.vertices: v.co *= 1 + g.normal(0, .13)
    o.location = HIDE; return o
_rk, _lf = [mat(c, .85) for c in ("4A4342", "5A504C", "37322F")], [mat(c, .9) for c in ("2B3A22", "39481F", "1F2F20", "6B4048")]
def inst(o, loc, sca, m, rz=0, parent=None):
    d = o.data if m.name == o.name else o.data
    q = bpy.data.objects.new("i", d); sc.collection.objects.link(q); q.location = loc; q.scale = sca if isinstance(sca, tuple) else (sca,) * 3; q.rotation_euler = (rz * .7, rz * .4, rz); q.parent = parent
    if not d.materials: d.materials.append(m)
    q.material_slots[0].link = "OBJECT"; q.material_slots[0].material = m; return q
def shore():
    rs = [rockmesh(i) for i in range(3)]; g = np.random.default_rng(11)
    P0, P1 = np.array([44., 190.]), np.array([135., 60.]); d = (P1 - P0) / np.linalg.norm(P1 - P0); nn = np.array([-d[1], d[0]]) * 1.0
    if nn[1] < 0: nn = -nn
    Lg = np.linalg.norm(P1 - P0)
    for i in range(330):
        u = g.random() * Lg; w_ = g.normal(0, 2.6); p = P0 + d * u + nn * w_; k = g.uniform(.8, 2.2); inst(rs[i % 3], (p[0], p[1], max(-.4, .9 + w_ * .45)), (k, k, k * .8), _rk[i % 3], g.random() * 6)
    c = (P0 + P1) / 2 + nn * 6.5; w_ = box((Lg * 1.02, 1.2, 9), (c[0], c[1], 1.6), mat("6E6769", .9)); w_.rotation_euler = (0, 0, math.atan2(d[1], d[0]))
    for i in range(420):
        u = g.random() ** .9 * Lg; w2 = g.uniform(8, 26); p = P0 + d * u + nn * w2; k = g.uniform(1.3, 3.4); inst(rs[i % 3], (p[0], p[1], 5.5 + g.random() * 5.5 * min(1, u / 30 + .3)), (k, k, k * .75), _lf[3 if g.random() < .09 else i % 3], g.random() * 6)
shore()

# ---------- 小舟・回転体 ----------
def lathe(prof, m, parent, n=48):
    vs = [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for r, z in prof for k in range(n)]
    fs = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(prof) - 1) for k in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); return fin(o, m, parent)
def boat(lamp=True, pan=False):
    """灯りをともした小舟。lamp=灯り、pan=皿を持つ"""
    H, LN, SKN, C1 = mat("4B3022", .7), mat("FFB95A", .4, emit=5) if lamp else mat("5A4A44", .8), mat("E9B48C", .6), mat("2E3E66", .7)
    n = 12; vs = []; fs = []
    for i in range(n + 1):
        u = i / n * 2 - 1; w_ = .8 * (1 - abs(u) ** 2.6) + .04; z = .75 + .6 * abs(u) ** 3; vs += [(u * 2.9, -w_ * .6, -.2), (u * 2.9, w_ * .6, -.2), (u * 3.1, w_, z), (u * 3.1, -w_, z)]
    for i in range(n):
        for k in range(4): a = i * 4; fs.append((a + k, a + (k + 1) % 4, a + 4 + (k + 1) % 4, a + 4 + k))
    me = bpy.data.meshes.new("bt"); me.from_pydata(vs, [], fs + [(3, 2, 1, 0), tuple(n * 4 + k for k in range(4))]); me.update(); o = bpy.data.objects.new("bt", me); sc.collection.objects.link(o); fin(o, H)
    ps = [o, cyl(.06, 2.4, (2.2, 0, 2), H, v=8), ball(.5, (2.2, 0, 3.2), LN, None, (1, 1, 1.2), 12)]
    for x, c in ((-1.2, C1), (.4, mat("8C3B3B", .7))):
        ps += [ball(.42, (x, 0, 1.25), c, None, (1, 1, 1.5), 12), ball(.3, (x, 0, 2.1), SKN, seg=12)]
        ps += [line([(x, q * .3, 1.6), (x + .7, q * .45, 2.7)], .1, SKN) for q in (-1, 1)]
        if pan: ps.append(lathe([(0, 0), (.5, .02), (.78, .2), (.82, .2), (.52, -.03), (0, -.05)], mat("8E96A0", .3, .9), None, 24)); ps[-1].location = (x + .6, 0, 3.0); ps[-1].rotation_euler = (.95, 0, 0)
    bpy.ops.object.select_all(action="DESELECT")
    for p in ps: p.select_set(True); bpy.context.view_layer.objects.active = p
    bpy.ops.object.convert(target="MESH"); bpy.context.view_layer.objects.active = o; bpy.ops.object.join(); o.location = HIDE; return o

# ---------- 撮影 ----------
cd.lens = 28; cd.clip_end = 60000; cd.clip_start = .05        # 見える幅 = 距離 × 0.857
def film(update, anchors, samples=10):
    """anchors: 名前→位置、または t を受け取る関数"""
    r = sc.render; r.engine = "CYCLES"; r.resolution_x = RX; r.resolution_y = RX * 16 // 9; r.use_persistent_data = True; r.threads_mode = "AUTO"
    c = sc.cycles; c.samples = samples; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.transparent_max_bounces = 6; c.transmission_bounces = 2; c.use_light_tree = False
    c.use_denoising = True; c.denoising_prefilter = "FAST"; c.denoising_quality = "BALANCED"; c.use_adaptive_sampling = False; c.sample_clamp_indirect = 3; c.seed = 1; c.caustics_reflective = c.caustics_refractive = False
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; r.image_settings.file_format = "PNG"
    if "--anchors" in sys.argv or A == 0:
        out = {k: [] for k in anchors}; keep = sea
        globals()["_skip"] = True
        for f in range(T["frames"]):
            ANCHOR_ONLY[0] = True; update(f / FPS); bpy.context.view_layer.update()
            for k, p in anchors.items():
                v = world_to_camera_view(sc, cam, Vector(p(f / FPS) if callable(p) else p)); out[k].append((round(v.x * 1080), round((1 - v.y) * 1920)))
        json.dump(out, open(f"{W}/anchors.json", "w")); ANCHOR_ONLY[0] = False
    for f in range(A, min(B, T["frames"]), STEP):
        p = f"{W}/f/{f:04d}.png"
        if os.path.exists(p) and "--skip" in sys.argv: continue
        update(f / FPS); r.filepath = p; bpy.ops.render.render(write_still=True)
ANCHOR_ONLY = [False]
_sea = sea
def sea(t, gold_r=0, on=1.):
    if not ANCHOR_ONLY[0]: _sea(t, gold_r, on)
