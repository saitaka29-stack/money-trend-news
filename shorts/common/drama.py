"""ドラマ風ショートの部品：人物・腕・表情・涙・カット割り・場面ごとの照明。kit.py の上に重ねて使う"""
from kit import *

class Actor(Face):
    """眉・涙・視線つきの顔。mood: happy / sad / shock"""
    def __init__(s, parent, x, y, z, k=1, ink=EYE, cheeks=True):
        super().__init__(parent, x, y, z, k, ink, cheeks)
        s.base = [e.location.copy() for e in s.eyes]
        s.brow = [line([(-.075 * k, 0, 0), (0, 0, .018 * k), (.075 * k, 0, 0)], .016 * k, ink, parent) for _ in (0, 1)]
        s.bp = [(x + q * .21 * k, y - .05 * k, z + .17 * k) for q in (-1, 1)]
        s.o = ball(.05 * k, (x, y - .03 * k, z - .13 * k), ink, parent, (1, .4, 1.25), 14)
        w = mat("7FD4FF", .08, emit=.35, coat=1)
        s.tears = [ball(.05 * k, (0, 0, 0), w, parent, (1, .7, 1.35), 12) for _ in range(4)]
        s.wet = [ball(.045 * k, (x + q * .21 * k, y - .04 * k, z - .075 * k), w, parent, (1.5, .6, .8), 12) for q in (-1, 1)]
        s.p = (x, y, z)
    def act(s, t, mood="happy", gaze=(0, 0), cry=False, ph=0):
        k = s.k; s.set(t, mood == "sad", ph)
        for e, b in zip(s.eyes, s.base):
            e.location = (b.x + gaze[0] * .05 * k, b.y, b.z + gaze[1] * .05 * k)
            if mood == "shock": e.scale = (1.25, .5, 1.5)
        s.o.hide_render = mood != "shock"
        if mood == "shock":
            for m in s.m: m.hide_render = True
        for i, (b, p) in enumerate(zip(s.brow, s.bp)):
            q = -1 if i == 0 else 1
            b.location = (p[0], p[1], p[2] + (.05 * k if mood != "sad" else 0)); b.rotation_euler = (0, q * (.42 if mood == "sad" else -.05), 0)
        x, y, z = s.p
        for i, w in enumerate(s.wet): w.hide_render = not cry
        for i, w in enumerate(s.tears):
            u = (t * 1.1 + i * .5 + (i % 2) * .23) % 2; q = -1 if i % 2 == 0 else 1
            w.hide_render = not cry or u > 1
            w.location = (x + q * (.215 + .05 * u) * k, y - .06 * k, z - (.09 + .33 * u * u) * k)

def limb(r, m, parent=None): return cyl(r, 1, (0, 0, 0), m, parent, 0, v=16)
def reach(o, a, b):
    a, b = Vector(a), Vector(b); d = b - a
    o.location = (a + b) / 2; o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.scale = (1, 1, max(.01, d.length))

class Person:
    """-y を向いた人。背の高さは約1.95×大きさ"""
    def __init__(s, shirt, hair="3B2A24", skin="FFCF9E", k=1):
        s.k = k; s.root = empty(); s.root.scale = (k,) * 3; s.b = empty((0, 0, 0), s.root)
        s.shirt = mat(shirt, .6); sk = mat(skin, .5); h = mat(hair, .6)
        ball(.5, (0, 0, .62), s.shirt, s.b, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), sk, s.b, seg=32)
        ball(.5, (0, .07, 1.56), h, s.b, (1, .97, .92), 32); s.face = Actor(s.b, 0, -.43, 1.4, 1.05)
        s.feet = [ball(.17, (q * .22, -.05, .1), mat("22304F", .5), s.root, (1, 1.4, .7)) for q in (-1, 1)]
        s.arm = [limb(.12, s.shirt, s.b) for _ in (0, 1)]; s.hand = [ball(.14, (0, 0, 0), sk, s.b, seg=16) for _ in (0, 1)]
        s.sh = [(q * .4, -.08, .92) for q in (-1, 1)]
    def pose(s, t, pos, hands=(None, None), walk=0, turn=0, bow=0):
        """hands: 世界座標。None なら体の横に下ろす"""
        s.root.location = pos; s.b.location.z = abs(math.sin(t * 11)) * .1 * walk + .012 * math.sin(t * 3)
        s.b.rotation_euler = (bow, .06 * math.sin(t * 11) * walk, turn)
        for i, f in enumerate(s.feet): f.location.z = .1 + .16 * max(0, math.sin(t * 11 + i * math.pi)) * walk
        c, n = math.cos(turn), math.sin(turn)
        for i, h in enumerate(hands):
            q = -1 if i == 0 else 1
            if h is None: v = Vector((q * .6, -.12 + .12 * math.sin(t * 11 + i * math.pi) * walk, .5))
            else:
                d = (Vector(h) - Vector(pos)) / s.k; d.z -= s.b.location.z; v = Vector((d.x * c + d.y * n, -d.x * n + d.y * c, d.z))
            reach(s.arm[i], s.sh[i], v); s.hand[i].location = v

# ---------- 場面 ----------
class Lights:
    """場面ごとに点け消しする照明（使わない場面の光は計算から外して、ノイズと時間を減らす）"""
    def __init__(s): s.d = {}
    def area(s, n, loc, target, size, col):
        area(loc, target, size, 1, col); s.d[n] = bpy.context.scene.collection.objects[-1]
    def spot(s, n, loc, target, col, ang=.6, soft=.3):
        l = bpy.data.lights.new(n, "SPOT"); l.color = col; l.spot_size = ang; l.spot_blend = .6; l.shadow_soft_size = soft
        o = bpy.data.objects.new(n, l); sc.collection.objects.link(o); o.location = loc
        o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); s.d[n] = o
    def set(s, **e):
        for n, o in s.d.items(): v = e.get(n, 0); o.hide_render = v <= .5; o.data.energy = max(v, 0)
def world(col, k): bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = k
def shots(t, table):
    """[(開始, (注視点, 位置), (注視点, 位置), 動く秒数)] カットで切り替え、カット内はゆっくり寄る"""
    s = [x for x in table if x[0] <= t + 1e-6][-1]; e = ease(t, s[0], s[3])
    look(mix(s[1][0], s[2][0], e), mix(s[1][1], s[2][1], e)); return table.index(s)
def shake(t, a, k=.08, d=.35):
    if a <= t < a + d:
        u = k * (1 - (t - a) / d); cam.location.x += u * math.sin(t * 90); cam.location.z += u * math.cos(t * 77)
def glow(m, v): next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Emission Strength"].default_value = v
def coin(kind="FFC21F"):
    o = empty(); m = mat(kind, .28, coat=.6, emit=.12); cyl(.3, .13, (0, 0, 0), m, o, .03); cyl(.21, .15, (0, 0, 0), mat("FFDF6B" if kind == "FFC21F" else "FF8A8A", .3, emit=.12), o, .02)
    return o
