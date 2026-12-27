"""漫画風3Dの共通部品：黒い輪郭線・網点の影・表情・小道具。kit.py の形づくりの部品も使える。
使い方: python3 scene.py 作業フォルダ [--step 刻み] [--ss 倍率] [--only コマ名,..] [--skip]
1コマ（パネル）＝1つの shot。W/s/コマ名/フレーム番号.png（背景は透明）に書き出し、2D側（manga2d.py）でページに並べる。
しくみ：光の跳ね返りは計算せず、色・法線・物の番号・直射光だけを1回で描き、numpy で線と網点に変える。GPUなしでも1枚1〜3秒。"""
import os, sys
_a = sys.argv[:]
def _opt(k, d): return type(d)(_a[_a.index(k) + 1]) if k in _a else d
STEP, SS, ONLY = _opt("--step", 1), _opt("--ss", 1.5), _opt("--only", "")
sys.argv = [_a[0], _a[1], "0", "99999", str(STEP)]
import kit
from kit import *
import cv2, numpy as np, OpenEXR
sys.argv = _a
W = _a[1]

# ---------- 素材：色はそのまま出る。灰色は網点になる ----------
_mm = {}
def ink(c):
    if c in _mm: return _mm[c]
    m = bpy.data.materials.new(c); m.use_nodes = True; n = m.node_tree.nodes; n.clear()
    d, o = n.new("ShaderNodeBsdfDiffuse"), n.new("ShaderNodeOutputMaterial"); m.node_tree.links.new(d.outputs[0], o.inputs[0])
    d.inputs[0].default_value = srgb(c); _mm[c] = m; return m
WH, BK, G1, G2, G3, RED, YEL = [ink(c) for c in ("FFFFFF", "000000", "D8D8D8", "AAAAAA", "6A6A6A", "F0303C", "FFD21E")]
_n = [0]
def grp(*os_):
    """同じ番号にした物どうしの間には輪郭線が出ない"""
    _n[0] += 1
    for o in os_: o["g"] = _n[0]
    return os_[0]
def noshadow(o): o.visible_shadow = False; return o

# kit の box/cyl/ball は bpy.ops を使い、物が増えると遅い。同じ形は1つのメッシュを使い回す
import bmesh
_me = {}
def _mesh(key, make, m):
    k = (key, m.name)
    if k not in _me:
        b = bmesh.new(); make(b); me = bpy.data.meshes.new("m"); b.to_mesh(me); b.free(); me.materials.append(m); me.shade_smooth(); _me[k] = me
    return _me[k]
def _obj(me, loc, parent, bevel=0):
    o = bpy.data.objects.new("o", me); sc.collection.objects.link(o); o.location = loc; o.parent = parent
    if bevel: d = o.modifiers.new("b", "BEVEL"); d.width = bevel; d.segments = 3; d.limit_method = "ANGLE"
    return o
def ball(r, loc, m, parent=None, scale=(1, 1, 1), seg=24):
    o = _obj(_mesh(("s", r, seg), lambda b: bmesh.ops.create_uvsphere(b, u_segments=seg, v_segments=seg // 2, radius=r), m), loc, parent); o.scale = scale; return o
def box(size, loc, m, parent=None, bevel=.04):
    def mk(b): bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, vec=size, verts=b.verts)
    return _obj(_mesh(("b", *size), mk, m), loc, parent, bevel)
def cyl(r, h, loc, m, parent=None, bevel=.02, rot=(0, 0, 0), v=40):
    o = _obj(_mesh(("c", r, h, v), lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=v, radius1=r, radius2=r, depth=h), m), loc, parent, bevel); o.rotation_euler = rot; return o

def lathe(pts, m, parent=None, loc=(0, 0, 0), n=48):
    """(半径, 高さ) の並びを回転させた形"""
    vs = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in pts for i in range(n)]
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pts) - 1) for i in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); o.location = loc; return fin(o, m, parent)
def disc(rx, rz, loc, m, parent=None): return noshadow(ball(1, loc, m, parent, (rx, .02, rz)))
def label(s, size, loc, m, plate, parent, rot=(math.pi / 2, 0, 0)):
    o = text(s, size, loc, m, parent, rot); o.data.extrude = 0; noshadow(o)
    if "g" not in plate: grp(plate)
    o["g"] = plate["g"]; return o

class MFace:
    """-y を向いた漫画の顔。目: n普通 w白目 h笑い x力み / 眉: a怒 s困 / 口: smile frown open gape wave grit"""
    def __init__(s, p, x, y, z, k=1, blush=True):
        s.r = r = empty((x, y, z), p); r.scale = (k,) * 3; s.P = {}
        def add(key, *os_): s.P.setdefault(key, []).extend(noshadow(o) for o in os_)
        def ln(pts, w): return line([(a, -.03, b) for a, b in pts], w, BK, r)
        for q in (-1, 1):
            e = disc(.085, .15, (q * .27, 0, 0), BK, r); h = disc(.034, .05, (q * .27 - .025, -.03, .06), WH, r); grp(e, h); add("n", e, h)
            e = disc(.17, .2, (q * .27, 0, .02), WH, r); add("w", e, disc(.03, .035, (q * .27, -.03, .02), BK, r))
            add("h", ln([(q * .27 + .13 * math.cos(a), -.05 + .13 * math.sin(a)) for a in np.linspace(0, math.pi, 12)], .028))
            add("x", ln([(q * .38, .1), (q * .17, 0), (q * .38, -.1)], .03))
            add("a", ln([(q * .46, .33), (q * .1, .17)], .04)); add("s", ln([(q * .44, .2), (q * .16, .33)], .034))
            if blush: add("blush", *[ln([(q * .52 + i * .06 - .03, -.2), (q * .52 + i * .06 + .03, -.11)], .013) for i in (-1, 0, 1)])
        A = np.linspace(0, math.pi, 14)
        add("smile", ln([(.13 * math.cos(a), -.2 - .09 * math.sin(a)) for a in A], .026)); add("frown", ln([(.13 * math.cos(a), -.32 + .1 * math.sin(a)) for a in A], .028))
        o = noshadow(prism([(.2 * math.cos(a), -.17 - .27 * math.sin(a)) for a in A], .03, (0, 0, 0), BK, r, 0)); add("open", o, disc(.1, .07, (0, -.03, -.36), RED, r))
        add("gape", disc(.13, .2, (0, 0, -.36), BK, r)); add("wave", ln([(i * .03, -.27 + .035 * math.sin(i * 1.3)) for i in range(-7, 8)], .026))
        g = noshadow(box((.42, .03, .17), (0, 0, -.28), WH, r, 0)); add("grit", g, *[ln([(i * .085, -.35), (i * .085, -.21)], .009) for i in range(-2, 3)], ln([(-.2, -.28), (.2, -.28)], .009))
        d = ball(1, (.62, -.02, .28), WH, r, (.07, .04, .12)); add("sweat", d)
        for q in (-1, 1): add("tear", noshadow(box((.09, .03, .5), (q * .27, -.02, -.33), WH, r, 0)))
        s.set(0, "n smile")
    def set(s, t, keys, ph=0):
        k = keys.split()
        b = .12 if (t + ph + 1) % 2.7 < .1 else 1
        for i, o in enumerate(s.P["n"]): o.scale[2] = (.05 if i % 2 else .15) * b
        for n, os_ in s.P.items():
            for o in os_: o.hide_render = n not in k

class Limb:
    """肩・腰から伸びる手足。rot(x, z)で振る"""
    def __init__(s, p, loc, L, r=.05, m=BK, end=WH, shoe=False):
        s.e = empty(loc, p); cyl(r, L, (0, 0, -L / 2), m, s.e, 0, v=12)
        ball(r * 2.3, (0, -.09 if shoe else 0, -L), end, s.e, (1, 1.7, .8) if shoe else (1, 1, 1), 16)
    def rot(s, x=0, y=0): s.e.rotation_euler = (x, y, 0)
class Body:
    """物に手足をつける"""
    def __init__(s, p, w, z, h=.55, arm=.5, leg=True):
        s.A = [Limb(p, (q * w, 0, z), arm) for q in (-1, 1)]
        s.L = [Limb(p, (q * w * .45, 0, .05), h, .055, BK, BK, True) for q in (-1, 1)] if leg else []
    def run(s, t, v=16, a=1.0):
        for i, l in enumerate(s.L): l.rot(a * math.sin(t * v + i * math.pi))
        for i, l in enumerate(s.A): l.rot(-a * math.sin(t * v + i * math.pi), (1 - 2 * i) * .5)
    def pose(s, l, r):
        s.A[0].rot(*l); s.A[1].rot(*r); [x.rot() for x in s.L]

# ---------- 登場するもの ----------
def shadow(p, rx, ry=.4, z=.0): return noshadow(ball(1, (0, 0, z), G3, p, (rx, ry, .01)))
def don(p, band):
    r = empty(parent=p); o = lathe([(.0, 0), (.5, 0), (.5, .1), (.78, .17), (.96, .42), (1.05, .7), (1.08, .95), (1.02, .97), (.9, .6)], WH, r)
    lathe([(1.045, .77), (1.10, .97)], band, r)
    ball(1, (0, 0, .86), WH, r, (1.0, 1.0, .3)); rnd = random.Random(3)
    for i in range(15):
        a, q = i * 2.4, .85 * math.sqrt((i + .5) / 15); b = ball(1, (q * math.cos(a), q * math.sin(a), 1.06 + .16 * (1 - q)), G2 if i % 4 else WH, r, (.34, .2, .09), 14); b.rotation_euler = (rnd.uniform(-.5, .5), rnd.uniform(-.4, .4), a + 1)
    for i in range(7): box((.05, .26, .05), (.12 * math.cos(i * 2), -.35 + .1 * math.sin(i * 2), 1.32 + .02 * i), RED, r, .01).rotation_euler = (.3 * i, .4, i)
    f = MFace(r, 0, -1.05, .5, .92); return r, f
def person(p, hair=BK, cloth=WH, apron=False, band=False, skirt=False):
    r = empty(parent=p); b = empty((0, 0, .62), r)
    lathe([(.0, 0), (.36, 0), (.42 if not skirt else .5, .1), (.36, .55), (.2, .82), (0, .86)], cloth, b)
    if apron: prism([(-.27, .02), (.27, .02), (.22, .55), (-.22, .55)], .06, (0, -.37, 0), BK, b, .02).rotation_euler = (-.12, 0, 0)
    h = empty((0, 0, 1.28), b); ball(.52, (0, 0, 0), WH, h, (1, .95, .98), 32); ball(.55, (0, .1, .1), hair, h, (1, .95, .98), 32)
    for q in (-.34, -.12, .12, .34): c = ball(.17, (q, -.34 + abs(q) * .25, .4), hair, h, (1, .8, .75), 14); grp(c)
    if band: lathe([(.565, .2), (.555, .33)], RED, h); [ball(.1, (.5, .1 + .12 * i, .3 - .1 * i), RED, h, (1.5, .5, .6), 12) for i in (0, 1)]
    f = MFace(h, 0, -.55, -.06, .78); B = Body(b, .36, .62, .62, .6); return r, f, B, b, h
def bread(p):
    r = empty(parent=p); q = [(-.62, 0), (.62, 0), (.62, .72), (.76, .9), (.68, 1.14), (.35, 1.24), (-.35, 1.24), (-.68, 1.14), (-.76, .9), (-.62, .72)]
    prism(q, .5, (0, 0, 0), G2, r, .08); prism([(x * .88, .07 + z * .89) for x, z in q], .06, (0, -.26, 0), WH, r, .02)
    return r, MFace(r, 0, -.32, .66, .95), Body(r, .66, .55)
def cheese(p):
    r = empty(parent=p); prism([(-.75, 0), (.75, 0), (.75, .95), (-.75, .6)], .6, (0, 0, 0), YEL, r, .06)
    for x, z, k in ((-.55, .15, .09), (.58, .78, .1), (.6, .14, .07)): disc(k, k, (x, -.31, z), ink('E3A600'), r)
    return r, MFace(r, .03, -.33, .5, .85), Body(r, .74, .4)
def pack(p, word, m=RED, lab=WH):
    r = empty(parent=p); b = box((1.15, .45, 1.35), (0, 0, .68), m, r, .1); box((1.18, .3, .1), (0, 0, 1.36), WH, r, .02)
    l = box((.95, .04, .34), (0, -.24, 1.08), lab, r, .02); label(word, .25, (0, -.27, 1.08), BK, l, r)
    q = disc(.47, .36, (0, -.225, .5), WH, r)
    return r, MFace(r, 0, -.27, .58, .78), Body(r, .57, .6)
def kome(p, crown=False, old=False):
    r = empty(parent=p); b = box((1.3, .7, 1.5), (0, 0, .78), WH, r, .3); box((.7, .34, .2), (0, 0, 1.62), WH, r, .06); box((.62, .38, .09), (0, 0, 1.52), RED, r, .02)
    l = disc(.24, .24, (0, -.37, 1.18), RED, r); label("米", .33, (0, -.41, 1.18), WH, l, r)
    f = MFace(r, 0, -.4, .74, .95); c = None
    if old:
        for a in ((-.5, 1.2), (.45, .28), (-.42, .22)): noshadow(line([(a[0], -.37, a[1]), (a[0] + .1, -.37, a[1] + .08), (a[0] + .06, -.37, a[1] + .16)], .015, BK, r))
    if crown:
        c = empty((0, 0, 1.7), r); n = 10; pr = []
        lathe([(.34, 0), (.38, .22)], YEL, c)
        for i in range(5): a = 2 * math.pi * i / 5 - math.pi / 2; k = prism([(-.17, 0), (.17, 0), (0, .3)], .05, (.37 * math.cos(a), .37 * math.sin(a), .16), YEL, c, .01); k.rotation_euler = (0, 0, a + math.pi / 2); ball(.055, (.37 * math.cos(a), .37 * math.sin(a), .48), RED, c, seg=12)
    return r, f, Body(r, .66, .75), c
def sign(p, s, w, h, size, m=WH, tc=BK, stick=0, loc=(0, 0, 0)):
    r = empty(loc, p); b = box((w, .1, h), (0, 0, h / 2), m, r, .04); o = label(s, size, (0, -.056, h / 2), tc, b, r)
    if stick: cyl(.04, stick, (0, .02, -stick / 2), BK, r, 0, v=10)
    return r, o
def weight(p, s, k=1, m=BK, tc=WH):
    r = empty(parent=p); r.scale = (k,) * 3; b = prism([(-.8, 0), (.8, 0), (.55, .85), (-.55, .85)], .8, (0, 0, 0), m, r, .06)
    line([(.17 * math.cos(a), 0, .87 + .2 * math.sin(a)) for a in np.linspace(0, math.pi, 12)], .055, BK, r); label(s, .5, (0, -.42, .4), tc, b, r); return r

def view(x, z, w, up=0., side=0.):
    """横幅 w が見える正面カメラ。up=上から見おろす量, side=横にずらす量"""
    return (x, 0, z), (x + side, -w / .48, z + up)
def at(o, x=0, y=0, z=0, k=None):
    o.location = (x, y, z)
    if k is not None: o.scale = (k,) * 3 if not isinstance(k, tuple) else k
    return o

# ---------- コマの登録と書き出し ----------
_shots = []
def shot(name, t0, t1, w, h):
    """w,h は画面（1080×1920）でのコマの大きさ。関数は土台rを受け取り、update(t)->(注視点, カメラ位置) を返す"""
    def deco(fn):
        if not ONLY or name in ONLY.split(","): _shots.append([name, t0, t1, w, h, fn])
        return fn
    return deco
_k = {}
def _tone(h, w):
    if (h, w) not in _k:
        y, x = np.mgrid[0:h, 0:w].astype(np.float32); p = 2 * math.pi / (12 * SS) / math.sqrt(2)
        _k[h, w] = (np.cos((x + y) * p) * .5 + np.cos((x - y) * p) * .5) * .5 + .5
    return _k[h, w]
def _post(path, out, w, h):
    ch = OpenEXR.File("/dev/shm/" + path, separate_channels=True).parts
    ch = {".".join(k.split(".")[-2:]): v for q in ch for k, v in q.channels.items()}; g = lambda n: ch[n].pixels.astype(np.float32)
    ix = g("Object Index.X"); N = np.stack([g("Normal." + a) for a in "XYZ"], -1); C = np.stack([g("Diffuse Color." + a) for a in "RGB"], -1); dd = g("Diffuse Direct.R")
    C = np.clip(C, 0, 1); C = np.where(C > .0031308, 1.055 * C ** (1 / 2.4) - .055, C * 12.92); H, Wd = ix.shape
    e1, e2 = np.zeros((H, Wd), np.uint8), np.zeros((H, Wd), np.uint8)
    e1[:, 1:] |= ix[:, 1:] != ix[:, :-1]; e1[1:] |= ix[1:] != ix[:-1]
    e2[:, 1:] |= ((N[:, 1:] * N[:, :-1]).sum(-1) < .72) & (ix[:, 1:] > 0) & (ix[:, :-1] > 0); e2[1:] |= ((N[1:] * N[:-1]).sum(-1) < .72) & (ix[1:] > 0) & (ix[:-1] > 0)
    el = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * round(r * SS) + 1,) * 2)
    ed = cv2.dilate(e1, el(2.6)) | cv2.dilate(e2, el(1.3)); solid = (ix > 0).astype(np.uint8)
    T_ = _tone(H, Wd); L = C.mean(-1); sat = C.max(-1) - C.min(-1); shade = dd < .3
    cov = np.where(L > .95, 0, np.where(L < .1, 1, (1 - L) * .85)); cov = np.where(shade & (L >= .1), np.minimum(cov + .3, .8), cov)
    img = np.repeat(np.where(T_ > 1 - cov, .05, 1.).astype(np.float32)[..., None], 3, -1)
    img[L < .1] = .05
    cm = sat > .2; dk = shade & (T_ > .56); img[cm] = C[cm]; img[cm & dk] = C[cm & dk] * .55
    al = cv2.dilate(solid | ed, el(5)); img[(solid | ed) == 0] = 1; img[ed > 0] = .04
    im = np.dstack([img, al.astype(np.float32)]); im[..., :3] *= im[..., 3:]
    im = cv2.resize(im, (w, h), interpolation=cv2.INTER_AREA); a = im[..., 3:]; im[..., :3] = np.where(a > 0, im[..., :3] / np.maximum(a, 1e-4), 1)
    cv2.imwrite(out + ".tmp.png", (im[..., [2, 1, 0, 3]] * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2]); os.replace(out + ".tmp.png", out)

def go():
    l = bpy.data.lights.new("s", "SUN"); l.angle = 0; l.energy = math.pi; o = bpy.data.objects.new("s", l); sc.collection.objects.link(o)
    o.rotation_euler = Vector((.42, .62, -.72)).to_track_quat("-Z", "Y").to_euler()
    r = sc.render; r.engine = "CYCLES"; r.use_persistent_data = False; c = sc.cycles; c.samples = 1; c.use_denoising = c.use_adaptive_sampling = False
    c.max_bounces = 0; c.pixel_filter_type = "BOX"; c.filter_width = .01; bg.inputs[1].default_value = 0
    for k in ("z", "normal", "object_index", "diffuse_direct", "diffuse_color"): setattr(sc.view_layers[0], "use_pass_" + k, True)
    i = r.image_settings; i.media_type = "MULTI_LAYER_IMAGE"; i.file_format = "OPEN_EXR_MULTILAYER"; i.color_depth = "16"; i.exr_codec = "NONE"
    ups, cols = [], []
    for n, (name, t0, t1, w, h, fn) in enumerate(_shots): 
        rt = empty((200 * n, 0, 0)); ups.append((fn(rt), 200 * n)); co = bpy.data.collections.new("shot"); sc.collection.children.link(co); cols.append(co)
        for ob in [rt] + rt.children_recursive: sc.collection.objects.unlink(ob); co.objects.link(ob)
    j = 5000
    for o in sc.objects:
        if o.type in ("MESH", "CURVE", "FONT"): j += 1; o.pass_index = o["g"] if "g" in o else j
    tmp = f"m{os.getpid()}.exr"
    for (name, t0, t1, w, h, _), (u, ox), me_ in zip(_shots, ups, cols):
        for q, lc in zip(cols, sc.view_layers[0].layer_collection.children): lc.exclude = q != me_     # 描くコマの物だけを計算する
        os.makedirs(f"{W}/s/{name}", exist_ok=True); r.resolution_x, r.resolution_y = round(w * SS), round(h * SS)
        for f in range(max(0, int(t0 * FPS)), min(T["frames"], int(t1 * FPS) + 2), STEP):
            p = f"{W}/s/{name}/{f:04d}.png"
            if os.path.exists(p) and "--skip" in _a: continue
            tg, ps = u(f / FPS); look((tg[0] + ox, *tg[1:]), (ps[0] + ox, *ps[1:]))
            r.filepath = "/dev/shm/" + tmp; bpy.ops.render.render(write_still=True); _post(tmp, p, w, h)
        print("コマ", name, flush=True)
    if os.path.exists("/dev/shm/" + tmp): os.remove("/dev/shm/" + tmp)
