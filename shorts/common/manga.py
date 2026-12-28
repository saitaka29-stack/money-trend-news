"""漫画風3Dの部品。kit.py の素材を「ベタ塗り＋網点の影＋太い輪郭線」に置き換える。
シーン側の使い方: python3 scene.py 作業フォルダ 開始 終了 刻み [倍率] [--skip]
コマ割りは各フォルダの pages.py（コマごとに背景透過で描き、manga_overlay.py で紙面に並べる）。"""
import os, sys
_a = list(sys.argv); SCALE = float(_a[5]) if len(_a) > 5 and _a[5][0] != "-" else 1.0
sys.argv = _a[:5] + ["648"] + _a[6:]
import kit
from kit import *

LIGHT = Vector((-.45, -.75, .75)).normalized()
_g = bpy.data.node_groups.new("res", "ShaderNodeTree")
_g.interface.new_socket("w", in_out="OUTPUT", socket_type="NodeSocketFloat"); _g.interface.new_socket("h", in_out="OUTPUT", socket_type="NodeSocketFloat")
_o = _g.nodes.new("NodeGroupOutput"); RESN = [_g.nodes.new("ShaderNodeValue") for _ in range(2)]
for i in (0, 1): _g.links.new(RESN[i].outputs[0], _o.inputs[i])

def _new(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; n.clear()
    return m, n, m.node_tree.links
def _math(n, l, op, a, b=None):
    x = n.new("ShaderNodeMath"); x.operation = op
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): x.inputs[i].default_value = v
        else: l.new(v, x.inputs[i])
    return x.outputs[0]
_t = {}
def toon(col, shade=None, dots=True, flat=False, cell=13):
    """col=地の色, shade=影の色。影の手前側は網点、奥は影の色のベタ"""
    k = (col, shade, dots, flat, cell)
    if k in _t: return _t[k]
    m, n, l = _new("toon" + col); out = n.new("ShaderNodeOutputMaterial"); e = n.new("ShaderNodeEmission"); l.new(e.outputs[0], out.inputs[0])
    base = srgb(col); e.inputs[0].default_value = base
    if not flat:
        c = [int(col[i:i+2], 16) for i in (0, 2, 4)]
        sh = srgb(shade) if shade else srgb("%02X%02X%02X" % tuple(int(v * .58) for v in c))
        geo = n.new("ShaderNodeNewGeometry"); dot = n.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = LIGHT
        l.new(geo.outputs["Normal"], dot.inputs[0]); d = dot.outputs["Value"]
        tc = n.new("ShaderNodeTexCoord"); sp = n.new("ShaderNodeSeparateXYZ"); l.new(tc.outputs["Window"], sp.inputs[0])
        g = n.new("ShaderNodeGroup"); g.node_tree = _g
        px = _math(n, l, "MULTIPLY", sp.outputs[0], g.outputs[0]); py = _math(n, l, "MULTIPLY", sp.outputs[1], g.outputs[1]); w = 2 * math.pi / cell / 1.414
        u = _math(n, l, "COSINE", _math(n, l, "MULTIPLY", _math(n, l, "ADD", px, py), w)); v = _math(n, l, "COSINE", _math(n, l, "MULTIPLY", _math(n, l, "SUBTRACT", px, py), w))
        scr = _math(n, l, "ADD", u, v)                                # -2..2
        # 影に近づくほど点が大きくなる: scr > (d-lo)*k で影色
        a = _math(n, l, "GREATER_THAN", scr, _math(n, l, "ADD", _math(n, l, "MULTIPLY", d, 5.2), .35)) if dots else 0
        b = _math(n, l, "LESS_THAN", d, -.30 if dots else .05)
        f = _math(n, l, "MAXIMUM", a, b); mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"
        l.new(f, mx.inputs[0]); mx.inputs[6].default_value = base; mx.inputs[7].default_value = sh; l.new(mx.outputs[2], e.inputs[0])
    _t[k] = m; return m
INKC = "14101A"
def _ink():
    m, n, l = _new("ink"); out = n.new("ShaderNodeOutputMaterial"); e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = srgb(INKC)
    tr = n.new("ShaderNodeBsdfTransparent"); geo = n.new("ShaderNodeNewGeometry"); mx = n.new("ShaderNodeMixShader")
    l.new(geo.outputs["Backfacing"], mx.inputs[0]); l.new(e.outputs[0], mx.inputs[1]); l.new(tr.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], out.inputs[0])
    return m
OUTL = _ink(); INK = toon(INKC, flat=True); WHT = toon("FFFFFF", flat=True)
LW = [.022]                                                             # 輪郭線の太さ（部品を作る前に変える）
def outline(o, w=None):
    w = LW[0] if w is None else w
    if not w: return o
    o.data.materials.append(OUTL); d = o.modifiers.new("ol", "SOLIDIFY"); d.thickness = w; d.offset = 1; d.use_flip_normals = True
    d.material_offset = 1; d.use_rim = False; return o
_fin = kit.fin
def fin(o, m, parent=None, bevel=0): return outline(_fin(o, m, parent, bevel))
kit.fin = fin; kit.EYE, kit.WHITE, kit.PINK = INK, WHT, toon("FF9DB0", flat=True)
def noline(f, *a, **k):
    w = LW[0]; LW[0] = 0; o = f(*a, **k); LW[0] = w; return o
def lathe(pts, loc, m, parent=None, wave=0, n=72, waves=9, zr=None):
    """(半径, 高さ) の列を回転させた形。wave=すそのひだ（下ほど強い）"""
    z0, z1 = zr or (pts[0][1], pts[-1][1]); vs = []
    for r, z in pts:
        k = wave * ((z1 - z) / (z1 - z0)) ** 2
        for i in range(n):
            a = 2 * math.pi * i / n; q = r * (1 + k * math.cos(waves * a)); vs.append((q * math.cos(a), q * math.sin(a), z))
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(pts) - 1) for i in range(n)]
    fs += [tuple(range(n - 1, -1, -1)), tuple((len(pts) - 1) * n + i for i in range(n))]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); o.location = loc
    return fin(o, m, parent)
def limb(r, m, parent=None):
    """2点を結ぶ棒（腕や脚）。put(a, b) で毎フレーム置く"""
    o = cyl(r, 1, (0, 0, 0), m, parent, bevel=0, v=16); return o
def put(o, a, b):
    a, b = Vector(a), Vector(b); d = b - a; o.location = (a + b) / 2; o.rotation_mode = "QUATERNION"
    o.rotation_quaternion = d.to_track_quat("Z", "Y"); o.scale = (1, 1, max(.01, d.length))

class MFace:
    """漫画の表情。-y を向く。set(t, 表情)  表情: smile / go / shock / happy / sad / flat"""
    def __init__(s, parent, x, y, z, k=1, cheeks=True):
        s.g = empty((x, y, z), parent); g = s.g; s.p = {}; s.open = []
        def add(n, o): s.p.setdefault(n, []).append(o); return o
        for q in (-1, 1):
            e = add("eye", noline(ball, .1 * k, (q * .23 * k, 0, 0), INK, g, (.82, .45, 1.25), 24)); s.open.append(e)
            noline(ball, .034 * k, (-.028 * k, -.085 * k, .045 * k), WHT, e, seg=12); noline(ball, .017 * k, (.03 * k, -.09 * k, -.04 * k), WHT, e, seg=10)
            add("wide", ball(.135 * k, (q * .23 * k, 0, .02 * k), WHT, g, (1, .4, 1.15), 24)); add("wide", noline(ball, .035 * k, (q * .23 * k, -.07 * k, .02 * k), INK, g, seg=12))
            add("arc", line([(q * .23 * k + math.cos(math.pi * i / 10) * .1 * k, -.04 * k, -.03 * k + math.sin(math.pi * i / 10) * .1 * k) for i in range(11)], .021 * k, INK, g))
            for n, (a, b) in dict(bgo=(.15, .25), bsad=(.25, .16), bup=(.27, .27)).items():
                add(n, line([(q * .1 * k, -.04 * k, a * k), (q * .33 * k, -.02 * k, b * k)], .02 * k, INK, g))
            if cheeks: add("ck", noline(ball, .065 * k, (q * .41 * k, .02 * k, -.12 * k), kit.PINK, g, (1.25, .3, .7), 16))
        arc = lambda f, w=.085: line([(math.cos(math.pi * i / 12) * w * k, -.05 * k, -.14 * k - f * math.sin(math.pi * i / 12) * .06 * k) for i in range(13)], .019 * k, INK, g)
        add("msm", arc(1)); add("msd", arc(-1)); add("mfl", line([(-.07 * k, -.05 * k, -.16 * k), (.07 * k, -.05 * k, -.16 * k)], .019 * k, INK, g))
        add("mbig", noline(ball, .115 * k, (0, -.02 * k, -.2 * k), INK, g, (1.05, .4, .85), 20)); add("mbig", noline(ball, .06 * k, (0, -.055 * k, -.245 * k), toon("FF5A6E", flat=True), g, (1.1, .4, .6), 16))
        add("mo", noline(ball, .07 * k, (0, -.03 * k, -.21 * k), INK, g, (.85, .4, 1.3), 16))
        s.sets = dict(smile=("eye", "msm", "ck"), go=("eye", "bgo", "mbig", "ck"), shock=("wide", "bup", "mo"), happy=("arc", "mbig", "ck"), sad=("eye", "bsad", "msd", "ck"),
                      flat=("eye", "mfl"), grit=("eye", "bgo", "mfl", "ck"), wow=("eye", "bup", "mbig", "ck"))
    def set(s, t, mood="smile", ph=0):
        on = s.sets[mood]
        for n, os_ in s.p.items():
            for o in os_:
                o.hide_render = n not in on
                for c in o.children: c.hide_render = n not in on
        b = .12 if (t + .5 + ph * .7) % 2.4 < .1 and mood in ("smile", "flat", "sad") else 1
        for e in s.open: e.scale = (.82, .45, 1.25 * b)

def run_pages(shots, pages, anchors=None):
    """shots: 名前 -> 関数(t)。カメラとポーズを決める。pages(t): その時刻のコマの一覧"""
    r = sc.render; r.engine = "CYCLES"; r.film_transparent = True; r.use_persistent_data = True; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.image_settings.compression = 30
    c = sc.cycles; c.samples = 6; c.max_bounces = 0; c.transparent_max_bounces = 16; c.use_denoising = False; c.use_adaptive_sampling = False; c.seed = 1; c.filter_width = 1.2
    c.use_light_tree = False; sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; r.resolution_percentage = 100
    out = {}
    def setup(t, p):
        x0, y0, x1, y1 = p["box"]; r.resolution_x, r.resolution_y = max(8, round((x1 - x0) * SCALE)), max(8, round((y1 - y0) * SCALE))
        cd.sensor_fit = "HORIZONTAL" if x1 - x0 < y1 - y0 else "VERTICAL"; cd.sensor_width = cd.sensor_height = 24
        RESN[0].outputs[0].default_value = r.resolution_x / SCALE; RESN[1].outputs[0].default_value = r.resolution_y / SCALE
        for o in HIDEALL: o.location = HIDE
        shots[p["shot"]](t); bpy.context.view_layer.update()
    for f in range(T["frames"]):                                          # ラベルを重ねるための紙面上の位置
        for p in pages(f / FPS):
            an = (anchors or {}).get(p["shot"])
            if not an: continue
            setup(f / FPS, p); x0, y0, x1, y1 = p["box"]
            for k, q in an.items():
                v = world_to_camera_view(sc, cam, Vector(q() if callable(q) else q)); out.setdefault(k, {})[f] = (round(x0 + v.x * (x1 - x0)), round(y0 + (1 - v.y) * (y1 - y0)))
    if A == 0: json.dump(out, open(f"{W}/anchors.json", "w"))
    for f in range(A, min(B, T["frames"]), STEP):
        for i, p in enumerate(pages(f / FPS)):
            q = f"{W}/f/{f:04d}_{i}.png"
            if os.path.exists(q) and "--skip" in sys.argv: continue
            setup(f / FPS, p); r.filepath = q; bpy.ops.render.render(write_still=True)
HIDEALL = []
