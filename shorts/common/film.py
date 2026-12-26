"""感動系ショートの共通部品：舞台ごとの空・光・カメラ割り、人、車、点字ブロックなど。kit.py の上に重ねて使う。
舞台は x方向に400ずつ離して置き、光は今の舞台へ毎フレーム運ぶ（ライトの数を増やさないため）。"""
import kit, bmesh
from mathutils import Matrix, Euler
# 部品が数百個になると bpy.ops は急に遅くなるので、形を直接作る版に差し替える（kit の Face なども速くなる）
def _add(make, loc, m, parent, bevel, scale=(1, 1, 1), rot=(0, 0, 0)):
    b = bmesh.new(); make(b); me = bpy.data.meshes.new("m"); b.to_mesh(me); b.free()
    o = bpy.data.objects.new("o", me); kit.sc.collection.objects.link(o); o.location = loc; o.scale = scale; o.rotation_euler = rot
    return kit.fin(o, m, parent, bevel)
def _box(size, loc, m, parent=None, bevel=.04): return _add(lambda b: bmesh.ops.create_cube(b, size=1, matrix=Matrix.Diagonal((*size, 1))), loc, m, parent, bevel)
def _cyl(r, h, loc, m, parent=None, bevel=.02, rot=(0, 0, 0), v=40, r2=None):
    return _add(lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=v, radius1=r, radius2=r if r2 is None else r2, depth=h), loc, m, parent, bevel, rot=rot)
def _ball(r, loc, m, parent=None, scale=(1, 1, 1), seg=24):
    return _add(lambda b: bmesh.ops.create_uvsphere(b, u_segments=seg, v_segments=seg // 2, radius=r), loc, m, parent, 0, scale)
import bpy
kit.box, kit.cyl, kit.ball = _box, _cyl, _ball
from kit import *
GAPX = 400
def stage(i): return empty((i * GAPX, 0, 0))

# ---------- 空（画面の上下でグラデーション） ----------
nt = wd.node_tree; nt.nodes.clear()
_nd = lambda k: nt.nodes.new("ShaderNode" + k)
_out, _mx, _sky, _amb, _lp, _tc, _sep, _rp = [_nd(k) for k in ("OutputWorld", "MixShader", "Background", "Background", "LightPath", "TexCoord", "SeparateXYZ", "ValToRGB")]
_rp.color_ramp.elements.new(.5)
for a, b in ((_tc.outputs["Window"], _sep.inputs[0]), (_sep.outputs[1], _rp.inputs[0]), (_rp.outputs[0], _sky.inputs[0]), (_lp.outputs["Is Camera Ray"], _mx.inputs[0]),
             (_amb.outputs[0], _mx.inputs[1]), (_sky.outputs[0], _mx.inputs[2]), (_mx.outputs[0], _out.inputs[0])): nt.links.new(a, b)
_L = []
for _ in range(3):
    l = bpy.data.lights.new("s", "AREA"); o = bpy.data.objects.new("s", l); sc.collection.objects.link(o); _L.append((l, o))
def _c(h): return srgb(h)
class Mood:
    """空の色（下・中・上）、環境光、主光・補助光・逆光（位置, 強さ, 色, 大きさ）"""
    def __init__(s, sky, amb, power, *lights): s.sky, s.amb, s.power, s.lights = sky, amb, power, lights
def set_mood(m, x):
    for e, c, p in zip(_rp.color_ramp.elements, m.sky, (.30, .52, .92)): e.color = _c(c); e.position = p
    _amb.inputs[0].default_value = _c(m.amb); _amb.inputs[1].default_value = m.power
    for (l, o), (loc, tg, w, col, size) in zip(_L, m.lights):
        l.energy = w; l.color = _c(col)[:3]; l.size = size; o.location = (loc[0] + x, loc[1], loc[2])
        o.rotation_euler = (Vector(tg) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
SUNSET = Mood(("FFB56B", "FF9E7A", "8C7BC9"), "FFD9C0", .55, ((-5, -7, 8), (0, 0, 1), 900, "FFE2B8", 4), ((6, -6, 4), (0, 0, 1), 260, "C9C4FF", 5), ((1, 12, 7), (0, 0, 1), 900, "FF9A4A", 5))
NIGHT = Mood(("2A3568", "1B2450", "0D1333"), "8FA3E8", .28, ((-2, -3, 6), (0, 0, 1), 330, "FFC27A", 1.5), ((6, -6, 5), (0, 0, 1), 200, "7F9BFF", 5), ((0, 8, 8), (0, 0, 1), 260, "8FA8FF", 5))
DAY = Mood(("DFF3FF", "A9DBFF", "5FAEF2"), "DCEBFF", .75, ((-5, -8, 10), (0, 0, 1), 1200, "FFF3DC", 4), ((7, -7, 6), (0, 0, 1), 420, "D8E6FF", 5), ((0, 9, 9), (0, 0, 1), 350, "FFF0D0", 5))
WINTER = Mood(("B9C8DE", "93A7C8", "5D7099"), "B8CBEE", .6, ((-5, -8, 10), (0, 0, 1), 620, "DDE8FF", 5), ((7, -7, 6), (0, 0, 1), 260, "C4D3FF", 5), ((0, 9, 9), (0, 0, 1), 300, "E6EEFF", 5))
DAWN = Mood(("FFE1A6", "FFC4A3", "8FB4EA"), "FFE9D6", .7, ((-6, -8, 9), (0, 0, 1), 1150, "FFEBC8", 4), ((7, -7, 5), (0, 0, 1), 360, "DDD8FF", 5), ((2, 12, 7), (0, 0, 1), 700, "FFC070", 5))

# ---------- カメラ割り：[(開始, 舞台, 見る点, カメラ, 終わりの見る点, 終わりのカメラ, 光)] ----------
def shoot(t, shots):
    i = max(k for k, s in enumerate(shots) if t >= s[0] or k == 0); a = shots[i]; e = shots[i + 1][0] if i + 1 < len(shots) else END
    k = cl((t - a[0]) / (e - a[0])); k = k + (k * k * (3 - 2 * k) - k) * .6; x = a[1] * GAPX
    off = lambda p: (p[0] + x, p[1], p[2])
    look(off(mix(a[2], a[4], k)), off(mix(a[3], a[5], k))); set_mood(a[6], x); return i

# ---------- 人（体・頭・髪・手足） ----------
SKIN = mat("FFD0A3", .5)
class Person:
    def __init__(s, parent, shirt="3A86FF", hair="4A3024", k=1, pants="2A3558", cane=False, legs=True, long=False, skin=None):
        sk = skin or SKIN; s.root = empty((0, 0, 0), parent); s.root.scale = (k,) * 3; s.bod = empty((0, 0, 0), s.root); m = mat(shirt, .55)
        ball(.46, (0, 0, .66), m, s.bod, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.46), sk, s.bod, seg=32)
        ball(.5, (0, .08, 1.57), mat(hair, .6), s.bod, (1, .97, .92), 32)
        if long: ball(.42, (0, .2, 1.2), mat(hair, .6), s.bod, (1.05, .7, 1.1), 28)
        s.face = Face(s.bod, 0, -.43, 1.42, 1.05); s.shut = cane
        s.hands = [ball(.12, (q * .5, -.12, .66), sk, s.bod, seg=16) for q in (-1, 1)]
        for q in (-1, 1): ball(.14, (q * .43, -.03, .82), m, s.bod, (.9, .9, 1.5), 16)
        s.feet = [ball(.17, (q * .2, -.05, .1), mat(pants, .5), s.root, (1, 1.4, .7), 16) for q in (-1, 1)] if legs else []
        s.cane = None
        if cane:
            s.cane = empty((.5, -.22, .72), s.bod); w = mat("FFFFFF", .3, emit=.25); r = mat("E8413C", .4)
            line([(0, 0, 0), (0, -.62, -.52)], .028, w, s.cane); line([(0, -.62, -.52), (0, -.78, -.66)], .03, r, s.cane)
    def pose(s, t, pos, turn=0, walk=0, sad=False, ph=0, dz=0):
        s.root.location = (pos[0], pos[1], (pos[2] if len(pos) > 2 else 0)); s.root.rotation_euler = (0, 0, turn)
        s.bod.location.z = abs(math.sin(t * 8 + ph)) * .09 * walk + dz + .012 * math.sin(t * 2.4 + ph); s.bod.rotation_euler = (0, .045 * math.sin(t * 8 + ph) * walk, 0)
        for i, f in enumerate(s.feet): a = t * 8 + ph + i * math.pi; f.location.z = .1 + .13 * max(0, math.sin(a)) * walk; f.location.y = -.05 + .15 * math.cos(a) * walk
        s.face.set(t, sad, ph)
        if s.shut:
            for e in s.face.eyes: e.scale = (1.15, .5, .16)             # 目を閉じたやさしい顔
        if s.cane: s.cane.rotation_euler = (0, 0, .42 * math.sin(t * 4 + ph) * walk)

def car(parent, col, face=True, k=1):
    """-y を向いた丸い車。特定の車種は再現しない"""
    r = empty((0, 0, 0), parent); b = empty((0, 0, 0), r); r.scale = (k,) * 3; m = mat(col, .25, coat=.8); g = mat("20304A", .1, coat=1); ch = mat("E9EDF2", .2, .6)
    box((1.7, 3.3, .72), (0, 0, .72), m, b, .3); box((1.42, 1.8, .74), (0, .25, 1.3), m, b, .3)
    box((1.18, .1, .42), (0, -.64, 1.36), g, b, .12); box((1.48, 1.25, .36), (0, .27, 1.36), g, b, .1); box((1.1, .1, .36), (0, 1.13, 1.36), g, b, .1)
    box((1.6, .16, .16), (0, -1.66, .46), ch, b, .07)
    for q in (-1, 1):
        ball(.17, (q * .6, -1.6, .8), mat("FFF3C4", .2, emit=1.4), b, (1, .5, 1), 20)
        ball(.1, (q * .62, 1.62, .78), mat("FF4040", .3, emit=.8), b, (1, .5, 1), 16)
        for y in (-1.05, 1.05):
            cyl(.34, .24, (q * .78, y, .34), mat("1C1E26", .7), r, .06, (0, math.pi / 2, 0)); cyl(.17, .27, (q * .79, y, .34), ch, r, .03, (0, math.pi / 2, 0))
    f = Face(b, 0, -1.63, .84, .82) if face else None
    return r, b, f

def building(parent, x, y, w, d, h, col, lit=.5, seed=0):
    """窓のあるビル。根元が原点なので、z を動かすと地面から生えてくる"""
    rr = random.Random(seed); o = empty((x, y, 0), parent); box((w, d, h), (0, 0, h / 2), mat(col, .7), o, .08)
    on, off = mat("FFE39A", .4, emit=1.1), mat("6C7FA6", .3)
    nx, nz = max(2, int(w / .62)), max(2, int(h / .85))
    for i in range(nx):
        for j in range(nz): box((.3, .05, .42), (-w / 2 + w * (i + .5) / nx, -d / 2 - .01, .5 + (h - .6) * (j + .3) / nz), on if rr.random() < lit else off, o, .02)
    return o
def tree(parent, x, y, k=1, col="5FAE5B", pine=False):
    o = empty((x, y, 0), parent); o.scale = (k,) * 3; cyl(.13, .8, (0, 0, .4), mat("7A5238", .7), o, v=14); m = mat(col, .7)
    if pine:
        for i in range(3):
            cyl(.75 - .17 * i, .95, (0, 0, 1.0 + .52 * i), m, o, .03, v=24, r2=.02)
    else:
        for x_, y_, z_, r in ((0, 0, 1.35, .62), (-.4, 0, 1.1, .42), (.4, .05, 1.12, .44)): ball(r, (x_, y_, z_), m, o, seg=20)
    return o

YEL = mat("FFC61A", .4, coat=.4); YEL2 = mat("FFD84A", .35, coat=.5)
_tile = {}
def tile(parent, loc, k=1, bars=False):
    """点字ブロック1枚（1辺1、上面に丸い点5×5）。形を使い回すので大量に置ける"""
    if bars not in _tile:
        o = [box((.98, .98, .12), (0, 0, .06), YEL, None, .03)]
        if bars: o += [box((.1, .8, .07), (-.33 + .22 * i, 0, .14), YEL2, None, .03) for i in range(4)]
        else: o += [ball(.07, (-.36 + .18 * i, -.36 + .18 * j, .12), YEL2, None, (1, 1, .75), 12) for i in range(5) for j in range(5)]
        # 全部を1つの形にまとめる
        bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new()
        for q in o:
            me = bpy.data.meshes.new_from_object(q.evaluated_get(dg)); me.transform(q.matrix_world); n = len(bm.faces); bm.from_mesh(me); bm.faces.ensure_lookup_table()
            for f in bm.faces[n:]: f.material_index = 0 if q is o[0] else 1; f.smooth = True
            if q is not o[0]: bpy.data.objects.remove(q)
        me = bpy.data.meshes.new("tile"); bm.to_mesh(me); bm.free(); o[0].modifiers.clear(); o[0].data = me; me.materials.append(YEL); me.materials.append(YEL2)
        _tile[bars] = o[0]; o[0].location = HIDE
    c = _tile[bars].copy(); sc.collection.objects.link(c); c.parent = parent; c.location = loc; c.scale = (k,) * 3
    return c

class Flakes:
    """ふわふわ漂う粒（雪・花びら・光）。範囲の中を繰り返し流れる"""
    def __init__(s, parent, n, lo, hi, m, r=.05, v=(.1, 0, -.6), seed=1):
        q = random.Random(seed); s.lo, s.hi, s.v = lo, hi, v; s.o = [(ball(r * q.uniform(.6, 1.3), HIDE, m, parent, seg=8), [q.uniform(a, b) for a, b in zip(lo, hi)], q.uniform(0, 6)) for _ in range(n)]
    def set(s, t, on=True):
        for o, p, ph in s.o:
            if not on: o.location = HIDE; continue
            o.location = [a + (x - a + v * t + (.18 * math.sin(t * 1.3 + ph) if i == 0 else 0)) % (b - a) for i, (x, a, b, v) in enumerate(zip(p, s.lo, s.hi, s.v))]

class Ribbon:
    """平らな帯（シートベルトなど）。毎フレーム点を渡すと形が変わる"""
    def __init__(s, parent, m, width, n):
        s.n, s.w = n, width; me = bpy.data.meshes.new("rb"); me.from_pydata([(0, 0, i * .01 + j * .001) for i in range(n) for j in range(2)], [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)]); me.update()
        s.o = bpy.data.objects.new("rb", me); sc.collection.objects.link(s.o); s.o.parent = parent; me.materials.append(m); me.shade_smooth()
        d = s.o.modifiers.new("s", "SOLIDIFY"); d.thickness = .03; d.offset = 0
    def set(s, pts, face=(0, -1, 0)):
        L = length(pts); q = [Vector(along(pts, L * i / (s.n - 1))) for i in range(s.n)]; out = []; f = Vector(face)
        for i, p in enumerate(q):
            a = q[min(i + 1, s.n - 1)] - q[max(i - 1, 0)]; w = a.cross(f); w = w.normalized() * s.w / 2 if w.length > 1e-6 else Vector((s.w / 2, 0, 0)); out += [*(p - w), *(p + w)]
        s.o.data.vertices.foreach_set("co", out); s.o.data.update()

def heart(parent, k, m, d=.3):
    pts = [(k * .062 * 16 * math.sin(a) ** 3, k * .062 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))) for a in (2 * math.pi * i / 36 for i in range(36))]
    return prism(pts, d * k, (0, 0, 0), m, parent, .08 * k)
GOLD = mat("FFC02E", .22, .8)
def coin(parent, loc, r=.3):
    o = empty(loc, parent); cyl(r, r * .28, (0, 0, 0), GOLD, o, .03, v=28); cyl(r * .7, r * .34, (0, 0, 0), mat("FFD767", .3, .6), o, .02, v=24); return o
