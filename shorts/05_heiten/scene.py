"""閉店まぎわのデパート。灯りが奥から消え、ぬいぐるみとカップがワルツを踊る。
床の光の足あとで4拍子と3拍子を見せ、映写機、出口へ歩くお客さん、最後の灯り、そしてまた灯りがつく"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from emo import *
s0, s1, s2, s3, s4, s5, s6 = S
TAU = 2 * math.pi
# 床・壁・外
for i in range(-6, 6):
    for j in range(-6, 17): box((1.98, 1.98, .2), (i * 2 + 1, j * 2, -.1), mat("F3E3CF", .16) if (i + j) % 2 else mat("C98F7A", .16), bevel=0)
box((26, 48, .1), (0, 10, -.2), mat('6B463C', .8), bevel=0); bulb((0, 3, 7.5), 'B59BE8', 330, r=2.5); bulb((0, 16, 7.5), 'B59BE8', 260, r=2.5)
WL = mat("8C5A78", .85); GOLDM = mat("E8B860", .3, .6)
for q in (-1, 1): box((.3, 46, 9), (q * 8.6, 10, 4.4), WL)
YB = 26
for q in (-1, 1): box((6.1, .4, 9), (q * 5.55, YB, 4.4), WL)
box((5.2, .4, 3.4), (0, YB, 7.3), WL); box((60, .1, 40), (0, YB + 26, 0), mat("1B2452", 1), bevel=0)
for q in (-1, 1): box((.25, .5, 5.6), (q * 2.5, YB - .1, 2.8), GOLDM)
box((5.4, .5, .3), (0, YB - .1, 5.6), GOLDM)
DOOR = []
for q in (-1, 1):
    h = empty((q * 2.4, YB - .1, 0)); DOOR.append((h, q)); [box((.14, .12, 5.4), (-q * x, 0, 2.7), GOLDM, h) for x in (.07, 2.3)]; [box((2.3, .12, .14), (-q * 1.18, 0, z), GOLDM, h) for z in (.1, 2.2, 5.35)]
box((18, 52, .3), (0, 1, 9.0), mat('6E4664', .9), bevel=0)
SIGN = glow("7CF0B8", 2.2); box((2.4, .16, .8), (0, YB - .4, 6.45), mat("15543F", .6)); text("出口", .62, (0, YB - .5, 6.45), SIGN)
MOON = ball(1.0, (1.5, YB + 18, 5.6), glow("FFF0C8", 2), seg=40)
for i in range(11): box((2.6, 2, 2 + (i * 7) % 5), (-13 + i * 2.7, YB + 20, .5 + ((i * 7) % 5) / 2), mat("273068", 1), bevel=0); [box((.3, .05, .4), (-13.6 + i * 2.7 + k * .7, YB + 18.95, .8 + ((i + k) % 3) * .8), WIN, bevel=0) for k in range(3)]
# 売り場の棚と商品
COL = [mat(c, .45, coat=.3) for c in ("FF8E8E", "FFC76B", "7FD1C2", "8AB6FF", "C6A3F0", "FFB3CF", "FFF3DC")]
WD = mat("B97F5A", .5, coat=.2); rr = random.Random(5)
for q in (-1, 1):
    for j in range(5):
        y = 1.5 + j * 5; box((2.0, 3.6, .9), (q * 6.6, y, .45), WD); box((2.1, 3.7, .1), (q * 6.6, y, .95), mat("FFF3DC", .4))
        box((.25, 3.6, 3.4), (q * 7.7, y, 1.9), WD); box((1.0, 3.6, .1), (q * 7.2, y, 2.4), WD)
        for k in range(4):
            u = y - 1.3 + k * .87; c = COL[(j * 3 + k + (q > 0) * 2) % 7]; z = 1.0; kind = (j + k + (q > 0)) % 3
            for zz, xx, kk in ((1.0, 6.3, 1), (2.45, 7.1, .75)):
                if kind == 0: box((.62 * kk, .62 * kk, .55 * kk), (q * xx, u, zz + .28 * kk), c, bevel=.05); box((.64 * kk, .12 * kk, .57 * kk), (q * xx, u, zz + .285 * kk), COL[6], bevel=.02); ball(.12 * kk, (q * xx, u, zz + .62 * kk), COL[6], seg=12)
                elif kind == 1: ball(.34 * kk, (q * xx, u, zz + .3 * kk), c, seg=20); ball(.24 * kk, (q * xx, u, zz + .78 * kk), c, seg=16); [ball(.09 * kk, (q * xx, u + s * .17 * kk, zz + .97 * kk), c, seg=10) for s in (-1, 1)]
                else: cyl(.17 * kk, .6 * kk, (q * xx, u, zz + .3 * kk), c, v=18, bevel=.05); cyl(.08 * kk, .25 * kk, (q * xx, u, zz + .7 * kk), GOLDM, v=12)
# つり灯り（列ごとに奥から消える）
ROWS = 6; LAMP = []
for j in range(ROWS):
    m = glow(("FFD79A", "FFD79B", "FFD79C", "FFD79D", "FFD79E", "FFD79F")[j], 3.2); ls = []
    for x in (-2.7, 2.7): y = -1 + j * 5; cyl(.025, 3, (x, y, 7.6), GOLDM, v=6, bevel=0); cyl(.5, .4, (x, y, 6.1), GOLDM, v=24, r2=.12); ball(.3, (x, y, 5.85), m, seg=20).visible_shadow = False
    ls = [bulb((x, -1 + j * 5, 5.3), "FFC98C", 0, r=.6) for x in (-2.6, 2.6)]; LAMP.append((m, ls))
# スピーカー（曲を流す子）
SPK = empty((-2.9, 6.2, 5.0)); box((1.5, .8, 1.15), (0, 0, 0), mat("6E4B8E", .5), SPK, .15); SF = Face(SPK, 0, -.41, .12, 1.15); cyl(.05, 3, (0, 0, 2), GOLDM, SPK, v=8)
# くまのぬいぐるみ・カップ
def bear():
    q = empty(); b = empty((0, 0, 0), q); c, d = mat("C98A5B", .85), mat("F2D3A8", .85)
    ball(.62, (0, 0, .85), c, b, (1, .85, 1.1), 32); ball(.4, (0, -.24, .82), d, b, (1, .8, 1.05)); ball(.62, (0, 0, 1.95), c, b, (1.08, .95, .95), 32)
    for s in (-1, 1): ball(.21, (s * .47, .02, 2.45), c, b); ball(.13, (s * .47, -.12, 2.45), d, b); ball(.2, (s * .32, -.05, .17), c, q, (1, 1.35, .8))
    ball(.26, (0, -.5, 1.8), d, b, (1.15, .6, .8)); [ball(.13, (s * .16, -.62, 1.36), mat("E4504C", .5), b, (1.4, .6, 1)) for s in (-1, 1)]
    ar = [empty((s * .55, -.05, 1.25), b) for s in (-1, 1)]; [ball(.19, (0, -.3, 0), c, a, (.85, 1.9, .85)) for a in ar]
    f = Face(b, 0, -.6, 1.97, 1.15); return q, b, f, ar
def cup():
    q = empty(); b = empty((0, 0, 0), q); w, p = mat("FFFFFF", .15, emit=.1, coat=1), mat("FF9DB5", .3, coat=.6)
    cyl(.72, .1, (0, 0, .28), w, b, .04); cyl(.42, 1.15, (0, 0, .9), w, b, .06, r2=.66); cyl(.645, .13, (0, 0, 1.36), p, b, .02, r2=.66); cyl(.58, .03, (0, 0, 1.475), mat("9B5B36", .2), b, 0)
    bpy.ops.mesh.primitive_torus_add(major_radius=.27, minor_radius=.065, location=(.72, .05, .95), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, w, b)
    [ball(.15, (s * .24, -.05, .12), p, q, (1, 1.3, .7)) for s in (-1, 1)]; return q, b, Face(b, 0, -.56, .95, 1.15)
BEAR, CUP = bear(), cup(); STM = dots(5, .12, glow("FFFFFF", .5))
SPOT = bpy.data.lights.new("sp", "SPOT"); SPOT.spot_size = .62; SPOT.spot_blend = .5; SPOT.color = (1, .84, .62); SPOT.shadow_soft_size = .3; so = bpy.data.objects.new("sp", SPOT); sc.collection.objects.link(so); so.location = (0, 1.6, 9.5); so.rotation_euler = (-.03, 0, 0)
# 拍子の足あと：左=4、右=3
FM = []; FT = []
for n, (cx, pts) in enumerate(((-1.35, [(-.62, .62), (.62, .62), (.62, -.62), (-.62, -.62)]), (1.4, [(0, .72), (.72, -.5), (-.72, -.5)]))):
    for k, (x, y) in enumerate(pts):
        m = glow(("FF9A7A", "FF9A7B", "FF9A7C", "FF9A7D", "7FE6D0", "7FE6D1", "7FE6D2")[n * 4 + k], 2); o = empty((cx * 1.0 + x, .4 + y, .03)); cyl(.4, .05, (0, 0, 0), m, o, 0, v=36); text(str(k + 1), .5, (0, 0, .06), EYE, o, (0, 0, 0)); FM.append(m); FT.append((o, n, k))
# スコットランドのひつじ・映写機・スクリーン
SHE = empty((-3.4, 2.4, 0)); SH = empty((0, 0, 0), SHE); wl = mat("FFF8EC", .95, emit=.08)
ball(.75, (0, .1, 1.05), wl, SH, (1.05, .95, .95), 28)
for i in range(16): a = i * 2.4; z = -.8 + i * .105; r = math.sqrt(1 - z * z) * .62; ball(.27, (r * math.cos(a), .1 + r * math.sin(a), 1.05 + z * .55), wl, SH, seg=14)
ball(.43, (0, -.62, 1.35), mat("5A4650", .7), SH, (1, .85, 1.05), 28); SHF = Face(SH, 0, -.98, 1.35, .9, ink=mat("FFFFFE", .3, emit=.4)); [ball(.24, (x, -.5, 1.78), wl, SH, seg=14) for x in (-.18, .02, .2)]
TA, TBB = mat("C23B4A", .8), mat("2E5A48", .8)
for i in range(14): a = TAU * i / 14; box((.27, .2, .26), (.52 * math.cos(a), -.42 + .47 * math.sin(a), .93), (TA, TBB)[i % 2], SH, .05).rotation_euler = (0, 0, a + math.pi / 2)
for i in range(5): box((.26, .12, .2), (.32, -.95, .82 - i * .16), (TA, TBB)[i % 2], SH, .03)
[cyl(.1, .4, (x, y, .2), mat("5A4650", .7), SHE, v=12) for x in (-.3, .3) for y in (-.2, .4)]
SCR = empty((2.5, 12.0, 4.6)); box((7.4, .2, 5.0), (0, .12, 0), mat("4A3350", .7), SCR); SCM = mat("FFF0D0", .8, emit=.001); box((6.8, .1, 4.4), (0, 0, 0), SCM, SCR, 0)
SIL = empty((0, -.1, -1.0), SCR); dk = mat("3B2A44", 1)
for s in (-1, 1): ball(.36, (s * .42, 0, 1.75), dk, SIL, (1, .1, 1.1)); prism([(s * .42 - (.42 if s < 0 else .85), -.9), (s * .42 + (.42 if s < 0 else .85), -.9), (s * .42 + .25, 1.35), (s * .42 - .25, 1.35)], .05, (0, 0, 0), dk, SIL, .02)
box((1.2, .05, .14), (0, 0, 1.0), dk, SIL, .02); [box((.3, .06, .22), (-3.15 + i * .7, -.06, z), dk, SCR, .02) for i in range(10) for z in (-2.0, 2.0)]
PRJ = empty((-3.3, 1.2, 0)); PB = empty((0, 0, 0), PRJ); MT = mat("6B7A8F", .35, .3); box((1.0, 1.3, 1.0), (0, 0, 1.6), MT, PB, .12); cyl(.3, .5, (.15, .85, 1.7), EYE, PB, .03, (math.pi / 2, 0, 0)); [line([(0, 0, 1.2), (.6 * math.cos(a), .6 * math.sin(a), 0)], .05, TRUNK, PRJ) for a in (.5, 2.6, 4.7)]
REEL = [empty((0, y, z), PB) for y, z in ((.4, 2.55), (-.6, 2.4))]; [cyl(.52, .14, (0, 0, 0), mat("C98F5A", .4, .3), r, .02, (0, math.pi / 2, 0)) for r in REEL]; [cyl(.12, .16, (0, .28 * math.cos(a), .28 * math.sin(a)), EYE, r, 0, (0, math.pi / 2, 0), 14) for r in REEL for a in (0, TAU / 3, 2 * TAU / 3)]; PF = Face(PB, 0, -.66, 1.62, 1.05)
BM = bpy.data.materials.new("beam"); BM.use_nodes = True; bn = BM.node_tree; bn.nodes.clear(); o_, tr, em, mi = bn.nodes.new("ShaderNodeOutputMaterial"), bn.nodes.new("ShaderNodeBsdfTransparent"), bn.nodes.new("ShaderNodeEmission"), bn.nodes.new("ShaderNodeAddShader")
em.inputs[0].default_value = (1, .85, .6, 1); em.inputs[1].default_value = .07; bn.links.new(tr.outputs[0], mi.inputs[0]); bn.links.new(em.outputs[0], mi.inputs[1]); bn.links.new(mi.outputs[0], o_.inputs[0]); BM.cycles.emission_sampling = "NONE"
P0 = (-1.75, 1.75, 1.75); C4 = [(-.8, 11.9, 2.5), (5.8, 11.9, 2.5), (5.8, 11.9, 6.7), (-.8, 11.9, 6.7)]; me = bpy.data.meshes.new("b"); me.from_pydata([P0] + C4, [], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1)]); BEAM = bpy.data.objects.new("b", me); sc.collection.objects.link(BEAM); me.materials.append(BM); BEAM.visible_shadow = BEAM.visible_diffuse = False
# お客さん
FOLK = [person(c, h, k, b) for c, h, k, b in (("5B8DEF", "3A2A22", 1, False), ("FF8FA8", "5B3A29", .95, True), ("7BC29A", "2A211C", .72, False), ("F2B24C", "6B4636", 1.02, False), ("A98BE0", "E9E6EE", .95, True))]
PX = [(-1.9, 3.2), (.2, 1.6), (1.1, 1.0), (2.3, 4.0), (-.6, 6.2)]
for i, f in enumerate(FOLK):
    if i in (0, 1, 3): box((.5, .28, .55), (.68, -.1, .55), COL[(i * 2) % 7], f[1], .04); line([(.5, -.1, .82), (.55, -.1, 1.02), (.8, -.1, 1.02), (.86, -.1, .82)], .025, WHITE, f[1])
# 音符・ほたる
NOTE = []; 
for i in range(12):
    q = empty(); m = glow(("FFD98A", "FFB4C4", "A6E8FF")[i % 3], .95); ball(.17, (0, 0, 0), m, q, (1.25, .7, .95), 14); cyl(.032, .72, (.17, 0, .36), m, q, 0, v=8); box((.26, .05, .1), (.29, 0, .68), m, q, .02).rotation_euler = (0, .5, 0); NOTE.append(q)
FFLY = dots(34, .06, glow("D8FF8A", 4)); FP = [(rr.uniform(-6, 6), rr.uniform(-2, 16), rr.uniform(.6, 6), rr.uniform(0, 6)) for _ in FFLY]

BACK = s6 + D[6] * .74                                    # また灯りがつく
OFF = [.55 + k * .55 for k in range(4)]                    # 冒頭、奥の灯りから消える時刻
BEAT4 = [s2 + .5 + k * .34 for k in range(4)]; w_ = s2 + D[2] * .5; BEAT3 = [w_ + .3 + k * .28 for k in range(6)]
LAST = s6 + D[6] * .36
json.dump(dict(off=OFF, b4=BEAT4, b3=BEAT3, last=LAST, back=BACK, exit=s4 + .4), open(f"{W}/events.json", "w"))
def V(*a): return (a[:3], a[3:])
def camera(t):
    u = lambda a, b: cl((t - a) / (b - a)); lp = 1.4 * math.sin(math.pi * u(0, s1))
    A0 = V(0, 9, 3.45, -.5, -13.5, 3.5)
    shots = [(-1, V(0, 9, 3.45, -.5 + .8 * u(0, s1), -13.5 + 2.6 * u(0, s1), 3.5)),
        (s1 - .4, V(0, .6, 1.75, -3.4 + 5.6 * u(s1 - .4, s2), -9.6 + .5 * u(s1, s2), 2.7)),
        (s2 - .4, V(0, 1.3, 1.0, .9 - 1.8 * u(s2 - .4, s3), -9.2, 7.2)),
        (s3 - .4, V(-3.0, 2.0, 1.75, -3.9 + .9 * u(s3 - .4, s3 + 2), -7.0, 2.3)),
        (s3 + D[3] * .44, V(.6, 9, 3.6, -1.4 - 1.0 * u(s3 + 2, s4), -9.6, 2.4)),
        (s4 - .5, V(0, 8, 3.2, 2.0 - 1.8 * u(s4 - .5, s5), -10.4 + 1.5 * u(s4, s5), 4.6)),
        (s5 - .3, V(0, 16, 2.7, 0, -8.9 + 7.4 * u(s5 - .3, s6 + .3), 3.0)),
        (s6 - .1, V(0, 12, 3.2 , -1.8 + 1.6 * u(s6, BACK), -7.5 - 2.6 * u(s6, BACK), 3.1)), (BACK - .25, A0)]
    v = shots[0][1]
    for a, w in shots[1:]: k = ease(t, a, 1.0 if a < BACK - .3 else END - a - .02); v = (mix(v[0], w[0], k), mix(v[1], w[1], k))
    return v
SKYN = [(0, "dusk", 0)]
def lamp(j, t):
    """j列目の明るさ（0=手前）"""
    if t < s4 - .6:
        k = ROWS - 1 - j; v = 1 - ease(t, OFF[k], .25) if k < 4 else 1 - .72 * ease(t, s1 - .5, .7)
        return max(v, .0) if t < s3 - .2 or k >= 4 else v
    v = .75 * ease(t, s4 - .6, .5) * (1 - ease(t, s5 + .3 + (ROWS - 1 - j) * .32 if j else LAST, .3))
    return max(v, ease(t, BACK + (ROWS - 1 - j) * .11, .2))
def update(t):
    tg, ps = camera(t); look(tg, ps); sky(t, SKYN); STARS.hide_render = True; sun_l.energy = .0; fill_l.energy = .16; bg.inputs[1].default_value = .42
    tot = 0
    for j, (m, ls) in enumerate(LAMP): v = lamp(j, t); tot += v; strength(m, .03 + 3.2 * v); [setattr(l.data, "energy", 330 * v) for l in ls]
    dn = (ease(t, s1 - .5, .6) - ease(t, s3 - .5, .5)); en = ease(t, LAST - .1, .5) - ease(t, BACK, .3); sg = ease(t, s3 - .4, .5) - ease(t, s4 - .6, .4); so.location = (0 - 2.6 * sg, 1.6 - 1.2 * sg, 8.7)
    SPOT.energy = 4200 * dn + 2600 * en + 2600 * sg
    # ふたりのワルツ：3拍で1回ゆれる
    b3 = END / 48; ph = t / b3
    dancing = s1 - .6 < t < s3 - .1 or t > s6 - .3 or t < s1
    if t < s1 - .1 or t > s6 - .3 and True: c = (0, 3.2)
    if s1 - .5 < t < s2 - .1: c = (0, .6)
    if s2 - .4 <= t < s3: c = (0, 4.2)
    e1 = ease(t, s1 - .6, .8) * (t < s6 - .3); c = mix((0, 3.2), (0, .6), e1); c = mix(c, (0, 4.3), ease(t, s2 - .5, .7) * (t < s6 - .3))
    a = TAU * ph / 12; r = .78
    for i, (q, f) in enumerate(((BEAR[0], BEAR[2]), (CUP[0], CUP[2]))):
        s = 1 if i else -1; ang = .55 * math.sin(a) ; x, y = c[0] + s * r * math.cos(ang), c[1] + s * r * math.sin(ang)
        q.location = (x, y, .1 * abs(math.sin(math.pi * ph / 1.0)) * (1.6 if int(ph) % 3 == 0 else .7)) if dancing else HIDE
        q.rotation_euler = (0, .13 * math.sin(TAU * ph / 6), -s * .45 + .25 * math.sin(a)); f.set(t, ph=i)
    for k, h in enumerate(BEAR[3]): h.rotation_euler = (.5 + .2 * math.sin(TAU * ph / 6), 0, .5 if k else -.3)
    for i, o in enumerate(STM): k = (t * .6 + i / 5) % 1; p = CUP[0].location; o.location = (p[0] + .12 * math.sin(k * 7 + i), p[1], 1.6 + k * .9 + p[2]) if dancing else HIDE; o.scale = (math.sin(math.pi * k) + .01,) * 3
    # スピーカーと音符
    SPK.scale = (1 + .04 * math.sin(TAU * ph / 1.5),) * 3; SPK.rotation_euler = (.12, .05 * math.sin(TAU * ph / 6), .25); SF.set(t, ph=2)
    if s2 - .3 < t < s4 - .5: SPK.location = HIDE
    else: SPK.location = (-2.9, 6.2, 5.0)
    for i, o in enumerate(NOTE):
        k = (t * 6 / END + i / 12) % 1; o.location = (-2.5 + 5.0 * k + .5 * math.sin(k * 9 + i), 5.6 - 6.0 * k, 4.8 - 1.4 * k + .5 * math.sin(k * 12 + i)); o.scale = (.85 * math.sin(math.pi * k) + .01,) * 3; o.rotation_euler = (0, .3 * math.sin(k * 14), .2)
        if s2 - .3 < t < s4 - .4: o.location = HIDE
    # 足あと
    for (o, n, k), m in zip(FT, FM):
        ts = BEAT4 if n == 0 else BEAT3; L = 0
        for i, b in enumerate(ts):
            if i % (4 if n == 0 else 3) == k: L = max(L, cl(1 - (t - b) / .75) if t >= b else 0)
        show = s2 - .25 < t < s3 - .1 and (n == 0 or t > w_ - .1); strength(m, .12 + 2.6 * L); u = back(t, (s2 - .1 if n == 0 else w_ - .1) + k * .06, .3) * (1 + .25 * L); o.location.z = .06 if show else -5; o.scale = (max(.01, u),) * 3
    # ひつじ → 映写機
    sh = s3 - .5 < t < s3 + D[3] * .5 + .3; g = ease(t, s3 + D[3] * .44, .5); SHE.location = (-3.0 - 3.0 * g, 1.2, 0) if sh else HIDE; SH.location.z = .1 * abs(math.sin(math.pi * ph)); SH.rotation_euler = (0, .1 * math.sin(TAU * ph / 6), .2); SHF.set(t, ph=1)
    pr = s3 + D[3] * .36 < t < s4 - .1; PRJ.location = (-2.35, .6, 0) if pr else HIDE; PB.rotation_euler.z = -.45; PF.set(t, ph=3); [setattr(r_, "rotation_euler", (t * 5, 0, 0)) for r_ in REEL]
    sr = ease(t, s3 + D[3] * .3, .6) * (1 - ease(t, s4 - .5, .45)); SCR.location.z = 4.6 + 8.5 * (1 - sr); SCR.location.y = 12.0; lit = pr and t > s3 + D[3] * .5
    fl = .9 + .1 * math.sin(t * 37); strength(SCM, .5 * fl if lit else .02); BEAM.hide_render = not lit; em.inputs[1].default_value = .06 * fl; SIL.scale = (1.15,) * 3
    SIL.rotation_euler = (0, .1 * math.sin(TAU * ph / 6), 0); SIL.location.x = .7 * math.sin(TAU * ph / 12); SIL.location.y = -.1 if lit else .3
    # お客さんは出口へ
    for i, f in enumerate(FOLK):
        x, y = PX[i]; a0 = s4 + 1.5 + .22 * (4 - i); go = ease(t, a0, .6); y2 = y + max(0, t - a0) * 5.2 * go; vis = s4 - .55 < t and y2 < YB + 9 and t < s6 + 1.2
        x2 = mix((x,), (x * .45,), cl((y2 - y) / 14))[0]; f[0].location = (x2, y2, 0) if vis else HIDE; walk(f, t * 1.1, .15 + .85 * go, i * 1.7); f[0].rotation_euler.z = mix((.4 * math.sin(i * 2),), (math.pi,), ease(t, a0 - .35, .6))[0]
    d = ease(t, s5 - .4, .7) - ease(t, s6 + 1.0, .7); [setattr(h, "rotation_euler", (0, 0, -q * 1.45 * d)) for h, q in DOOR]
    strength(SIGN, 2.2 + 1.2 * math.sin(t * 5) * (s4 < t < s6))
    for o, (x, y, z, h) in zip(FFLY, FP):
        o.location = (x + .5 * math.sin(TAU * 4 * t / END + h), y, z + .4 * math.sin(TAU * 5 * t / END + h * 2)); on = max(0, math.sin(TAU * 9 * t / END + h * 3)); o.scale = (on + .01,) * 3
        if s2 - .3 < t < s6 - .2: o.location = HIDE
run(update, dict(sheep=(-3.0, 1.2, 2.7)))
