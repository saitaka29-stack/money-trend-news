"""回転寿司ショートの3Dシーン。
使い方: python3 scene.py 作業フォルダ 開始 終了 刻み [幅] [--skip=書き出し済みを飛ばす]   （作業フォルダに timeline.json が必要）
毎フレームの位置を時刻から直接計算する（キーフレームは使わない）。12fpsのコマ撮り風。"""
import bpy, json, math, random, sys
from mathutils import Vector

W, A, B, STEP = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
RX = int(sys.argv[5]) if len(sys.argv) > 5 else 720
T = json.load(open(f"{W}/timeline.json"))
S, END, FPS = T["start"], T["end"], T["fps"]
random.seed(4)
SSS = False   # 表面下散乱。きれいだが数倍重い

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------- 素材 ----------
def srgb(h):
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + .055) / 1.055) ** 2.4 if x > .04045 else x / 12.92 for x in c) + (1,)

def mat(name, col, rough=.45, metal=0, sss=0, emit=0, coat=0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = srgb(col)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    if sss and SSS:
        b.inputs["Subsurface Weight"].default_value = sss
        b.inputs["Subsurface Radius"].default_value = (.12, .05, .03)
    if emit:
        b.inputs["Emission Color"].default_value = srgb(col)
        b.inputs["Emission Strength"].default_value = emit
    return m

def striped(name, c1, c2, scale, width, rough=.25):
    m = mat(name, c1, rough, coat=.5, sss=.15)
    nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    tc = nt.nodes.new("ShaderNodeTexCoord"); w = nt.nodes.new("ShaderNodeTexWave"); r = nt.nodes.new("ShaderNodeValToRGB")
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, 0, .55)
    w.inputs["Scale"].default_value = scale; w.inputs["Distortion"].default_value = 1.6; w.inputs["Detail"].default_value = 1
    r.color_ramp.elements[0].position = 1 - width; r.color_ramp.elements[0].color = srgb(c1)
    r.color_ramp.elements[1].position = 1; r.color_ramp.elements[1].color = srgb(c2)
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], w.inputs[0])
    nt.links.new(w.outputs["Color"], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Base Color"])
    return m

M = dict(
    rice=mat("rice", "FFFBF0", .5, sss=.2), nori=mat("nori", "12241A", .55),
    maguro=striped("maguro", "D3202F", "F5808A", 1.5, .32), salmon=striped("salmon", "FF7A33", "FFD9BC", 1.9, .35),
    egg=mat("egg", "FFC928", .4, sss=.2, coat=.2), tuna=mat("tuna", "F3DDB8", .45, sss=.15, coat=.2),
    corn=mat("corn", "FFC21A", .3), green=mat("green", "5FA83A", .5), ikura=mat("ikura", "FF4A12", .08, sss=.3, coat=1),
    plate=mat("plate", "FFFFFF", .15, coat=1), rim=mat("rim", "1E63C6", .2, coat=1),
    belt=mat("belt", "3A3F4A", .5), steel=mat("steel", "C9CED6", .25, 1),
    wood=mat("wood", "C98A4E", .45, coat=.2), wood2=mat("wood2", "A9683A", .55),
    wall=mat("wall", "1C7C86", .9), slat=mat("slat", "16656E", .8),
    gold=mat("gold", "FFBE1A", .22, .85), cost=mat("cost", "E5383B", .35, coat=.4),
    eye=mat("eye", "14110F", .1, coat=1), white=mat("white", "FFFFFF", .3, emit=.6), cheek=mat("cheek", "FF8FA0", .6),
    lamp=mat("lamp", "FF3B1F", .6, emit=.9), black=mat("black", "1B1B1B", .5))

def fin(o, m, parent=None, bevel=0, sub=0, smooth=True):
    o.data.materials.append(M[m])
    if bevel:
        d = o.modifiers.new("b", "BEVEL"); d.width = bevel; d.segments = 4; d.limit_method = "ANGLE"
    if sub:
        d = o.modifiers.new("s", "SUBSURF"); d.levels = d.render_levels = sub
    if smooth: o.data.shade_smooth()
    if parent: o.parent = parent
    return o

def box(size, loc, m, parent=None, bevel=.03, sub=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object
    o.scale = size; bpy.ops.object.transform_apply(location=False, rotation=False)
    return fin(o, m, parent, bevel, sub)

def cyl(r, h, loc, m, parent=None, bevel=.02, v=48):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=h, location=loc, vertices=v)
    return fin(bpy.context.object, m, parent, bevel)

def ball(r, loc, m, parent=None, scale=(1, 1, 1), seg=20):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.object; o.scale = scale
    return fin(o, m, parent)

def empty(loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new("e", None); sc.collection.objects.link(o); o.location = loc; o.parent = parent
    return o

# ---------- 寿司 ----------
def lathe(profile, m, parent, n=64):
    vs, fs = [], []
    for r, z in profile:
        vs += [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
    for k in range(len(profile) - 1):
        fs += [(k*n+i, k*n+(i+1) % n, (k+1)*n+(i+1) % n, (k+1)*n+i) for i in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new("l", me); sc.collection.objects.link(o)
    return fin(o, m, parent)

def grains(parent, n, fn):
    """米粒：1つのメッシュを共有して軽くする"""
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.047, segments=10, ring_count=6)
    g = bpy.context.object; g.data.materials.append(M["rice"]); g.data.shade_smooth()
    for i in range(n):
        o = g if i == 0 else g.copy()
        if i: sc.collection.objects.link(o)
        o.location = fn(); o.scale = (1.75, 1, .95); o.parent = parent
        o.rotation_euler = [random.uniform(0, 6) for _ in range(3)]

def face(parent, z, y):
    """目と口。まばたきと表情はフレームごとに変える"""
    eyes = []
    for s in (-1, 1):
        e = ball(.078, (s * .21, y, z), "eye", parent, (1, .5, 1.2)); eyes.append(e)
        ball(.02, (-.026, -.072, .036), "white", e, seg=10)
        ball(.062, (s * .37, y + .01, z - .09), "cheek", parent, (1.2, .3, .7))
    mouths = []
    for flip in (1, -1):
        cu = bpy.data.curves.new("m", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .018
        sp = cu.splines.new("POLY"); sp.points.add(12)
        for i, p in enumerate(sp.points):
            a = math.pi * i / 12
            p.co = (math.cos(a) * .075, y - .03, z - .1 - flip * math.sin(a) * .05, 1)
        o = bpy.data.objects.new("m", cu); sc.collection.objects.link(o); cu.materials.append(M["eye"]); o.parent = parent
        mouths.append(o)
    return eyes, mouths

def sushi(kind):
    root = empty(); body = empty((0, 0, 0), root)
    lathe([(0, .05), (.62, .05), (.7, .08), (.9, .17), (.93, .16), (.7, .02), (.55, 0), (0, 0)], "plate", root)
    lathe([(.80, .137), (.9, .182), (.945, .172), (.935, .15)], "rim", root)
    lathe([(.60, .062), (.64, .068)], "rim", root)
    f = None
    if kind in ("maguro", "salmon", "egg"):
        box((1.0, .5, .44), (0, 0, .29), "rice", body, .14)
        def p():
            a = random.uniform(0, 6.28); r = random.uniform(.8, 1)
            c, s = math.cos(a), math.sin(a)
            if s < -.3 and abs(c) < .93: return (random.uniform(-.4, .4), .2, .3)   # 顔の前には置かない
            return (.5 * r * math.copysign(abs(c) ** .5, c), .25 * r * math.copysign(abs(s) ** .5, s), random.uniform(.12, .46))
        grains(body, 170, p)
        n, w = 16, 6; vs, fs = [], []
        th = .2 if kind == "egg" else .12
        for i in range(n + 1):
            for j in range(w + 1):
                x = (i / n - .5) * 1.28; y = (j / w - .5) * .62
                droop = (.0 if kind == "egg" else .26) * abs(x / .64) ** 3 + .1 * abs(y / .31) ** 3 * (kind != "egg")
                vs.append((x, y, .52 - droop))
        for i in range(n):
            for j in range(w):
                q = i * (w + 1) + j; fs.append((q, q + w + 1, q + w + 2, q + 1))
        me = bpy.data.meshes.new("neta"); me.from_pydata(vs, [], fs); me.update()
        o = bpy.data.objects.new("neta", me); sc.collection.objects.link(o)
        d = o.modifiers.new("t", "SOLIDIFY"); d.thickness = th; d.offset = 1
        fin(o, kind, body, .045, 1)
        if kind == "egg":
            box((.2, .68, .62), (0, 0, .43), "nori", body, .05)
            f = None
        f = face(body, .335, -.38 if kind != "egg" else -.40)
    else:
        o = cyl(.42, .46, (0, 0, .3), "nori", body, .03); o.scale = (1.2, .8, 1)
        if kind == "tuna":
            o = ball(.4, (0, 0, .54), "tuna", body, (1.12, .74, .42), 32)
            tx = bpy.data.textures.new("n", "CLOUDS"); tx.noise_scale = .12
            d = o.modifiers.new("s", "SUBSURF"); d.levels = d.render_levels = 1
            d = o.modifiers.new("d", "DISPLACE"); d.texture = tx; d.strength = .1
            for i in range(16):
                a, r = random.uniform(0, 6.28), random.uniform(0, .3)
                x, y = r * 1.12 * math.cos(a), r * .74 * math.sin(a)
                ball(.038, (x, y, .55 + .165 * math.sqrt(max(0, 1 - (r / .4) ** 2))), "corn" if i % 3 else "green", body, seg=10)
        else:
            for i in range(34):
                a, r = i * 2.4, .062 * math.sqrt(i)
                ball(.078, (r * 1.2 * math.cos(a), r * .8 * math.sin(a), .6 - r * .16), "ikura", body, seg=14)
        f = face(body, .33, -.35)
        for m in f[1]: m.data.materials[0] = M["white"]
        for e in f[0]:   # 海苔の上でも目が見えるように白目を敷く
            k = ball(1, (e.location.x, -.325, e.location.z), "white", body, (.095, .03, .11)); k.parent = body
    return dict(root=root, body=body, face=f, kind=kind)

GAP, LOOP, INTRO = 2.2, 11.0, .55
kinds = ["maguro", "egg", "tuna", "salmon", "ikura"]
SU = [sushi(k) for k in kinds]

# ---------- 店 ----------
box((30, 1.95, .3), (0, 0, -.32), "steel", bevel=.06)
SL = [box((.52, 1.75, .06), (0, 0, -.14), "belt", bevel=.02) for _ in range(44)]
for y in (-1.02, 1.02): box((30, .14, .28), (0, y, -.13), "steel", bevel=.05)
box((30, 9, .5), (0, -5.6, -.5), "wood", bevel=.08)
box((30, 2.6, .4), (0, 2.4, -.2), "wood", bevel=.06)
box((60, .2, 40), (0, 6, 8), "wall", bevel=0)
for i in range(-14, 24): box((.12, .12, 30), (i * .95, 5.85, 8), "slat", bevel=.02)
LAN = []
for i, x in enumerate((-3.6, 1.0, 5.6, 10.2)):
    e = empty((x, 5, 7.6)); LAN.append(e)
    ball(.62, (0, 0, 0), "lamp", e, (1, 1, 1.15), 32)
    for z in (.68, -.68): cyl(.3, .12, (0, 0, z), "black", e)
    cyl(.02, 9, (0, 0, 5), "black", e, 0, 8)

# ---------- コイン（1枚=5円） ----------
CH = .165
def coin(m):
    root = empty(); r = cyl(.6, .14, (0, 0, 0), m, root, .03, 40)
    lathe([(.43, .068), (.43, .085), (.47, .085), (.47, .068)], m, root, 40)
    return root
def stack(cost):
    """1皿100円=20枚。下が利益（金）、上が原価（赤）"""
    return [coin("gold") for _ in range(20 - cost)] + [], [coin("gold") for _ in range(cost)], [coin("cost") for _ in range(cost)]
ST = [stack(15), stack(3), stack(4)]
SY = 2.25

# ---------- 光とカメラ ----------
def area(loc, target, size, power, col):
    l = bpy.data.lights.new("a", "AREA"); l.size = size; l.energy = power; l.color = col
    o = bpy.data.objects.new("a", l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
area((-4, -6, 9), (2, 0, 0), 4, 1150, (1, .93, .82))
area((9, -5, 6), (2, 0, 1), 5, 520, (.8, .9, 1))
area((2, 4.6, 9), (2, 2, 0), 5, 420, (1, .8, .55))
wd = bpy.data.worlds.new("w"); sc.world = wd; wd.use_nodes = True
bg = next(n for n in wd.node_tree.nodes if n.type == "BACKGROUND")
bg.inputs[0].default_value = (.75, .85, 1, 1); bg.inputs[1].default_value = .45
cd = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", cd); sc.collection.objects.link(cam); sc.camera = cam
cd.sensor_fit = "HORIZONTAL"; cd.lens = 50; cd.sensor_width = 24

# ---------- 動き ----------
cl = lambda x: max(0., min(1., x))
def ease(t, a, d): x = cl((t - a) / d); return x * x * (3 - 2 * x)
def out(t, a, d): return 1 - (1 - cl((t - a) / d)) ** 3
def back(t, a, d):
    x = cl((t - a) / d); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def hop(t, a, d=.42, h=.35): x = (t - a) / d; return h * math.sin(math.pi * x) if 0 < x < 1 else 0
def mix(a, b, k): return tuple(p + (q - p) * k for p, q in zip(a, b))
HIDE = (0, 0, -50)

# (注視点, カメラ位置)
WIDE = ((2.2, .9, 2.2), (2.2, -13.2, 6.4))
C0 = ((0, 0, .5), (0, -5.3, 2.5))
C1 = ((0, 1.1, 1.75), (0, -8.8, 4.3))
C2 = ((0, 1.3, 1.0), (0, -5.6, 3.1))
C3 = ((3.3, .9, 1.6), (3.3, -10.8, 5.0))

def camera(t):
    k = [(S[1] - .1, .6, C1), (S[2] - .1, .6, C2), (S[3] - .1, .7, C3), (S[4] - .1, .8, WIDE), (S[6] + .35, 1.0, C0)]
    v = C0
    for a, d, c in k:
        e = ease(t, a, d); v = (mix(v[0], c[0], e), mix(v[1], c[1], e))
    return v

def belt(t):
    # 最後の位置 = 最初の位置 + 1周。ここで無限ループがつながる
    a = -INTRO * (1 - out(t, 0, .8))
    s = S[6] + .3; d = END - s
    x = cl((t - s) / d)
    return a + (LOOP - INTRO) * (x * x * (1.9 - .9 * x)) if t > s else a

def update(t):
    off = belt(t)
    for i, s in enumerate(SL): s.location.x = -11 + i * .55 + off % .55
    for i, s in enumerate(SU):
        x = (i * GAP + off + 3.3) % LOOP - 3.3 if i or t > S[6] else off
        if t > S[6]: x = (i * GAP + off + 4.4) % LOOP - 4.4
        s["root"].location = (x, 0, -.1)
        z = hop(t, .95) if i == 0 else 0
        talk = {0: [S[1] + .1, S[4] + .1, S[5] + 1.9], 1: [S[3] + 1.5, S[4] + 1.2, S[5] + 3.6], 2: [S[3] + 3.3, S[4] + 1.5, S[5] + 3.9]}.get(i, [])
        z += sum(hop(t, a) for a in talk)
        b = s["body"]; b.location.z = z
        q = 1 + .025 * math.sin(t * 5 + i); q *= 1 + .25 * z
        b.scale = (1 / math.sqrt(q), 1 / math.sqrt(q), q)
        sad = i == 0 and S[0] + 1.2 < t < S[4] - .3
        b.rotation_euler = (.0, .05 * math.sin(t * 2.6 + i * 2), 0)
        if s["face"]:
            eyes, (smile, frown) = s["face"]
            bl = .12 if (t + .5 + i * .7) % 2.6 < .12 else 1
            for e in eyes: e.scale = (1, .5, 1.2 * bl)
            smile.hide_render, frown.hide_render = sad, not sad
    # コイン
    apps = [S[1] - .05, S[3] + .95, S[3] + 2.75]                 # 積み上がり開始
    turns = [S[1] + 1.35, S[3] + 1.75, S[3] + 3.75]              # 原価が赤くなる
    merge, gone = S[4] + 2.75, S[6] + .2
    pre = 0
    for i, (gold, gc, rc) in enumerate(ST):
        n = len(gold); x0 = i * GAP
        for j, c in enumerate(gold):
            p = back(t, apps[i] + j * .035, .3)
            if t < apps[i] + j * .035: c.location = HIDE; continue
            z = .08 + j * CH + (1 - p) * 3
            pos = (x0, SY, z); tilt = 0
            # 3皿分の利益を真ん中の1本に積み直す
            m = ease(t, merge + (pre + j) * .025, .45)
            if m > 0:
                order = [17, 0, 22][i] + j   # 真ん中(たまご)が土台
                tgt = (GAP, SY, .08 + order * CH)
                pos = mix(pos, tgt, m); pos = (pos[0], pos[1], pos[2] + 1.3 * math.sin(math.pi * m) * (i != 1)); tilt = math.sin(math.pi * m) * 1.2 * (i != 1)
            # 分けて考える：マグロ（左）と、たまご・ツナ（右）に戻す
            g = ease(t, gone + j * .01, .4)
            pos = (pos[0], pos[1] + 0, pos[2] - 9 * g) if g > 0 else pos
            c.location = pos if g < 1 else HIDE; c.rotation_euler = (0, tilt, 0)
        for j in range(len(gc)):
            a = apps[i] + (n + j) * .035; tu = turns[i] + j * .03
            p = back(t, a, .3); z = .08 + (n + j) * CH + (1 - p) * 3
            lift = ease(t, turns[i] + .75, .4) * (.55 if i == 0 else .4)      # パカッと浮く
            gx = ease(t, (S[2] - .35 if i == 0 else S[4] - .35) + j * .015, .5)
            pos = (x0 + (-7 * gx if i == 0 else 7 * gx), SY - 1.2 * gx, z + lift + 1.2 * math.sin(math.pi * gx))
            red = t >= tu
            gc[j].location = HIDE if (t < a or red) else pos
            rc[j].location = pos if (red and gx < 1) else HIDE
            rc[j].rotation_euler = gc[j].rotation_euler = (0, -2 * gx, 0)
            pop = 1 + .18 * math.sin(math.pi * cl((t - tu) / .25)); rc[j].scale = (pop, pop, 1)
        pre += n
    for i, l in enumerate(LAN): l.rotation_euler = (0, .035 * math.sin(2 * math.pi * 6 * t / END + i), 0)
    tg, ps = camera(t)
    cam.location = ps
    cam.rotation_euler = (Vector(tg) - Vector(ps)).to_track_quat("-Z", "Y").to_euler()

# ---------- 書き出し ----------
r = sc.render; r.engine = "CYCLES"; r.resolution_x = RX; r.resolution_y = RX * 16 // 9; r.use_persistent_data = True
c = sc.cycles; c.samples = 6; c.max_bounces = 2; c.diffuse_bounces = 1; c.glossy_bounces = 1; c.use_light_tree = False; c.use_denoising = True
c.denoising_prefilter = "FAST"; c.denoising_quality = "BALANCED"; c.use_adaptive_sampling = False; c.sample_clamp_indirect = 4; c.seed = 1
c.caustics_reflective = c.caustics_refractive = False
sc.view_settings.view_transform = "Standard"; sc.view_settings.look = "None"; sc.view_settings.exposure = 0
r.image_settings.file_format = "PNG"
if len(sys.argv) > 6 and sys.argv[6].isdigit(): r.threads_mode = "FIXED"; r.threads = int(sys.argv[6])
import os
for f in range(A, B, STEP):
    p = f"{W}/f/{f:04d}.png"
    if os.path.exists(p) and "--skip" in sys.argv: continue
    update(f / FPS); r.filepath = p; bpy.ops.render.render(write_still=True)
