"""漫画風3Dの部品：網点つきセル塗り＋太い輪郭線。コマごとに背景透明のPNGを書き出す（背景・コマ枠・文字は page.py が2Dで描く）。
光源は使わず、面の向きだけで明暗を決めるので、ノイズがなく1枚1秒ほどで描ける。
シーン側の使い方: python3 scene.py 作業フォルダ 開始 終了 刻み [縮小率%] [--skip] [--only コマ名]"""
import kit, bpy, json, math, os, sys, time
from mathutils import Vector
from kit import empty, ease, back, hop, cl, mix, keyed, cam, cd, sc, S, D, END, T, W, HIDE as _H
HIDE = (0, 0, -900); cd.clip_end = 200
A, B, STEP, PCT = kit.A, kit.B, kit.STEP, (kit.RX if len(sys.argv) > 5 else 100)
INK = .026

# ---------- 塗り ----------
_res = []          # 画面座標を「網点の数」に直す値（コマの大きさごとに変える）
_m = {}
def _group():
    g = bpy.data.node_groups.new("tone", "ShaderNodeTree"); N, L = g.nodes.new, g.links.new
    g.interface.new_socket("v", in_out="OUTPUT", socket_type="NodeSocketFloat")
    tc = N("ShaderNodeTexCoord"); sp = N("ShaderNodeSeparateXYZ"); L(tc.outputs["Window"], sp.inputs[0])
    def M(op, a, b=None):
        n = N("ShaderNodeMath"); n.operation = op
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): n.inputs[i].default_value = v
            else: L(v, n.inputs[i])
        return n.outputs[0]
    vx, vy = N("ShaderNodeValue"), N("ShaderNodeValue"); _res.extend((vx, vy))
    x, y = M("MULTIPLY", sp.outputs[0], vx.outputs[0]), M("MULTIPLY", sp.outputs[1], vy.outputs[0])
    d = M("MULTIPLY", M("COSINE", M("ADD", x, y)), M("COSINE", M("SUBTRACT", x, y)))
    ge = N("ShaderNodeNewGeometry"); dt = N("ShaderNodeVectorMath"); dt.operation = "DOT_PRODUCT"
    L(ge.outputs["Normal"], dt.inputs[0]); dt.inputs[1].default_value = Vector((-.5, -.55, .68)).normalized()
    out = N("NodeGroupOutput"); L(M("ADD", dt.outputs["Value"], M("MULTIPLY", d, .2)), out.inputs[0])
    return g
TONE = _group()
def mat(col, gloss=0, flat=False, dark=.6):
    k = (col, gloss, flat, dark)
    if k in _m: return _m[k]
    m = bpy.data.materials.new(col); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); N, L = n.nodes.new, n.links.new
    out, em = N("ShaderNodeOutputMaterial"), N("ShaderNodeEmission"); c = kit.srgb(col); L(em.outputs[0], out.inputs[0])
    if flat: em.inputs[0].default_value = c
    else:
        g = N("ShaderNodeGroup"); g.node_tree = TONE; st = N("ShaderNodeMath"); st.operation = "GREATER_THAN"; st.inputs[1].default_value = .12
        L(g.outputs[0], st.inputs[0]); mx = N("ShaderNodeMix"); mx.data_type = "RGBA"; L(st.outputs[0], mx.inputs["Factor"])
        i = [s for s in mx.inputs if s.type == "RGBA"]; i[0].default_value = (c[0] * dark, c[1] * dark * .86, min(1, c[2] * dark + .03), 1); i[1].default_value = c
        o = [s for s in mx.outputs if s.type == "RGBA"][0]
        if gloss:
            ge = N("ShaderNodeNewGeometry"); dt = N("ShaderNodeVectorMath"); dt.operation = "DOT_PRODUCT"; L(ge.outputs["Normal"], dt.inputs[0])
            dt.inputs[1].default_value = Vector((-.42, -.72, .55)).normalized(); s2 = N("ShaderNodeMath"); s2.operation = "GREATER_THAN"; s2.inputs[1].default_value = 1 - gloss
            L(dt.outputs["Value"], s2.inputs[0]); m2 = N("ShaderNodeMix"); m2.data_type = "RGBA"; L(s2.outputs[0], m2.inputs["Factor"])
            j = [s for s in m2.inputs if s.type == "RGBA"]; L(o, j[0]); j[1].default_value = (1, 1, 1, 1); o = [s for s in m2.outputs if s.type == "RGBA"][0]
        L(o, em.inputs[0])
    _m[k] = m; return m
def _hull():
    m = bpy.data.materials.new("ink"); m.use_nodes = True; n = m.node_tree; n.nodes.clear(); N, L = n.nodes.new, n.links.new
    out, em, g, tr, mx = (N(x) for x in ("ShaderNodeOutputMaterial", "ShaderNodeEmission", "ShaderNodeNewGeometry", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader"))
    em.inputs[0].default_value = kit.srgb("17121C"); L(g.outputs["Backfacing"], mx.inputs[0]); L(em.outputs[0], mx.inputs[1]); L(tr.outputs[0], mx.inputs[2]); L(mx.outputs[0], out.inputs[0])
    return m
HULL = _hull()
def fin(o, m, parent=None, bevel=0, ink=None):
    o.data.materials.append(m); ink = INK if ink is None else ink
    if bevel:
        d = o.modifiers.new("b", "BEVEL"); d.width = bevel; d.segments = 3; d.limit_method = "ANGLE"
        o.modifiers.new("w", "WEIGHTED_NORMAL").keep_sharp = False
    o.data.shade_smooth(); o.parent = parent
    if ink:
        o.data.materials.append(HULL); s = o.modifiers.new("i", "SOLIDIFY"); s.thickness = -ink; s.offset = -1; s.use_flip_normals = True; s.use_rim = False; s.material_offset = 1
    return o
kit.mat, kit.fin = mat, fin
box, cyl, ball, prism = kit.box, kit.cyl, kit.ball, kit.prism
BLK, WHT, PNK = mat("17121C", flat=True), mat("FFFFFF", flat=True), mat("FF8FA0", flat=True)
MOU, TON = mat("8E1B2E", flat=True), mat("FF7A8A", flat=True)

def lathe(prof, m, parent=None, loc=(0, 0, 0), n=80, ink=None):
    vs = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in prof for i in range(n)]
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); o.location = loc
    return fin(o, m, parent, 0, ink)
def tube(pts, r, m, parent=None, ink=0, res=3):
    """線。ink>0 で輪郭線つき（メッシュ化）"""
    o = kit.line(pts, r, m, parent); o.data.bevel_resolution = res; o.data.materials.clear()
    if not ink: o.data.materials.append(m); return o
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    me.materials.clear(); o = bpy.data.objects.new("t", me); sc.collection.objects.link(o)
    return fin(o, m, parent, 0, ink)
def ell(rx, rz, n=28, a0=0, a1=2 * math.pi): return [(rx * math.cos(a0 + (a1 - a0) * i / n), rz * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + (a1 - a0 < 6.2))]
def flat(pts, x, y, z, m, parent, ink=0, dep=.06): return fin_prism(pts, dep, (x, y, z), m, parent, ink)
def fin_prism(pts, dep, loc, m, parent, ink):
    n = len(pts); vs = [(x, -dep / 2, z) for x, z in pts] + [(x, dep / 2, z) for x, z in pts]
    a = sum(pts[i][0] * pts[(i + 1) % n][1] - pts[(i + 1) % n][0] * pts[i][1] for i in range(n))
    if a < 0: vs = vs[:n][::-1] + vs[n:][::-1]
    fs = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)]
    me = bpy.data.meshes.new("p"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("p", me); sc.collection.objects.link(o); o.location = loc
    return fin(o, m, parent, 0, ink)

class Face:
    """表情つきの顔（-y 向き）。set(目, 口, 眉)
    目: n ふつう / hap にっこり / sho びっくり / x いたい / smg ドヤ顔   口: smi / opn / big / sad / wav / grt 食いしばり / o"""
    def __init__(s, parent, x, y, z, k=1, brow=False):
        s.r = r = empty((x, y, z), parent); r.scale = (k,) * 3; s.e = {}; s.m = {}; s.k = k; e = .012
        def g(d, n): o = empty((0, 0, 0), r); d[n] = o; return o
        a = g(s.e, "n")
        for q in (-1, 1): flat(ell(.075, .115), q * .21, 0, 0, BLK, a); flat(ell(.03, .038), q * .21 - .022, -.035, .045, WHT, a); flat(ell(.014, .018), q * .21 + .03, -.035, -.045, WHT, a)
        a = g(s.e, "hap")
        for q in (-1, 1): tube([(q * .21 + .1 * math.cos(math.pi * i / 10), -.03, -.04 + .1 * math.sin(math.pi * i / 10)) for i in range(11)], .024, BLK, a)
        a = g(s.e, "sho")
        for q in (-1, 1): flat(ell(.125, .15), q * .21, 0, .02, WHT, a, .022); flat(ell(.028, .034), q * .21, -.035, .02, BLK, a)
        a = g(s.e, "x")
        for q in (-1, 1): tube([(q * .3, -.03, .09), (q * .14, -.03, 0), (q * .3, -.03, -.09)], .024, BLK, a)
        a = g(s.e, "smg")
        for q in (-1, 1): flat(ell(.09, .1, 18, math.pi, 2 * math.pi), q * .21, 0, .03, BLK, a); flat(ell(.026, .03), q * .21 - .02, -.035, -.005, WHT, a); tube([(q * .21 - .11, -.03, .035), (q * .21 + .11, -.03, .035)], .022, BLK, a)
        arc = lambda w, h, f: [(w * math.cos(math.pi * i / 12), -.03, -.16 - f * h * math.sin(math.pi * i / 12)) for i in range(13)]
        tube(arc(.09, .06, 1), .02, BLK, g(s.m, "smi")); tube([(p[0], p[1], p[2] - .06) for p in arc(.09, .06, -1)], .02, BLK, g(s.m, "sad"))
        for n, w, h in (("opn", .12, .15), ("big", .19, .27)):
            a = g(s.m, n); flat(ell(w, h, 18, math.pi, 2 * math.pi), 0, 0, -.13, MOU, a, .02); flat(ell(w * .55, h * .36), 0, -.03, -.13 - h * .62, TON, a)
        tube([(-.16 + .32 * i / 24, -.03, -.2 + .025 * math.sin(i * 1.05)) for i in range(25)], .02, BLK, g(s.m, "wav"))
        a = g(s.m, "grt"); flat([(-.17, -.29), (.17, -.29), (.17, -.13), (-.17, -.13)], 0, 0, 0, WHT, a, .022)
        for u in (-.09, 0, .09): tube([(u, -.04, -.28), (u, -.04, -.14)], .008, BLK, a)
        tube([(-.16, -.04, -.21), (.16, -.04, -.21)], .008, BLK, a)
        a = g(s.m, "o"); flat(ell(.055, .075), 0, 0, -.2, MOU, a, .02)
        for q in (-1, 1): flat(ell(.075, .042), q * .38, .02, -.1, PNK, r)
        s.b = [tube([(-.09, -.03, 0), (.09, -.03, 0)], .022, BLK, r) for _ in (0, 1)] if brow else []
    def set(s, eye="n", mouth="smi", brow=0, t=0):
        if eye == "n" and (t + .5) % 2.4 < .1: eye = "hap"
        for d, k in ((s.e, eye), (s.m, mouth)):
            for n, o in d.items(): o.location = (0, 0, 0) if n == k else HIDE
        for q, o in zip((-1, 1), s.b): o.location = (q * .21, 0, .2 + .03 * abs(brow)); o.rotation_euler = (0, q * brow * .45, 0)

RIGS = []
def rig(o): RIGS.append(o); return o
def look(tg, ps, roll=0, up=0):
    """up: 遠近感を変えずに、絵を上へずらす量（画素）"""
    cd.shift_y = -up / 1080
    cam.location = ps; e = (Vector(tg) - Vector(ps)).to_track_quat("-Z", "Y").to_euler(); e.rotate_axis("Z", roll); cam.rotation_euler = e

def run(pages, poses):
    """pages: board.py のページ一覧 / poses: {コマ名: f(t) → {名前: 位置}（字幕を重ねる場所）}"""
    from bpy_extras.object_utils import world_to_camera_view
    r = sc.render; r.engine = "CYCLES"; r.film_transparent = True; r.use_persistent_data = True; r.resolution_percentage = 100
    c = sc.cycles; c.samples = 8; c.max_bounces = 0; c.transparent_max_bounces = 12; c.use_denoising = False; c.use_adaptive_sampling = False; c.pixel_filter_type = "BLACKMAN_HARRIS"
    sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.image_settings.compression = 15
    only = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else None
    if only:      # 選んだコマで使わない物を消し、輪郭線などを確定させて軽くする
        used = set()
        for pg in pages:
            for p in pg["panels"]:
                if p["name"] in only:
                    for f in range(int(p["at"] * T["fps"]), min(T["frames"], math.ceil(pg["end"] * T["fps"]) + 1)):
                        for o in RIGS: o.location = HIDE
                        poses[p["name"]](f / T["fps"]); used |= {o.name for o in RIGS if o.location.z > -800}
        gone = [x for o in RIGS if o.name not in used for x in [o, *o.children_recursive]]; keep = [o for o in RIGS if o.name in used]
        for x in gone: x.hide_render = x.hide_viewport = True
        for x in gone:
            if x not in RIGS: bpy.data.objects.remove(x)
        dg = bpy.context.evaluated_depsgraph_get()
        for o in list(sc.objects):
            if o.type == "MESH" and o.modifiers and not o.hide_render: me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), depsgraph=dg); o.modifiers.clear(); o.data = me
    if not only:      # 軽く位置だけ計算する
        for o in sc.objects: o.modifiers.clear() if o.type == "MESH" else None
    anc = {}; t0 = time.time(); n = 0
    for render in (False, True):
        for pg in pages:
            for p in pg["panels"]:
                if only and p["name"] not in only: continue
                x0, y0, x1, y1 = p["box"]; r.resolution_x = int((x1 - x0) * PCT / 100); r.resolution_y = int((y1 - y0) * PCT / 100)
                _res[0].outputs[0].default_value = (x1 - x0) / 15 * math.pi; _res[1].outputs[0].default_value = (y1 - y0) / 15 * math.pi
                a, b = int(p["at"] * T["fps"]), min(T["frames"], math.ceil(pg["end"] * T["fps"]) + 1)
                for f in range(a, b):
                    if render and ((f - a) % STEP if STEP < 90 else f != a + (b - a) * 2 // 3): continue
                    if render and not A <= f < B: continue
                    path = f"{W}/f/{p['name']}_{f:04d}.png"
                    if render and "--skip" in sys.argv and os.path.exists(path): continue
                    for o in RIGS: o.location = HIDE; o.rotation_euler = (0, 0, 0); o.scale = (1, 1, 1)
                    pts = poses[p["name"]](f / T["fps"]) or {}; bpy.context.view_layer.update()
                    if not render:
                        for k, q in pts.items():
                            v = world_to_camera_view(sc, cam, Vector(q)); anc.setdefault(f"{p['name']}.{k}", {})[f] = (round(x0 + v.x * (x1 - x0)), round(y1 - v.y * (y1 - y0)))
                    else: r.filepath = path; bpy.ops.render.render(write_still=True); n += 1
        if not render and not only: json.dump(anc, open(f"{W}/anchors.json", "w"))
    print("DONE", n, round(time.time() - t0, 1), "s", flush=True)
