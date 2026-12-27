"""漫画風の3D：白黒＋差し色1色。太い輪郭線（裏返した外殻）と、画面に張りつく網点の影。
kit.py の形・動きの部品をそのまま使い、素材と書き出しだけ差し替える。
コマ割りは各動画の panels.py に書く（3Dと2Dの両方から読む）。背景は透明で書き出し、2D側で重ねる。
使い方: python3 scene.py 作業フォルダ 開始 終了 刻み 幅 [--skip]"""
import kit
from kit import *

INK, YEL = "15120F", os.environ.get("ACCENT", "FFC91F")     # 差し色は panels.py で決める
_t = {}
def _tree(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree; n.nodes.clear()
    o = n.nodes.new("ShaderNodeOutputMaterial"); return m, n, o
# 網点の大きさは画面の画素数で決めるので、コマごとに幅と高さを入れ直す
_dims = []
def toon(col, shade=1., line=True):
    """col=地の色。影は黒い網点で表す（shade=0で影なし）"""
    k = (col, shade)
    if k in _t: return _t[k]
    m, n, o = _tree(col); L, N = n.links.new, n.nodes.new
    e = N("ShaderNodeEmission"); L(e.outputs[0], o.inputs[0])
    if not shade: e.inputs[0].default_value = srgb(col); _t[k] = m; return m
    def math_(op, a, b=None):
        q = N("ShaderNodeMath"); q.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): q.inputs[i].default_value = v
            else: L(v, q.inputs[i])
        return q.outputs[0]
    g = N("ShaderNodeNewGeometry"); d = N("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"
    L(g.outputs["Normal"], d.inputs[0]); d.inputs[1].default_value = Vector((-.5, -.55, .67)).normalized()
    s = N("ShaderNodeSeparateXYZ"); L(N("ShaderNodeTexCoord").outputs["Window"], s.inputs[0])
    vw, vh = N("ShaderNodeValue"), N("ShaderNodeValue"); _dims.append((vw, vh))
    x, y = math_("MULTIPLY", s.outputs[0], vw.outputs[0]), math_("MULTIPLY", s.outputs[1], vh.outputs[0])
    cell = lambda v: math_("SUBTRACT", math_("FRACT", v), .5)
    u, v = cell(math_("ADD", math_("ADD", x, y), 500)), cell(math_("ADD", math_("SUBTRACT", x, y), 500))
    r = math_("SQRT", math_("ADD", math_("MULTIPLY", u, u), math_("MULTIPLY", v, v)))
    size = math_("MINIMUM", math_("MULTIPLY", math_("SUBTRACT", .32, d.outputs["Value"]), .75 * shade), .44)
    mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; L(math_("LESS_THAN", r, size), mx.inputs[0])
    mx.inputs[6].default_value = srgb(col); mx.inputs[7].default_value = srgb(INK); L(mx.outputs[2], e.inputs[0])
    _t[k] = m; return m
def _line():
    m, n, o = _tree("line"); L, N = n.links.new, n.nodes.new
    e = N("ShaderNodeEmission"); e.inputs[0].default_value = srgb(INK); x = N("ShaderNodeMixShader")
    L(N("ShaderNodeNewGeometry").outputs["Backfacing"], x.inputs[0]); L(e.outputs[0], x.inputs[1]); L(N("ShaderNodeBsdfTransparent").outputs[0], x.inputs[2]); L(x.outputs[0], o.inputs[0]); return m
LINE = _line(); FLAT = toon(INK, 0); PAPER = toon("FFFFFF", 0); WHT = toon("FFFFFF"); GOLD = toon(YEL); GRAY = toon("C9C9CC"); DARK = toon("4A4A50")
THICK = [.05]
_fin = kit.fin
def fin(o, m, parent=None, bevel=0):
    _fin(o, m, parent, bevel)
    if m not in (FLAT, PAPER):
        o.data.materials.append(LINE); s = o.modifiers.new("l", "SOLIDIFY")
        s.thickness = THICK[0]; s.offset = 1; s.use_flip_normals = True; s.material_offset = 1; s.use_rim = False; s.use_even_offset = True
    return o
kit.fin = fin
def box(size, loc, m, parent=None, bevel=0):
    """角のある箱。面ごとに平らに塗る（角を丸めると網点が縁でギザギザになる）"""
    o = kit.box(size, loc, m, parent, .012); o.data.shade_flat(); return o

class MFace:
    """漫画の顔。mood: norm / wow / happy / sly / sad"""
    def __init__(s, p, x, y, z, k=1, gap=.3, mouth=True):
        s.g = {n: empty((x, y, z), p) for n in ("norm", "wow", "happy", "sly", "sad")}; s.eyes = []
        for q in (-1, 1):
            c = (q * gap * k, 0, 0)
            e = ball(.13 * k, c, FLAT, s.g["norm"], (.8, .35, 1.3)); s.eyes.append(e); ball(.05 * k, (-.035 * k, -.13 * k, .05 * k), PAPER, e, seg=12)
            w = ball(.2 * k, c, PAPER, s.g["wow"], (.95, .3, 1.15)); r = ball(.235 * k, (c[0], .03, 0), FLAT, s.g["wow"], (.95, .2, 1.15)); ball(.07 * k, (c[0], -.07 * k, 0), FLAT, s.g["wow"], (1, .3, 1.1), seg=14)
            line([(c[0] + math.cos(math.pi * i / 10) * .15 * k, -.02, math.sin(math.pi * i / 10) * .14 * k - .05 * k) for i in range(11)], .035 * k, FLAT, s.g["happy"])
            e = ball(.13 * k, c, FLAT, s.g["sly"], (1, .35, .75)); ball(.045 * k, (-.04 * k, -.13 * k, .02 * k), PAPER, e, seg=12)
            line([(c[0] - .19 * k, -.05, (.19 + q * .07) * k), (c[0] + .19 * k, -.05, (.19 - q * .07) * k)], .035 * k, FLAT, s.g["sly"])
            e = ball(.12 * k, c, FLAT, s.g["sad"], (.8, .35, 1.1)); ball(.045 * k, (-.03 * k, -.12 * k, .04 * k), PAPER, e, seg=12)
            line([(c[0] - q * .16 * k, -.05, .3 * k), (c[0] + q * .16 * k, -.05, .19 * k)], .03 * k, FLAT, s.g["sad"])
        if mouth:
            line([(math.cos(math.pi * i / 12) * .13 * k, -.02, -.3 * k + math.sin(math.pi * i / 12) * .08 * k) for i in range(13)], .03 * k, FLAT, s.g["sad"])
            arc = lambda w, h, z: [(math.cos(math.pi * i / 12) * w * k, -.02, z * k - math.sin(math.pi * i / 12) * h * k) for i in range(13)]
            line(arc(.13, .08, -.2), .03 * k, FLAT, s.g["norm"]); line(arc(.18, .07, -.2), .03 * k, FLAT, s.g["sly"])
            ball(.15 * k, (0, 0, -.36 * k), FLAT, s.g["wow"], (.8, .3, 1.15)); ball(.2 * k, (0, 0, -.27 * k), FLAT, s.g["happy"], (1, .3, .8))
    def set(s, t, mood="norm", ph=0):
        for n, g in s.g.items(): g.scale = (1,) * 3 if n == mood else (0.0001,) * 3
        b = .1 if (t + ph) % 2.3 < .1 else 1
        for e in s.eyes: e.scale = (.8, .35, 1.3 * b)

def run(update, panels_at, points):
    """panels_at(t) が返すコマを1枚ずつ、そのコマの大きさで描く。points は字幕を合わせる位置"""
    r = sc.render; r.engine = "CYCLES"; r.film_transparent = True; r.use_persistent_data = True
    r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.image_settings.compression = 20
    c = sc.cycles; c.samples = 10; c.max_bounces = 0; c.transparent_max_bounces = 24; c.use_denoising = False; c.use_adaptive_sampling = False; c.seed = 1
    sc.view_settings.view_transform = "Standard"; bg.inputs[1].default_value = 0
    k = RX / 1080; out = {n: [] for n in points}
    def aim(p, t):
        x0, y0, x1, y1 = p["box"]; r.resolution_x = max(8, round((x1 - x0) * k)); r.resolution_y = max(8, round((y1 - y0) * k)); look(*p["cam"](t))
    for f in range(T["frames"]):
        t = f / FPS; ps = [p for p in panels_at(t) if p.get("cam")]; update(t)
        for n, (pid, q) in points.items():
            p = next((p for p in ps if p["id"] == pid), None); v = None
            if p:
                aim(p, t); bpy.context.view_layer.update(); w = world_to_camera_view(sc, cam, Vector(q(t) if callable(q) else q)); x0, y0, x1, y1 = p["box"]
                v = (round(x0 + w.x * (x1 - x0)), round(y0 + (1 - w.y) * (y1 - y0)))
            out[n].append(v)
    json.dump(out, open(f"{W}/anchors.json", "w"))
    for f in range(A, min(B, T["frames"]), STEP):
        t = f / FPS; update(t)
        for p in panels_at(t):
            path = f"{W}/f/{f:04d}_{p['id']}.png"
            if not p.get("cam") or (os.path.exists(path) and "--skip" in sys.argv): continue
            aim(p, t); pitch = 24 * k     # 斜め45度の網。24=網目の対角の画素数
            for a, b in _dims: a.outputs[0].default_value = r.resolution_x / pitch; b.outputs[0].default_value = r.resolution_y / pitch
            r.filepath = path; bpy.ops.render.render(write_still=True)
