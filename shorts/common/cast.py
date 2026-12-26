"""04以降で使い回すキャラと小物：人・服・ベビーカー・コイン・太陽の光・場面の切り替え"""
from kit import *

def sun(power=2.1, sky=.8):
    """どの場面でも同じ明るさになる光（場面を遠くに並べて切り替えるとき用）"""
    l = bpy.data.lights.new("s", "SUN"); l.energy = power; l.angle = .35; l.color = (1, .96, .9)
    o = bpy.data.objects.new("s", l); sc.collection.objects.link(o); o.rotation_euler = (.62, -.42, 0)
    bg.inputs[1].default_value = sky; bg.inputs[0].default_value = (.38, .74, 1, 1)
def cut(t, cam): return (t, .001, cam)
def head(dx, dy): return math.atan2(dx, -dy)      # 進む向き → 体の回転
def show(o, on, p=None):
    if not on: o.location = HIDE
    elif p is not None: o.location = p

SKIN = mat("FFCF9E", .5); SHOE = mat("22304F", .5); GOLD = mat("FFC21A", .3, .25, .12, .5)
class Person:
    def __init__(s, col="3A86FF", hair="5B3A29", k=1.15, apron=None):
        s.r = empty(HIDE); s.b = empty((0, 0, 0), s.r); s.k = k; s.r.scale = (k,) * 3
        ball(.5, (0, 0, .62), mat(col, .5), s.b, (1, .85, 1.15), 28); ball(.47, (0, 0, 1.45), SKIN, s.b, seg=28)
        ball(.5, (0, .07, 1.56), mat(hair, .6), s.b, (1, .97, .92), 28)
        if apron: box((.62, .1, .6), (0, -.4, .62), mat(apron, .5), s.b, .05)
        s.f = Face(s.b, 0, -.43, 1.42, 1.05)
        s.arms = [ball(.15, (q * .5, -.1, .75), SKIN, s.b, seg=14) for q in (-1, 1)]
        s.feet = [ball(.17, (q * .22, -.05, .1), SHOE, s.r, (1, 1.4, .7), 14) for q in (-1, 1)]
    def set(s, t, p, yaw=0, walk=0, ph=0, jump=0, sad=False, wave=False):
        if p is None: s.r.location = HIDE; return
        s.r.location = (p[0], p[1], p[2] if len(p) > 2 else 0); s.r.rotation_euler = (0, 0, yaw)
        w = t * 11 + ph * 2.1; s.b.location.z = abs(math.sin(w)) * .16 * walk + jump
        s.b.rotation_euler = (0, .07 * math.sin(w) * walk, 0)
        for i, f in enumerate(s.feet): f.location.z = .1 + .16 * max(0, math.sin(w + i * math.pi)) * walk + jump
        s.arms[1].location = (.62, -.15, 1.25 + .14 * math.sin(t * 13)) if wave else (.5, -.1, .75)
        s.f.set(t, sad, ph)

def follow(t, keys):
    """[(時刻,(x,y))] を歩く → 位置・向き・歩きの強さ"""
    p, q = keyed(t, keys), keyed(t + .08, keys); v = math.dist(p, q) / .08
    return p, (head(q[0] - p[0], q[1] - p[1]) if v > .15 else 0), cl(v / 1.5)

SHIRT = [(-.3, 0), (.3, 0), (.3, .5), (.52, .4), (.66, .66), (.3, .92), (.12, .92), (0, .84), (-.12, .92), (-.3, .92), (-.66, .66), (-.52, .4), (-.3, .5)]
def shirt(col, hanger=True, face=True, k=1.):
    """原点は首もと（ハンガーで揺らせる）"""
    r = empty(HIDE); r.scale = (k,) * 3; b = empty((0, 0, 0), r)
    prism(SHIRT, .2, (0, 0, -.95), mat(col, .6), b, .06)
    if hanger:
        g = mat("8C93A6", .3, .6)
        line([(-.4, 0, -.12), (0, 0, .04), (.4, 0, -.12)], .025, g, b)
        line([(0, 0, .04), (0, 0, .16)] + [(.07 * math.cos(a) , 0, .23 + .07 * math.sin(a)) for a in [math.pi * (1.3 - i * .16) for i in range(9)]], .02, g, b)
    return r, b, (Face(b, 0, -.13, -.5, .62) if face else None)

def coin(k=1., face=False, txt="円"):
    r = empty(HIDE); r.scale = (k,) * 3
    cyl(.34, .11, (0, 0, 0), GOLD, r, .03, (math.pi / 2, 0, 0), 32); cyl(.27, .13, (0, 0, 0), mat("FFD75A", .35, .2, .12, .4), r, .01, (math.pi / 2, 0, 0), 32)
    if face: return r, Face(r, 0, -.08, .03, .75)
    text(txt, .3, (0, -.075, 0), mat("B87400", .5), r); return r

def stroller(col="FF6F91"):
    r = empty(HIDE); c = mat(col, .5, coat=.2); g = mat("5A6275", .4, .3); wh = mat("2B3145", .5)
    box((.86, .95, .42), (0, 0, .62), c, r, .16); box((.7, .75, .1), (0, -.02, .84), mat("FFF3E0", .7), r, .04)
    ball(.5, (0, .2, 1.0), c, r, (1, .8, 1.05), 28)
    b = empty((0, -.2, 1.0), r); ball(.36, (0, 0, 0), SKIN, b, seg=24); ball(.09, (0, -.02, .36), mat("5B3A29", .6), b, seg=10); f = Face(b, 0, -.33, .0, .85)
    for x in (-.4, .4):
        for y in (-.35, .38):
            cyl(.17, .1, (x, y, .17), wh, r, .03, (0, math.pi / 2, 0), 20); cyl(.07, .12, (x, y, .17), WHITE, r, .01, (0, math.pi / 2, 0), 12)
        line([(x, .38, .2), (x, .2, .6), (x, .85, 1.15)], .035, g, r)
    line([(-.42, .85, 1.15), (.42, .85, 1.15)], .05, wh, r)
    return r, b, f

def cloud(x, y, z, k=1):
    m = mat("FFFFFF", .9, emit=.35)
    for dx, dz, r in ((-.9, 0, .6), (0, .25, .85), (.9, 0, .65), (.4, -.1, .6), (-.4, -.1, .6)): ball(r * k, (x + dx * k, y, z + dz * k), m, scale=(1, .5, .8), seg=20)
