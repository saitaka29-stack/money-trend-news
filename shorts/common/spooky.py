"""怖い回の共通部品：おばけ・人・コイン・明るさの変わる照明。kit.py と一緒に使う"""
from kit import *

def lamp(loc, target, size, col, kind="AREA"):
    """明るさを .energy で毎フレーム変えられる照明"""
    l = bpy.data.lights.new("l", kind); l.color = col; l.energy = 0
    if kind == "AREA": l.size = size
    else: l.shadow_soft_size = size
    o = bpy.data.objects.new("l", l); sc.collection.objects.link(o); o.location = loc
    if target: o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return l
def world(col, k): bg.inputs[0].default_value = (*col, 1); bg.inputs[1].default_value = k
def glow(col, k=1):
    """あとから光の強さを変えられる専用の素材。戻り値 (素材, 強さの入力)"""
    m = bpy.data.materials.new("g"); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs
    b["Base Color"].default_value = srgb(col); b["Emission Color"].default_value = srgb(col); b["Emission Strength"].default_value = k
    return m, b["Emission Strength"]
def ghostly(col="EAF4FF", alpha=.8, emit=.25):
    """半透明の素材。戻り値 (素材, 透け具合の入力)"""
    m = bpy.data.materials.new("gh"); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs
    b["Base Color"].default_value = srgb(col); b["Emission Color"].default_value = srgb(col); b["Emission Strength"].default_value = emit
    b["Roughness"].default_value = .6; b["Alpha"].default_value = alpha
    return m, b["Alpha"]
def flick(t, a, d, on=1., off=0.):
    """a から d 秒、切れかけの電球のようにチカチカして on に落ち着く"""
    if t < a: return off
    if t >= a + d: return on
    return on if (int((t - a) * 12 + .01) * 7919 % 5) in (0, 3) else off + (on - off) * .15

def ghost(m, parent=None, face=True, seg=48):
    """高さ約1.7のおばけ。すそは波形"""
    r = empty(parent=parent)
    prof = [(.0, 1.7), (.2, 1.67), (.38, 1.57), (.5, 1.4), (.56, 1.18), (.58, .9), (.6, .6), (.64, .3), (.7, .06)]
    vs, fs = [], []
    for k, (q, z) in enumerate(prof):
        for i in range(seg):
            a = 2 * math.pi * i / seg; w = max(0, .6 - z) / .6
            q2 = q * (1 + .07 * w * math.cos(6 * a)); vs.append((q2 * math.cos(a), q2 * .85 * math.sin(a), z + .1 * w * math.cos(6 * a)))
    for k in range(len(prof) - 1):
        for i in range(seg):
            j = (i + 1) % seg; fs.append((k * seg + i, (k + 1) * seg + i, (k + 1) * seg + j, k * seg + j))
    me = bpy.data.meshes.new("g"); me.from_pydata(vs, [], fs); me.update()
    o = bpy.data.objects.new("g", me); sc.collection.objects.link(o); fin(o, m, r)
    arms = [ball(.15, (q * .62, -.12, .85), m, r, (1.35, .8, .8)) for q in (-1, 1)]
    return r, (Face(r, 0, -.47, 1.2, 1.15) if face else None), arms

def person(shirt="3A86FF", hair="5B3A29", skin="FFCF9E"):
    r = empty(); b = empty(parent=r); sk = mat(skin, .5)
    ball(.5, (0, 0, .62), mat(shirt, .5), b, (1, .85, 1.15), 32); ball(.47, (0, 0, 1.45), sk, b, seg=32)
    ball(.5, (0, .07, 1.56), mat(hair, .6), b, (1, .97, .92), 32); f = Face(b, 0, -.43, 1.42, 1.05)
    feet = [ball(.17, (q * .22, -.05, .1), mat("22304F", .5), r, (1, 1.4, .7)) for q in (-1, 1)]
    hands = [ball(.13, (q * .56, -.12, .75), sk, b) for q in (-1, 1)]
    return r, b, f, feet, hands
def running(p, t, k=1, sp=11):
    r, b, f, feet, hands = p
    b.location.z = abs(math.sin(t * sp)) * .12 * k
    for i, o in enumerate(feet): o.location.z = .1 + .2 * max(0, math.sin(t * sp + i * math.pi)) * k; o.location.y = -.05 + .22 * math.cos(t * sp + i * math.pi) * k
    for i, o in enumerate(hands): o.location.y = -.12 - .2 * math.sin(t * sp + i * math.pi) * k

GOLD, GOLD2 = mat("FFC21A", .28, metal=.35, emit=.12, coat=.5), mat("E89B00", .4, metal=.3, emit=.08)
def coin(r=.2, parent=None):
    """正面(-y)を向いたコイン（本物の硬貨には似せない）"""
    e = empty(parent=parent); cyl(r, r * .3, (0, 0, 0), GOLD, e, .02, (math.pi / 2, 0, 0), 28)
    cyl(r * .68, r * .34, (0, 0, 0), GOLD2, e, .01, (math.pi / 2, 0, 0), 28)
    return e
def put(o, loc, s=1):
    """loc が None なら画面の外へ"""
    o.location = loc if loc is not None and s > .01 else HIDE; o.scale = (max(s, .01),) * 3

class Scare:
    """怖い顔。Face と同じ場所に置き、set(True) で普通の顔と入れ替わる"""
    def __init__(s, face, parent, y, z, k=1):
        s.f = face; hol = mat("05030A", .9); s.o = []; s.eye = glow("FF2A2A", 3)[0]
        for q in (-1, 1):
            s.o.append(ball(.15 * k, (q * .23 * k, y, z + .02), hol, parent, (1, .5, 1.35))); s.o.append(ball(.036 * k, (q * .23 * k, y - .08 * k, z), s.eye, parent, seg=12))
        s.m = ball(.15 * k, (0, y - .0, z - .37 * k), hol, parent, (1.5, .45, 1)); s.o.append(s.m)
        for x in (-.12, -.04, .04, .12): s.o.append(prism([(-.035 * k, .05 * k), (.035 * k, .05 * k), (0, -.05 * k)], .03, (x * k, y - .085 * k, z - .30 * k), WHITE, parent, 0))
    def set(s, on, t=0):
        for o in s.o: o.hide_render = not on
        for o in s.f.parts: o.hide_render = on
        if on: s.f.m[0].hide_render = s.f.m[1].hide_render = True
        s.m.scale = (1.5, .45, 1 + .2 * math.sin(t * 15))
