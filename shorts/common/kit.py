"""3Dショート共通の部品：素材・形・顔・動き・書き出し。
シーン側の使い方: python3 scene.py 作業フォルダ 開始 終了 刻み [幅] [--skip]
毎フレームの位置を時刻から直接計算する（キーフレームは使わない）。12fpsのコマ撮り風。"""
import bpy, json, math, os, random, sys
from mathutils import Vector

W, A, B, STEP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
RX = int(sys.argv[5]) if len(sys.argv) > 5 else 648
T = json.load(open(f"{W}/timeline.json"))
S, D, END, FPS = T["start"], T["dur"], T["end"], T["fps"]
random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
HIDE = (0, 0, -60)
_m = {}

def srgb(h):
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c) + (1,)
def mat(col, rough=.45, metal=0, emit=0, coat=0):
    k = (col, rough, metal, emit, coat)
    if k in _m: return _m[k]
    m = bpy.data.materials.new(col); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs
    b["Base Color"].default_value = srgb(col); b["Roughness"].default_value = rough
    b["Metallic"].default_value = metal; b["Coat Weight"].default_value = coat
    if emit: b["Emission Color"].default_value = srgb(col); b["Emission Strength"].default_value = emit
    _m[k] = m; return m
EYE, WHITE, PINK = mat("14110F", .1, coat=1), mat("FFFFFF", .3, emit=.5), mat("FF8FA0", .6)

def fin(o, m, parent=None, bevel=0):
    o.data.materials.append(m)
    if bevel:
        d = o.modifiers.new("b", "BEVEL"); d.width = bevel; d.segments = 4; d.limit_method = "ANGLE"
    o.data.shade_smooth(); o.parent = parent
    return o
_me = {}
def _prim(key, m, make, loc):
    """同じ形・同じ色のメッシュは使い回す（bpy.opsは物が増えるほど遅くなるため）"""
    k = (key, m.name)
    if k not in _me:
        import bmesh
        bm = bmesh.new(); make(bm); me = bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free()
        me.materials.append(m); me.shade_smooth(); _me[k] = me
    o = bpy.data.objects.new("o", _me[k]); sc.collection.objects.link(o); o.location = loc
    return o
def _bev(o, w):
    if w: d = o.modifiers.new("b", "BEVEL"); d.width = w; d.segments = 4; d.limit_method = "ANGLE"
def tube(r, r2, h, loc, m, parent=None, bevel=0, rot=(0, 0, 0), v=32):
    """円柱・円すい（r=下の半径、r2=上の半径）"""
    import bmesh
    o = _prim(("t", r, r2, h, v), m, lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, segments=v, radius1=r, radius2=r2, depth=h), loc)
    o.rotation_euler = rot; o.parent = parent; _bev(o, bevel); return o
def cyl(r, h, loc, m, parent=None, bevel=.02, rot=(0, 0, 0), v=40): return tube(r, r, h, loc, m, parent, bevel, rot, v)
def ball(r, loc, m, parent=None, scale=(1, 1, 1), seg=24):
    import bmesh
    o = _prim(("b", r, seg), m, lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r), loc)
    o.scale = scale; o.parent = parent; return o
def box(size, loc, m, parent=None, bevel=.04):
    import bmesh
    def mk(bm):
        bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    o = _prim(("x", tuple(size)), m, mk, loc); o.parent = parent; _bev(o, bevel); return o
def bake(root):
    """空の親にぶら下げた部品を1つのメッシュにまとめる。同じ物を何十個も並べるときに使う（まとめた物は inst で増やす）"""
    bpy.context.view_layer.update(); kids = [o for o in root.children_recursive if o.type == "MESH"]
    vs, fs, ms, mi = [], [], [], []; inv = root.matrix_world.inverted()
    for o in kids:
        M = inv @ o.matrix_world; n = len(vs); vs += [tuple(M @ v.co) for v in o.data.vertices]
        m = o.data.materials[0]
        if m not in ms: ms.append(m)
        for f in o.data.polygons: fs.append([n + i for i in f.vertices]); mi.append(ms.index(m))
    me = bpy.data.meshes.new("bake"); me.from_pydata(vs, [], fs)
    for m in ms: me.materials.append(m)
    me.polygons.foreach_set("material_index", mi); me.shade_smooth(); me.update()
    for o in list(root.children_recursive) + [root]: bpy.data.objects.remove(o)
    return me
def inst(me, loc=(0, 0, 0), rot=(0, 0, 0), k=1):
    o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = rot; o.scale = (k,) * 3
    return o
def empty(loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new("e", None); sc.collection.objects.link(o); o.location = loc; o.parent = parent
    return o
def prism(pts, depth, loc, m, parent=None, bevel=.05):
    """xz平面の多角形をy方向に押し出す"""
    n = len(pts); vs = [(x, -depth / 2, z) for x, z in pts] + [(x, depth / 2, z) for x, z in pts]
    fs = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)]
    me = bpy.data.meshes.new("p"); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new("p", me); sc.collection.objects.link(o); o.location = loc
    return fin(o, m, parent, bevel)
def line(pts, r, m, parent=None):
    cu = bpy.data.curves.new("c", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.use_fill_caps = True
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for p, q in zip(sp.points, pts): p.co = (*q, 1)
    o = bpy.data.objects.new("c", cu); sc.collection.objects.link(o); cu.materials.append(m); o.parent = parent
    return o

def text(s, size, loc, m, parent=None, rot=(math.pi / 2, 0, 0)):
    """立体文字（作業フォルダのフォントを使う）"""
    cu = bpy.data.curves.new("t", "FONT"); cu.body = s; cu.size = size; cu.extrude = .01; cu.align_x = "CENTER"; cu.align_y = "CENTER"
    cu.font = bpy.data.fonts.load(f"{W}/MPLUSRounded1c-Black.ttf", check_existing=True)
    o = bpy.data.objects.new("t", cu); sc.collection.objects.link(o); cu.materials.append(m); o.location = loc; o.rotation_euler = rot; o.parent = parent
    return o

class Face:
    """-y を向いた顔。k=大きさ"""
    def __init__(s, parent, x, y, z, k=1, ink=EYE, cheeks=True):
        s.k = k; s.eyes = []
        for q in (-1, 1):
            e = ball(.078 * k, (x + q * .21 * k, y, z), ink, parent); s.eyes.append(e)
            ball(.02 * k, (-.026 * k, -.072 * k, .036 * k), WHITE, e, seg=10)
            if cheeks: ball(.062 * k, (x + q * .37 * k, y + .01, z - .09 * k), PINK, parent, (1.2, .3, .7))
        s.m = [line([(x + math.cos(math.pi * i / 12) * .075 * k, y - .03 * k, z - .1 * k - f * math.sin(math.pi * i / 12) * .05 * k) for i in range(13)], .018 * k, ink, parent) for f in (1, -1)]
    def set(s, t, sad=False, ph=0):
        b = .12 if (t + .5 + ph * .7) % 2.6 < .12 else 1
        for e in s.eyes: e.scale = (1, .5, 1.2 * b)
        s.m[0].hide_render, s.m[1].hide_render = sad, not sad

# ---------- 動き ----------
cl = lambda x: max(0., min(1., x))
def ease(t, a, d): x = cl((t - a) / d); return x * x * (3 - 2 * x)
def back(t, a, d): x = cl((t - a) / d); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def hop(t, a, d=.42, h=.35): x = (t - a) / d; return h * math.sin(math.pi * x) if 0 < x < 1 else 0
def mix(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b))
def along(pts, s):
    """折れ線上を距離sだけ進んだ位置"""
    for a, b in zip(pts, pts[1:]):
        d = math.dist(a, b)
        if s <= d: return mix(a, b, max(0, s) / d)
        s -= d
    return pts[-1]
def length(pts): return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
def keyed(t, keys):
    """[(時刻, 位置), ...] をなめらかにつなぐ"""
    if t <= keys[0][0]: return keys[0][1]
    for (a, p), (b, q) in zip(keys, keys[1:]):
        if t < b: return mix(p, q, ease(t, a, b - a))
    return keys[-1][1]
def cams(t, first, moves):
    v = first
    for a, d, c in moves:
        e = ease(t, a, d); v = (mix(v[0], c[0], e), mix(v[1], c[1], e))
    return v

# ---------- 光・カメラ・書き出し ----------
def area(loc, target, size, power, col):
    l = bpy.data.lights.new("a", "AREA"); l.size = size; l.energy = power; l.color = col
    o = bpy.data.objects.new("a", l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True
bg = next(n for n in wd.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs[0].default_value = (.8, .88, 1, 1); bg.inputs[1].default_value = .5
cd = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam
cd.sensor_fit = "HORIZONTAL"; cd.lens = 50; cd.sensor_width = 24     # 見える幅 = 距離 × 0.48
def look(tg, ps): cam.location = ps; cam.rotation_euler = (Vector(tg) - Vector(ps)).to_track_quat("-Z", "Y").to_euler()

def run(update, anchors):
    r = sc.render; r.engine = "CYCLES"; r.resolution_x = RX; r.resolution_y = RX * 16 // 9; r.use_persistent_data = True
    c = sc.cycles; c.samples = 6; c.max_bounces = 2; c.diffuse_bounces = c.glossy_bounces = 1; c.use_light_tree = False
    c.use_denoising = True; c.denoising_prefilter = "FAST"; c.denoising_quality = "BALANCED"; c.use_adaptive_sampling = False
    c.sample_clamp_indirect = 4; c.seed = 1; c.caustics_reflective = c.caustics_refractive = False
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; r.image_settings.file_format = "PNG"
    # 字幕を物に重ねるための画面上の位置（1080×1920）を書き出す
    out = {k: [] for k in anchors} if A == 0 else {}     # 分担して描くときは、先頭の担当だけが書き出す
    for f in range(T["frames"] if out else 0):
        update(f / FPS); M = cam.matrix_basis.inverted(); g = cd.lens / cd.sensor_width      # 場面全体の更新は重いので、カメラだけで計算する
        for k, p in anchors.items():
            v = M @ Vector(p); z = max(.01, -v.z); out[k].append((round((.5 + v.x / z * g) * 1080), round((.5 - v.y / z * g * 9 / 16) * 1920)))
    if out: json.dump(out, open(f"{W}/anchors.json", "w"))
    for f in range(A, min(B, T["frames"]), STEP):
        p = f"{W}/f/{f:04d}.png"
        if os.path.exists(p) and "--skip" in sys.argv: continue
        update(f / FPS); r.filepath = p; bpy.ops.render.render(write_still=True)
