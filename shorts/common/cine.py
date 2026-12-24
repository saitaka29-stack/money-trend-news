"""映画風ショート（黒い空間＋ネオン＋大群）の3D部品。kit.py の上に重ねて使う。
場面（stage）ごとに物・光をまとめ、使う場面だけを描く。全場面とも原点の近くに作る。"""
from kit import *
from contextlib import contextmanager
import numpy as np
from PIL import Image, ImageDraw, ImageFont

bg.inputs[0].default_value = (.012, .02, .05, 1); bg.inputs[1].default_value = .09
FAR = (0, 0, -900)
def neon(col, k=4): return mat(col, .4, emit=k)
BLACK = mat("07080D", .22, coat=.5); DARK = mat("10131C", .35, coat=.4); STEEL = mat("2A3040", .3, metal=.6)
STAGE, _now = {}, [None]
@contextmanager
def stage(name):
    old = set(bpy.data.objects); yield
    STAGE[name] = [o for o in bpy.data.objects if o not in old]
def use(name):
    if _now[0] == name: return
    _now[0] = name
    for k, os_ in STAGE.items():
        for o in os_: o.hide_render = k != name

def floor(col="05060A", rough=.16, z=0, spec=.5):
    """黒い床。spec を下げると照明の映り込みが弱まる"""
    o = box((400, 400, .1), (0, 0, z - .05), mat(col, rough, coat=.001 + abs(z) / 1e4), bevel=0)
    next(n for n in o.data.materials[0].node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Specular IOR Level"].default_value = spec; return o
def light(loc, target, size, power, col, sy=None):
    area(loc, target, size, power, col); o = sc.collection.objects[-1]
    if sy: o.data.shape = "RECTANGLE"; o.data.size_y = sy
    return o
def spot(loc, target, power, col, deg=40, blend=.5, r=.15):
    l = bpy.data.lights.new("s", "SPOT"); l.energy = power; l.color = col; l.spot_size = math.radians(deg); l.spot_blend = blend; l.shadow_soft_size = r
    o = bpy.data.objects.new("s", l); sc.collection.objects.link(o); aim(o, loc, target); return o
def aim(o, loc, target): o.location = loc; o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()

def loop(pts, r, m, parent=None):
    o = line(pts, r, m, parent); o.data.splines[0].use_cyclic_u = True; return o
def ring(r, w, loc, m, parent=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=w, location=loc, rotation=rot, major_segments=64, minor_segments=8)
    return fin(bpy.context.object, m, parent)
def edges(size, loc, m, r=.018, parent=None):
    """直方体の輪郭だけを光らせる"""
    e = empty(loc, parent); a, b, c = (s / 2 for s in size)
    for z in (-c, c): loop([(-a, -b, z), (a, -b, z), (a, b, z), (-a, b, z)], r, m, e)
    for x in (-a, a):
        for y in (-b, b): line([(x, y, -c), (x, y, c)], r, m, e)
    return e

def join(objs):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.join(); return objs[0]

class Swarm:
    """同じ形を大量に並べる。set(位置の配列 n×3) で毎コマ動かす"""
    def __init__(s, make, n):
        s.n = n; me = bpy.data.meshes.new("sw"); me.from_pydata([FAR] * n, [], []); s.me = me
        s.o = bpy.data.objects.new("sw", me); sc.collection.objects.link(s.o); s.o.instance_type = "VERTS"; s.o.show_instancer_for_render = False
        c = make(); c.parent = s.o; c.location = (0, 0, 0); s.c = c
    def set(s, p):
        q = np.full((s.n, 3), -900., np.float32); q[:len(p)] = p[:s.n]
        s.me.vertices.foreach_set("co", q.ravel()); s.me.update()

def glyph(word, n, width, seed=2):
    """文字の形に並ぶ点（xz平面、中心が原点）"""
    f = ImageFont.truetype(f"{W}/N.ttf", 200); f.set_variation_by_axes([800]); w = int(f.getlength(word)); im = Image.new("L", (w, 260))
    ImageDraw.Draw(im).text((w // 2, 130), word, font=f, fill=255, anchor="mm")
    a = np.array(im) > 128; st = max(1, math.sqrt(a.sum() / n)); pts = []
    for j in np.arange(0, a.shape[0], st):
        for i in np.arange(0, w, st):
            if a[int(j), int(i)]: pts.append((i - w / 2, 0, 130 - j))
    p = np.array(pts) * width / w; np.random.default_rng(seed).shuffle(p); return p[:n]

# ---------- キャラ ----------
def brows(root, y, z, k, m=EYE): return [line([(q * .33 * k, y, z + .06 * k), (q * .1 * k, y, z - .03 * k)], .028 * k, m, root) for q in (-1, 1)]
def coin(num="1", r=1., col="D5DCE6", rim="FFFFFF", face=True):
    """正面(-y)を向いたコイン。実物の図柄は再現しない"""
    g = empty(); m = mat(col, .28, metal=.55, coat=.2); R9 = (math.pi / 2, 0, 0)
    cyl(r, .24 * r, (0, 0, 0), m, g, .04, R9, 72); ring(r * .93, .05 * r, (0, -.12 * r, 0), mat(rim, .25, metal=.5), g, R9)
    if num: text(num, .5 * r if len(num) < 2 else .4 * r, (0, -.13 * r, .6 * r), mat("56617A" if num == "1" else "6B4510", .4), g)
    return g, (Face(g, 0, -.15 * r, -.1 * r, 1.25 * r) if face else None)
def fedora(parent, z, k=1):
    h = empty((0, 0, z), parent); m = mat("3A2A20", .7)
    cyl(.95 * k, .07, (0, 0, 0), m, h, .03); o = cyl(.55 * k, .55 * k, (0, 0, .28 * k), m, h, .12); cyl(.565 * k, .13 * k, (0, 0, .1 * k), mat("C7402F", .6), h, .02); return h
def person(col="3A86FF", hair="5B3A29", emit=0):
    g = empty(); b = empty(parent=g); m = mat(col, .5, emit=emit)
    ball(.5, (0, 0, .62), m, b, (1, .85, 1.15), 28); ball(.47, (0, 0, 1.45), mat("FFCF9E", .5, emit=emit * .4), b, seg=28)
    ball(.5, (0, .07, 1.56), mat(hair, .6), b, (1, .97, .92), 28); return g, b, Face(b, 0, -.43, 1.42, 1.05)
def mini(col="FFB38A", head="FFE2C4", k=1., e=.9):
    a = ball(.5, (0, 0, .55), mat(col, .5, emit=e), None, (1, .9, 1.15), 12); b = ball(.42, (0, 0, 1.4), mat(head, .5, emit=e), None, seg=12)
    bpy.ops.object.select_all(action="DESELECT"); o = join([a, b]); o.scale = (k,) * 3; return o

def render(update, anchors, hfov=1.0, samples=8):
    """anchors: 名前→ 時刻tでの3D位置を返す関数（または固定位置）"""
    r = sc.render; r.engine = "CYCLES"; r.resolution_x = RX; r.resolution_y = RX * 16 // 9; r.use_persistent_data = True
    c = sc.cycles; c.samples = samples; c.max_bounces = 3; c.diffuse_bounces = 1; c.glossy_bounces = 2; c.use_light_tree = False
    c.use_denoising = True; c.denoising_prefilter = "FAST"; c.denoising_quality = "BALANCED"; c.use_adaptive_sampling = False
    c.sample_clamp_indirect = 3; c.seed = 1; c.caustics_reflective = c.caustics_refractive = False
    sc.view_settings.view_transform = "Standard"; r.image_settings.file_format = "PNG"; r.image_settings.compression = 5
    if A == 0:
        out = {k: [] for k in anchors}
        for f in range(T["frames"]):
            update(f / FPS); bpy.context.view_layer.update()
            for k, p in anchors.items():
                v = world_to_camera_view(sc, cam, Vector(p(f / FPS) if callable(p) else p)); out[k].append((round(v.x * 1080), round((1 - v.y) * 1920)))
        json.dump(out, open(f"{W}/anchors.json", "w"))
    for f in range(A, min(B, T["frames"]), STEP):
        p = f"{W}/f/{f:04d}.png"
        if os.path.exists(p) and "--skip" in sys.argv: continue
        update(f / FPS); r.filepath = p; bpy.ops.render.render(write_still=True)
