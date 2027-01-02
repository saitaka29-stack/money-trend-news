"""3Dを漫画の絵にして書き出す部品。kit.py の形と動きを使い、輪郭線・ベタ影・網点・コマ割りは2Dで足す。
場面側は update(t) で「コマ」の一覧を返す：dict(cam=(見る点, カメラ位置), poly=[画面の多角形 1080x1920], bg=背景, anc={名前: 3D座標})"""
import cv2, numpy as np, OpenEXR
import kit
from kit import *

_mm = {}
def M(col):
    if col not in _mm:
        m = bpy.data.materials.new(col); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
        d = nt.nodes.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = srgb(col); o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(d.outputs[0], o.inputs[0]); _mm[col] = m
    return _mm[col]
for n, c in (("EYE", "14110F"), ("WHITE", "FFFFFF"), ("PINK", "FF8FA0")): setattr(kit, n, M(c)); globals()[n] = M(c)
Face.__init__.__defaults__ = (1, EYE, True)
bg.inputs[1].default_value = 0
_s = bpy.data.lights.new("sun", "SUN"); _s.energy = math.pi; _s.angle = 0; _so = bpy.data.objects.new("sun", _s); sc.collection.objects.link(_so)
_so.rotation_euler = Vector((.45, .75, -1.0)).to_track_quat("-Z", "Y").to_euler()
cd.clip_end = 90

FULL = [(0, 0), (1080, 0), (1080, 1920), (0, 1920)]
def rgb(h): return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], np.float32) / 255

# ---------- 背景（漫画の効果） ----------
def grid(w, h, k): return np.meshgrid(np.arange(w, dtype=np.float32) / k, np.arange(h, dtype=np.float32) / k)
def bg_burst(w, h, k, t, a="FFE03A", b="FFB400", c="FFFFFF"):
    """集中線"""
    X, Y = grid(w, h, k); X -= w / k / 2; Y -= h / k * .5; th = np.arctan2(Y, X); r = np.hypot(X, Y)
    n = int(t * 8); rng = np.random.default_rng(n % 5); q = ((th + math.pi) / (2 * math.pi) * 150).astype(int) % 150
    im = np.where((((th + n % 2 * .06) * 14 / math.pi).astype(int) % 2 == 0)[..., None], rgb(a), rgb(b))
    L = rng.uniform(430, 1100, 150)[q]; wd_ = np.abs((th + math.pi) / (2 * math.pi) * 150 % 1 - .5) * 2
    return np.where(((r > L) & (wd_ < .75 * np.clip((r - L) / 500, 0, 1)))[..., None], rgb("1A1420"), im)
def bg_dots(w, h, k, t, a="BFE9FF", b="6CC3F5", c="FFFFFF"):
    """網点のグラデーション"""
    X, Y = grid(w, h, k); s = 30; u, v = (X + Y) / 1.414 / s, (X - Y) / 1.414 / s
    d = np.hypot(u % 1 - .5, v % 1 - .5); return np.where((d < .62 * np.clip(1.15 - Y / (h / k), 0, 1))[..., None], rgb(b), rgb(a))
def bg_speed(w, h, k, t, a="8FD8FF", b="FFFFFF", c="4FB4EE"):
    """流れる線"""
    X, Y = grid(w, h, k); q = ((Y + X * .35) / 26).astype(int) % 128; rng = np.random.default_rng(3); o = rng.uniform(0, 1600, 128)[q]; ln = rng.uniform(100, 620, 128)[q]
    on = ((X + o + t * 2600) % 1600 < ln) & (np.abs((Y + X * .35) / 26 % 1 - .5) < .22); im = np.where((q % 3 == 0)[..., None], rgb(b), rgb(c))
    return np.where(on[..., None], im, rgb(a))
def bg_gloom(w, h, k, t, a="8E9BC9", b="4B5488", c=""):
    """どんより縦線"""
    X, Y = grid(w, h, k); q = (X / 22).astype(int); L = np.random.default_rng(5).uniform(.25, .8, 64)[q % 64] * h / k
    return np.where(((Y < L) & (np.abs(X / 22 % 1 - .5) < .2))[..., None], rgb(b), rgb(a))
BG = dict(burst=bg_burst, dots=bg_dots, speed=bg_speed, gloom=bg_gloom)

# ---------- 3D → 漫画 ----------
NOINK = False     # True: 黒い文字のまわりに輪郭線を足さない（小さい文字がつぶれない）
def toon(path, k, t, bgd):
    with OpenEXR.File(path) as f:
        ch = {n: c.pixels for q in f.parts for n, c in q.channels.items()}
    g = lambda s: next(v for n, v in ch.items() if s in n)
    alb, li, z = (np.asarray(g(s), np.float32) for s in ("Diffuse Color", "Diffuse Direct", "Depth")); nm = np.stack([np.asarray(g("Normal." + c), np.float32) for c in "XYZ"], -1)
    alb, li, nm = alb[..., :3], li[..., :3].max(-1), nm[..., :3]; h, w = z.shape
    sky = z > 1e4; A = np.clip(alb, 0, 1); A = np.where(A > .0031308, 1.055 * np.maximum(A, 1e-6) ** (1 / 2.4) - .055, 12.92 * A)
    X, Y = grid(w, h, k); s = 11; d = np.hypot((X + Y) / 1.414 / s % 1 - .5, (X - Y) / 1.414 / s % 1 - .5)
    li = cv2.GaussianBlur(li, (0, 0), 1.2 * k + .3); on = np.clip((li - .30) / .04, 0, 1); dot = np.clip((.36 - d) / .1, 0, 1) * (1 - on)
    sh = A * np.array([.80, .74, .88], np.float32); dk = A * np.array([.58, .5, .72], np.float32)
    im = A * on[..., None] + (1 - on)[..., None] * (sh * (1 - dot[..., None]) + dk * dot[..., None])
    B_ = BG[bgd[0]](w, h, k, t, *bgd[1:]).astype(np.float32); im = np.where(sky[..., None], B_, im)
    zz = np.where(sky, 200, z); e = np.zeros((h, w), np.float32); r = max(1, round(1.6 * k))
    def sft(a, dx, dy): return cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), (w, h), borderMode=cv2.BORDER_REPLICATE)
    for dx, dy in ((r, 0), (0, r), (r, r), (r, -r)):
        p, q = sft(zz, dx, dy), sft(zz, -dx, -dy); e = np.maximum(e, np.abs(p + q - 2 * zz) / np.minimum(np.minimum(p, q), zz) > .035)
        e = np.maximum(e, (sft(nm, dx, dy) * sft(nm, -dx, -dy)).sum(-1) < np.where(sky, -2, .35)); e = np.maximum(e, np.where(NOINK & (np.minimum(sft(A, dx, dy).max(-1), sft(A, -dx, -dy).max(-1)) < .2), 0, np.abs(sft(A, dx, dy) - sft(A, -dx, -dy)).max(-1)) > np.where(sky, 9, .34))
    e = cv2.GaussianBlur(e.astype(np.float32), (0, 0), 1.0 * k + .25); e = np.clip(e * 1.9 - .25, 0, 1)[..., None]
    return im * (1 - e) + rgb("1A1420") * e

def run(update):
    r = sc.render; r.engine = "CYCLES"; r.use_persistent_data = True; r.threads_mode = "FIXED"; r.threads = int(os.environ.get("TH", 4))
    c = sc.cycles; c.samples = 4; c.max_bounces = 0; c.use_denoising = False; c.use_adaptive_sampling = False; c.seed = 1; c.pixel_filter_type = "BOX"
    vl = sc.view_layers[0]; vl.use_pass_diffuse_color = vl.use_pass_diffuse_direct = vl.use_pass_normal = vl.use_pass_z = True; vl.use_pass_combined = False
    s = r.image_settings; s.media_type = "MULTI_LAYER_IMAGE"; s.file_format = "OPEN_EXR_MULTILAYER"; s.color_depth = "32"; s.exr_codec = "NONE"
    k = RX / 1080
    def setup(p):
        x0, y0 = min(q[0] for q in p["poly"]), min(q[1] for q in p["poly"]); x1, y1 = max(q[0] for q in p["poly"]), max(q[1] for q in p["poly"])
        look(*p["cam"]); r.resolution_x = round((x1 - x0) * k); r.resolution_y = round((y1 - y0) * k); return x0, y0, x1, y1
    if A == 0:
        out = []
        for f in range(T["frames"]):
            o = {}
            for p in update(f / FPS):
                x0, y0, x1, y1 = setup(p); bpy.context.view_layer.update()
                for n, q in p.get("anc", {}).items(): v = world_to_camera_view(sc, cam, Vector(q)); o[n] = (round(x0 + v.x * (x1 - x0)), round(y0 + (1 - v.y) * (y1 - y0)))
            out.append(o)
        json.dump(out, open(f"{W}/anchors.json", "w"))
    tmp = f"{W}/tmp_{os.getpid()}.exr"
    for f in range(A, min(B, T["frames"]), STEP):
        dst = f"{W}/f/{f:04d}.png"
        if os.path.exists(dst) and "--skip" in sys.argv: continue
        page = np.ones((round(1920 * k), RX, 3), np.float32); ps = update(f / FPS)
        for p in ps:
            x0, y0, x1, y1 = setup(p); r.filepath = tmp; bpy.ops.render.render(write_still=True); im = toon(tmp, k, f / FPS, p["bg"])
            X0, Y0 = round(x0 * k), round(y0 * k); h, w = im.shape[:2]; h, w = min(h, page.shape[0] - Y0), min(w, page.shape[1] - X0)
            m = np.zeros(page.shape[:2], np.uint8); P = np.int32(np.array(p["poly"]) * k * 16); cv2.fillPoly(m, [P], 255, cv2.LINE_AA, 4)
            a = m[Y0:Y0+h, X0:X0+w, None].astype(np.float32) / 255; page[Y0:Y0+h, X0:X0+w] = page[Y0:Y0+h, X0:X0+w] * (1 - a) + im[:h, :w] * a
            if len(ps) > 1: cv2.polylines(page, [P], True, tuple(map(float, rgb("1A1420"))), max(1, round(9 * k)), cv2.LINE_AA, 4)
        cv2.imwrite(dst, (np.clip(page[..., ::-1], 0, 1) * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
    if os.path.exists(tmp): os.remove(tmp)
def split(e, y=960, sl=55, g=11):
    """1コマ → 上下2コマ（e=0→1で下のコマがせり上がる）。(上, 下) の多角形"""
    b = 1920 + 80 - (1920 + 80 - y) * e
    return [(0, 0), (1080, 0), (1080, min(1920, b - sl - g)), (0, min(1920, b + sl - g))], [(0, min(1919, b + sl + g)), (1080, min(1918, b - sl + g)), (1080, 1920), (0, 1920)]
