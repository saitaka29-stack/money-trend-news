"""プチプチ：指で押す → 壁紙だった → 発明 → 売れない → 温室もダメ → 荷物を守る → 世界へ → 宝物 → 最初の画に戻る。
場面ごとに x を20ずつ離して置き、カメラと光を場面へ移して切り替える"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
import bmesh
from mathutils import Matrix, Quaternion

FILM, BUB, FLAT = mat("D3EEFF", .25, coat=.6), mat("8FD3FF", .12, coat=1), mat("C3E4F7", .4, coat=.3)
WD, WD2, WH, GOLD = mat("C98B53", .6), mat("8F5B34", .6), mat("FFFFFF", .4, coat=.2), mat("FFC21F", .22, .35, coat=.6)
SKIN, CARD = mat("FFC99B", .5), mat("D9A066", .8)
SX = [20 * i for i in range(9)]    # 0部屋 1工房 2店 3温室 4花びん 5トラック 6地球 7表彰台 8ベルトコンベヤー

def kids(o):
    r = [o]
    for c in o.children: r += kids(c)
    return r
def merge(root):
    """rootの下の部品を1つのメッシュにまとめる（同じ形を何百個も並べるため）"""
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new(); ms = []
    inv = root.matrix_world.inverted(); all_ = kids(root)
    for o in all_:
        if o.type == "EMPTY" or o.hide_render: continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(inv @ o.matrix_world)
        base = []
        for m in (me.materials or o.data.materials):
            if m not in ms: ms.append(m)
            base.append(ms.index(m))
        n = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
        for f in bm.faces[n:]: f.material_index = base[min(f.material_index, len(base) - 1)]; f.smooth = True
    out = bpy.data.meshes.new("merged"); bm.to_mesh(out); bm.free()
    for m in ms: out.materials.append(m)
    for o in reversed(all_): bpy.data.objects.remove(o)
    return out
def inst(me, loc=(0, 0, 0), parent=None, scale=1):
    o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = loc; o.parent = parent; o.scale = (scale,) * 3
    return o

# ---------- 粒（ふつう・ぎゅっ・つぶれた・顔なし） ----------
def bubble(kind):
    r = empty()
    if kind == "flat":
        cyl(.27, .05, (0, -.02, 0), FLAT, r, .02, (math.pi / 2, 0, 0), 28)
        for a, l in ((.5, .23), (2.2, .2), (3.9, .22), (5.2, .19)):
            line([(math.cos(a) * l, -.055, math.sin(a) * l), (math.cos(a + .35) * .17, -.06, math.sin(a + .35) * .17)], .012, BUB, r)
        for q in (-1, 1):       # にっこり閉じた目
            line([(q * .1 + math.cos(math.pi * i / 8) * .045, -.06, .02 + math.sin(math.pi * i / 8) * .04) for i in range(9)], .014, EYE, r)
            ball(.04, (q * .18, -.05, -.05), PINK, r, (1.2, .3, .7), 12)
        ball(.035, (0, -.055, -.07), mat("FF6B81", .5), r, (1.1, .4, 1), 12)
        return merge(r)
    ball(.3, (0, 0, 0), BUB, r, (1, .66, 1), 28)
    ball(.05, (-.12, -.15, .15), WHITE, r, (1.3, .5, .8), 12)
    if kind == "ok": Face(r, 0, -.19, .0, .52).set(1)
    if kind == "sq":
        for q in (-1, 1): line([(q * .155, -.18, .06), (q * .07, -.21, .02), (q * .155, -.18, -.02)], .017, EYE, r)
        ball(.035, (0, -.2, -.08), EYE, r, (1, .5, 1), 12)
    return merge(r)
OK, SQ, FL, PL = (bubble(k) for k in ("ok", "sq", "flat", "plain"))

def person(shirt, hair, coat=False, glasses=False, stache=False, k=1.15):
    r = empty(); r.scale = (k,) * 3; b = empty((0, 0, 0), r)
    ball(.5, (0, 0, .62), WH if coat else mat(shirt, .5), b, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), SKIN, b, seg=32)
    ball(.5, (0, .08, 1.57), mat(hair, .6), b, (1, .95, .92), 32); f = Face(b, 0, -.43, 1.42, 1.05)
    if coat:
        ball(.1, (-.1, -.42, .98), mat(shirt, .5), b, (1, .5, .7)); ball(.1, (.1, -.42, .98), mat(shirt, .5), b, (1, .5, .7))
        for z in (.75, .5): ball(.035, (0, -.44, z), EYE, b)
    if glasses:
        for q in (-1, 1):
            bpy.ops.mesh.primitive_torus_add(major_radius=.15, minor_radius=.022, location=(q * .22, -.5, 1.42), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, EYE, b)
        line([(-.07, -.51, 1.43), (.07, -.51, 1.43)], .02, EYE, b)
    if stache:
        for q in (-1, 1): ball(.09, (q * .075, -.47, 1.33), mat(hair, .6), b, (1.2, .5, .55))
    hands = [ball(.14, (q * .56, -.2, .75), SKIN, b) for q in (-1, 1)]
    for q in (-1, 1): ball(.17, (q * .22, -.05, .1), mat("22304F", .5), r, (1, 1.4, .7))
    return r, b, f, hands

# ---------- 主役：プチプチのロール ----------
ROLL = empty(); RB = empty((0, 0, 0), ROLL)
_r = empty(); cyl(.62, 1.55, (0, 0, .85), FILM, _r, .06, v=48)
for j in range(5):
    for i in range(16):
        a = 2 * math.pi * (i + j % 2 * .5) / 16
        if math.cos(a) > .72 and 1 <= j <= 3: continue
        ball(.115, (math.sin(a) * .62, -math.cos(a) * .62, .22 + j * .315), BUB, _r, (1, 1, 1), 14)
line([(math.cos(a * .5) * (.56 - a * .018), math.sin(a * .5) * (.56 - a * .018), 1.635) for a in range(29)], .022, BUB, _r)
cyl(.13, .02, (0, 0, 1.635), CARD, _r)
_fl = [(.1, .61), (.45, .62), (.8, .56), (1.08, .4), (1.24, .16)]
for (x0, y0), (x1, y1) in zip(_fl, _fl[1:]):
    o = box((math.dist((x0, y0), (x1, y1)) + .04, .05, 1.5), ((x0 + x1) / 2, (y0 + y1) / 2, .85), FILM, _r, 0); o.rotation_euler = (0, 0, math.atan2(y1 - y0, x1 - x0))
for j in range(5):
    for x, y in ((.8, .5), (1.05, .36), (1.2, .14)): ball(.1, (x, y, .22 + j * .315), BUB, _r, seg=14)
inst(merge(_r), parent=RB); RF = Face(RB, 0, -.63, .92, 1.15)
for q in (-1, 1): ball(.14, (q * .25, -.12, .05), BUB, ROLL, (1, 1.4, .7))
CROWN = empty((0, 0, 1.62), RB)
prism([(-.34, 0), (.34, 0), (.42, .42), (.18, .2), (0, .5), (-.18, .2), (-.42, .42)], .34, (0, 0, 0), GOLD, CROWN, .05)
for x, z in ((-.42, .45), (0, .54), (.42, .45)): ball(.07, (x, 0, z), mat("FF4D6D", .2, coat=1), CROWN)

def stage(i, wall, floor):
    x = SX[i]; box((19, .3, 24), (x, 5.2, 8), mat(wall, .9), bevel=0); box((19, 24, .3), (x, -4, -.15), mat(floor, .7, coat=.15), bevel=0)
for i, (w, f) in enumerate((("FFE3C2", "D79A62"), ("FFC9B0", "C97B5A"), ("C9B8F5", "9B86D6"), ("BFEBFF", "8CCB6B"), ("FFD166", "F2B134"), ("9ADCF7", "6D7A8C"), ("2B2A5E", "201F4A"), ("FF9FB8", "F27C9B"), ("A6E3C9", "6CC3A0"))): stage(i, w, f)

# 0 部屋：壁いちめんがプチプチ
SP = .66; box((9.4, .1, 12), (0, .06, 6), FILM, bevel=0)
GRID = {}
for j in range(19):
    for i in range(-6, 7): GRID[i, j] = [inst(OK, (i * SP + (j % 2) * SP / 2, 0, .4 + j * .6))]
ORDER = [(0, 10), (1, 10), (0, 9), (-1, 10)]; PT = [.33, .75, 1.17, 1.59]
for k in ORDER: GRID[k] += [inst(SQ, HIDE), inst(FL, HIDE)]
SOFA = empty((-.3, -1.7, 0)); SM = mat("FF7A6B", .7)
box((4.0, 1.2, .8), (0, 0, .6), SM, SOFA, .2); box((4.0, .5, 1.7), (0, .5, 1.1), SM, SOFA, .22)
for q in (-1, 1): box((.55, 1.35, 1.25), (q * 2, 0, .75), SM, SOFA, .22); box((.9, .3, .8), (q * 1.15, .1, 1.35), mat("FFD166", .7), SOFA, .14).rotation_euler = (-.2, q * .15, 0)
SOF = Face(SOFA, 0, -.62, .68, 1.5)
LAMP = empty((2.75, -1.5, 0)); cyl(.4, .1, (0, 0, .05), WD2, LAMP); cyl(.05, 3.6, (0, 0, 1.8), WD2, LAMP); 
bpy.ops.mesh.primitive_cone_add(radius1=.72, radius2=.4, depth=.9, location=(0, 0, 3.7), vertices=40); fin(bpy.context.object, mat("FFF1B8", .6, emit=.7), LAMP)
box((8, 4, .06), (0, -2.4, .03), mat("8AC6D1", .9), bevel=.03)
# 指
HAND = empty(); dv = Vector((.42, -.62, -.95)).normalized(); FR = empty((0, 0, 0), HAND); FR.rotation_euler = dv.to_track_quat("Z", "X").to_euler()
ball(.25, (0, 0, .24), SKIN, FR, seg=32); cyl(.25, 5, (0, 0, 2.74), SKIN, FR, 0, v=32)
NAIL = ball(.16, (0, 0, 0), mat("FFE1D6", .15, coat=1), HAND, (1, .35, 1.35), 24)
nd = (Vector((0, -1, .35)) - dv * Vector((0, -1, .35)).dot(dv)).normalized()
NAIL.location = dv * .3 + nd * .2; NAIL.rotation_mode = "QUATERNION"
zz = dv; yy = -nd; xx = yy.cross(zz); NAIL.rotation_quaternion = Matrix((xx, yy, zz)).transposed().to_quaternion()
STAR = [inst(merge(prism([(math.sin(math.pi * k / 5) * (.12 if k % 2 == 0 else .05), math.cos(math.pi * k / 5) * (.12 if k % 2 == 0 else .05)) for k in range(10)], .05, (0, 0, 0), mat(c, .4, emit=.6), bevel=0)), HIDE) for c in ("FFE03A", "FF8FAB", "FFFFFF", "7BE0AD", "FFE03A", "FF8FAB", "FFFFFF", "7BE0AD")]

# 1 工房：機械からデコボコのシートが出てくる
X = SX[1]; MC = mat("3AAFA9", .4, coat=.4); MCH = empty((X, .6, 0))
for q in (-1, 1): box((.45, 1.1, 5.0), (q * 1.95, 0, 2.5), MC, MCH, .12); ball(.13, (q * 1.95, -.56, 4.6), mat("FF5A5F", .3, emit=.6), MCH)
box((4.4, 1.2, .8), (0, 0, 5.0), MC, MCH, .15); box((1.7, .1, .42), (0, -.62, 5.0), WH, MCH, .05); text("1957", .42, (0, -.69, 5.0), EYE, MCH)
ROLLER = []
for z in (4.25,):
    o = empty((0, -.35, z), MCH); cyl(.3, 3.5, (0, 0, 0), mat("FFB400", .35, coat=.5), o, rot=(0, math.pi / 2, 0)); ROLLER.append(o)
    for a in range(6): box((3.45, .06, .06), (0, .3 * math.cos(a * math.pi / 3), .3 * math.sin(a * math.pi / 3)), mat("E08E00", .4), o, .01)
box((3.4, .06, 3.9), (X, .35, 2.2), FILM, bevel=.01); box((3.9, 1.0, .8), (X, .1, .4), WD, bevel=.08)
MR = [[inst(OK, HIDE) for i in range(5)] for j in range(7)]
INV = [person("FF5A5F", "6B4A35", True, True), person("3A86FF", "B9B9C4", True, False, True)]
for q, (r, b, f, h) in zip((-1, 1), INV): r.location = (X + q * 2.2, -1.3, 0)

# 2 店：誰も買わない
X = SX[2]; box((1.9, 1.5, .9), (X, 0, .45), WH, bevel=.1); box((2.2, 1.8, .16), (X, 0, .95), mat("FF7F11", .4, coat=.3), bevel=.05)
box((4.6, .16, 1.2), (X, 1.6, 4.3), mat("FF7F11", .4), bevel=.1); text("壁紙 新発売", .68, (X, 1.5, 4.3), WHITE)
for q in (-1, 1): cyl(.06, 4.0, (X + q * 2.0, 1.65, 2), WD2)
SHOP = [person("2EC4B6", "3B2A22"), person("FFB400", "8A4B2A")]

# 3 温室
X = SX[3]; FRM = mat("FFFFFF", .4, coat=.3); arch = [(math.cos(math.pi * i / 16) * 2.7, 2.2 + math.sin(math.pi * i / 16) * 2.2) for i in range(17)]
arch = [(2.7, 0)] + arch + [(-2.7, 0)]
for y in (-.6, 1.0, 2.6): line([(X + x, y, z) for x, z in arch], .07, FRM)
for k in (1, 5, 9, 13, 17): line([(X + arch[k][0], -.6, arch[k][1]), (X + arch[k][0], 2.6, arch[k][1])], .06, FRM)
PAN = []      # 奥の壁をおおうプチプチ
for j in range(7):
    for i in range(-4, 5):
        x, z = i * .62 + (j % 2) * .31, .5 + j * .58
        if abs(x) < 2.45 and (z < 2.2 or (x / 2.6) ** 2 + ((z - 2.2) / 2.1) ** 2 < .93): PAN.append((inst(OK, HIDE), X + x, z))
PLANT = []
for q, c in ((-1.65, "FF5A5F"), (1.65, "FFB400")):
    r = empty((X + q, .5, 0)); cyl(.42, .6, (0, 0, .3), mat("C8643C", .7), r, .06); s = empty((0, 0, .6), r)
    cyl(.06, 1.0, (0, 0, .4), mat("3E9B4F", .6), s)
    for a in (-1, 1): ball(.3, (a * .32, 0, .25), mat("4DBB63", .5), s, (1.2, .4, .5)).rotation_euler = (0, -a * .5, 0)
    ball(.42, (0, 0, 1.15), mat(c, .25, coat=.8), s, (1.08, 1, .95), 28); ball(.16, (0, 0, 1.55), mat("3E9B4F", .6), s, (1.4, 1.4, .4))
    PLANT.append((s, Face(s, 0, -.41, 1.15, .85)))

# 4 花びん
X = SX[4]; TB = empty((X, 0, 0)); box((4.4, 2.2, .22), (0, 0, 1.2), WD, TB, .08)
for a in (-1.9, 1.9):
    for b in (-.8, .8): cyl(.12, 1.1, (a, b, .55), WD2, TB)
def lathe(prof, m, parent, n=48):
    vs = [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for r, z in prof for i in range(n)]
    fs = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]
    me = bpy.data.meshes.new("l"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("l", me); sc.collection.objects.link(o)
    return fin(o, m, parent)
def vase():
    r = empty(); lathe([(.01, 0), (.4, .0), (.52, .15), (.68, .6), (.72, 1.0), (.64, 1.4), (.4, 1.72), (.33, 1.9), (.36, 2.05), (.48, 2.16), (.44, 2.17), (.28, 2.0), (.01, 1.9)], mat("FF6F91", .15, coat=1), r)
    lathe([(.665, 1.36), (.60, 1.5), (.52, 1.62)], WH, r)
    for i, (x, c) in enumerate(((-.2, "FFE03A"), (.05, "FFFFFF"), (.28, "8338EC"))):
        cyl(.035, .7, (x, 0, 2.35), mat("3E9B4F", .6), r); z = 2.75 - abs(x) * .4
        for a in range(5): ball(.12, (x + .14 * math.cos(a * 1.257), -.02, z + .14 * math.sin(a * 1.257)), mat(c, .5), r, (1, .5, 1), 12)
        ball(.09, (x, -.07, z), mat("FF9F1C", .5), r, seg=12)
    return r, Face(r, 0, -.7, 1.18, 1.1)
VASE, VF = vase()
def wrap(rad, rows, n, z0=.18, dz=.27, s=.5):
    """物に巻きつける粒の帯"""
    r = empty(); cyl(rad, rows * dz + .1, (0, 0, z0 + (rows - 1) * dz / 2), FILM, r, .03, v=48)
    for j in range(rows):
        for i in range(n):
            a = 2 * math.pi * (i + j % 2 * .5) / n; o = inst(PL, (math.sin(a) * rad, -math.cos(a) * rad, z0 + j * dz), r, s); o.rotation_euler = (0, 0, a)
    return merge(r)
WRV = wrap(.8, 3, 18); VW = inst(WRV, parent=VASE)

# 5 トラック（むかしのコンピューターを運ぶ）
X = SX[5]; box((19, 6, .05), (X, 0, .02), mat("4C5566", .8), bevel=0)
DASH = [box((1.1, .16, .04), (0, 0, 0), WHITE, bevel=.01) for _ in range(9)]
POLE = []
for i in range(4):
    r = empty(); cyl(.13, 1.1, (0, 0, .55), WD2, r); ball(.75, (0, 0, 1.7), mat("4DBB63", .6), r, (1, .9, 1.15)); POLE.append(r)
TRK = empty(); TR = mat("FF5A5F", .3, coat=.7)
box((3.9, 1.7, .25), (-.7, 0, .8), mat("E9EEF5", .4), TRK, .06); box((1.35, 1.7, 1.6), (1.95, 0, 1.4), TR, TRK, .25)
box((.75, 1.74, .6), (2.1, 0, 1.75), mat("BFE3FF", .1, coat=1), TRK, .1); box((5.3, 1.5, .2), (0, 0, .6), EYE, TRK, .05)
WHL = []
for x in (-1.9, -1.0, 1.8):
    w = empty((x, -.8, .45), TRK); cyl(.45, .35, (0, 0, 0), EYE, w, .06, (math.pi / 2, 0, 0)); cyl(.2, .4, (0, 0, 0), WH, w, .02, (math.pi / 2, 0, 0)); box((.3, .42, .06), (0, 0, 0), EYE, w, .01); WHL.append(w)
TF = Face(TRK, 1.95, -.88, 1.15, .9)
def computer(parent=None):
    r = empty(parent=parent); b = mat("5C7CFA", .35, coat=.4)
    box((2.2, 1.1, 2.7), (0, 0, 1.35), mat("EDEFF7", .35, coat=.3), r, .12); box((2.24, 1.14, .3), (0, 0, 2.5), b, r, .06)
    reels = []
    for q in (-1, 1):
        o = empty((q * .52, -.58, 1.98), r); cyl(.34, .08, (0, 0, 0), EYE, o, .02, (math.pi / 2, 0, 0)); cyl(.13, .12, (0, 0, 0), WH, o, .02, (math.pi / 2, 0, 0))
        for a in range(3): cyl(.06, .1, (.22 * math.cos(a * 2.09), -.01, .22 * math.sin(a * 2.09)), b, o, .01, (math.pi / 2, 0, 0), 16)
        reels.append(o)
    for i, c in enumerate(("FF5A5F", "FFB400", "2EC4B6", "FF5A5F", "FFB400")): ball(.055, (-.8 + i * .16, -.58, 2.5), mat(c, .3, emit=1), r, seg=12)
    return r, Face(r, 0, -.57, 1.36, 1.2), reels
PC, PCF, REEL = computer(TRK); PC.location = (-1.0, 0, .95)
_w = empty(); box((2.44, 1.34, 1.06), (0, 0, .55), FILM, _w, .05)
for j in range(4):
    for i in range(9): inst(PL, (-1.08 + i * .265 + (j % 2) * .1, -.68, .18 + j * .25), _w, .48)
    for i in range(5):
        for q in (-1, 1): inst(PL, (q * 1.23, -.52 + i * .26, .18 + j * .25), _w, .48).rotation_euler = (0, 0, q * math.pi / 2)
PCW = inst(merge(_w), parent=PC)

# 6 地球
X = SX[6]; GLB = empty((X, 0, 3)); ball(1.5, (0, 0, 0), mat("3FA7F5", .2, coat=.8), GLB, seg=48)
def on(lat, lon, r=1.5):
    a, b = math.radians(lat), math.radians(lon); return Vector((math.cos(a) * math.sin(b), -math.cos(a) * math.cos(b), math.sin(a))) * r
for la, lo, s, k in ((52, -30, .62, 1.3), (60, 35, .6, 1.5), (35, 60, .5, 1), (-38, -55, .5, .8), (-50, 20, .55, 1.2), (-20, 68, .42, 1), (25, -72, .5, .9), (-65, -20, .4, 1.4)):
    p = on(la, lo); o = ball(s, p * .93, mat("5CCB6E", .5), GLB, (k, 1, .28)); o.rotation_euler = p.to_track_quat("Z", "Y").to_euler()
GF = Face(GLB, 0, -1.49, .0, 2.0)
def parcel():
    r = empty(); box((.62, .62, .5), (0, 0, .25), CARD, r, .04); box((.64, .14, .51), (0, 0, .25), mat("F4DDB5", .5), r, .02)
    Face(r, 0, -.32, .27, .62).set(1)
    return merge(r)
PARC = parcel(); SPOT = [(78, 0), (48, -62), (48, 62), (8, -88), (8, 88), (-32, -72), (-32, 72), (-62, 0)]
GP = [inst(PARC, HIDE, GLB) for _ in SPOT]
rnd = random.Random(7)
for _ in range(60): ball(rnd.uniform(.02, .05), (X + rnd.uniform(-5, 5), rnd.uniform(3, 4.8), rnd.uniform(-1, 11)), WHITE, seg=8)

def openbox():
    r = empty(); 
    for s, l in (((1.9, .08, 1.1), (0, -.75, .55)), ((1.9, .08, 1.1), (0, .75, .55)), ((.08, 1.5, 1.1), (-.93, 0, .55)), ((.08, 1.5, 1.1), (.93, 0, .55)), ((1.9, 1.5, .08), (0, 0, .04))): box(s, l, CARD, r, .02)
    for q in (-1, 1): box((.6, 1.45, .06), (q * 1.17, 0, .98), CARD, r, .02).rotation_euler = (0, q * .5, 0)
    box((1.8, 1.4, .5), (0, 0, .8), FILM, r, .1)
    for i in range(5):
        for j in range(3): o = inst(PL, (-.7 + i * .35, -.45 + j * .45, 1.06), r, .55); o.rotation_euler = (-math.pi / 2, 0, 0)
    for i in range(6): inst(PL, (-.78 + i * .31, -.72, 1.06), r, .55)
    text("ワレモノ", .3, (0, -.8, .5), mat("D7263D", .6), r)
    return merge(r)
OB = openbox()

# 7 表彰台：同じプチプチが、使い道だけを変えていく
X = SX[7]; PH = [.7, 1.3, 2.1]; PX = [-2.0, 0, 2.0]; PED = []
for x, h, c in zip(PX, PH, ("B8C0D9", "B8C0D9", "FFC21F")): PED.append(box((1.85, 1.7, h), (X + x, 0, h / 2), GOLD if c == "FFC21F" else mat(c, .4, coat=.3), bevel=.1))
ICON = [empty((X + x, 1.2, h)) for x, h in zip(PX, PH)]
box((1.5, .1, 1.9), (0, 0, 2.7), WD2, ICON[0], .05); box((1.3, .12, 1.7), (0, -.02, 2.7), FILM, ICON[0], .02)
for j in range(5):
    for i in range(4): inst(PL, (-.48 + i * .32, -.08, 2.05 + j * .32), ICON[0], .5)
ga = [(.75, 1.8)] + [(math.cos(math.pi * i / 12) * .75, 2.6 + math.sin(math.pi * i / 12) * .7) for i in range(13)] + [(-.75, 1.8), (.75, 1.8)]
for y in (-.25, .25): line([(x, y, z) for x, z in ga], .05, FRM, ICON[1])
for k in (1, 4, 7, 10, 13): line([(ga[k][0], -.25, ga[k][1]), (ga[k][0], .25, ga[k][1])], .04, FRM, ICON[1])
cyl(.05, .6, (0, 0, 2.1), mat("3E9B4F", .6), ICON[1]); ball(.25, (0, 0, 2.55), mat("FF5A5F", .25, coat=.8), ICON[1])
for a in (-1, 1): ball(.18, (a * .22, 0, 2.1), mat("4DBB63", .5), ICON[1], (1.2, .5, .5))
inst(OB, (0, 0, 2.0), ICON[2], .78)
COIN = [cyl(.2, .07, HIDE, GOLD, v=28) for _ in range(26)]; CD = [(rnd.uniform(-2.3, 2.3), rnd.uniform(4.5, 7.5), rnd.uniform(-1.6, .6), rnd.uniform(0, 6)) for _ in COIN]
RAY = [prism([(-.06, 1.4), (.06, 1.4), (.42, 7), (-.42, 7)], .02, HIDE, mat("FFE98A", .8, emit=.6), bevel=0) for _ in range(12)]

# 8 ベルトコンベヤー：今日も荷物を守っている
X = SX[8]; box((19, 2.1, .5), (X, 0, 1.0), mat("3C4454", .5), bevel=.05); box((19, .1, .62), (X, -1.08, 1.0), mat("FFB400", .4), bevel=.03)
CLT = [box((.08, 1.9, .03), (0, 0, 0), mat("596275", .5), bevel=0) for _ in range(14)]
for x in (-3, 0, 3): box((.3, 1.4, .8), (X + x, 0, .4), mat("596275", .5), bevel=.04)
BX = [empty() for _ in range(4)]; BF = []
for i, r in enumerate(BX):
    inst(OB, parent=r); g = empty((0, -.05, .95), r)
    if i % 2 == 0:
        lathe([(.01, 0), (.5, 0), (.55, .1), (.55, .95), (.5, .97), (.46, .85), (.01, .8)], mat(("FFFFFF", "FFE03A")[i // 2], .2, coat=.8), g)
        bpy.ops.mesh.primitive_torus_add(major_radius=.24, minor_radius=.07, location=(.62, 0, .52), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, mat(("FFFFFF", "FFE03A")[i // 2], .2, coat=.8), g)
        BF.append((g, Face(g, 0, -.55, .55, .95)))
    else:
        ball(.52, (0, 0, .55), mat("FF6F91" if i == 1 else "7BC950", .15, coat=1), g, (1, 1, 1.05), 32); cyl(.16, .3, (0, 0, 1.12), mat("FF6F91" if i == 1 else "7BC950", .15, coat=1), g)
        BF.append((g, Face(g, 0, -.52, .58, .95)))

# ---------- 光（場面と一緒に動かす） ----------
LT = empty(); n0 = set(bpy.data.objects)
area((-4.5, -7, 10), (0, 0, 2), 4.5, 1000, (1, .95, .88)); area((5.5, -5, 6), (0, 0, 2), 4, 380, (.86, .93, 1)); area((0, 2.5, 9), (0, 0, 2), 3, 260, (1, 1, 1))
for o in set(bpy.data.objects) - n0: o.parent = LT

# ---------- 時間割 ----------
HK = ((.1, 0, 6.15), (.55, -6.3, 5.75)); PULL = S[0] + 1.62
CUT1, CUT2, CUT3, CUT4 = S[1] - .12, S[2] - .12, S[2] + 1.38, S[3] - .14
FAIL, CUT5, CUT6, CUT7 = S[2] + 4.22, S[4] - .12, S[4] + 1.68, S[5] - .12
JOIN, WRAP, DROP = S[3] + .85, S[3] + 1.4, S[3] + 2.15
H1, H2 = S[5] + .62, S[5] + 1.42; WIN = S[6] + 1.72; CUT8 = S[6] + 2.98; CUT9 = S[6] + 4.62
def V(i, tx, tz, dist, h, side=0): return ((SX[i] + tx, 0, tz), (SX[i] + tx + side, -dist, h))
SHOTS = [(0, 0, HK, HK), (PULL, 0, HK, ((0, 0, 3.0), (.6, -16.5, 3.8))), (CUT1, 1, V(1, 0, 2.9, 14.2, 4.0, -.8), V(1, 0, 2.9, 13.6, 3.6, .6)),
    (CUT2, 2, V(2, 0, 2.3, 11.5, 3.2), V(2, 0, 2.1, 9.6, 2.9)), (CUT3, 3, V(3, 0, 2.4, 13.8, 3.6, -.8), V(3, 0, 2.3, 12.6, 3.2, .4)),
    (CUT4, 4, V(4, 0, 2.5, 12, 3.6, .6), V(4, 0, 2.4, 10.4, 3.2, -.3)), (CUT5, 5, V(5, .1, 2.2, 14, 3.4, 1.2), V(5, 0, 2.2, 13, 3.0, -.6)),
    (CUT6, 6, V(6, 0, 3, 8.5, 3.4), V(6, 0, 3, 11.5, 3.4)), (CUT7, 7, V(7, .2, 2.9, 15.4, 4.8), V(7, .2, 2.9, 14.6, 4.3)),
    (S[6] + .1, 7, V(7, .2, 2.9, 14.6, 4.3), V(7, 2.0, 3.5, 9.2, 4.0)), (CUT8, 8, V(8, 0, 2.0, 12.4, 4.8, -.5), V(8, 0, 2.0, 11.4, 4.5, .3)), (CUT9, 0, HK, HK)]
SPD = {1: .85, 9: 1.2}
json.dump(dict(pops=PT, pull=PULL, cuts=[c[0] for c in SHOTS if c[0] != PULL], fail=FAIL, join=JOIN, wrap=WRAP, drop=DROP, h1=H1, h2=H2, win=WIN, cut8=CUT8, cut9=CUT9, spots=[CUT6 + .1 + i * .13 for i in range(8)],
    panel=[CUT3 + .75, FAIL], row=.42), open(f"{W}/events.json", "w"))
def squash(o, s): o.scale = (1 + .5 * (1 - s), 1 + .5 * (1 - s), s)
def bounce(t, a, amp=.25): x = t - a; return 1 - amp * math.exp(-x * 7) * math.cos(x * 22) if x > 0 else 1

def update(t):
    k = max(i for i, s in enumerate(SHOTS) if t >= s[0] - 1e-6); a, st, c0, c1 = SHOTS[k]
    e = ease(t, a, SPD[k]) if k in SPD else cl((t - a) / ((SHOTS[k + 1][0] if k + 1 < len(SHOTS) else END) - a))
    look(mix(c0[0], c1[0], e), mix(c0[1], c1[1], e)); LT.location = (SX[st], 0, 0)
    if st == 0: LT.location = (0, 0, 1.6)
    # --- 0 指でプチッ ---
    h = t if t < CUT9 - .1 else t - END
    for (i, j), g in GRID.items():
        x, z = i * SP + (j % 2) * SP / 2, .4 + j * .6; w = 0
        if PULL + .7 < h < CUT1: w = .12 * max(0, math.sin((h - PULL - .7) * 7 - math.hypot(x, z - 4) * .9))
        g[0].location = (x, -w, z); g[0].scale = (1 + w, 1 + w, 1 + w)
        if (i, j) in ORDER:
            p = PT[ORDER.index((i, j))]; pr = ease(h, p - .16, .16)
            for o in g: o.location = HIDE
            if h < p - .12: g[0].location = (x, 0, z)
            elif h < p: g[1].location = (x, 0, z); g[1].scale = (1 + .22 * pr, 1 - .55 * pr, 1 + .22 * pr)
            else: s = bounce(h, p, .35); g[2].location = (x, 0, z); g[2].scale = (2 - s, 1, 2 - s)
    keys = [(-1.15, (1.9, -1.7, 3.2)), (-.45, (.42, -.85, 6.0))]
    for (i, j), p in zip(ORDER, PT):
        x, z = i * SP + (j % 2) * SP / 2, .4 + j * .6
        keys += [(p - .2, (x + .03, -.52, z - .03)), (p - .02, (x, -.06, z)), (p + .06, (x, -.06, z))]
    keys += [(PULL + .25, (2.4, -2.2, 3.4))]
    HAND.location = keyed(h, keys) if (st == 0 and h < PULL + .3) else HIDE
    lp = [(p, o) for p, o in zip(PT, ORDER) if p <= h < p + .36]
    for n, s in enumerate(STAR):
        if not lp: s.location = HIDE; continue
        p, (i, j) = lp[0]; u = (h - p + .05) / .41; an = n * math.pi / 4 + .3
        s.location = (i * SP + (j % 2) * SP / 2 + math.cos(an) * (.25 + .6 * ease(u, 0, 1)), -.4, .4 + j * .6 + math.sin(an) * (.25 + .6 * ease(u, 0, 1))); s.scale = (1.2 * (1 - u * .7),) * 3; s.rotation_euler = (0, u * 3 + n, 0)
    SOF.set(t); SOFA.scale = (1, 1, bounce(t, PULL + .75, .15))
    # --- 1 機械 ---
    sp = (t - CUT1) * 1.45
    ROLLER[0].rotation_euler = (sp * 3, 0, 0)
    for j, row in enumerate(MR):
        d = (sp + j * .6) % 4.2; n = math.floor((sp + j * .6) / 4.2)
        for i, o in enumerate(row):
            s = back(d, .35 + .09 * i, .45) if d > .35 + .09 * i else 0
            o.location = (SX[1] - 1.28 + i * .62 + ((j + n) % 2) * .1, .28, 4.05 - d); o.scale = (max(.001, s),) * 3
    for q, (r, b, f, hd) in enumerate(INV):
        f.set(t, ph=q); b.location.z = .13 * abs(math.sin((t + q * .2) * 7)); b.rotation_euler = (0, (.07 - .14 * q) + .05 * math.sin(t * 7), (.35 if q == 0 else -.35))
        hd[1 - q].location = ((.55, -.55)[q], -.3, 1.0 + .18 * math.sin(t * 9 + q))
        if t > S[1] + 2.9: hd[q].location = ((-.6, .6)[q], -.2, 1.5 + .12 * math.sin(t * 14))
        else: hd[q].location = ((-.56, .56)[q], -.2, .75)
    # --- 2 お客さんは素通り ---
    for q, (r, b, f, hd) in enumerate(SHOP):
        u = (t - CUT2 + .25 - q * .35) / 1.35; r.location = (SX[2] + (-4.2 + 8.4 * u) * (1 - 2 * q), -1.9 - .7 * q, 0) if st == 2 else HIDE
        b.location.z = .14 * abs(math.sin(t * 11 + q)); b.rotation_euler = (0, .07 * math.sin(t * 11), (1.0, -1.0)[q]); f.set(t, ph=q)
    # --- 主役 ---
    sad, crown, sc_, rz, z = False, 0, 1, .05 * math.sin(t * 5), 0
    if st == 2: p = (SX[2], -.1, 1.03); sad = t > S[2] + .45; sc_ = 1.15 - .14 * ease(t, S[2] + .5, .3); rz = -.25 * math.sin((t - CUT2) * 4)
    elif st == 3:
        u = ease(t, CUT3 + .1, .5); p = (SX[3] - 4 + 4 * u, -.9, 0); z = hop(t, CUT3 + .1, .5, .9); sad = t > FAIL + .1
        sc_ = bounce(t, CUT3 + .6) - .14 * ease(t, FAIL + .05, .25); z += .1 * abs(math.sin(t * 8)) if CUT3 + .8 < t < FAIL else 0
    elif st == 4:
        u = ease(t, JOIN - .4, .45); p = (SX[4] + 4 - 2.75 * u, -.35, 1.31); z = hop(t, JOIN - .4, .45, .9) + hop(t, WRAP - .05, .3, .3) + hop(t, DROP + .5, .4, .3); sc_ = .95 * bounce(t, JOIN + .05); rz = -.35 * (t > JOIN)
    elif st == 7:
        q = [(PX[i], PH[i]) for i in range(3)]; u1, u2 = ease(t, H1 - .38, .38), ease(t, H2 - .38, .38)
        x = PX[0] + 2 * u1 + 2 * u2; zz = PH[0] + (PH[1] - PH[0]) * u1 + (PH[2] - PH[1]) * u2
        p = (SX[7] + x, -.1, zz); z = hop(t, H1 - .38, .38, .8) + hop(t, H2 - .38, .38, .8); sc_ = bounce(t, H1) * bounce(t, H2) * bounce(t, WIN + .1)
        sad = t < H2 - .3 and not H1 - .4 < t < H1 - .05
        if S[6] < t < S[6] + 1.0: sad = True; sc_ = 1 - .1 * ease(t, S[6], .2)
        crown = ease(t, WIN - .25, .35)
        if t > WIN + .3: z += .28 * abs(math.sin((t - WIN - .3) * 7.5)); rz = .3 * math.sin((t - WIN) * 7.5)
    else: p = HIDE
    ROLL.location = (p[0], p[1], p[2] + z); squash(RB, sc_); RB.rotation_euler = (0, .04 * math.sin(t * 6), rz); RF.set(t, sad, 2)
    ROLL.scale = (1.15,) * 3 if st in (2, 3) else (1, 1, 1)
    CROWN.location = (0, 0, 1.62 + 3 * (1 - crown)) if crown > 0 else HIDE; CROWN.scale = (1.15,) * 3
    # --- 3 温室 ---
    for n, (o, x, zz) in enumerate(PAN):
        a = CUT3 + .75 + (zz * .16 + (x - SX[3] + 2.5) * .11); s = back(t, a, .25) if t > a else 0; f = max(0, t - FAIL - (n * 37 % 11) * .025)
        o.location = (x, 2.3 - 1.2 * min(1, f * 2), max(.12, zz - 9 * f * f)); o.scale = (max(.001, s),) * 3; o.rotation_euler = (-1.5 * min(1, f * 2), f * (n % 3 - 1) * 2 if f < .6 else (n % 3 - 1) * 1.2, 0)
    for q, (s, f) in enumerate(PLANT):
        d = ease(t, FAIL + .05, .35); f.set(t, t > FAIL, q); s.rotation_euler = (.1 * d, (.45 - .9 * q) * d * -1 + .05 * math.sin(t * 6 + q) * (1 - d), 0); s.location.z = .6 + (1 - d) * .08 * abs(math.sin(t * 8 + q))
    # --- 4 花びん ---
    if st == 4:
        fear = t < WRAP; sh = .05 * math.sin(t * 60) if fear else 0
        hv = hop(t, DROP, .5, 1.25) + hop(t, DROP + .52, .3, .35); VASE.location = (SX[4] - .55 + sh, 0, 1.31 + hv); VASE.scale = (1, 1, 1)
        s = 1 - .16 * max(0, math.sin(cl((t - DROP - .48) / .14) * math.pi)); squash(VASE, s); VASE.rotation_euler = (0, .06 * math.sin(t * 25) if fear else .08 * math.sin(t * 6), 0); VF.set(t, fear)
        w = ease(t, WRAP - .1, .4); VW.scale = (1 + .5 * (1 - w), 1 + .5 * (1 - w), max(.001, w)); VW.rotation_euler = (0, 0, -5 * (1 - w)); VW.hide_render = w <= 0
    # --- 5 トラック ---
    u = t - CUT5; tx = -7 * (1 - ease(u, -.25, .7)); TRK.location = (SX[5] + .3 + tx, 0, .03 + .05 * abs(math.sin(t * 15))); TF.set(t, ph=1); PCF.set(t, ph=3)
    PC.location.z = .95 + .16 * abs(math.sin(t * 9)); PC.scale = (1, 1, 1 + .04 * math.sin(t * 18))
    for w in WHL: w.rotation_euler = (0, t * 9, 0)
    for r in REEL: r.rotation_euler = (0, t * 5, 0)
    for i, o in enumerate(DASH): o.location = (SX[5] + 9 - (i * 2 + u * 6) % 18, -2.3, .06)
    for i, o in enumerate(POLE): o.location = (SX[5] + 9 - (i * 4.5 + u * 4 + 2) % 18, 3.2, 0)
    # --- 6 地球 ---
    GLB.rotation_euler = (0, .1 * math.sin(t * 4), .16 * math.sin(t * 3)); GF.set(t, ph=1); GLB.location.z = 3 + .1 * math.sin(t * 5)
    for i, (o, (la, lo)) in enumerate(zip(GP, SPOT)):
        a = CUT6 + .1 + i * .13; s = back(t, a - .08, .25) if t > a - .08 else 0; pp = on(la, lo, 1.5 + 1.2 * (1 - ease(t, a - .08, .2))); o.location = pp; o.scale = (max(.001, s) * 1.05,) * 3
        o.rotation_mode = "QUATERNION"; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(pp)
    # --- 7 宝物 ---
    for i, o in enumerate(ICON):
        on_ = (t < H1 - .2, H1 - .2 <= t < H2 - .2, t >= H2 - .2)[i]; s = 1.12 if on_ else .95; o.scale = (s, 1, s); o.location.z = PH[i] * 1 + (.06 * math.sin(t * 8) if on_ else 0) + 1 - s
    g = 1 - ease(t, S[6] + .05, .3); ICON[2].scale = tuple(v * max(.001, g) for v in ICON[2].scale); ICON[2].location.z += 2 * (1 - g)
    w = t - WIN
    for o, (vx, vz, vy, ph) in zip(COIN, CD):
        o.location = (SX[7] + 2 + vx * w, -.9 + vy * w * .6, PH[2] + .6 + vz * w - 5.2 * w * w) if 0 < w < 1.5 else HIDE; o.rotation_euler = (math.pi / 2 + w * 5, ph + w * 6, 0)
    for i, o in enumerate(RAY):
        o.location = (SX[7] + 2, 4.6, 3.8) if w > 0 else HIDE; o.rotation_euler = (0, i * math.pi / 6 + t * .5, 0); s = max(.001, ease(w, 0, .3)); o.scale = (s, 1, s)
    # --- 8 ベルトコンベヤー ---
    m = (t - CUT8) * 1.9
    for i, (r, (g, f)) in enumerate(zip(BX, BF)):
        r.location = (SX[8] + 4.2 - ((i * 3.1 + m + 1.4) % 12.4) + (0 if 1 else 0), 0, 1.26); f.set(t, ph=i); g.location.z = .95 + .12 * abs(math.sin(t * 8 + i)); g.rotation_euler = (0, .1 * math.sin(t * 8 + i), 0)
    for i, o in enumerate(CLT): o.location = (SX[8] + 7 - (i + m) % 14, 0, 1.26)

run(update, dict(roll2=(SX[2], 0, 3.3), pc=(SX[5] - .7, 0, 4.3), p0=(SX[7] - 2, 1.2, 4.7), p1=(SX[7], 1.2, 5.1), p2=(SX[7] + 2, 1.2, 6.0), pop=(.33, 0, 6.4), vase=(SX[4] - .5, 0, 4.6)))
