"""漫画風の描画：太い輪郭線・ベタ塗り・網点・集中線・コマ割り。kit.py の部品をそのまま使える。
シーン側: from manga import * → 物を置く → update(t) がコマ（panel）のリストを返す → run(update)
使い方: python3 scene.py 作業フォルダ 開始 終了 刻み [幅] [--skip] [--compose]（--compose は3Dを描き直さず背景とコマだけ作り直す）
光は使わない。陰は面の向きだけで決めるので速い（1枚約2秒）。"""
from kit import *
import numpy as np
from PIL import Image, ImageDraw
FLAT = set()                                   # 陰を付けない素材名
def flat(col): m = mat(col, .9, 0, 0, .013); FLAT.add(m.name); return m
_res = []                                      # 網点の大きさ合わせ用（コマの画素数）
def _toon(m, line=False):
    b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    c = tuple(b.inputs["Base Color"].default_value)[:3] if b else (0, 0, 0)
    fl = m.name in FLAT or m in (EYE, WHITE, PINK) or (b and b.inputs["Emission Strength"].default_value > 0)
    gloss = b and b.inputs["Coat Weight"].default_value > .2
    nt = m.node_tree; nt.nodes.clear(); N = nt.nodes.new; L = nt.links.new
    out = N("ShaderNodeOutputMaterial"); em = N("ShaderNodeEmission"); em.inputs[0].default_value = (*c, 1)
    if line:
        em.inputs[0].default_value = (.006, .004, .01, 1)
        g, tr, mx = N("ShaderNodeNewGeometry"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeMixShader")
        L(g.outputs["Backfacing"], mx.inputs[0]); L(em.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0]); return
    L(em.outputs[0], out.inputs[0])
    if fl: return
    def ma(op, a, b_=None, c_=None):
        n = N("ShaderNodeMath"); n.operation = op
        for i, v in enumerate((a, b_, c_)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    def dot(vec):
        n = N("ShaderNodeVectorMath"); n.operation = "DOT_PRODUCT"; g = N("ShaderNodeNewGeometry"); L(g.outputs["Normal"], n.inputs[0])
        n.inputs[1].default_value = Vector(vec).normalized(); return n.outputs["Value"]
    w = N("ShaderNodeSeparateXYZ"); L(N("ShaderNodeTexCoord").outputs["Window"], w.inputs[0])
    vx, vy = N("ShaderNodeValue"), N("ShaderNodeValue"); _res.append((vx.outputs[0], vy.outputs[0]))
    x, y = ma("MULTIPLY", w.outputs[0], vx.outputs[0]), ma("MULTIPLY", w.outputs[1], vy.outputs[0])
    u, v = ma("SUBTRACT", ma("FRACT", ma("ADD", x, y)), .5), ma("SUBTRACT", ma("FRACT", ma("ADD", ma("SUBTRACT", x, y), 1000)), .5)
    r = ma("SQRT", ma("ADD", ma("MULTIPLY", u, u), ma("MULTIPLY", v, v)))
    rad = ma("MULTIPLY", ma("SUBTRACT", .34, dot((-.5, -.62, .6))), 1.15)          # 陰に向かって点が大きくなり、最後はベタ
    k = ma("LESS_THAN", r, rad)
    mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; ca, cb, cc = [s for s in mx.inputs if s.type == "RGBA"][0], [s for s in mx.inputs if s.type == "RGBA"][1], [s for s in mx.outputs if s.type == "RGBA"][0]
    L(k, mx.inputs[0]); ca.default_value = (*c, 1); cb.default_value = (c[0] * .5, c[1] * .42, c[2] * .62, 1); last = cc
    if gloss:
        m2 = N("ShaderNodeMix"); m2.data_type = "RGBA"; i2 = [s for s in m2.inputs if s.type == "RGBA"]
        L(ma("GREATER_THAN", dot((-.5, -.75, .75)), .975), m2.inputs[0]); L(last, i2[0]); i2[1].default_value = (1, 1, 1, 1); last = [s for s in m2.outputs if s.type == "RGBA"][0]
    L(last, em.inputs[0])

NOLINE = set()
def noline(o): NOLINE.add(o.name); return o
def solid(s, size, loc, m, parent=None, depth=.12):
    """輪郭線の付く、ぶ厚い立体文字"""
    o = text(s, size, (0, 0, 0), m); o.data.extrude = depth; o.data.bevel_depth = .015; o.data.offset = .012
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    q = bpy.data.objects.new("s", me); sc.collection.objects.link(q); q.location = loc; q.rotation_euler = (math.pi / 2, 0, 0); q.parent = parent
    if not me.materials: me.materials.append(m)
    bpy.data.objects.remove(o); return q
def blob(r, loc, parent=None): return noline(cyl(r, .012, loc, flat("3B2F4A"), parent, 0, v=28))
SKIN = mat("FFD9B3", .5)
class Person:
    """2頭身の人。原点は足もと、-y向き"""
    def __init__(s, col, hair="3A2A2A", bun=False, k=1.):
        s.o = empty(); s.o.scale = (k,) * 3; s.b = empty((0, 0, 0), s.o); h = mat(hair, .6)
        ball(.42, (0, 0, .6), mat(col, .5), s.b, (1, .8, 1.15)); ball(.56, (0, 0, 1.5), SKIN, s.b, seg=32)
        ball(.6, (0, .1, 1.63), h, s.b, (1, .95, .9), 32)
        if bun: ball(.17, (0, .05, 2.28), h, s.b, (.8, 1.5, .8))
        s.f = Face(s.b, 0, -.53, 1.44, 1.3); s.f.set(0)
        s.arm = [ball(.13, (q * .47, -.12, .78), SKIN, s.b, (1, 1, 1.5)) for q in (-1, 1)]
        s.ft = [ball(.16, (q * .2, -.06, .1), mat("2A2A48", .5), s.o, (1, 1.4, .7)) for q in (-1, 1)]
        s.sh = blob(.5, (0, 0, .008), s.o)
    def pose(s, t, loc, walk=0, jump=0, sad=False, ph=0, up=0, rz=0):
        s.o.location = loc; s.b.location.z = jump + abs(math.sin(t * 11 + ph)) * .12 * walk; s.b.rotation_euler = (0, .07 * math.sin(t * 11 + ph) * walk, 0); s.o.rotation_euler.z = rz
        for i, f in enumerate(s.ft): f.location.z = .1 + jump * .9 + .16 * max(0, math.sin(t * 11 + ph + i * math.pi)) * walk
        for a in s.arm: a.location.z = .78 + .75 * up; a.location.y = -.12 - .1 * up
        s.f.set(t, sad, ph)
def drop(parent, loc, k=1.): return ball(.09 * k, loc, mat("5CC8FF", .3, coat=.5), parent, (.8, .6, 1.35), 14)   # 汗

def mangaify(th=.042):
    ln = bpy.data.materials.new("LINE"); ln.use_nodes = True
    for o in list(bpy.data.objects):
        if o.type != "MESH": continue
        bpy.context.view_layer.update(); big = max(o.dimensions)
        if any(d.type == "BEVEL" for d in o.modifiers): w = o.modifiers.new("w", "WEIGHTED_NORMAL"); w.keep_sharp = True
        if o.name in NOLINE or big < .13 or o.data.materials[0] in (EYE, WHITE, PINK): continue
        while len(o.data.materials) > 1: o.data.materials.pop()
        o.data.materials.append(ln); d = o.modifiers.new("l", "SOLIDIFY")
        d.thickness = min(th, big * .09) / max(1e-3, sum(o.scale) / 3); d.offset = 1; d.use_flip_normals = True; d.material_offset = 1; d.use_rim = False; d.use_even_offset = False
    for m in list(bpy.data.materials):
        if m.node_tree: _toon(m, m is ln)

# ---------- コマと背景 ----------
PX, PY = 1080, 1920
def panel(id, poly, tg, ps, bg=("flat", "FFFFFF"), off=(0, 0)): return dict(id=id, poly=poly, tg=tg, ps=ps, bg=bg, off=off)
def quad(y0, y1, a=0, b=0, x0=26, x1=1054): return [(x0, y0 + a), (x1, y0 - a), (x1, y1 - b), (x0, y1 + b)]    # a,b=上下の辺の傾き
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
_g = {}
def _dots(w, h, top, bot, up):
    if (w, h, top, bot, up) not in _g:
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); p = 26; u, v = (xx + yy) / p % 1 - .5, (xx - yy) / p % 1 - .5
        k = yy / h; k = 1 - k if up else k; a = np.clip((k * .72 - np.sqrt(u * u + v * v)) * 12 + .5, 0, 1)[..., None]
        _g[(w, h, top, bot, up)] = Image.fromarray((np.array(rgb(top)) * (1 - a) + np.array(rgb(bot)) * a).astype(np.uint8))
    return _g[(w, h, top, bot, up)].copy()
def draw_bg(bg, w, h, f):
    kind = bg[0]; rr = random.Random(f // 2)
    if kind == "flat": return Image.new("RGB", (w, h), rgb(bg[1]))
    if kind == "dots": return _dots(w, h, bg[1], bg[2], len(bg) > 3 and bg[3])
    if kind == "sky":                                                    # 上=網点の空、下=床
        im = _dots(w, h, bg[1], bg[2], True); ImageDraw.Draw(im).rectangle((0, h * bg[4], w, h), fill=rgb(bg[3]), outline=(20, 14, 24), width=7); return im
    im = _dots(w, h, bg[1], bg[2], False) if kind in ("focus", "speed") else None; d = ImageDraw.Draw(im); ink = rgb(bg[3])
    if kind == "focus":                                                  # 集中線（中心は割合で指定）
        cx, cy = bg[4] * w, bg[5] * h; R = math.hypot(w, h)
        for i in range(84):
            a = (i + rr.random() * .8) / 84 * 2 * math.pi; r0 = min(w, h) * (.46 + .22 * rr.random()); e = .004 + .017 * rr.random()
            d.polygon([(cx + r0 * math.cos(a), cy + r0 * math.sin(a))] + [(cx + R * math.cos(a + q * e), cy + R * math.sin(a + q * e)) for q in (-1, 1)], fill=ink)
    else:                                                                # 流線（横）
        for i in range(46):
            y = rr.random() * h; x = rr.random() * w * .9 - .2 * w; l = w * (.25 + .6 * rr.random()); q = 1.5 + 5 * rr.random()
            d.polygon([(x, y), (x + l, y - q), (x + l * 1.04, y), (x + l, y + q)], fill=ink)
    return im
def run(update):
    mangaify(); K = RX / PX; r = sc.render; r.engine = "CYCLES"; r.film_transparent = True; r.use_persistent_data = True; r.threads_mode = "FIXED"; r.threads = int(os.environ.get("TH", "4"))
    c = sc.cycles; c.samples = 8; c.use_denoising = False; c.max_bounces = 0; c.transparent_max_bounces = 12; c.use_adaptive_sampling = False; c.pixel_filter_type = "BLACKMAN_HARRIS"
    sc.view_settings.view_transform = "Standard"; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.image_settings.compression = 5
    json.dump({}, open(f"{W}/anchors.json", "w")); os.makedirs(f"{W}/p", exist_ok=True)
    for f in range(A, min(B, T["frames"]), STEP):
        out = f"{W}/f/{f:04d}.png"
        if os.path.exists(out) and "--skip" in sys.argv: continue
        page = Image.new("RGB", (PX, PY), (255, 255, 255))
        for q in update(f / FPS):
            xs, ys = [p[0] for p in q["poly"]], [p[1] for p in q["poly"]]; x0, y0 = int(min(xs)), int(min(ys)); w, h = int(max(xs)) - x0, int(max(ys)) - y0
            pp = f"{W}/p/{f:04d}_{q['id']}.png"
            if "--compose" not in sys.argv:
                look(q["tg"], q["ps"]); r.resolution_x, r.resolution_y = max(8, round(w * K)), max(8, round(h * K))
                for vx, vy in _res: vx.default_value, vy.default_value = w / 22, h / 22
                r.filepath = pp; bpy.ops.render.render(write_still=True)
            im = Image.open(pp).convert("RGBA").resize((w, h), Image.LANCZOS); bg = draw_bg(q["bg"], w, h, f); bg.paste(im, (0, 0), im)
            ox, oy = q["off"]; loc = [(2 * (x - x0), 2 * (y - y0)) for x, y in q["poly"]]
            mk = Image.new("L", (2 * w, 2 * h), 0); ImageDraw.Draw(mk).polygon(loc, fill=255); bd = Image.new("L", (2 * w, 2 * h), 0)
            ImageDraw.Draw(bd).line(loc + loc[:2], fill=255, width=26, joint="curve")
            mk, bd = mk.resize((w, h), Image.LANCZOS), bd.resize((w, h), Image.LANCZOS); bg.paste((20, 14, 24), (0, 0), bd); page.paste(bg, (int(x0 + ox), int(y0 + oy)), mk)
        page.save(out, compress_level=2)
