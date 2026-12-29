"""漫画ショートの部品その3（16〜18で使用）：カメラ1行指定、スマホ、炎と煙、車、紙の地図、手持ちの紙"""
from comic_props import *
def shot(x, d=13.4, z=2.0, h=3.4, poly=FULL, bg=("dots",), **anc):
    """正面のカメラ1コマ。x=場面の中心、d=距離、z=見る高さ、h=カメラの高さ"""
    return dict(cam=((x, 0, z), (x, -d, h)), poly=poly, bg=bg, anc=anc)
def cone(r1, r2, h, loc, m, parent=None, v=40, bevel=.03):
    bpy.ops.mesh.primitive_cone_add(radius1=r1, radius2=r2, depth=h, location=loc, vertices=v); return fin(bpy.context.object, m, parent, bevel)
def rot2(x, y, a): return x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
class Flame:
    def __init__(s):
        s.o = empty(); cone(.5, .02, 1.5, (0, 0, .95), M("FF6A1A"), s.o, 20, 0); ball(.5, (0, 0, .3), M("FF6A1A"), s.o, seg=20); cone(.28, .01, .85, (0, -.32, .62), M("FFD23F"), s.o, 16, 0); ball(.28, (0, -.32, .28), M("FFD23F"), s.o, seg=16)
    def put(s, loc, t, k=1, ph=0): s.o.location = loc; q = .25 * math.sin(t * 19 + ph * 2.3); s.o.scale = (k * (1 - .3 * q), k, k * (1 + q)); s.o.rotation_euler = (0, .18 * math.sin(t * 11 + ph), 0)
def puff(c="6B6478"):
    o = empty(); [ball(r, (x, 0, z), M(c), o, seg=16) for r, x, z in ((.42, 0, 0), (.32, .4, .12), (.3, -.36, .1))]; return o
class Car:
    """正面が -y を向いた車。burnt=True で黒こげ"""
    def __init__(s, c="FF4D5E", burnt=False):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); m = M("3A3542" if burnt else c); d = M("5B5468" if burnt else "BFE9FF"); k = M("18141E")
        box((2.7, 4.4, .95), (0, 0, .95), m, b, .22); box((2.3, 2.3, 1.0), (0, .35, 1.8), m, b, .25); box((1.95, .1, .62), (0, -.85, 1.85), d, b, .04); [box((.1, 1.7, .6), (q * 1.15, .35, 1.85), d, b, .04) for q in (-1, 1)]
        for q in (-1, 1): [cyl(.48, .4, (q * 1.25, y, .48), k, b, .05, (0, math.pi / 2, 0)) for y in (-1.35, 1.35)]; cyl(.24, .12, (q * 1.0, -2.22, 1.05), M("8C8598" if burnt else "FFE98A"), b, .03, (math.pi / 2, 0, 0))
        box((2.5, .25, .22), (0, -2.2, .55), M("2A2630" if burnt else "FFFFFF"), b, .06); s.f = Face(b, 0, -2.24, 1.06, 1.35, M("F4F0FA") if burnt else EYE, not burnt)
        if burnt: [ball(r, p, M("5B5468"), b, (1, 1, .35), 14) for r, p in ((.4, (.6, -1.3, 1.42)), (.3, (-.7, -1.6, 1.42)), (.35, (-.4, .3, 2.3)))]
        else:
            for a in (0, 1): box((.3, 2.5, .08) if a else (2.45, .3, .08), (0, .35, 2.32), M("FFD23F"), b, .02)
            [ball(.36, (q * .38, .35, 2.52), M("FFD23F"), b, (1.2, .6, .8), 20) for q in (-1, 1)]; ball(.18, (0, .3, 2.5), M("FFB400"), b)
    def put(s, loc, t, k=1, turn=0, sq=0, sad=False): s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, 0, turn); s.f.set(t, sad)
class Phone:
    def __init__(s, scr="DFF4FF"):
        s.o = empty(); box((3.0, .25, 5.2), (0, 0, 2.6), M("2A2438"), s.o, .2); box((2.65, .3, 4.5), (0, 0, 2.65), M(scr), s.o, .1); cyl(.14, .32, (0, 0, .2), M("6B6478"), s.o, 0, (math.pi / 2, 0, 0))
    def put(s, loc, k=1, rot=0, turn=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, turn)
class Map_:
    """架空の道路地図（立てた紙）。town=True でウソの町つき"""
    def __init__(s, c="F7EDCF", town=True, face=False):
        o = s.o = empty(); box((4.6, .12, 3.4), (0, 0, 1.7), M(c), o, .03); y = -.09
        for x, z, r, sx, sz, q in ((-1.4, 2.6, .55, 1.2, .8, "BFE3A8"), (1.3, .8, .6, 1.2, .8, "BFE3A8"), (-1.5, .7, .4, 1.3, .8, "A8DCF5")): ball(r, (x, -.05, z), M(q), o, (sx, .06, sz), 28)
        for p in (((-2.2, 1.2), (-.9, 1.6), (.1, 1.5), (1.2, 2.1), (2.2, 2.2)), ((-.5, 3.3), (-.3, 2.4), (.1, 1.5), (-.1, .7), (.3, .1)), ((1.2, 2.1), (1.5, 1.3), (2.2, .9))): line([(a, y, b) for a, b in p], .05, M("E86A5A"), o)
        for x, z in ((-.9, 1.6), (1.2, 2.1), (-.3, 2.4), (1.5, 1.3)): cyl(.12, .1, (x, y - .03, z), M("3A86FF"), o, 0, (math.pi / 2, 0, 0))
        s.t = empty((.1, -.14, 1.5), o)
        if town: cyl(.2, .12, (0, 0, 0), M("FF3B3B"), s.t, 0, (math.pi / 2, 0, 0))
    def put(s, loc, k=1, rot=0, turn=0, tilt=0): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (tilt, rot, turn)
