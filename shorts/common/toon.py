"""漫画調の3D部品（kit.py の形と動きを使い、素材を「ベタ＋網点＋主線」に置き換える）。
使い方: python3 scene.py 作業フォルダ 言語(ja/en) 担当 分担数 刻み 拡大率
場面(shot)ごとに背景透過のPNGを W/f/場面_コマ.png に書き出す。効果線・コマ割り・文字は manga.py が重ねる。"""
import json, math, os, sys
W, LANG, PART, PARTS, STEP, RS = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), float(sys.argv[6])
sys.argv = [sys.argv[0], W, "0", "0", str(STEP)]
sys.path.insert(0, os.path.dirname(__file__))
import bpy, kit
from kit import *
from mathutils import Vector
JA = LANG == "ja"
sc = bpy.context.scene
_t = {}
INK = "17131C"

def _emit(m, build):
    m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(build(nt), o.inputs[0]); return m
def flat(col):
    k = ("flat", col)
    if k not in _t:
        def b(nt): e = nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = srgb(col); return e.outputs[0]
        _t[k] = _emit(bpy.data.materials.new("f" + col), b)
    return _t[k]
def ink(col, dot=None, amt=1.):
    """明るい面はベタ、陰は網点。dot=網点の色"""
    k = (col, dot, amt)
    if k in _t: return _t[k]
    r = [int(col[i:i+2], 16) for i in (0, 2, 4)]
    dot = dot or "%02X%02X%02X" % tuple(int(c * .55) for c in r)
    def b(nt):
        N = lambda t, **kw: _mk(nt, t, **kw); L = nt.links.new
        g = N("ShaderNodeNewGeometry"); d = N("ShaderNodeVectorMath", operation="DOT_PRODUCT"); d.inputs[1].default_value = Vector((-.45, -.62, .75)).normalized(); L(g.outputs["Normal"], d.inputs[0])
        tc = N("ShaderNodeTexCoord"); mp = N("ShaderNodeMapping"); mp.name = "DOTS"; mp.inputs["Rotation"].default_value = (0, 0, math.pi / 4); L(tc.outputs["Window"], mp.inputs[0]); DOTS.append(mp)
        fr = N("ShaderNodeVectorMath", operation="FRACTION"); L(mp.outputs[0], fr.inputs[0])
        su = N("ShaderNodeVectorMath", operation="SUBTRACT"); su.inputs[1].default_value = (.5, .5, 0); L(fr.outputs[0], su.inputs[0])
        zz = N("ShaderNodeVectorMath", operation="MULTIPLY"); zz.inputs[1].default_value = (1, 1, 0); L(su.outputs[0], zz.inputs[0])
        ln = N("ShaderNodeVectorMath", operation="LENGTH"); L(zz.outputs[0], ln.inputs[0])
        # 半径 = clamp((.35 - 明るさ) * .75 , 0, .62)
        s1 = N("ShaderNodeMath", operation="MULTIPLY_ADD"); s1.inputs[1].default_value = -.75 * amt; s1.inputs[2].default_value = .27 * amt; L(d.outputs["Value"], s1.inputs[0])
        lt = N("ShaderNodeMath", operation="LESS_THAN"); L(ln.outputs["Value"], lt.inputs[0]); L(s1.outputs[0], lt.inputs[1])
        a, c, mx = N("ShaderNodeEmission"), N("ShaderNodeEmission"), N("ShaderNodeMixShader")
        a.inputs[0].default_value = srgb(col); c.inputs[0].default_value = srgb(dot)
        L(lt.outputs[0], mx.inputs[0]); L(a.outputs[0], mx.inputs[1]); L(c.outputs[0], mx.inputs[2]); return mx.outputs[0]
    _t[k] = _emit(bpy.data.materials.new("i" + col), b); return _t[k]
DOTS = []
def _mk(nt, t, **kw):
    n = nt.nodes.new(t)
    for a, v in kw.items(): setattr(n, a, v)
    return n
def _hull(nt):
    g = _mk(nt, "ShaderNodeNewGeometry"); tr = _mk(nt, "ShaderNodeBsdfTransparent"); e = _mk(nt, "ShaderNodeEmission"); e.inputs[0].default_value = srgb(INK); m = _mk(nt, "ShaderNodeMixShader")
    nt.links.new(g.outputs["Backfacing"], m.inputs[0]); nt.links.new(e.outputs[0], m.inputs[1]); nt.links.new(tr.outputs[0], m.inputs[2]); return m.outputs[0]
HULL = _emit(bpy.data.materials.new("hull"), _hull)
OUT = [.03]       # 主線の太さ
def fin(o, m, parent=None, bevel=0):
    o.data.materials.append(m)
    if bevel:
        d = o.modifiers.new("b", "BEVEL"); d.width = bevel; d.segments = 3; d.limit_method = "ANGLE"
    o.data.shade_smooth()
    if bevel: o.data.set_sharp_from_angle(angle=.7)
    if OUT[0]:
        o.data.materials.append(HULL); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = OUT[0]; s.offset = 1; s.use_flip_normals = True; s.use_rim = False; s.material_offset = 1; s.use_even_offset = False
    o.parent = parent; return o
kit.fin = fin
class thin:
    """with thin(0): 主線なし / with thin(.015): 細い主線"""
    def __init__(s, w): s.w = w
    def __enter__(s): s.o = OUT[0]; OUT[0] = s.w
    def __exit__(s, *a): OUT[0] = s.o
BLK, WHT, G1, G2, G3 = flat(INK), ink("FFFFFF", "9A96A4"), ink("E3E1E8", "8E8A99"), ink("B9B5C2", "6D6878"), ink("6A6574", "3A3542")
SKIN = ink("FFFFFF", "B9B5C2", .8)

VER, ON = [0], set()
def show(o, v):
    (ON.add if v else ON.discard)(o)
    if o.type != "EMPTY" and (o.hide_render == v or o.hide_viewport == v): o.hide_render = o.hide_viewport = not v
    for c in o.children: show(c, v)
def arc(x, y, z, rx, rz, a0, a1, r, parent, m=BLK, n=12):
    return line([(x + rx * math.cos(a0 + (a1 - a0) * i / n), y, z + rz * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)], r, m, parent)
class Mug:
    """漫画の表情。set('happy') などで切り替える"""
    KINDS = ("calm", "happy", "sad", "shock", "angry", "spark")
    def __init__(s, parent, y, z, k=1, x=0):
        s.root = empty((x, y, z), parent); s.root.scale = (k,) * 3; s.g = {}; s.cur = None; pi = math.pi
        with thin(0):
            for n in s.KINDS:
                g = s.g[n] = empty((0, 0, 0), s.root)
                for q in (-1, 1):
                    X = q * .2
                    if n in ("calm", "sad", "angry", "spark"):
                        h = 1.55 if n != "spark" else 1.9; w = 1 if n != "spark" else 1.35
                        ball(.07, (X, 0, 0), BLK, g, (w, .25, h)); ball(.026, (X - .022 * w, -.025, .05 * h / 1.5), flat("FFFFFF"), g, (w, .4, 1.1))
                        if n == "spark": ball(.016, (X + .035, -.025, -.06), flat("FFFFFF"), g, (1.2, .4, 1.2))
                    if n == "happy": arc(X, -.01, -.03, .085, .085, .1, pi - .1, .022, g)
                    if n == "shock":
                        ball(.115, (X, .005, .02), BLK, g, (1, .2, 1.15)); ball(.092, (X, -.012, .02), flat("FFFFFF"), g, (1, .2, 1.15)); ball(.022, (X, -.035, .02), BLK, g, (1, .3, 1))
                    if n == "sad": line([(X - .08, -.01, .17 + q * .035), (X + .08, -.01, .17 - q * .035)], .016, BLK, g)
                    if n == "angry": line([(X - .1, -.02, .16 - q * .05), (X + .1, -.02, .16 + q * .05)], .026, BLK, g)
                    if n in ("calm", "spark"): line([(X - .07, -.01, .19), (X + .07, -.01, .19)], .012, BLK, g)
                    if n in ("happy", "spark"): [line([(q * .33 + d, -.005, -.1), (q * .33 + d + .03, -.005, -.05)], .01, BLK, g) for d in (-.05, -.01, .03)]
                if n == "calm": arc(0, -.01, -.13, .06, .04, pi, 2 * pi, .015, g)
                if n in ("happy", "spark"): prism([(.11 * math.cos(pi + pi * i / 10), .15 * math.sin(pi + pi * i / 10)) for i in range(11)], .02, (0, -.005, -.1), BLK, g, 0); ball(.05, (0, -.018, -.205), flat("B9B5C2"), g, (1.1, .2, .6))
                if n == "sad": line([(-.1 + .02 * i, -.01, -.17 + .018 * math.sin(i * 2.1)) for i in range(11)], .015, BLK, g)
                if n == "shock": ball(.09, (0, 0, -.2), BLK, g, (.9, .2, 1.5))
                if n == "angry": prism([(-.12, -.05), (.12, -.05), (.09, .06), (-.09, .06)], .02, (0, -.005, -.19), BLK, g, 0); box((.17, .02, .03), (0, -.018, -.155), flat("FFFFFF"), g, 0)
        s.set("calm")
    def set(s, n):
        if (n, VER[0]) == s.cur: return
        s.cur = (n, VER[0])
        for k, g in s.g.items(): show(g, k == n and s.root in ON)
class Limb:
    def __init__(s, parent, r, m, tip=None, tr=0):
        s.o = cyl(r, 1, (0, 0, 0), m, parent, 0, v=14); s.tip = ball(tr, (0, 0, 0), tip, parent) if tip else None
    def set(s, p, q):
        a, b = Vector(p), Vector(q); d = b - a; s.o.location = (a + b) / 2; s.o.scale = (1, 1, max(.01, d.length)); s.o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        if s.tip: s.tip.location = b
class Guy:
    """2.5頭身の人物。hair: short/bob/bald/cap　足元が原点、高さ約2"""
    def __init__(s, coat=G2, hair="short", pants=BLK, hcol=None, skirt=False, extra=None):
        s.r = empty(); s.b = empty((0, 0, .5), s.r); s.h = empty((0, 0, .78), s.b); hc = hcol or BLK
        ball(.52, (0, 0, .42), SKIN, s.h, (1, .92, .95), 32); s.f = Mug(s.h, -.49, .36, 1.05)
        for q in (-1, 1): ball(.09, (q * .51, .02, .36), SKIN, s.h, seg=12)
        if hair in ("short", "bob"):
            ball(.56, (0, .1, .5), hc, s.h, (1, .92, .93), 32)
            for i, (x, w, d) in enumerate(((-.33, .2, .2), (-.12, .22, .25), (.12, .22, .2), (.34, .18, .22))): prism([(x - w * .75, .2), (x + w * .75, .2), (x + w * .1, -d * .6)], .14, (0, -.42 + abs(x) * .22, .68), hc, s.h, .02)
        if hair == "short":
            for x, z, a in ((-.2, 1.0, .3), (.08, 1.05, 0), (.3, .95, -.4)): o = prism([(-.13, 0), (.13, 0), (0, .24)], .16, (x, .05, z - .04), hc, s.h, .02); o.rotation_euler[1] = -a
        if hair == "bob":
            for q in (-1, 1): ball(.24, (q * .47, .1, .16), hc, s.h, (.7, 1, 1.5))
            for q in (-1, 1): prism([(0, 0), (.22, .13), (.22, -.13)] if q < 0 else [(0, 0), (-.22, -.13), (-.22, .13)], .08, (.36 - q * .0, -.12, .98), extra or G1, s.h, .02)
        if hair == "bald":
            for q in (-1, 1): ball(.17, (q * .47, .08, .38), hc, s.h, (.7, 1.1, 1.1))
            for q in (-1, 1): ball(.11, (q * .1, -.5, .24), hc, s.h, (1.1, .4, .42))
        if hair == "cap":
            ball(.53, (0, .1, .45), BLK, s.h, (1, .92, .93), 32); cyl(.56, .22, (0, .02, .72), G3, s.h, .04); cyl(.66, .16, (0, .02, .9), G3, s.h, .06); prism([(-.42, 0), (.42, 0), (.3, -.1), (-.3, -.1)], .3, (0, -.55, .66), BLK, s.h, .02); ball(.09, (0, -.63, .87), extra or WHT, s.h, (1, .4, 1))
        bpy.ops.mesh.primitive_cone_add(radius1=.42 if skirt else .33, radius2=.2, depth=.75, location=(0, 0, .4), vertices=32); fin(bpy.context.object, coat, s.b, .03)
        s.a = [Limb(s.r, .085, coat, SKIN, .115) for _ in (0, 1)]; s.l = [Limb(s.r, .1, SKIN if skirt else pants, BLK, .14) for _ in (0, 1)]
        s.pose()
    def pose(s, L=(-.55, -.1, .75), R=(.55, -.1, .75), walk=0, face="calm", tilt=0, dz=0, lean=0, head=0):
        s.f.set(face); s.b.location[2] = .5 + dz; s.b.rotation_euler = (lean, tilt, 0); s.h.rotation_euler = (0, head, 0)
        for q, l, h in ((-1, s.a[0], L), (1, s.a[1], R)): l.set((q * .24, 0, 1.12 + dz), h)
        for q, l in zip((-1, 1), s.l): l.set((q * .15, 0, .55 + dz), (q * .17, -.25 * q * math.sin(walk), .12 + max(0, q * math.cos(walk)) * .12 * (walk != 0)))
def put(o, loc, rz=0, s=1, rx=0, ry=0):
    o = getattr(o, "r", o); o.location = loc; o.rotation_euler = (rx, ry, rz); o.scale = (s,) * 3
class Bill:
    """お札（実物の図柄は使わない）。足元が原点、幅1.7"""
    def __init__(s, m, dark, sym="¥", limbs=True):
        s.r = empty(); s.b = empty((0, 0, .75), s.r)
        box((1.7, .1, .95), (0, 0, 0), m, s.b, .04)
        with thin(0):
            line([(-.76, -.06, -.39), (.76, -.06, -.39), (.76, -.06, .39), (-.76, -.06, .39), (-.76, -.06, -.39)], .014, dark, s.b)
            for q in (-1, 1): cyl(.13, .02, (q * .6, -.055, .23 * -q), dark, s.b, 0, (math.pi / 2, 0, 0)); text(sym, .2, (q * .6, -.075, .23 * -q), m, s.b)
        s.f = Mug(s.b, -.065, .05, 1.05); s.limbs = limbs
        s.a = [Limb(s.r, .045, BLK, WHT, .09) for _ in (0, 1)] if limbs else []; s.l = [Limb(s.r, .045, BLK, BLK, .1) for _ in (0, 1)] if limbs else []
        s.pose()
    def pose(s, L=(-1.1, -.1, .5), R=(1.1, -.1, .5), walk=0, face="calm", tilt=0, dz=0, sit=False):
        s.f.set(face); s.b.location[2] = .75 + dz - .2 * sit; s.b.rotation_euler = (0, tilt, 0)
        for q, l, h in zip((-1, 1), s.a, (L, R)): l.set((q * .82, 0, .7 + dz - .2 * sit), h)
        for q, l in zip((-1, 1), s.l): l.set((q * .3, 0, .3 + dz - .2 * sit), (q * .34, -.55, .1) if sit else (q * .32, -.2 * q * math.sin(walk), .1 + max(0, q * math.cos(walk)) * .15 * (walk != 0)))
class Coin:
    """硬貨。足元が原点、直径1.5"""
    def __init__(s, m, dark, sym="1¢", limbs=True):
        s.r = empty(); s.b = empty((0, 0, 1.0), s.r); cyl(.75, .2, (0, 0, 0), m, s.b, .04, (math.pi / 2, 0, 0), 56)
        with thin(0): arc(0, -.105, 0, .63, .63, 0, 2 * math.pi, .018, s.b, dark, 40); text(sym, .3, (0, -.115, .38), dark, s.b)
        s.f = Mug(s.b, -.115, -.02, 1.15)
        s.a = [Limb(s.r, .05, BLK, WHT, .1) for _ in (0, 1)] if limbs else []; s.l = [Limb(s.r, .05, BLK, BLK, .11) for _ in (0, 1)] if limbs else []
        s.pose()
    pose = Bill.pose
    def pose(s, L=(-1.05, -.1, .6), R=(1.05, -.1, .6), walk=0, face="calm", tilt=0, dz=0, sit=False):
        s.f.set(face); s.b.location[2] = 1.0 + dz; s.b.rotation_euler = (0, tilt, 0)
        for q, l, h in zip((-1, 1), s.a, (L, R)): l.set((q * .7, 0, .9 + dz), h)
        for q, l in zip((-1, 1), s.l): l.set((q * .25, 0, .35 + dz), (q * .27, -.2 * q * math.sin(walk), .1 + max(0, q * math.cos(walk)) * .15 * (walk != 0)))
class Prop:
    """顔つきの小物。r=足元、b=本体"""
    def __init__(s, y, z, k, build, h=0, arms=0, legs=.0):
        s.r = empty(); s.b = empty((0, 0, h), s.r); build(s.b); s.f = Mug(s.b, y, z, k); s.h, s.w, s.lg = h, arms, legs
        s.a = [Limb(s.r, .045, BLK, WHT, .09) for _ in (0, 1)] if arms else []; s.l = [Limb(s.r, .045, BLK, BLK, .1) for _ in (0, 1)] if legs else []
        s.pose()
    def pose(s, L=None, R=None, walk=0, face="calm", tilt=0, dz=0):
        s.f.set(face); s.b.location[2] = s.h + dz; s.b.rotation_euler = (0, tilt, 0); w = s.w
        for q, l, e in zip((-1, 1), s.a, (L or (-w - .28, -.1, s.h - .3), R or (w + .28, -.1, s.h - .3))): l.set((q * w * .95, 0, s.h + dz), e)
        for q, l in zip((-1, 1), s.l): l.set((q * s.lg, 0, .3 + dz), (q * s.lg, -.2 * q * math.sin(walk), .1 + max(0, q * math.cos(walk)) * .15 * (walk != 0)))
def q4(t): return round(t * 4) / 4
def group(*os_):
    g = empty()
    for o in os_: o.parent = g
    return g
def house(w, h, m, x, y, win=G2):
    g = empty((x, y, 0)); box((w, 1, h), (0, .5, h / 2), m, g, .03)
    with thin(.015): [box((w * .16, .04, h * .09), ((i - 1) * w * .28, -.01, h * (.28 + .2 * j)), win, g, 0) for i in range(3) for j in range(4) if h * (.28 + .2 * j) < h - .1]
    return g
def shadow(w=.6, d=.35):
    with thin(0): return ball(1, (0, 0, .01), flat("8E8A99"), None, (w, d, .004), 32)

def bake():
    """モディファイアと曲線を先にメッシュへ焼き、1コマごとの計算を軽くする"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); new = []
    for o in list(sc.objects):
        if o.type in ("MESH", "CURVE", "FONT") and (o.type != "MESH" or o.modifiers): new.append((o, bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)))
    for o, me in new:
        if o.type == "MESH": o.modifiers.clear(); o.data = me
        else:
            q = bpy.data.objects.new("m", me); sc.collection.objects.link(q); q.parent = o.parent; q.matrix_basis = o.matrix_basis.copy(); bpy.data.objects.remove(o)
def run(shots):
    """shots = {名前: dict(t=(開始,終了), wh=(幅,高さ), use=[出す部品], f=関数(t) -> (注視点, カメラ位置[, 傾き]))}"""
    bake(); r = sc.render; r.engine = "CYCLES"; c = sc.cycles; c.samples = int(os.environ.get("SPP", 6)); c.max_bounces = 0; c.transparent_max_bounces = 12; c.use_denoising = False; c.use_adaptive_sampling = False
    c.pixel_filter_type = "BLACKMAN_HARRIS"; c.filter_width = 1.3; r.film_transparent = True; r.use_persistent_data = True; c.seed = 1
    if PARTS > 1: r.threads_mode = "FIXED"; r.threads = 1
    sc.view_settings.view_transform = "Standard"; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.image_settings.compression = 15
    FP = T["fps"]; os.makedirs(f"{W}/f", exist_ok=True)
    json.dump({k: dict(t=v["t"], wh=v["wh"]) for k, v in shots.items()}, open(f"{W}/shots.json", "w"))
    todo = [(k, n) for k, v in shots.items() for n in range(int(v["t"][0] * FP), min(T["frames"], math.ceil(v["t"][1] * FP)), STEP)]
    todo = todo[len(todo) * PART // PARTS: len(todo) * (PART + 1) // PARTS]; last = None
    for k, n in todo:
        p = f"{W}/f/{k}_{n:04d}.png"
        if os.path.exists(p): continue
        v = shots[k]; w, h = v["wh"]
        if k != last:
            r.resolution_x, r.resolution_y = int(w * RS) // 2 * 2, int(h * RS) // 2 * 2
            for d in DOTS: d.inputs["Scale"].default_value = (w / 17, h / 17, 1)
            root = lambda o: getattr(o, "r", o)
            for o in list(sc.objects):
                if o.parent is None: show(o, False)
            for o in v["use"]: show(root(o), True)
            last = k; VER[0] += 1
        o = v["f"](n / FP); tg, ps = o[0], o[1]; look(tg, ps)
        if len(o) > 2: cam.rotation_euler.rotate_axis("Z", o[2])
        if "PROF" in os.environ: import time; print(k, n, time.time())
        r.filepath = p
        if "ONLY" in os.environ and k not in os.environ["ONLY"].split(","): continue      # 一部の場面だけ描く
        bpy.ops.render.render(write_still=True)
