"""ドラゴン・人・金貨など、くり返し使うキャラの部品。kit を先に読み込んで使う。"""
from kit import *

def merge(build):
    """build() が作った物を1つのメッシュにまとめる（同じ物をたくさん並べても軽い）"""
    old = set(sc.objects); build(); bpy.context.view_layer.update()
    new = [o for o in sc.objects if o not in old]; dg = bpy.context.evaluated_depsgraph_get()
    vs, fs, mi, ms = [], [], [], []
    for o in new:
        if o.type not in ("MESH", "CURVE", "FONT") or o.hide_render: continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); n = len(vs)
        m = o.data.materials[0]
        if m not in ms: ms.append(m)
        vs += [o.matrix_world @ v.co for v in me.vertices]
        for p in me.polygons: fs.append([n + i for i in p.vertices]); mi.append(ms.index(m))
    for o in new: bpy.data.objects.remove(o)
    me = bpy.data.meshes.new("merged"); me.from_pydata(vs, [], fs)
    for m in ms: me.materials.append(m)
    me.polygons.foreach_set("material_index", mi); me.polygons.foreach_set("use_smooth", [True] * len(fs)); me.update()
    return me
def inst(me, loc=HIDE, parent=None):
    o = bpy.data.objects.new("i", me); sc.collection.objects.link(o); o.location = loc; o.parent = parent; return o
def put(o, loc, s=1, rot=None):
    o.location = loc; o.scale = (s,) * 3 if not isinstance(s, tuple) else s
    if rot is not None: o.rotation_euler = rot
def arc(p, q, e, h): x = mix(p, q, e); return (x[0], x[1], x[2] + h * math.sin(math.pi * e))

GOLD = mat("FFC21F", .24, .55, emit=.12, coat=.4); GOLD2 = mat("E89A0C", .3, .4)
def coin(r=.25):
    def b():
        cyl(r, r * .3, (0, 0, 0), GOLD, rot=(math.pi / 2, 0, 0), bevel=r * .08, v=28)
        for q in (-1, 1): cyl(r * .68, r * .08, (0, q * r * .15, 0), GOLD2, rot=(math.pi / 2, 0, 0), bevel=0, v=24); box((r * .22, r * .1, r * .75), (0, q * r * .18, 0), GOLD, bevel=.01)
    return merge(b)

def sky(col="6EC6FF", y=60): box((200, .2, 160), (0, y, 20), mat(col, 1, emit=.85), bevel=0)
def sun(d, power, col=(1, .95, .86)):
    l = bpy.data.lights.new("s", "SUN"); l.energy = power; l.color = col; l.angle = .15
    o = bpy.data.objects.new("s", l); sc.collection.objects.link(o); o.rotation_euler = Vector(d).to_track_quat("-Z", "Y").to_euler()

class Dragon:
    """-y を向いた、ころんとしたドラゴン。高さ約2.3"""
    def __init__(s, body="35B58A", belly="FFE9A8", wing="FF8A3D", horn="FFF3D6", fire=True):
        m, be, wi, ho = mat(body, .4, coat=.4), mat(belly, .5), mat(wing, .45, coat=.3), mat(horn, .4, coat=.3)
        s.root = empty(); s.body = empty((0, 0, 0), s.root); s.head = empty((0, -.05, 1.35), s.body); B, H = s.body, s.head
        ball(.56, (0, 0, .62), m, B, (1, .92, 1.08), 32); ball(.47, (0, -.17, .57), be, B, (.88, .86, 1), 32)
        ball(.56, (0, 0, .12), m, H, (1.08, .95, .95), 32); ball(.36, (0, -.40, -.06), m, H, (1.15, .85, .72), 28)
        for q in (-1, 1):
            ball(.035, (q * .13, -.695, .05), EYE, H, seg=12)
            bpy.ops.mesh.primitive_cone_add(radius1=.12, radius2=.02, depth=.42, location=(q * .27, .1, .72), rotation=(-.35, q * .35, 0)); fin(bpy.context.object, ho, H)
            ball(.13, (q * .57, .05, .3), m, H, (1.1, .45, .8)); ball(.075, (q * .37, -.42, .06), PINK, H, (1, .4, .7))
            ball(.17, (q * .28, -.12, .1), m, s.root, (1, 1.5, .7))
        for k in range(3): bpy.ops.mesh.primitive_cone_add(radius1=.12 - .02 * k, radius2=.01, depth=.26, location=(0, .32 + .16 * k, .62 - .3 * k), rotation=(-.7 - .45 * k, 0, 0)); fin(bpy.context.object, wi, H)
        s.eyes = []
        for q in (-1, 1):
            e = empty((q * .235, -.44, .27), H); s.eyes.append(e)
            ball(.135, (0, 0, 0), mat("FFFFFF", .25, emit=.25), e, (1, .6, 1.12)); ball(.085, (-q * .02, -.055, 0), EYE, e, (1, .6, 1.15)); ball(.028, (-.03, -.115, .045), WHITE, e, seg=10)
        s.smile, s.frown = [line([(math.cos(math.pi * i / 12) * .17, -.655 - .03 * math.sin(math.pi * i / 12), -.13 - f * math.sin(math.pi * i / 12) * .075) for i in range(13)], .02, EYE, H) for f in (1, -1)]
        s.mouth = ball(.17, (0, -.60, -.14), mat("7A1626", .6), H, (1, .8, .8)); s.tongue = ball(.1, (0, -.70, -.2), PINK, H, (1, .5, .45))
        s.arms = []
        for q in (-1, 1):
            a = empty((q * .46, -.16, .78), B); s.arms.append(a); ball(.13, (q * .1, -.12, -.1), m, a, (1, 1.3, 1.2))
        s.wings = []
        for q in (-1, 1):
            w = empty((q * .3, .38, .95), B); s.wings.append(w)
            prism([(q * x, z) for x, z in (((0, 0), (.35, .55), (1.05, .8), (.95, .4), (.72, .3), (.68, .02), (.42, .02), (.3, -.22)) if q < 0 else ((0, 0), (.3, -.22), (.42, .02), (.68, .02), (.72, .3), (.95, .4), (1.05, .8), (.35, .55)))], .07, (0, 0, 0), wi, w, .03)
        for k in range(6):
            a = k / 5; ball(.25 - .035 * k, (.15 + .62 * a, .5 + .32 * math.sin(a * 2.6), .3 + .32 * a * a), m, B)
        bpy.ops.mesh.primitive_cone_add(radius1=.17, radius2=.01, depth=.3, location=(.88, .66, .75), rotation=(0, .4, 0)); fin(bpy.context.object, wi, B)
        s.fire = [ball(1, HIDE, mat(c, .6, emit=e), seg=14) for c, e in [("FF5A1F", 1.1), ("FF9A1F", 1.2), ("FFD93B", 1.3)] * 5] if fire else []
    def pose(s, t, loc, k=1, turn=0, flap=0, open=0, sad=False, tilt=0, nod=0, wave=0):
        put(s.root, loc, k, (tilt, 0, turn)); br = math.sin(t * 5)
        s.body.scale = (1 + .012 * br, 1 + .012 * br, 1 - .012 * br)
        s.head.rotation_euler = (nod, .05 * math.sin(t * 2.7), 0)
        for q, w in zip((-1, 1), s.wings): a = .55 * math.sin(t * 15) * flap - .1 * br * (1 - flap); w.rotation_euler = (0, q * (-a), q * -.35)
        for q, a in zip((-1, 1), s.arms): a.rotation_euler = (-2.0 * wave * (1 + .15 * math.sin(t * 16 + q)), 0, 0)
        b = .12 if (t + 1.1) % 2.7 < .12 else 1
        for e in s.eyes: e.scale = (1, 1, b)
        s.mouth.scale = (open, .8 * open, .8 * open) if open > .05 else (0.001,) * 3
        s.tongue.scale = (open, .5 * open, .45 * open) if open > .05 else (.001,) * 3
        s.smile.hide_render, s.frown.hide_render = sad or open > .05, not sad or open > .05
    def blow(s, t, target, on, w=.38):
        """口から target へ火を吹く（on=0〜1）"""
        bpy.context.view_layer.update(); a = s.head.matrix_world @ Vector((0, -.75, -.14)); g = Vector(target); n = len(s.fire)
        for i, o in enumerate(s.fire):
            u = ((i / n) + t * 2.3) % 1; r = (.06 + w * u) * on * (1 if i % 3 == 0 else .75 if i % 3 == 1 else .5)
            if on < .05: o.location = HIDE; continue
            j = Vector((math.sin(i * 7 + t * 31), math.cos(i * 5 + t * 27), math.sin(i * 3 + t * 29))) * .1 * u
            o.location = a.lerp(g, u) + j + Vector((0, -.02 * (i % 3), 0)); o.scale = (r,) * 3

def person(shirt, hair, skin="FFCF9E", sad=False, gold=False):
    """高さ約1.5の人。まとめたメッシュを返す"""
    def b():
        sh = mat(shirt, .5); hr = mat(hair, .6)
        ball(.36, (0, 0, .46), sh, None, (1, .85, 1.15), 24); ball(.36, (0, 0, 1.1), mat(skin, .5), seg=24)
        ball(.385, (0, .06, 1.19), hr, None, (1, .97, .92), 24)
        for q in (-1, 1): ball(.13, (q * .16, -.05, .1), mat("22304F", .5), None, (1, 1.4, .7), 14); ball(.1, (q * .36, -.08, .55), sh, None, (1, 1, 1.5), 14)
        Face(None, 0, -.335, 1.07, .82).set(0, sad)
        if gold: box((.4, .04, .24), (.42, -.24, .66), GOLD, bevel=.03); box((.26, .05, .05), (.42, -.25, .66), WHITE, bevel=.01)
    return merge(b)
SHIRTS = [("FF5A5F", "3B2A20"), ("3A86FF", "5B3A29"), ("FFB400", "22222A"), ("2EC4B6", "7A4A2A"), ("8338EC", "2B1D18"), ("FF8FAB", "4A2E22")]
