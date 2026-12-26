"""富士山頂のコーラ：雲の上の自販機 → ふもととの値段くらべ → 荷物を背負って登る缶 → 粗利 → てんびん"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from wafu import *
from mathutils import noise
from mathutils.bvhtree import BVHTree
sky(DAWN, .85, "FFD7B0", .6); sun((1.05, 0, -.6), 3.1, (1, .87, .74))
AKA, GIN, AO, KI = mat("E02B2B", .22, metal=.15, coat=.6), mat("D9DDE3", .25, metal=.7), mat("4DB4F2", .15, coat=.8, emit=.1), mat("FFD84A", .25, emit=.5, coat=.5)
GOLD, HAI, GRN = mat("F5BE35", .25, metal=.6, emit=.15), mat("5B5560", .7), mat("3FA05A", .5)

# 山（主役の舞台）と雲海
H = 15; M = fuji((0, 0, -1), 24, H, "F0D8D8", "7D5D6C", "5C5673", .1, .075, .74, 160, .05); TOPZ = -1 + H * .97 + .02
cyl(1.75, .3, (0, 0, TOPZ - .13), mat("6A4B55", .9), None, .05)
bv = BVHTree.FromPolygons([v.co[:] for v in M.data.vertices], [p.vertices[:] for p in M.data.polygons])
def surf(x, y):
    h = bv.ray_cast(Vector((x, y, 99)), Vector((0, 0, -1)))[0]; return h.z - 1 if h else 0
n = 240; L = 170; vs = []; fs = []
for j in range(n):
    for i in range(n):
        x, y = (i / (n - 1) - .5) * L, (j / (n - 1)) * L - 45; d = noise.voronoi(Vector((x / 6, y / 6, 0)))[0][0]; d2 = noise.voronoi(Vector((x / 2.4, y / 2.4, 5)))[0][0]
        vs.append((x, y, 2.2 + 2.1 * (1 - d ** 2 * 1.6) + .55 * (1 - d2 ** 2 * 1.5)))
fs = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]
me = bpy.data.meshes.new("u"); me.from_pydata(vs, [], fs); me.materials.append(mat("FFE6E2", .95, emit=.12)); me.shade_smooth(); sc.collection.objects.link(bpy.data.objects.new("u", me))
torii((0, 1.35, TOPZ), .42, "山頂", False)

# ふもとの舞台（x=300 に別に置く）
FX = 300
bpy.ops.mesh.primitive_circle_add(radius=75, vertices=64, fill_type="NGON", location=(FX, 40, 0)); fin(bpy.context.object, mat("8CBF6A", .9))
fuji((FX, 95, -1), 46, 21, glow=.3); torii((FX, 9, 0), .95, "登山口"); kumo((FX - 13, 60, 17), 2.4); kumo((FX + 13, 62, 13), 2, seed=3)
box((3.4, 40, .06), (FX, 10, 0), mat("E8D6B0", .9), None, .02); rnd = random.Random(5)
for i in range(26):
    x = rnd.choice((-1, 1)) * rnd.uniform(4.5, 17); y = rnd.uniform(9, 34); k = rnd.uniform(.8, 1.5)
    cyl(.16 * k, 1, (FX + x, y, .4), mat("6B4A35", .9), v=10)
    for q in range(3):
        bpy.ops.mesh.primitive_cone_add(radius1=(1.1 - q * .25) * k, depth=1.3 * k, location=(FX + x, y, (1.1 + q * .75) * k), vertices=14); fin(bpy.context.object, mat("2F7A55", .8))

def can(pack=False):
    r = empty(); b = empty((0, 0, 0), r); cyl(.46, 1.15, (0, 0, .72), AKA, b, .07); cyl(.41, .1, (0, 0, 1.33), GIN, b, .03); cyl(.41, .1, (0, 0, .13), GIN, b, .03)
    box((.18, .1, .03), (0, -.1, 1.39), GIN, b, .01)
    cyl(.468, .16, (0, 0, .3), WHITE, b, 0)
    f = Face(b, 0, -.46, .85, .95); ft = [ball(.13, (q * .2, -.05, .06), HAI, r, (1, 1.4, .7)) for q in (-1, 1)]
    if pack:
        box((.8, .5, .85), (0, .68, .85), mat("B7813F", .7), b, .08); ball(.3, (-.22, .65, 1.5), AO, b); cyl(.2, .45, (.25, .68, 1.48), GRN, b, .04); ball(.2, (.02, .5, 1.62), KI, b)
        for q in (-1, 1): box((.1, .5, .1), (q * .43, .22, 1.0), mat("7A5232", .7), b, .03)
    return r, b, f, ft
CANS = [can(i < 3) for i in range(5)]     # 0〜2=荷物つき, 3=ふもとの缶, 4=山頂の缶
CAN = {k: CANS[v] for k, v in dict(a=0, b=1, c=2, foot=3, top=4).items()}

# 自販機
VM = empty(); BL = mat("2F6FDB", .3, coat=.5)
box((1.7, 1.0, 2.7), (0, 0, 1.35), BL, VM, .1); box((1.42, .08, 1.0), (0, -.5, 2.0), mat("EAF6FF", .3, emit=.7), VM, .04)
for i in range(4): cyl(.12, .42, (-.48 + i * .32, -.6, 1.98), [AKA, GRN, KI, AO][i], VM, .03, v=16); box((.16, .05, .06), (-.48 + i * .32, -.57, 1.62), mat("FF5A5F", .4, emit=.5), VM, .01)
box((1.1, .08, .26), (0, -.5, .3), KURO, VM, .04); VF = Face(VM, 0, -.53, 1.12, 1.35)
SIGN = empty(); box((2.0, .14, .85), (0, 0, 0), WHITE, SIGN, .08); box((1.86, .15, .71), (0, -.01, 0), AKA, SIGN, .06); text("600円", .62, (0, -.11, -.02), WHITE, SIGN)
# 水・電気・燃料
def drop():
    r = empty(); ball(.45, (0, 0, .45), AO, r); bpy.ops.mesh.primitive_cone_add(radius1=.385, depth=.65, location=(0, 0, .98), vertices=32); fin(bpy.context.object, AO, r); return r, Face(r, 0, -.42, .48, .9)
def bulb():
    r = empty(); ball(.45, (0, 0, .85), KI, r); cyl(.2, .35, (0, 0, .28), GIN, r); cyl(.22, .06, (0, 0, .3), HAI, r); return r, Face(r, 0, -.42, .85, .9)
def tank():
    r = empty(); cyl(.42, 1.0, (0, 0, .55), GRN, r, .06); [cyl(.44, .07, (0, 0, z), mat("2C7440", .5), r) for z in (.3, .82)]; cyl(.1, .14, (.18, 0, 1.1), GIN, r); return r, Face(r, 0, -.43, .57, .9)
THREE = [drop(), bulb(), tank()]
PUFF = [[ball(.17, HIDE, mat("FFFFFF", .9, emit=.3), seg=10) for _ in range(8)] for _ in range(3)]
SWEAT = [ball(.07, HIDE, AO, seg=8, scale=(1, 1, 1.4)) for _ in range(6)]
def coin(r=.42, h=.17): return cyl(r, h, HIDE, GOLD, None, .03, v=32)
C1, C6 = [coin() for _ in range(17)], [coin(.62, .3) for _ in range(6)]; CF = empty(); Face(CF, 0, 0, 0, .55, cheeks=False)
# てんびん
BAL = empty((FX, 0, 0)); cyl(.9, .2, (0, 0, .1), HAI, BAL, .05); cyl(.1, 2.6, (0, 0, 1.4), KIN, BAL); BEAM = empty((0, 0, 2.7), BAL); box((3.7, .14, .14), (0, 0, 0), KIN, BEAM, .04); ball(.2, (0, 0, 0), KIN, BEAM)
PAN = [empty() for _ in range(2)]
for p in PAN: cyl(.85, .1, (0, 0, 0), KIN, p, .04); [line([(q * .75, 0, 0), (0, 0, 1.35)], .02, KIN, p) for q in (-1, 1)]
LOAD = empty(); [box(s, l, mat(c, .7), LOAD, .06) for s, l, c in (((.8, .6, .6), (0, 0, .35), "B7813F"), ((.55, .5, .45), (-.1, 0, .87), "D19C58"), ((.4, .4, .35), (.05, 0, 1.27), "8E6A3A"))]; LF = Face(LOAD, 0, -.32, .4, .7)

CS = ((0, 0, TOPZ + 2.1), (0, -8.2, TOPZ + 2.5)); CS2 = ((0, 0, TOPZ + 1.35), (0, -7.4, TOPZ + 2.2)); CFT = ((FX, 0, 2.15), (FX, -9.2, 2.6)); CFC = ((FX, 0, 1.9), (FX, -7.9, 2.4)); CB = ((FX, 0, 2.2), (FX, -9.4, 2.6))
# 登山道（正面をジグザグ）
ZIG = []
for i in range(11):
    y = -10.5 + i * .92; x = (-1 if i % 2 else 1) * (1.0 - .04 * i); ZIG.append((x, y))
ZIG[-1] = (0, -1.55); LZ = length(ZIG)
def trail(s): x, y = along(ZIG, s); return Vector((x, y, surf(x, y)))
def climb(c, s, t, k=.75):
    r, b, f, ft = c; p, q = trail(s), trail(min(LZ, s + .25)); r.location = p; r.scale = (k,) * 3; r.rotation_euler = (0, 0, .5 * (1 if q.x > p.x else -1))
    walk(b, t); f.set(t, sad=True); [setattr(o.location, "z", .06 + .13 * max(0, math.sin(t * 11 + i * math.pi))) for i, o in enumerate(ft)]
def stand(c, p, t, k=1, sad=False, z=0, ry=0):
    r, b, f, ft = c; r.location = Vector(p); r.scale = (k,) * 3; r.rotation_euler = (0, 0, 0); b.location.z = z; b.rotation_euler = (0, ry, 0); f.set(t, sad=sad)
KEEP = S[4] + D[4] * .45; T3 = [S[2] + D[2] * v for v in (.36, .52, .68)]; T3X = S[2] + D[2] * .86; IN = END - 1.15
json.dump(dict(keep=KEEP, t3=T3, t3x=T3X, enter=IN), open(f"{W}/events.json", "w"))
def update(t):
    s1, s2, s3, s4, s5, s6 = (S[i] - .14 for i in range(1, 7))
    top = t < s1 or s2 <= t < s3; foot = s1 <= t < s2 or s4 <= t < s6
    for c in CANS: c[0].location = HIDE
    # カメラ
    if t < s1: look(*cams(t, CS, [(S[0] + D[0] * .45, .8, CS2)]))
    elif t < s2: look(*cams(t, CFT, [(S[1] + D[1] * .5, .5, ((FX, 0, 2.1), (FX, -8.8, 2.5)))]))
    elif t < s3: look(*cams(t, CS2, [(T3[0] - .3, 2.5, ((0, 0, TOPZ + 1.3), (0, -7.0, TOPZ + 2.0)))]))
    elif t < s4: s = 1.4 + (t - s3) * 1.7; p = trail(s); look((p.x * .3, p.y + 1.3, p.z + .75), (p.x * .3 + 1.2, p.y - 6.4, p.z + 3.0))
    elif t < s5: look(*CFC)
    elif t < s6: look(*CB)
    else:
        s = 4.2 + (t - s6) * 3.05; p = trail(min(s, LZ)); e = ease(t, IN - .9, 1.3); a = ((p.x * .3, p.y + 1.6, p.z + 1.6), (p.x * .3 + 1.0, p.y - 7.4, p.z + 4.0)); look(mix(a[0], CS[0], e), mix(a[1], CS[1], e))
    # 自販機と値札
    VM.location = (0, .1, TOPZ); g = hop(t, END - .35, .3, .2) + hop(t, S[0] + D[0] * .45, .4, .25); VM.location.z += g; VF.set(t, sad=t > T3X and t < s3)
    u = min(1, t / .3); sz = TOPZ + 3.2 + 4 * (1 - u * u) + .15 * abs(math.sin(max(0, t - .3) * 12)) * math.exp(-max(0, t - .3) * 5); SIGN.location = (0, -.35, sz if t < s6 + 1 else 60); SIGN.rotation_euler = (0, .04 * math.sin(t * 5), 0); VM.scale = (1, 1, 1 - .18 * hop(t, .28, .25, 1))
    if t < s1: stand(CAN["top"], (1.12, -.95, max(TOPZ, surf(1.12, -.95)) + .02 + hop(t, S[0] + D[0] * .5, .4, .5)), t, .62 * max(.01, back(t, .45, .3)))
    # 値段くらべ：50円玉のつもりで5枚と12枚
    for i, o in enumerate(C1):
        lo = i < 5; k = i if lo else i - 5; a = s1 + .15 + (k * .05 if lo else .35 + k * .07); z = .13 + k * .175; e = 1 - ease(t, a, .18)
        o.location = (FX + (-1.45 if lo else .1), -.5, z + 3 * e) if s1 <= t < s2 and t > a else HIDE
    if s1 <= t < s2: q = t > S[1] + D[1] * .5; stand(CAN["foot"], (FX + 1.4, -.7, 0), t, .95, q, hop(t, S[1] + D[1] * .52, .35, .35), .12 * math.sin(t * 9) * q)
    # 水・電気・燃料：出てきて、ポンと消える
    for i, (r, f) in enumerate(THREE):
        x = (-.86, 0, .86)[i]; on = s2 <= t and T3[i] < t < T3X + i * .1; u = max(.01, back(t, T3[i], .3)); r.location = (x, -1.35, max(TOPZ, surf(x, -1.35)) + hop(t, T3[i] + .1, .3, .3)) if on else HIDE; r.scale = (.72 * u,) * 3; f.set(t, ph=i, sad=t > T3X - .25)
        for j, o in enumerate(PUFF[i]):
            d = t - T3X - i * .1; a = j * .785; o.location = (x + math.cos(a) * (.25 + d * 1.3), -1.8, TOPZ + .6 + math.sin(a) * (.25 + d * 1.3)) if 0 <= d < .45 else HIDE; o.scale = (max(.01, 1.5 - d * 3.2),) * 3
    # 登る
    if s3 <= t < s4:
        s = 1.4 + (t - s3) * 1.7; climb(CAN["a"], s + 1.6, t); climb(CAN["b"], s, t + .3); climb(CAN["c"], max(0, s - 1.5), t + .5)
    if t >= s6:
        s = 4.2 + (t - s6) * 3.05
        for j, k in enumerate("ab"):
            v = s - j * 1.9 + 1.2
            if v < LZ: climb(CAN[k], v, t + j * .3)
            elif j == 0 and v < LZ + 1.6: u = (v - LZ) / 1.6; stand(CAN[k], Vector((0, -1.55 + 1.0 * u, TOPZ + .9 * math.sin(math.pi * u))), t, .75 * (1 - .6 * u))
    lead = CAN["a"][0].location if (s3 <= t < s4 or t >= s6) else None
    for i, o in enumerate(SWEAT):
        u = (t * 1.8 + i / 6) % 1; o.location = Vector(lead) + Vector(((-1 if i % 2 else 1) * (.35 + .5 * u), -.3, 1.0 + .7 * u - 1.3 * u * u)) if lead is not None and lead.z > -20 else HIDE
    # 粗利：100円玉6枚のうち1枚だけ残る
    for i, o in enumerate(C6):
        a = s4 + .1 + i * .06; go = KEEP + (5 - i) * .09; z = .17 + i * .31 + 3 * (1 - ease(t, a, .2)); u = max(0, t - go) if i else 0; o.location = (FX - .55 + (-1 if i % 2 else 1) * 7 * u, -.6, z + 3 * u - 5 * u * u) if a < t and s4 <= t < s5 and u < .9 else HIDE; o.rotation_euler = (0, u * 6, 0)
    if s4 <= t < s5: stand(CAN["foot"], (FX + 1.15, -.5, 0), t, 1.0, t > KEEP + .5, abs(math.sin(t * 9)) * .1 * (t < KEEP))
    # てんびん：中身 < 届ける手間
    on = s5 <= t < s6; BAL.location = (FX, 0, 0) if on else HIDE; tilt = .34 * back(t, S[5] + D[5] * .62, .7) - .12 * ease(t, S[5] + D[5] * .3, .4) * (1 - ease(t, S[5] + D[5] * .62, .3)); BEAM.rotation_euler = (0, tilt, 0)
    for i, p in enumerate(PAN):
        q = -1 if i == 0 else 1; p.location = (FX + q * 1.4 * math.cos(tilt), 0, 2.7 - q * 1.4 * math.sin(tilt) - 1.38) if on else HIDE
    if on:
        a = S[5] + D[5] * .22; e = 3 * (1 - ease(t, a, .25)); 
        if t > a: stand(CAN["foot"], PAN[0].location + Vector((0, 0, .06 + e)), t, .72, t > S[5] + D[5] * .7)
        a = S[5] + D[5] * .6; e = 3 * (1 - ease(t, a, .25)); LOAD.location = PAN[1].location + Vector((0, 0, .06 + e)) if t > a else HIDE
    else: LOAD.location = HIDE
    LF.set(t, ph=2)
run(update, dict(low=(FX - 1.45, -.5, 1.6), high=(FX + .1, -.5, 2.7), w0=(-.86, -1.35, TOPZ + 1.15), w1=(0, -1.35, TOPZ + 1.15), w2=(.86, -1.35, TOPZ + 1.15), cost=(FX - .55, -.6, 2.7)))
