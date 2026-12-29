"""漫画風の書き出し。kit.py の run の代わりに使う（from manga import * で kit も読み込む）。
3Dの色・影・奥行き・向きを別々に取り出し、太い輪郭線＋2段階の影＋網点に描き直す。1080×1920で直接描く。"""
from kit import *
import numpy as np, OpenEXR
from PIL import Image, ImageFilter

_dc = {}
def _dots(h, w):
    if (h, w) not in _dc:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); c = 13 * w / 1080; u, v = (xx + yy) / c, (xx - yy) / c
        _dc[h, w] = np.clip((.36 - np.hypot(u % 1 - .5, v % 1 - .5)) * c * .8, 0, 1)[..., None]     # 網点
    return _dc[h, w]
def _srgb(x):
    if "l" not in _dc: q = np.linspace(0, 1, 4096, dtype=np.float32); _dc["l"] = np.where(q > .0031308, 1.055 * np.clip(q, 1e-6, 1) ** (1 / 2.4) - .055, q * 12.92).astype(np.float32)
    return _dc["l"][(np.clip(x, 0, 1) * 4095 + .5).astype(np.int32)]
def _tone(p, png):
    ch = {k: v for q in OpenEXR.File(p, separate_channels=True).parts for k, v in q.channels.items()}
    g = lambda s: next(v.pixels for k, v in ch.items() if k.endswith(s)).astype(np.float32)
    col = np.stack([g("Diffuse Color." + c) for c in "RGB"], -1); lit = g("Diffuse Direct.R")
    z = np.minimum(g("Depth.Z") if any(k.endswith("Depth.Z") for k in ch) else g("Depth.V"), 200); n = np.stack([g("Normal." + c) for c in "XYZ"], -1)
    idx = g("Object Index.X") if any(k.endswith("Object Index.X") for k in ch) else g("Object Index.V")
    h, w = z.shape; sky = z > 150
    s = _srgb(col)
    k = np.clip((lit - .16) / .06, 0, 1)[..., None]                       # 影の境目をくっきりさせる
    dot = _dots(h, w)
    F = lambda *v: np.array(v, np.float32); sh = s * F(.86, .84, .95); sh = sh * (1 - dot) + s * F(.60, .56, .74) * dot
    out = sh + (s - sh) * k
    g1 = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]; bgc = F(.36, .76, 1.) * (1 - g1) + F(.86, .96, 1.) * g1
    out = np.where(sky[..., None], bgc, out)
    big, small = np.zeros((h, w), bool), np.zeros((h, w), bool)
    for ax in (0, 1):
        a = [slice(None)] * 2; b = list(a); a[ax] = slice(1, None); b[ax] = slice(None, -1); a, b = tuple(a), tuple(b)
        dz = np.abs(z[a] - z[b]) / np.minimum(z[a], z[b]); big[a] |= dz > .03
        small[a] |= (idx[a] != idx[b]) | (((n[a] * n[b]).sum(-1) < .45) & ~(sky[a] | sky[b]))
    def thick(m, r): return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(r)).filter(ImageFilter.GaussianBlur(.9)), np.float32) / 255
    q = max(1, round(w / 1080 * 2)); L = np.maximum(thick(big, 2 * q + 3 if w > 700 else 3), thick(small, 3))[..., None]
    out = out * (1 - L) + F(.07, .05, .1) * L
    Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8)).save(png, compress_level=1)

def run(update, anchors, sun=(-.45, .55, -1)):
    """anchors の値は座標か、座標を返す関数"""
    r = sc.render; r.engine = "CYCLES"; r.resolution_x = RX; r.resolution_y = RX * 16 // 9; r.use_persistent_data = True
    c = sc.cycles; c.samples = 5; c.max_bounces = 0; c.use_denoising = False; c.use_adaptive_sampling = False; c.seed = 1; c.use_light_tree = False
    for o in [o for o in sc.objects if o.type == "LIGHT"]: bpy.data.objects.remove(o)
    for m in bpy.data.materials:
        if not m.node_tree: continue
        b = next(x for x in m.node_tree.nodes if x.type == "BSDF_PRINCIPLED").inputs
        for k, v in (("Metallic", 0), ("Coat Weight", 0), ("Specular IOR Level", 0), ("Emission Strength", 0), ("Roughness", 1)): b[k].default_value = v
    l = bpy.data.lights.new("sun", "SUN"); l.energy = 3.2; l.angle = 0; o = bpy.data.objects.new("sun", l); sc.collection.objects.link(o)
    o.rotation_euler = Vector(sun).to_track_quat("-Z", "Y").to_euler(); bg.inputs[1].default_value = 0
    for i, o in enumerate(sc.objects): o.pass_index = o.get("idx", i % 30000 + 1)     # 同じ idx の物どうしの境目には線を引かない
    vl = sc.view_layers[0]
    for a in ("use_pass_z", "use_pass_normal", "use_pass_object_index", "use_pass_diffuse_color", "use_pass_diffuse_direct"): setattr(vl, a, True)
    im = r.image_settings
    if hasattr(im, "media_type"): im.media_type = "MULTI_LAYER_IMAGE"
    im.file_format = "OPEN_EXR_MULTILAYER"; im.color_depth = "32"; im.exr_codec = "NONE"
    out = {k: [] for k in anchors}
    for f in range(T["frames"]):
        update(f / FPS); bpy.context.view_layer.update()
        for k, p in anchors.items():
            v = world_to_camera_view(sc, cam, Vector(p() if callable(p) else p)); out[k].append((round(v.x * 1080), round((1 - v.y) * 1920)))
    json.dump(out, open(f"{W}/anchors.json", "w"))
    for f in range(A, min(B, T["frames"]), STEP):
        p = f"{W}/f/{f:04d}.png"
        if os.path.exists(p) and "--skip" in sys.argv: continue
        update(f / FPS); e = f"{W}/tmp_{os.getpid()}.exr"; r.filepath = e; bpy.ops.render.render(write_still=True); _tone(e, p); os.remove(e)
