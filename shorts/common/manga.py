"""漫画風3Dの共通部品。kit.py の形を使い、描画だけ漫画にする（黒い輪郭線・ベタ塗り2段・網点の影・背景は透明）。
シーン側の使い方: python3 scene.py 作業フォルダ 開始 終了 刻み 幅 [--skip]   出力は透明つきPNG（背景は manga_overlay.py で描く）"""
import numpy as np, OpenEXR
from scipy import ndimage as ni
from kit import *
import kit

BLACK, W1, RED = mat("1A1420"), mat("FFFFFF"), mat("FF4040")
def ell(rx, ry, rz, loc, m, parent=None, seg=24): return ball(1, loc, m, parent, (rx, ry, rz), seg)
def copy(o, loc, parent=None, scale=None):
    """同じ形を使い回す（軽い）"""
    n = o.copy(); sc.collection.objects.link(n); n.parent = parent; n.location = loc
    if scale: n.scale = scale
    return n
def show(o, v):
    """親ごと出し入れする"""
    if o.get("v") == v: return
    o["v"] = v
    for x in [o, *o.children_recursive]: x.hide_render = not v

class MFace:
    """漫画の顔。mood: happy / sad / shock / joy(^ ^) / angry"""
    def __init__(s, parent, x, y, z, k=1, cheeks=True, ink=BLACK):
        s.root = empty((x, y, z), parent); r = s.root; r.scale = (k,) * 3; s.eye = []; s.arc = []; s.brow = []; s.tear = []
        for q in (-1, 1):
            e = empty((q * .23, 0, .04), r); ell(.095, .035, .15, (0, 0, 0), ink, e); ell(.036, .02, .05, (-.025, -.035, .06), W1, e, 12); s.eye.append(e)
            s.arc.append(line([(q * .23 + math.cos(math.pi * i / 10) * .11, -.03, math.sin(math.pi * i / 10) * .11) for i in range(11)], .026, ink, r))
            b = line([(-.11, -.03, 0), (.11, -.03, 0)], .026, ink, r); b.location = (q * .24, 0, .29); s.brow.append(b)
            s.tear.append(ell(.05, .03, .09, (q * .33, -.04, -.12), mat("5CC8FF"), r, 12))
            if cheeks: ell(.085, .02, .05, (q * .42, -.0, -.12), mat("FF8FA0"), r, 14)
        arc = lambda f, w=.12, h=.08: [(math.cos(math.pi * i / 12) * w, -.03, -.17 - f * math.sin(math.pi * i / 12) * h) for i in range(13)]
        s.smile, s.frown = line(arc(1), .024, ink, r), line([(x, y, z - .07) for x, y, z in arc(-1)], .024, ink, r)
        s.open = ell(.12, .03, .1, (0, -.01, -.2), mat("C21F3A"), r); s.o = ell(.07, .03, .1, (0, -.01, -.22), mat("7A1028"), r)
    def set(s, t, mood="happy", ph=0):
        blink = .1 if (t + .5 + ph * .7) % 2.7 < .1 else 1
        for i, q in enumerate((-1, 1)):
            s.eye[i].hide_render = False; k = 1.3 if mood == "shock" else 1; s.eye[i].scale = (k, 1, k * blink)
            for c in s.eye[i].children: c.hide_render = mood == "joy"
            s.arc[i].hide_render = mood != "joy"; s.tear[i].hide_render = mood != "sad"
            s.tear[i].location.z = -.1 - .16 * ((t * 1.3 + i * .5) % 1)
            s.brow[i].hide_render = mood not in ("sad", "angry", "shock")
            s.brow[i].rotation_euler.y = q * (.45 if mood == "sad" else -.45 if mood == "angry" else 0); s.brow[i].location.z = .29 + (.08 if mood == "shock" else 0)
        s.smile.hide_render = mood != "happy"; s.frown.hide_render = mood not in ("sad", "angry"); s.open.hide_render = mood != "joy"; s.o.hide_render = mood != "shock"

class Person:
    def __init__(s, shirt, hair="5B3A29", style="short", k=1, extra=None):
        s.r = empty(); s.b = empty(parent=s.r); s.r.scale = (k,) * 3; sk = mat("FFD2A6")
        ell(.5, .42, .58, (0, 0, .72), mat(shirt), s.b, 32); ball(.52, (0, 0, 1.62), sk, s.b, seg=32); h = mat(hair)
        ell(.55, .52, .5, (0, .1, 1.76), h, s.b, 32)
        if style == "long": ell(.58, .36, .75, (0, .26, 1.45), h, s.b, 32)
        if style == "tache":
            for q in (-1, 1): e = ell(.14, .05, .055, (q * .11, -.52, 1.47), h, s.b, 16); e.rotation_euler.y = q * .3
        if style == "glasses":
            for q in (-1, 1):
                line([(q * .23 + math.cos(a * math.pi / 10) * .18, -.55, 1.66 + math.sin(a * math.pi / 10) * .18) for a in range(21)], .025, BLACK, s.b)
        if style == "beret": e = ell(.5, .5, .16, (.08, .02, 2.18), mat("D7263D"), s.b, 24); e.rotation_euler.y = .2; ball(.05, (.08, .02, 2.36), mat("D7263D"), s.b)
        if style == "helmet": ell(.6, .58, .42, (0, .04, 1.95), mat("FFC21A"), s.b, 32); cyl(.66, .06, (0, -.04, 1.92), mat("FFC21A"), s.b)
        s.f = MFace(s.b, 0, -.49, 1.6, .95)
        s.h = [ball(.16, (q * .62, -.1, .8), sk, s.b) for q in (-1, 1)]; s.ft = [ell(.18, .25, .13, (q * .22, -.06, .12), BLACK, s.r) for q in (-1, 1)]
    def set(s, t, mood="happy", ph=0, up=0, walk=0):
        """up=両手を上げる量"""
        s.f.set(t, mood, ph); w = math.sin(t * 11 + ph)
        for i, q in enumerate((-1, 1)):
            s.h[i].location = (q * (.62 + .1 * up), -.1 - .25 * walk * w * q, .8 + 1.0 * up + .05 * math.sin(t * 7 + ph + i * 2))
            s.ft[i].location.z = .12 + .16 * max(0, w * q) * walk
        s.b.location.z = abs(w) * .1 * walk + .03 * math.sin(t * 5 + ph)

def limbs(root, x, zh, col, y=-.1, foot=.35, k=1):
    """手足（浮いた手と足）。戻り値 (手2つ, 足2つ)"""
    m = mat(col)
    return [ball(.2 * k, (q * x, y, zh), m, root) for q in (-1, 1)], [ell(.24 * k, .32 * k, .15 * k, (q * foot, y, .15 * k), m, root) for q in (-1, 1)]
def coin(parent=None):
    r = empty(parent=parent); cyl(.3, .1, (0, 0, 0), mat("FFC21A"), r, .03, (math.pi / 2, 0, 0), 32); cyl(.2, .13, (0, 0, 0), mat("FFE27A"), r, .02, (math.pi / 2, 0, 0), 28); return r
def floor(c, parent, back=3.5):
    return box((16, 24, .3), (0, back - 12, -.15), mat(c), parent)
def star(k, loc, m, parent=None, d=.25):
    return prism([(math.sin(math.pi * i / 5) * (k if i % 2 == 0 else k * .48), math.cos(math.pi * i / 5) * (k if i % 2 == 0 else k * .48)) for i in range(10)][::-1], d, loc, m, parent, .05)
def squash(o, t, a, k=.35, d=.5):
    """aで着地してぷるんと揺れる。戻り値=拡大率"""
    x = t - a
    if x < 0 or x > d * 2: return (1, 1, 1)
    e = k * math.exp(-x * 5) * math.cos(x * 22); return (1 + e * .6, 1 + e * .6, 1 - e)
def shot(t, starts):
    """いまの場面番号"""
    return max(0, sum(t >= a - 1e-6 for a in starts) - 1)

def run_manga(update, anchors, sun=(-.38, -.85, .62)):
    for m in bpy.data.materials:      # 反射のない単純な塗りに置きかえる
        nt = m.node_tree; b = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if not b: continue
        c = tuple(b.inputs["Base Color"].default_value); nt.nodes.clear()
        d = nt.nodes.new("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = c; o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(d.outputs[0], o.inputs[0])
    for i, m in enumerate(bpy.data.materials): m.pass_index = i + 1
    for i, o in enumerate(o for o in bpy.data.objects if o.type != "EMPTY"): o.pass_index = i + 1
    l = bpy.data.lights.new("s", "SUN"); l.angle = 0; l.energy = math.pi; lo = bpy.data.objects.new("s", l); sc.collection.objects.link(lo)
    lo.rotation_euler = Vector(sun).to_track_quat("Z", "Y").to_euler()
    r = sc.render; r.engine = "CYCLES"; r.resolution_x = RX; r.resolution_y = RX * 16 // 9; r.use_persistent_data = True; r.film_transparent = True; r.threads_mode = "FIXED"; r.threads = 1
    bg.inputs[1].default_value = 0; c = sc.cycles; c.samples = int(os.environ.get("SPP", 1)); c.max_bounces = 0; c.use_denoising = False; c.use_adaptive_sampling = False; c.seed = 1; c.pixel_filter_type = "BLACKMAN_HARRIS"
    v = bpy.context.view_layer; v.use_pass_diffuse_color = v.use_pass_diffuse_direct = v.use_pass_normal = v.use_pass_z = v.use_pass_object_index = v.use_pass_material_index = True
    s = r.image_settings
    try: s.media_type = "MULTI_LAYER_IMAGE"
    except Exception: pass
    s.file_format = "OPEN_EXR_MULTILAYER"; s.color_depth = "32"
    out = {k: [] for k in anchors}
    for f in range(T["frames"]) if A == 0 else ():      # 位置の書き出しは最初の1本だけ
        update(f / FPS); bpy.context.view_layer.update()
        for k, p in anchors.items():
            p = p() if callable(p) else p; q = world_to_camera_view(sc, cam, Vector(p)); out[k].append((round(q.x * 1080), round((1 - q.y) * 1920)))
    if A == 0: json.dump(out, open(f"{W}/anchors.json", "w"))
    for f in range(A, min(B, T["frames"]), STEP):
        p = f"{W}/f/{f:04d}.png"
        if os.path.exists(p) and "--skip" in sys.argv: continue
        import time; _a = time.time(); update(f / FPS); e = f"{W}/_tmp{A}.exr"; r.filepath = e; bpy.ops.render.render(write_still=True); _b = time.time(); ink(e, p); print("TIME", f, round(_b - _a, 1), round(time.time() - _b, 1), flush=True)

def ink(exr, png):
    """描画の素材（色・光・向き・奥行き）から漫画の絵を作る"""
    from PIL import Image
    ch = {}
    for part in OpenEXR.File(exr, separate_channels=True).parts: ch.update({k.split(".", 1)[-1] if k.startswith("ViewLayer") else k: c.pixels for k, c in part.channels.items()})
    g = lambda *n: np.stack([next(v for k, v in ch.items() if k.endswith(x)) for x in n], -1).astype(np.float32)
    find = lambda *w: [k for k in ch if all(x in k.lower() for x in w)]
    col = g(*(sorted(find("diffuse", "col"), key=lambda k: "RGB".index(k[-1])))); lit = g(*(sorted(find("diffuse", "dir"), key=lambda k: "RGB".index(k[-1]))))[..., 0]
    nor = g(*(sorted(find("normal"), key=lambda k: "XYZ".index(k[-1])))); z = ch[find("depth")[0]].astype(np.float32); al = ch[find("combined", ".a")[0]].astype(np.float32)
    oid, mid = (ch[find(*w)[0]].astype(np.float32) for w in (("object", "index"), ("material", "index")))
    h, w = z.shape; k = w / 1080; z = np.minimum(z, 1e3)
    def jump(a, th):
        m = np.zeros((h, w), bool); d = np.abs(np.diff(a, axis=1)) > th; m[:, 1:] |= d; d = np.abs(np.diff(a, axis=0)) > th; m[1:] |= d; return m
    dn = np.zeros((h, w), bool); x = (nor[:, 1:] * nor[:, :-1]).sum(-1) < .55; dn[:, 1:] |= x; x = (nor[1:] * nor[:-1]).sum(-1) < .55; dn[1:] |= x
    outer = jump(np.log(z), .035) | jump((al > .5).astype(np.float32), .5); inner = jump(oid, .5) | jump(mid, .5) | (dn & (al > .9))
    line_ = lambda m, r: np.clip(r * k + .6 - ni.distance_transform_edt(~m), 0, 1) if m.any() else np.zeros((h, w), np.float32)
    L = np.maximum(line_(outer, 3.6), line_(inner, 1.7))
    a = np.clip(al, 1e-3, 1)[..., None]; col = np.clip(col / a, 0, 1); srgb_ = np.where(col > .0031308, 1.055 * np.maximum(col, 1e-6) ** (1 / 2.4) - .055, col * 12.92)
    v = lit / a[..., 0]; s = np.clip((v - .22) / .05, 0, 1)      # 光が当たる所=1、影=0
    yy, xx = np.mgrid[0:h, 0:w] / k; P = 13.; u, q = (xx + yy) / P, (xx - yy) / P
    dots = np.clip((.36 - np.hypot(u - np.round(u), q - np.round(q))) * 6 + .5, 0, 1)
    shade = srgb_ * np.array([.76, .72, .86]) * (1 - .17 * dots[..., None])
    im = shade * (1 - s[..., None]) + srgb_ * s[..., None]
    im = im * (1 - L[..., None]) + np.array([.07, .05, .1]) * L[..., None]; al = np.maximum(al, L)
    Image.fromarray((np.dstack([im, al]) * 255 + .5).clip(0, 255).astype(np.uint8), "RGBA").save(png, compress_level=1)
