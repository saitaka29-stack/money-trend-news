"""人類の金ぜんぶ：一辺22.6mの金の立方体が鳥居の横に落ちてくる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from sea import *
import sea as SEAM

SIDE = 22.6; CX, CY = 26.0, 5.0; G2 = gold_mat("g2", .22, .07); G3 = gold_mat("g3", .13, .05)
CUBE = empty(); nx, ny, nz = 4, 8, 12; bx, by, bz = SIDE / nx, SIDE / ny, SIDE / nz
def bar(sx, sy, sz, m, taper=.0, bevel=.09):
    bpy.ops.mesh.primitive_cube_add(size=1); o = bpy.context.object
    for v in o.data.vertices:
        k = 1 - taper * (v.co.z > 0); v.co = (v.co.x * sx * (1 - (1 - k) * .5), v.co.y * sy * k, v.co.z * sz)
    fin(o, m, None, bevel); bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="b"); o.location = HIDE; return o
B0, B1 = bar(bx * .985, by * .985, bz * .98, G2, .05), bar(by * .985, bx * .985, bz * .98, G2, .05)
for k in range(nz):
    lay = k % 2; a, b = (nx, ny) if not lay else (ny, nx); sx, sy = SIDE / a, SIDE / b; o = B0 if not lay else B1
    for i in range(a):
        for j in range(b):
            if 0 < i < a - 1 and 0 < j < b - 1 and k < nz - 1: continue
            q = bpy.data.objects.new("c", o.data); sc.collection.objects.link(q); q.parent = CUBE; q.location = ((i + .5) * sx - SIDE / 2, (j + .5) * sy - SIDE / 2, (k + .5) * bz)
            if r3.random() < .4: q.material_slots[0].link = "OBJECT"; q.material_slots[0].material = G3
box((SIDE * .96, SIDE * .96, SIDE * .95), (0, 0, SIDE * .485), G2, CUBE, 0)
# 飛んでくる指輪・金貨・延べ棒
bpy.ops.mesh.primitive_torus_add(major_radius=1.25, minor_radius=.24, major_segments=40, minor_segments=14); RG = fin(bpy.context.object, GOLD); RG.location = HIDE
ball(.42, (0, 0, 0), mat("BFEFFF", .05, coat=1, emit=.5), None, (1, 1, .8), 8); GEM = bpy.context.object; GEM.location = HIDE
CO = cyl(1.3, .26, HIDE, GOLD, bevel=.07); CI = cyl(.95, .3, HIDE, G2, bevel=.03); BR_ = bar(3.4, 1.5, .95, GOLD, .22, .1)
FLY = []
def dup(o, p=None): q = bpy.data.objects.new("f", o.data); sc.collection.objects.link(q); q.parent = p; return q
for i in range(84):
    kd = i * 3 // 84; e = empty(HIDE); dup([RG, CO, BR_][kd], e)
    if kd == 0: q = dup(GEM, e); q.location = (0, 1.5, 0); q.rotation_euler = (1.57, 0, 0)
    if kd == 1: dup(CI, e)
    FLY.append((e, kd, r3.random(6)))
# しぶき
WM = mat("E8EEF0", .25, emit=.25); DR = [ball(1, HIDE, WM, seg=8) for _ in range(230)]; dr = r3.random((230, 5))
# 値段の階段
PR = [box((2.1, 2.1, 1), HIDE, mat("FFDF8C", .4, emit=.85), bevel=.05) for _ in range(9)]
ADD = bar(3.6, 1.8, 1.2, GOLD, .2, .09)
# 小舟と灯り
def boat():
    H, LN, SKN, C1 = mat("4B3022", .7), mat("FFB95A", .4, emit=5), mat("E9B48C", .6), mat("2E3E66", .7)
    n = 12; vs = []; fs = []
    for i in range(n + 1):
        u = i / n * 2 - 1; w_ = .8 * (1 - abs(u) ** 2.6) + .04; z = .75 + .6 * abs(u) ** 3; vs += [(u * 2.9, -w_ * .6, -.2), (u * 2.9, w_ * .6, -.2), (u * 3.1, w_, z), (u * 3.1, -w_, z)]
    for i in range(n):
        for k in range(4): a = i * 4; fs.append((a + k, a + (k + 1) % 4, a + 4 + (k + 1) % 4, a + 4 + k))
    me = bpy.data.meshes.new("bt"); me.from_pydata(vs, [], fs + [(3, 2, 1, 0), tuple(n * 4 + k for k in range(4))]); me.update(); o = bpy.data.objects.new("bt", me); sc.collection.objects.link(o); fin(o, H)
    ps = [o, cyl(.06, 2.4, (2.2, 0, 2), H, v=8), ball(.5, (2.2, 0, 3.2), LN, None, (1, 1, 1.2), 12)]
    for x, c in ((-1.2, C1), (.4, mat("8C3B3B", .7))):
        ps += [ball(.42, (x, 0, 1.25), c, None, (1, 1, 1.5), 12), ball(.3, (x, 0, 2.1), SKN, seg=12)]
        ps += [line([(x, q * .3, 1.6), (x + .7, q * .45, 2.7)], .1, SKN) for q in (-1, 1)]
    bpy.ops.object.select_all(action="DESELECT")
    for p in ps: p.select_set(True); bpy.context.view_layer.objects.active = p
    bpy.ops.object.convert(target="MESH"); bpy.context.view_layer.objects.active = o; bpy.ops.object.join(); o.location = HIDE; return o
BT = boat(); BO = []
for i in range(150):
    a = i * 2.39996; r_ = 21 + 4.4 * math.sqrt(i * 2.2) + r3.random() * 3; x, y = CX + r_ * math.cos(a), CY + r_ * math.sin(a)
    if abs(x) < 10 and abs(y) < 8: continue
    BO.append((dup(BT), a, r_, r3.random()))
area((60, -60, 40), (CX, CY, 10), 30, 42000, (1, .8, .55))

f = lambda i, k: S[i] + D[i] * k
HIT = .30; UP = END - 1.0; ITEM = [f(2, 0), f(2, .17), f(2, .36)]; RISE = f(3, .32); STOP = f(3, .66); BOATS = S[4] - .1; HIGH = f(4, .72)
json.dump(dict(hit=HIT, up=UP, item=ITEM, rise=RISE, stop=STOP, boats=BOATS, high=HIGH), open(f"{W}/events.json", "w"))
C0 = ((14.5, 0, 12.5), (12, -68, 6)); C1 = ((14.5, 0, 12.5), (14.5, -76, 9)); C2 = ((20, 0, 17), (-6, -66, 15)); C2b = ((21, 0, 17), (4, -70, 17)); C3 = ((10, 4, 17), (12, -84, 10))
C4 = ((21, 2, 9), (2, -84, 44)); C4b = ((23, 4, 9), (14, -74, 38)); C5 = ((25, 0, 17.5), (39, -36, 2.0)); C5b = ((25, 0, 17.8), (36, -40, 2.4))
def lerpc(a, b, e): return mix(a[0], b[0], e), mix(a[1], b[1], e)
def camera(t):
    if t < S[1]: return lerpc(C0, ((14.5, 0, 12.5), (12.6, -66, 6.2)), t / S[1])
    if t < S[2] - .1: return lerpc(((14.5, 0, 12.5), (12.6, -66, 6.2)), C1, ease(t, S[1], 1.4))
    if t < S[3] - .1: return lerpc(lerpc(C1, C2, ease(t, S[2] - .1, .9)), C2b, ease(t, S[2] + .8, 4))
    if t < S[4] - .1: return lerpc(C2b, C3, ease(t, S[3] - .1, .8))
    if t < S[5] - .1: return lerpc(C4, C4b, (t - S[4]) / 4)
    if t < S[6] - .1: return lerpc(C5, C5b, (t - S[5]) / 1.7)
    return lerpc(((15, 0, 13), (15, -80, 12)), C0, ease(t, S[6] - .1, END - S[6]))
def cube_z(t):
    if t < HIT: return 11 * (1 - (t / HIT) ** 1.6) - 1.0 * (t / HIT)
    if t > UP: return 11 * ease(t, UP, END - UP + .02)
    u = t - HIT; return -1.6 * math.exp(-u * 2.6) * math.cos(u * 6.5)
def update(t):
    look(*camera(t)); RIP[:] = [(HIT, CX, CY, 3.2), (HIT + .25, CX, CY, 2.0), (UP + .1, CX, CY, .8)]
    SEAM.sea(t) if not SEAM.ANCHOR_ONLY[0] else None
    pul = sum(.012 * math.exp(-((t - a - .75) / .16) ** 2) for a in ITEM)
    CUBE.location = (CX, CY, cube_z(t)); CUBE.scale = (1 + pul,) * 3; CUBE.rotation_euler = (0, 0, .30)
    # しぶき
    for i, (o, (a, b, c, d, e)) in enumerate(zip(DR, dr)):
        t0 = HIT if i < 200 else UP + b * .5; u = t - t0 - b * .06; ang = a * 6.283; big = i < 200; r0 = 13.5
        if 0 < u < 2.6:
            v = (4 + 9 * c, 9 + 17 * d) if big else (0, 0); z = v[1] * u - 9.8 * u * u if big else (cube_z(t) - 4.9 * (u % .8) ** 2)
            rr = r0 + v[0] * u; o.location = (CX + rr * math.cos(ang), CY + rr * math.sin(ang), z); k = (.2 + .75 * e ** 2) * (1 if big else .5) * (1 - u / 3); o.scale = (k, k, k * 1.25) if z > -.5 else (.001,) * 3
        else: o.location = HIDE
    # 飛んでくる物
    for i, (o, kd, q) in enumerate(FLY):
        a = ITEM[kd] - .15 + q[0] * .85; u = (t - a) / 1.15
        if 0 < u < 1:
            v = u * u * (3 - 2 * u); p0 = Vector((-20 + 60 * q[1], -26 + 22 * q[2], 36 + 14 * q[3])); p1 = Vector((CX + 9 * (q[4] - .5), CY, 17 + 4 * q[5])); mid = Vector((-6 + 34 * q[1], -24, 20 + 10 * q[2]))
            o.location = p0.lerp(mid, v).lerp(mid.lerp(p1, v), v); o.rotation_euler = (q[1] * 6 + t * 3, q[2] * 6, q[3] * 6 + t * 2.4); o.scale = ((1 - .55 * max(0, v - .7) / .3) * (1.0 if kd != 2 else 1.1),) * 3
        else: o.location = HIDE
    # 値段の階段
    for i, o in enumerate(PR):
        h = (3 + 3.7 * i + (1.2 if i % 3 == 1 else 0)) * back(t, RISE + i * .1, .35); on = RISE < t < S[4] - .1 and h > .05
        o.location = (-15.5 + i * 2.75, 16, h / 2 - .1) if on else HIDE; o.scale = (1, 1, max(h, .05))
    e = ease(t, STOP - .1, 1.1); ADD.location = (CX - 2, CY - 3, SIDE + .3 + 9 * (1 - e)) if STOP - .1 < t < S[4] - .1 else HIDE
    # 小舟
    for i, (o, a, r_, q) in enumerate(BO):
        if BOATS <= t < S[5] - .1:
            rr = r_ + 34 * (1 - ease(t, BOATS - .3, 3.2)) * (.6 + q); aa = a + .10 * (1 - ease(t, BOATS, 3)); x, y = CX + rr * math.cos(aa), CY + rr * math.sin(aa)
            o.location = (x, y, float(sea_z(x, y, t)) + .1); o.scale = (1.35,) * 3; o.rotation_euler = (.05 * math.sin(t * 2 + i), .04 * math.sin(t * 1.7 + i), aa + math.pi)
        else: o.location = HIDE
R_ = SIDE / 2
film(update, dict(cb=(CX - R_ - 1.5, CY - R_, 0), ct=(CX - R_ - 1.5, CY - R_, SIDE), tb=(-11.6, 0, 0), tt=(-11.6, 0, 16.6), torii=(0, 0, 19), cube=lambda t: (CX, CY, SIDE + 2), price=(6.5, 16, 37)))
