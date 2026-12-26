"""ポテチの袋。袋の中（ちっそ・さんそ）→落としても平気→工場から子どもの手まで、の3つの舞台を切り替える"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
from PIL import Image, ImageDraw, ImageFont

A_, B_, C_ = empty(), empty(), empty()          # 舞台ごとの親。使わない舞台は隠す
RED, YEL, SILV = mat("FF4B3A", .3, coat=.5), mat("FFC928", .35, emit=.2, coat=.3), mat("DCE3EC", .35, .25)
SHW = mat("FFFFFF", .4)

# ---------- 袋 ----------
HW, HH, TH = 1.95, 2.35, 1.2                   # 半分の幅・半分の高さ・ふくらみ
def art():
    im = Image.new("RGB", (1000, 1200), "#FF4B3A"); d = ImageDraw.Draw(im)
    for i in range(12):
        for j in range(14): d.ellipse([i * 95 + (j % 2) * 47 - 14, j * 95 - 14, i * 95 + (j % 2) * 47 + 14, j * 95 + 14], fill="#FF6A55")
    d.polygon([(x, 880 + 38 * math.sin(x / 80)) for x in range(0, 1001, 5)] + [(1000, 1200), (0, 1200)], fill="#FFC928")
    d.polygon([(x, 930 + 38 * math.sin(x / 80)) for x in range(0, 1001, 5)] + [(1000, 1200), (0, 1200)], fill="#FFE27A")
    d.text((500, 300), "ポテチ", font=ImageFont.truetype(f"{W}/MPLUSRounded1c-Black.ttf", 215), fill="#FFFFFF", anchor="mm", stroke_width=20, stroke_fill="#8E1B12")
    im.save(f"{W}/bag.png")
art()
SKIN = bpy.data.materials.new("skin"); SKIN.use_nodes = True
_b = next(n for n in SKIN.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); _i = SKIN.node_tree.nodes.new("ShaderNodeTexImage")
_i.image = bpy.data.images.load(f"{W}/bag.png"); SKIN.node_tree.links.new(_i.outputs["Color"], _b.inputs["Base Color"])
SKIN.node_tree.links.new(_i.outputs["Color"], _b.inputs["Emission Color"]); _b.inputs["Emission Strength"].default_value = .22; _b.inputs["Roughness"].default_value = .28; _b.inputs["Coat Weight"].default_value = .5
def thick(u, v):
    e = max(0, (1 - abs(u) ** 3) * (1 - abs(v) ** 3)) ** .55
    return TH * e + .05 * math.sin(u * 21 + v * 2) * abs(v) ** 3 * min(1, e * 3)
def half(sign, m, parent):
    nx, nz = 48, 56; vs, fs, uv = [], [], []
    for j in range(nz + 1):
        for i in range(nx + 1):
            u, v = 2 * i / nx - 1, 2 * j / nz - 1
            vs.append((u * HW * (1 - .07 * (1 - v * v)), sign * thick(u, v), v * HH)); uv.append((i / nx, j / nz))
    for j in range(nz):
        for i in range(nx):
            a = j * (nx + 1) + i; q = (a, a + 1, a + nx + 2, a + nx + 1); fs.append(q if sign < 0 else q[::-1])
    me = bpy.data.meshes.new("h"); me.from_pydata(vs, [], fs); me.update(); l = me.uv_layers.new()
    for lp in me.loops: l.data[lp.index].uv = uv[lp.vertex_index]
    o = bpy.data.objects.new("h", me); sc.collection.objects.link(o); return fin(o, m, parent)
def bag(parent, openable=False):
    """原点＝袋の下端。rootのyの拡大率でふくらみを変える"""
    r = empty(parent=parent); mid = empty((0, 0, HH + .3), r); fr = empty(parent=mid)
    half(-1, SKIN, fr); half(1, SILV if openable else RED, mid)
    n = 26
    for s in (1, -1):
        own = fr if openable else mid
        zig = [(-HW + 2 * HW * i / n, s * (HH + (.3 if i % 2 else .22))) for i in range(n + 1)]
        for p, y, m in ((own, -.03, RED if s > 0 else YEL),) + (((mid, .03, SILV),) if openable else ()):
            prism(([(HW, s * (HH - .03)), (-HW, s * (HH - .03))] + zig)[::1 if s > 0 else -1], .05, (0, y, 0), m, p, .01)
        for i in range(1, n): box((.03, .03, .2), (-HW + 2 * HW * i / n, -.065, s * (HH + .11)), mat("D93A2B" if s > 0 else "E8AE10", .4), own, 0)
    return r, mid, fr, Face(fr, 0, -TH - .0, -.18, 1.75)

# ---------- ポテチ・気体 ----------
def chipmat():
    m = bpy.data.materials.new("chip"); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.2; rp = nt.nodes.new("ShaderNodeValToRGB")
    rp.color_ramp.elements[0].position = .42; rp.color_ramp.elements[1].position = .7
    nt.links.new(nz.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .45
    return m, rp.color_ramp.elements
CM, CR = chipmat()                              # 袋の中のポテチ（古くなると茶色）
CM2, CR2 = chipmat()                            # いつもおいしいポテチ
def fresh(cr, k):
    for e, a, b in zip(cr, ("FFD45C", "F5A030"), ("A98A58", "6E5232")): e.color = mix(srgb(a), srgb(b), k)
fresh(CR, 0); fresh(CR2, 0)
def chip(parent, r=.7, m=CM, face=True):
    o = empty(parent=parent); vs, fs = [(0, 0, 0)], []; R_, N_ = 7, 40
    f = lambda x, z: .2 * (x * x - z * z) / r
    for j in range(1, R_ + 1):
        for i in range(N_):
            a = 2 * math.pi * i / N_; q = r * j / R_ * (1 + .03 * math.sin(3 * a + 1) + .02 * math.sin(7 * a))
            x, z = 1.12 * q * math.cos(a), q * math.sin(a); vs.append((x, f(x, z), z))
    ix = lambda j, i: 1 + (j - 1) * N_ + i % N_
    for i in range(N_):
        fs.append((0, ix(1, i), ix(1, i + 1)))
        for j in range(1, R_): fs.append((ix(j, i), ix(j + 1, i), ix(j + 1, i + 1), ix(j, i + 1)))
    me = bpy.data.meshes.new("c"); me.from_pydata(vs, [], fs); me.update(); c = bpy.data.objects.new("c", me); sc.collection.objects.link(c)
    d = c.modifiers.new("s", "SOLIDIFY"); d.thickness = .07; d.offset = 0; fin(c, m, o)
    return o, (Face(o, 0, -.06, .06 * r, 1.6 * r) if face else None)
def gas(parent, col, bad=False):
    o = empty(parent=parent); m = mat(col, .5, emit=.12)
    ball(.4, (0, 0, 0), m, o)
    for i in range(6):
        a = i * math.pi / 3 + .3; ball(.2, (.3 * math.cos(a), .06, .3 * math.sin(a)), m, o, seg=16)
    f = Face(o, 0, -.39, .04, .85)
    if bad:
        for q in (-1, 1): line([(q * .29, -.42, .23), (q * .08, -.46, .13)], .026, EYE, o)
    return o, f
def star(parent, r=.13):
    return prism([((r if i % 2 == 0 else r * .45) * math.sin(i * math.pi / 5), (r if i % 2 == 0 else r * .45) * math.cos(i * math.pi / 5)) for i in range(10)], .06, HIDE, mat("FFF27A", .4, emit=.9), parent, .01)

# ---------- 背景 ----------
def backdrop(parent, wall, ray, floor):
    box((90, .2, 60), (0, 13, 10), mat(wall, .9, emit=.35), parent, 0); box((90, 40, .3), (0, 0, -.15), mat(floor, .7), parent, 0)
    if not ray: return
    r = empty((0, 12.7, 3.2), parent); m = mat(ray, .9, emit=.35)
    for i in range(12):
        a = i * math.pi / 6; prism([(0, 0), (26 * math.cos(a), 26 * math.sin(a)), (26 * math.cos(a + .26), 26 * math.sin(a + .26))], .05, (0, 0, 0), m, r, 0)
    return r
RAY = [backdrop(A_, "35C3CC", "5AD6DB", "8ADDE0"), backdrop(B_, "FFCF3F", "FFDD70", "F5B324")]
backdrop(C_, "86D6FF", None, "86CF4E")

# ---------- 舞台A：袋の中 ----------
BAG, MID, FR, BF = bag(A_, True)
CH = [chip(A_, r) for r in (.86, .5, .5, .46, .46)]
CP = [(0, -.75, 2.15), (-1.12, -.1, 1.35), (1.12, -.1, 1.3), (-1.08, -.05, 3.55), (1.1, -.05, 3.5)]
N2 = [gas(A_, "9BE1FF") for _ in range(8)]
NP = [(0, -.75, 3.75), (-1.1, -.45, 2.45), (1.12, -.45, 2.4), (-.02, -.6, .95), (-.62, -.1, 4.35), (.66, -.1, 4.35), (-.75, -.1, .72), (.75, -.1, .7)]
O2 = [gas(A_, "FF4F64", True) for _ in range(6)]
OP = [(-1.0, -.85, 2.75), (1.02, -.85, 2.7), (-.95, -.8, 1.25), (.98, -.8, 1.2), (0, -.85, 3.5), (.02, -.95, .85)]
STA = [star(A_, .17) for _ in range(12)]

# ---------- 舞台B：落とす ----------
FLT, FM, _, FF = bag(B_); PUF, PM, _, PF = bag(B_)
SHARD = [prism([(-.16, -.1), (.15, -.13), (.02, .16)], .05, HIDE, CM2, B_, .01) for _ in range(12)]
FLT.scale = PUF.scale = (1, 1, 1)

# ---------- 舞台C：工場から手元まで ----------
box((60, 3.4, .06), (10, 0, .02), mat("6B7280", .8), C_, 0)
for i in range(-6, 24): box((.9, .14, .03), (i * 1.9, 0, .06), SHW, C_, 0)
def house(x, y, w, h, m, roof=None):
    box((w, 2.4, h), (x, y, h / 2), m, C_, .08)
    for i in range(int(w // 1.1)): box((.55, .1, .6), (x - w / 2 + .75 + i * 1.1, y - 1.22, h * .62), mat("BFEAFF", .2, emit=.3), C_, .03)
    box((.8, .1, 1.1), (x, y - 1.22, .55), mat("7A4A2B", .6), C_, .03)
    if roof: prism([(-w / 2 - .3, 0), (w / 2 + .3, 0), (0, 1.5)], 2.8, (x, y, h), roof, C_, .06)
house(-1.2, 5, 5, 3, mat("FFF1DC", .7))
for k in range(3): prism([(-.8, 0), (.8, 0), (.8, 1.1)], 2.5, (-2.9 + k * 1.65, 5, 3), RED, C_, .04)
cyl(.32, 3, (.95, 5.6, 4.6), mat("FF8A5B", .6), C_)
SMK = [ball(.4, HIDE, SHW, C_) for _ in range(4)]
text("ポテチ工場", .72, (-1.2, 3.7, 2.72), mat("B3261E", .5), C_)
house(8.2, 5, 4, 2.6, mat("FFE8EF", .7), mat("3A86FF", .5)); house(17.5, 5.4, 4.4, 2.7, mat("FFF6D8", .7), mat("FF7F50", .5))
for x, y in ((3.5, 4), (5.2, 5), (11.6, 4.2), (13.4, 5), (21, 4), (-6, 4), (-7.4, 5)):
    cyl(.17, 1.2, (x, y, .6), mat("8B5A2B", .7), C_); ball(.85, (x, y, 1.9), mat("3FA64B", .8), C_); ball(.6, (x + .4, y - .2, 1.5), mat("4DB859", .8), C_)
TRK = empty(parent=C_); BL = mat("2F80ED", .3, coat=.5)
box((3.3, 1.7, .25), (-.6, 0, .72), SHW, TRK); box((3.3, .1, .45), (-.6, -.8, .98), BL, TRK, .03); box((3.3, .1, .45), (-.6, .8, .98), BL, TRK, .03); box((.1, 1.7, .45), (-2.2, 0, .98), BL, TRK, .03)
box((1.35, 1.75, 1.7), (1.75, 0, 1.4), BL, TRK, .22); box((.85, 1.78, .65), (1.88, 0, 1.75), mat("CFF0FF", .15, emit=.25), TRK, .08); ball(.13, (2.42, -.6, .95), mat("FFF3A0", .3, emit=1), TRK)
TF = Face(TRK, 1.75, -.9, 1.05, .62)
WHL = []
for x in (-1.5, 1.6):
    for y in (-.85, .85):
        e = empty((x, y, .42), TRK); cyl(.42, .28, (0, 0, 0), mat("22262E", .7), e, .05, (math.pi / 2, 0, 0)); cyl(.2, .3, (0, 0, 0), SHW, e, .02, (math.pi / 2, 0, 0)); box((.5, .32, .07), (0, 0, 0), mat("9AA3B2", .5), e, .01); WHL.append(e)
CB, CMD, _, CF = bag(C_)
KX = 14.2
KID = empty((KX, -.9, 0), C_); BOD = empty(parent=KID); SK = mat("FFCF9E", .5)
ball(.55, (0, 0, .72), mat("FFB400", .5), BOD, (1, .85, 1.15), 32); ball(.62, (0, 0, 1.78), SK, BOD, seg=32); ball(.65, (0, .09, 1.93), mat("4A2E22", .6), BOD, (1, .97, .92), 32)
ball(.6, (0, .02, 2.12), RED, BOD, (1.08, 1.05, .72), 32); box((.8, .55, .08), (0, -.68, 2.14), RED, BOD, .04)
KF = Face(BOD, 0, -.58, 1.72, 1.3); MOU = ball(.17, HIDE, mat("7A1F2B", .5), BOD, (1.1, .4, 1))
ARM = [ball(.17, (0, 0, 0), SK, BOD) for _ in (0, 1)]
for q in (-1, 1): ball(.2, (q * .27, -.08, .12), mat("E63946", .5), KID, (1, 1.4, .7))
EAT, EF = chip(C_, .42, CM2)
STC = [star(C_, .13) for _ in range(10)]

area((-6, -9, 11), (0, 0, 2), 5, 1500, (1, .96, .9)); area((8, -7, 7), (0, 0, 2.5), 5, 700, (.9, .95, 1))

LGT = [(o, o.location.x) for o in bpy.data.objects if o.type == "LIGHT"]

# ---------- 時間 ----------
OPEN = S[0] + D[0] * .62; O2IN = S[2] + .1; SWAP = S[3] + .15; DROP = S[4] - .1; GO = S[5] + .05
LAND = DROP + .55; ARR = S[5] + D[5] * .62; EATT = S[6] + D[6] * .22; HOME = S[6] + D[6] * .5; PUFF = S[6] + D[6] * .74
json.dump(dict(open=OPEN, o2=O2IN, swap=SWAP, drop=DROP, land=LAND, go=GO, arr=ARR, eat=EATT, home=HOME, puff=PUFF), open(f"{W}/events.json", "w"))
C0 = ((0, 0, 3.0), (2.6, -11.6, 4.0)); CI = ((0, 0, 2.5), (0, -11, 2.9))
CUTA, CUTB, CUTC = DROP, GO - .1, HOME

def update(t):
    st = "A" if t < CUTA or t >= CUTC else "B" if t < CUTB else "C"
    for k, o in (("A", A_), ("B", B_), ("C", C_)): o.location = (0, 0, 0) if k == st else (0, 0, -200)
    if st == "A":
        end = t >= CUTC; tt = t - END if end else t                       # 最後は最初の画につながる
        RAY[0].rotation_euler = (0, tt * .06, 0)
        if end: look(*C0)
        else: look(*cams(t, C0, [(OPEN, .8, CI), (O2IN, 1.2, ((0, 0, 2.45), (0, -9.8, 2.7))), (S[3] - .1, .5, CI)]))
        w = 0 if t < OPEN else 1
        k = 1 if not end else .35 + .65 * back(t, PUFF, .4)
        b = 0 if (w and not end) else .05 * math.sin(tt * math.pi * 4) * (1 if not end else cl((t - PUFF - .3) / .3))
        BAG.scale = (1 + b * .6, k * (1 + b), 1 - b * .6)
        BAG.rotation_euler = (0, .045 * math.sin(tt * math.pi * 2) * (0 if w and not end else 1), 0)
        BAG.location = (0, 0, 0 if not end else hop(t, PUFF, .4, .7))
        e = 0 if end else ease(t, OPEN, .7); FR.location = (0, -1.5 * e, 9 * e * e); FR.rotation_euler = (-.9 * e, 0, .3 * e); FR.scale = (1, 1, 1) if e < 1 else (0, 0, 0)
        BF.set(tt % END, ph=1)
        old = ease(t, S[2] + D[2] * .38, D[2] * .45) if t < S[3] - .02 else 0; fresh(CR, old)
        joy = t > S[3] + D[3] * .5
        for i, ((c, f), p) in enumerate(zip(CH, CP)):
            j = hop(t, S[3] + D[3] * .55 + i * .07, .4, .35) + hop(t, S[3] + D[3] * .8 + i * .05, .35, .25) + hop(t, S[1] + .35 + i * .07, .4, .25)
            sh = .035 * math.sin(t * 40 + i) if O2IN + .5 < t < S[3] else 0
            c.location = (p[0] + sh, p[1], p[2] + .05 * math.sin(t * 3 + i * 2) + j - .15 * old); c.rotation_euler = (.1 * math.sin(t * 2 + i), .13 * math.sin(t * 2.4 + i * 1.7), 0)
            c.scale = (1, 1, 1 - .1 * old) if not end and t > OPEN - .05 else (0, 0, 0)
            f.set(t, sad=O2IN + .55 < t < S[3] + .55, ph=i)
        for i, ((g, f), p) in enumerate(zip(N2, NP)):
            f.set(t, ph=i); bob = (.05 * math.sin(t * 2.6 + i), 0, .07 * math.sin(t * 3.1 + i * 1.3)); s = 1.15 if i == 0 else .82
            if end or t < OPEN: g.location = HIDE; continue
            if t < S[3] - .1:
                a = back(t, S[1] + .1 + i * .06, .35) if t > S[1] + .1 + i * .06 else 0; q = ease(t, O2IN - .05 + i * .03, .5)
                g.location = Vector(p) + Vector(bob) + Vector((0, -.5 * q, 10 * q)); s *= a
            else:
                q = back(t, SWAP + .1 + i * .06, .5) if t > SWAP + .1 + i * .06 else 0; g.location = Vector((-6, -1, p[2] + 2)).lerp(Vector(p), q) + Vector(bob)
            g.scale = (s,) * 3
        for i, ((g, f), p) in enumerate(zip(O2, OP)):
            f.set(t, sad=t > SWAP + .1, ph=i + 2)
            if not O2IN < t < SWAP + 1.4 or end: g.location = HIDE; continue
            side = -1 if p[0] < 0 else 1; q = ease(t, O2IN + .1 + i * .07, .6); a = Vector((side * 5, -1.5, p[2] + .8)).lerp(Vector(p), q)
            poke = .12 * max(0, math.sin(t * 9 + i * 1.4)) * q; a.x += (-side) * poke; x = ease(t, SWAP + .2 + i * .06, .6)
            g.location = a + Vector((6.5 * x, -.8 * x, 1.6 * math.sin(math.pi * x))); g.rotation_euler = (0, 6 * x, 0); g.scale = (1,) * 3
        for i, s in enumerate(STA):
            q = (t - S[3] - D[3] * .55 - (i % 3) * .08) / .8; a = i * math.pi / 6
            s.location = ((1.3 + 1.1 * q) * math.cos(a), -1.5, 2.3 + (1.5 + 1.5 * q) * math.sin(a)) if 0 < q < 1 and not end else HIDE; s.scale = (1.4 * math.sin(math.pi * cl(q)),) * 3; s.rotation_euler = (0, t * 4, 0)
    elif st == "B":
        RAY[1].rotation_euler = (0, t * .1, 0); look(*cams(t, ((-.1, 0, 2.3), (-.1, -14.6, 4.0)), []))
        k = .74; u = t - LAND
        zf = 8 * (1 - cl((t - DROP) / .55) ** 2) if u < 0 else 0
        FLT.location = (-1.85, 0, zf); sq = .12 * math.exp(-u * 7) * math.cos(u * 25) if u > 0 else 0
        FLT.scale = (k * (1 + sq), k * .13, k * (1 - sq)); FLT.rotation_euler = (-.08, -.1 * ease(t, LAND, .25), .5)
        z, q, h, d, ub = 0, 0, 2.3, .62, u                                 # ぽよんと何度か弾む
        while ub > 0 and h > .08:
            if ub < d: z = 4 * h * (ub / d) * (1 - ub / d); q = .2 * math.sqrt(h / 2.3) * max(math.exp(-ub * 14), math.exp(-(d - ub) * 22)); break
            ub -= d; h *= .5; d *= .74
        if ub > 0 and h <= .08: q = .02 * math.sin(t * 8)
        PUF.location = (1.6, 0, zf if u < 0 else z); PUF.scale = (k * (1 + q), k * 1.25 * (1 + q), k * (1 - q)); PUF.rotation_euler = (0, .1 * math.sin(u * 6) * math.exp(-max(0, u) * 1.4), -.45)
        FF.set(t, sad=u > 0, ph=1); PF.set(t, ph=2)
        for i, s in enumerate(SHARD):
            a = random.Random(i); vx, vz = a.uniform(-1.7, 1.2), a.uniform(4, 7.5); x = max(0, u - .02); z = 3.4 * k + vz * x - 9 * x * x
            s.location = HIDE if u < .02 else (-1.85 + vx * min(x, .9), -.7 - .7 * min(x, .9), max(.12, z)); s.rotation_euler = (x * 6 * (z > .12) + i, x * 5 * (z > .12) + i * 2, i)
            s.scale = (1.35,) * 3
    else:
        x = -1.5 + 12.6 * ease(t, GO, ARR - GO); near = ((KX + .0, -.9, 1.75), (KX - .2, -9.4, 2.6))
        cx = x + .3
        c = ((cx, 0, 2.1), (cx, -17, 4.3))
        look(*cams(t, c, [(ARR - .35, .75, ((KX - 1.6, 0, 2.0), (KX - 1.9, -14.5, 3.8))), (S[6] - .15, .6, near)]))
        v = (ease(t + .04, GO, ARR - GO) - ease(t - .04, GO, ARR - GO)) * 12.6 / .08
        TRK.location = (x, 0, .05 * abs(math.sin(t * 13)) * cl(v)); TF.set(t, ph=3)
        for w_ in WHL: w_.rotation_euler = (0, x / .42, 0)
        g = ease(t, ARR, .6); hold = Vector((KX, -1.75, .3)); k = .52
        CB.location = Vector((x - .75, 0, .86 + TRK.location.z * 2)).lerp(hold, g) + Vector((0, 0, 2.2 * math.sin(math.pi * g) + hop(t, GO + .5, .4, .25) + hop(t, GO + 1.1, .4, .25)))
        CB.rotation_euler = (0, .06 * math.sin(t * 9) * (1 - g), 0); kk = k * (1 - .58 * g); CB.scale = (kk,) * 3; CF.set(t, ph=1)
        j = hop(t, ARR + .55, .4, .3) + hop(t, ARR + .95, .35, .2) + hop(t, EATT + .65, .35, .25) + hop(t, EATT + 1.0, .35, .2)
        BOD.location = (0, 0, j + .03 * math.sin(t * 7)); CB.location.z += j * (g == 1); KF.set(t, ph=2)
        for q, a in zip((-1, 1), ARM): a.location = Vector((q * .62, -.3, 1.35 + .25 * abs(math.sin(t * 8)))).lerp(Vector((q * .5, -.85, .85)), g)
        e = ease(t, EATT, .5); z = 1.72 + j                               # 1枚とび出して、ぱくっ
        opn = EATT - .1 < t < EATT + .55; MOU.location = (0, -.6, 1.56) if opn else HIDE
        if opn: KF.m[0].hide_render = KF.m[1].hide_render = True
        EAT.location = Vector((KX, -1.75, 1.75)).lerp(Vector((KX, -1.55, 1.58)), e) + Vector((0, 0, 1.25 * math.sin(math.pi * e))) if EATT <= t < EATT + .5 else HIDE
        EAT.scale = (1 - .55 * e,) * 3; EAT.rotation_euler = (0, 6.28 * e, 0); EF.set(t)
        for i, s in enumerate(STC):
            q = (t - EATT - .5) / .8; a = i * math.pi / 5 + .2; s.location = (KX + 1.75 * math.cos(a) * ease(q, 0, 1), -1.3, 1.9 + 1.75 * math.sin(a) * ease(q, 0, 1)) if 0 < q < 1 else HIDE; s.scale = (1.3 * math.sin(math.pi * cl(q)),) * 3
        for i, s in enumerate(SMK): q = (t * .6 + i / 4) % 1; s.location = (.95 + .5 * q, 5.6, 6.2 + 2 * q); s.scale = (.5 + q,) * 3

_u = update
def update(t):                                  # 光はカメラの見ている所についていく
    _u(t)
    for o, x in LGT: o.location.x = x + (cam.location.x if CUTB <= t < CUTC else 0)

run(update, dict(n2=(0, -.8, 4.35), o2=(1.0, -1, 3.2), flat=(-1.75, 0, 4.1), puf=(1.6, 0, 4.2)))
