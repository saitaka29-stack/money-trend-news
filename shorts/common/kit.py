"""3Dショート共通の部品：素材・形・顔・動き・書き出し。
シーン側の使い方: python3 scene.py 作業フォルダ 開始 終了 刻み [幅] [--skip]
毎フレームの位置を時刻から直接計算する（キーフレームは使わない）。12fpsのコマ撮り風。"""
import bpy, json, math, os, random, sys
from bpy_extras.object_utils import world_to_camera_view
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
def box(size, loc, m, parent=None, bevel=.04):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object
    o.scale = size; bpy.ops.object.transform_apply(location=False, rotation=False)
    return fin(o, m, parent, bevel)
def cyl(r, h, loc, m, parent=None, bevel=.02, rot=(0, 0, 0), v=40):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, rotation=rot, vertices=v)
    return fin(bpy.context.object, m, parent, bevel)
def ball(r, loc, m, parent=None, scale=(1, 1, 1), seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.scale = scale
    return fin(o, m, parent)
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

def person(shirt, hair, k=1, skin="FFCF9E"):
    """2.5頭身の人。(根元, 体, 顔, 足) を返す。-y が正面"""
    root = empty(); body = empty((0, 0, 0), root); sk = mat(skin, .5)
    ball(.5, (0, 0, .62), mat(shirt, .5), body, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), sk, body, seg=32)
    if hair: ball(.5, (0, .07, 1.56), mat(hair, .6), body, (1, .97, .92), 32)
    f = Face(body, 0, -.43, 1.42, 1.05); root.scale = (k,) * 3
    return root, body, f, [ball(.17, (q * .22, -.05, .1), mat("22304F", .5), root, (1, 1.4, .7)) for q in (-1, 1)]
def walk(p, t, speed=1.):
    """person の足ぶみ。speed=0で止まる"""
    p[1].location.z = abs(math.sin(t * 11)) * .16 * speed; p[1].rotation_euler.y = .07 * math.sin(t * 11) * speed
    for i, f in enumerate(p[3]): f.location.z = .1 + .16 * max(0, math.sin(t * 11 + i * math.pi)) * speed
def own(col, rough=.5, **k):
    """途中で色を変えるための、使い回さない素材"""
    _m.pop((col, rough, k.get("metal", 0), k.get("emit", 0), k.get("coat", 0)), None); m = mat(col, rough, **k); _m.clear(); return m
def tint(m, a, b, k):
    b_ = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Base Color"]
    b_.default_value = mix(srgb(a), srgb(b), cl(k))
def torus(R, r, loc, m, parent=None, rot=(math.pi / 2, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=36, minor_segments=12)
    return fin(bpy.context.object, m, parent)
def coin(r=.3, parent=None):
    """架空のコイン（¥マークつき）。-y が正面"""
    e = empty((0, 0, 0), parent); g = mat("FFBE1A", .3, .55, emit=.15)
    cyl(r, r * .3, (0, 0, 0), g, e, rot=(math.pi / 2, 0, 0), bevel=r * .08); text("¥", r * 1.25, (0, -r * .17, 0), mat("B86E00", .5), e)
    return e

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
    out = {k: [] for k in anchors}
    for f in range(T["frames"]):
        update(f / FPS); bpy.context.view_layer.update()
        for k, p in anchors.items():
            v = world_to_camera_view(sc, cam, Vector(p)); out[k].append((round(v.x * 1080), round((1 - v.y) * 1920)))
    json.dump(out, open(f"{W}/anchors.json", "w"))
    for f in range(A, min(B, T["frames"]), STEP):
        p = f"{W}/f/{f:04d}.png"
        if os.path.exists(p) and "--skip" in sys.argv: continue
        update(f / FPS); r.filepath = p; bpy.ops.render.render(write_still=True)
