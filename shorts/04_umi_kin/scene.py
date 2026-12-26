"""海に溶けた金：1億トンの海水の立方体 → 1gの金 → ドーム80杯 → 百年前の船 → 天秤"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from sea import *
import sea as SEAM

# 金の粒
def nugget(r, m=GOLD):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=r); o = bpy.context.object; g = np.random.default_rng(3); ph = g.random((6, 3)) * 6.28; k = g.normal(0, 5.2, (6, 3)) / r
    for v in o.data.vertices:
        c = np.array(v.co); v.co *= 1 + .05 * sum(math.sin(float(k[i] @ c) * .6 + ph[i][0]) for i in range(6))
    return fin(o, m)
NUG = nugget(.36); GP = Vector((3.0, -24, 5.2))
# 1億トン＝一辺約460mの海水
s = NT("water"); P, X3 = s.xyz(); nz = s.noise(P, .03, 5); b = s.n("Bump"); s.put(nz, b.inputs["Height"]); b.inputs["Distance"].default_value = 18; b.inputs["Strength"].default_value = .5; s.put(b.outputs[0], s.p.inputs["Normal"])
s.put(s.mix(s.step(X3[2], 0., 470.), srgb("0E4A5E"), srgb("3FA3AE")), s.p.inputs["Base Color"]); s.p.inputs["Roughness"].default_value = .12; s.p.inputs["Alpha"].default_value = .9
s.put(s.mix(s.step(nz, .4, .7), srgb("0E5A6C"), srgb("7FD6D2")), s.p.inputs["Emission Color"]); s.p.inputs["Emission Strength"].default_value = .22
WAT = box((1, 1, 1), (0, 0, 0), s.m, bevel=.018); WC = Vector((60, 335, 0))
# ドーム80個（直径約200m）
DW, DB = mat("F7F4EC", .5, emit=.06), mat("2F7F92", .2, emit=.05)
bpy.ops.mesh.primitive_uv_sphere_add(radius=100, segments=40, ring_count=20); d0 = fin(bpy.context.object, DW); d0.scale = (1, 1, .42); bpy.ops.object.transform_apply(location=False, rotation=False)
base = cyl(101, 26, (0, 0, 8), DB, v=40, bevel=3); rb = [line([(100.5 * math.cos(a) * math.cos(e), 100.5 * math.sin(a) * math.cos(e), 42.5 * math.sin(e)) for e in np.linspace(0, math.pi, 25)], 1.1, mat("C9C2B4", .6)) for a in np.linspace(0, math.pi, 7)[:-1]]
for o in rb: o.select_set(True)
bpy.ops.object.select_all(action="DESELECT")
for o in rb: o.select_set(True); bpy.context.view_layer.objects.active = o
bpy.ops.object.convert(target="MESH")
for o in (d0, base): o.select_set(True)
bpy.context.view_layer.objects.active = base; bpy.ops.object.convert(target="MESH"); bpy.context.view_layer.objects.active = d0; bpy.ops.object.join(); d0.hide_render = True
DOME = []
for j in range(10):
    for i in range(8):
        q = bpy.data.objects.new("d", d0.data); sc.collection.objects.link(q); q.location = ((i - 3.5) * 232, 700 + j * 250, 0); DOME.append(q)
# 百年前の船
SHIP = empty(); HU, HR, SW, WD_ = mat("20242B", .45), mat("7A2A22", .6), mat("E9E0CF", .5), mat("7A4E2E", .6)
def hull(L, w, h, m, z):
    n = 20; vs = []; fs = []
    for i in range(n + 1):
        u = i / n * 2 - 1; ww = w * (1 - abs(u) ** (3.2 if u < 0 else 2.4)) ** .6 + .05; up = h + 1.1 * abs(u) ** 3
        vs += [(u * L * .96, -ww * .72, z), (u * L * .96, ww * .72, z), (u * L, ww, z + up), (u * L, -ww, z + up)]
    for i in range(n):
        for k in range(4): a = i * 4; fs.append((a + k, a + (k + 1) % 4, a + 4 + (k + 1) % 4, a + 4 + k))
    fs += [(3, 2, 1, 0), tuple(n * 4 + k for k in range(4))]
    me = bpy.data.meshes.new("h"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("h", me); sc.collection.objects.link(o); fin(o, m, SHIP, .06)
hull(20, 3.1, 3.2, HU, .3); hull(19.4, 2.7, 1.2, HR, -.9)
box((17, 4.6, 2.0), (-1, 0, 4.3), SW, SHIP, .1); box((11, 3.8, 1.7), (-.5, 0, 6.1), SW, SHIP, .1); box((3.2, 4.4, 1.6), (4.6, 0, 7.6), SW, SHIP, .1)
for i in range(11): cyl(.26, .1, (-8 + i * 1.4, -2.33, 4.4), mat("FFCF7A", .4, emit=1.6), SHIP, .02, (math.pi / 2, 0, 0), 16)
for i in range(7): box((.7, .1, .6), (-5 + i * 1.5, -1.93, 6.2), mat("FFCF7A", .4, emit=1.6), SHIP, .02)
cyl(1.0, 5.6, (-1.6, 0, 9.4), mat("B8862E", .5), SHIP, .08); cyl(1.04, 1.1, (-1.6, 0, 11.8), HU, SHIP, .05)
for x in (-13, 11.5): cyl(.17, 13, (x, 0, 9), WD_, SHIP, .02); line([(x, 0, 15), (-1.6 if x < 0 else 4.6, 0, 9)], .035, HU, SHIP)
line([(11.5, 0, 15), (19.6, 0, 4.7)], .035, HU, SHIP); line([(-13, 0, 15), (-19.5, 0, 4.7)], .035, HU, SHIP)
s = NT("smoke"); fc = s.n("LayerWeight", .35).outputs["Facing"]; s.put(srgb("B7A3B0"), s.p.inputs["Base Color"]); s.p.inputs["Roughness"].default_value = 1
s.put(s.math("MULTIPLY", s.math("POWER", s.math("SUBTRACT", 1., fc), 1.6), .38), s.p.inputs["Alpha"]); SM = [ball(1, HIDE, s.m, seg=20) for _ in range(26)]
SX = Vector((-75, 34, 0)); SHIP.rotation_euler = (0, 0, .42)
# 手前の机とフラスコ
TB = empty((-75, -20.1, 3.55)); [box((8, .33, .14), (0, -.75 + i * .345, 0), mat("6A4228", .55), TB, .02) for i in range(6)]
s = NT("glass"); s.p.inputs["Base Color"].default_value = srgb("DDF3F0"); s.p.inputs["Roughness"].default_value = .04; s.p.inputs["Alpha"].default_value = .2; s.p.inputs["Specular IOR Level"].default_value = 1.; GLS = s.m
def lathe(prof, m, parent, n=48):
    vs = [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z) for r, z in prof for k in range(n)]
    fs = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(prof) - 1) for k in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("l", me); sc.collection.objects.link(o); return fin(o, m, parent)
FL = empty((-.95, .1, .07), TB); lathe([(0, 0), (.42, .0), (.46, .05), (.44, .13), (.15, .8), (.13, .9), (.13, 1.2), (.17, 1.23), (.17, 1.26)], GLS, FL)
lathe([(0, .02), (.41, .02), (.44, .06), (.42, .13), (.315, .37), (0, .37)], mat("2D7F92", .1, coat=1, emit=.12), FL)
FD = [ball(.022, (0, 0, 0), GLOWG, FL, seg=8) for _ in range(26)]; fr = r3.random((26, 3))
BK = empty((.75, .25, .07), TB); BK.rotation_euler = (0, 0, .25)
for i, c in enumerate(("7C2D2D", "2E4A5A", "8A6A34")): box((1.0, .72, .15), (0, 0, .08 + i * .16), mat(c, .7), BK, .02).rotation_euler = (0, 0, i * .13); 
for i in range(3): box((.96, .7, .1), (.015, -.02, .08 + i * .16), mat("E8DCC0", .8), BK, .0).rotation_euler = (0, 0, i * .13)
# 見込みの金（一辺10）→ 実際（一辺1＝体積1000分の1）
EXP = box((1, 1, 1), (0, 0, 0), GOLD, bevel=.03); EP = Vector((-66, 14, 0))
# 天秤
BAL = empty((1.5, -13, 0)); BR = mat("8C6A34", .3, .9); IR = mat("33353C", .4, .7)
cyl(.32, 12.5, (0, 0, 5), BR, BAL, .05); ball(.55, (0, 0, 11.4), BR, BAL); cyl(1.7, .9, (0, 0, .5), BR, BAL, .2)
BEAM = empty((0, 0, 11.0), BAL); o = box((11, .34, .42), (0, 0, 0), BR, BEAM, .08)
PAN = []
for q in (-1, 1):
    e = empty((0, 0, 0), BAL); PAN.append(e)
    for a in (0, 2.09, 4.19): line([(0, 0, 0), (2.1 * math.cos(a + .5), 2.1 * math.sin(a + .5), -4.4)], .035, BR, e)
    lathe([(0, -4.75), (1.3, -4.7), (2.15, -4.4), (2.2, -4.36), (2.1, -4.36), (1.2, -4.62), (0, -4.66)], BR, e)
for x, y, z, k in ((-.75, 0, -4.6, .85), (.8, .1, -4.6, .75), (.0, -.35, -3.1, .7)): cyl(.8 * k, 1.5 * k, (x, y, z + .75 * k), IR, PAN[0], .1); cyl(.3 * k, .4 * k, (x, y, z + 1.7 * k), IR, PAN[0], .06)
NG2 = nugget(.62); NG2.parent = PAN[1]; NG2.location = (0, 0, -4.05)
# 舞い上がる金の粒
DU = [ball(.05, HIDE, GLOWG, seg=6) for _ in range(150)]; dr = r3.random((150, 4))

C0 = ((4.6, 0, 9.3), (6.5, -36, 2.7)); C0b = ((4.6, 0, 9.4), (6.1, -32, 2.9))
FAR = ((55, 300, 175), (0, -760, 95)); FAR2 = ((55, 300, 180), (0, -800, 105)); G1 = ((3.0, -24, 5.05), (3.2, -27.3, 5.0))
AIR = ((0, 1900, 0), (0, -300, 1210)); AIR2 = ((0, 1960, 0), (0, -230, 1240))
CS = ((-75, 30, 7.2), (-75.2, -24.6, 5.0)); CS2 = ((-75, 30, 7.5), (-75.1, -24.0, 5.05)); CE = ((-70, 30, 8.5), (-71, -17, 6.0)); CB = ((1.5, -10, 8.6), (2.2, -39, 5.2)); CB2 = ((1.5, -10, 8.4), (.9, -36.5, 5.6))
f = lambda i, k: S[i] + D[i] * k
SHR = f(1, .60); YEN = f(2, .64); CUT = f(4, .40); GONE = f(4, .70); TIP = f(5, .62); PLAIN = f(6, .52)
json.dump(dict(shr=SHR, yen=YEN, cut=CUT, gone=GONE, tip=TIP, plain=PLAIN, dome=f(2, -.02)), open(f"{W}/events.json", "w"))
SHOTS = [(0, C0, C0b), (S[1] - .12, None, None), (f(2, -.03), AIR, AIR2), (S[3] - .12, CS, CS2), (S[4] - .1, CE, CE), (S[5] - .1, CB, CB2), (S[6] - .1, None, None)]
def lerpc(a, b, e): return mix(a[0], b[0], e), mix(a[1], b[1], e)
def camera(t):
    if t < S[1] - .12: return lerpc(C0, C0b, t / S[1])
    if t < SHR: return lerpc(lerpc(C0b, FAR, ease(t, S[1] - .12, 1.25)), FAR2, ease(t, S[1] + 1.1, 2))
    if t < S[2] - .1: return lerpc(FAR2, G1, 1 - (1 - ease(t, SHR + .1, 1.0)) ** 2.2)
    if t < YEN - .1: return lerpc(AIR, AIR2, (t - S[2]) / 2.5)
    if t < S[3] - .12: a = lerpc(G1, ((3.0, -24, 5.05), (2.6, -26.6, 5.05)), ease(t, YEN - .1, 1.6)); return a
    if t < S[4] - .1: return lerpc(CS, CS2, ease(t, S[3], 5.6))
    if t < S[5] - .1: return lerpc(CS2, CE, ease(t, S[4] - .1, .8))
    if t < S[6] - .1: return lerpc(CB, CB2, (t - S[5]) / 5)
    return lerpc(((4.6, 0, 9.8), (7.6, -47, 5.5)), C0, ease(t, S[6] - .1, END - S[6]))

def update(t):
    look(*camera(t)); RIP.clear()
    gr = 0
    if t < S[2]: gr = 9 + 150 * cl(t / 1.5) ** 1.5 if t < S[1] + .3 else max(0, 159 * (1 - ease(t, S[1] + .1, 1.1)))
    if t > S[6] - .1: gr = 260 * (1 - ease(t, PLAIN - .25, 1.1))
    SEAM.sea(t, gr) if not SEAM.ANCHOR_ONLY[0] else None
    # 金の粒子
    for o, (a, b, c, d) in zip(DU, dr):
        on = t < S[1] + .8 or t > S[6]
        u = (t * (.16 + .1 * d) + a) % 1; k = (1 - ease(t, PLAIN - .2, .9)) if t > S[6] else 1 - ease(t, S[1] + .1, .7)
        o.location = (-9 + 26 * b + .5 * math.sin(t * 1.3 + a * 9), -26 + 30 * c, u * 15) if on and k > .01 else HIDE
        q = (.5 + d) * math.sin(math.pi * u) * max(k, .01) * .95; o.scale = (q,) * 3
    # 海水の立方体
    e = back(t, S[1] + .15, 1.2); sh = ease(t, SHR, .75)
    vis = S[1] + .1 < t < SHR + .8; WAT.hide_render = not vis; k = max(.002, 1 - sh)
    WAT.scale = (464 * k,) * 3; c = Vector((WC.x, WC.y, 232 - 470 * (1 - min(e, 1.02)))); WAT.location = c.lerp(GP, sh); WAT.rotation_euler = (0, 0, .32 + sh * 2.2)
    # 1g
    g1 = back(t, SHR + .55, .4) if t < S[2] - .1 else (1 if YEN - .1 < t < S[3] - .12 else 0)
    NUG.location = GP + Vector((0, 0, .05 * math.sin(t * 2.2))) if g1 > 0 else HIDE; NUG.scale = (max(g1, .01) * .85,) * 3; NUG.rotation_euler = (.3, .2, t * 1.1)
    # ドーム
    for i, o in enumerate(DOME):
        e = back(t, S[2] - .1 + i * .017, .3) if S[2] - .1 <= t < YEN - .1 else 0
        o.hide_render = e <= .01; o.scale = (max(e, .01),) * 3
    # 船とフラスコ
    sp = S[3] - .12 <= t < S[5] - .1; go = ease(t, GONE, 1.4); u = t - S[3]
    SHIP.location = SX + Vector((u * 1.3 - 4 + go * 45, go * 900, .22 * math.sin(t * 1.4))) if sp else HIDE; SHIP.rotation_euler = (.012 * math.sin(t * 1.1), .012 * math.sin(t * .9), .42 + go * .8)
    SHIP.scale = (1 - .55 * go,) * 3
    for i, o in enumerate(SM):
        v = (t * .22 + i / 26) % 1; o.location = SHIP.location + Vector((-1.6 - v * 13 + .8 * math.sin(i * 2.1), -.7 - v * 3, 12.4 + v * 6.5)) if sp and go < .05 else HIDE; o.scale = ((.6 + v * 2.3) * math.sin(math.pi * min(1, v * 1.05)) ** .4 + .01,) * 3
    TB.location = (-75, -20.1, 3.55 - 7 * ease(t, S[4] - .15, .5)) if S[3] - .12 <= t < S[4] + .4 else HIDE
    for o, (a, b, c) in zip(FD, fr): v = (t * .3 + a) % 1; o.location = ((.435 - .12 * v) * math.cos(b * 6.28 + t), (.435 - .12 * v) * math.sin(b * 6.28 + t), .07 + .3 * v)
    # 見込みと実際
    e = back(t, S[4] + .05, .5); q = ease(t, CUT, .35); k = 10 * e * (1 - .9 * q)
    on = S[4] + .05 < t < S[5] - .1; EXP.location = EP + Vector((0, 0, 9 - 5.6 * q + .2 * math.sin(t * 1.8))) if on else HIDE; EXP.scale = (max(.01, k),) * 3; EXP.rotation_euler = (0, 0, .5 + t * .25)
    # 天秤
    on = S[5] - .1 <= t < S[6] - .1; BAL.location = (1.5, -13, 0) if on else HIDE
    a = .055 * math.sin((t - S[5]) * 2.6) * (1 - ease(t, TIP, .2)) + (.27 * back(t, TIP, .7) + .02 * math.sin((t - TIP) * 5) * math.exp(-max(0, t - TIP)) if t > TIP else 0)
    BEAM.rotation_euler = (0, -a, 0)
    for q_, e_ in zip((-1, 1), PAN): e_.location = (q_ * 5.3 * math.cos(a), 0, 11.0 + q_ * 5.3 * math.sin(a))
film(update, dict(grain=tuple(GP), torii=(0, 0, 17), ctop=(60, 100, 470), ship=lambda t: tuple(SHIP.matrix_world.translation), exp=lambda t: tuple(EXP.location), panl=lambda t: tuple(PAN[0].matrix_world @ Vector((0, 0, -5.4))), panr=lambda t: tuple(PAN[1].matrix_world @ Vector((0, 0, -5.4)))))
