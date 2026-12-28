"""使い回すキャラ・小物（人・おにぎり・お札・硬貨）。kit を import したあとに使う"""
from kit import *
SKIN = mat("FFCF9E", .5)

class Person:
    """-y を向いた丸い人。put() で位置とポーズを毎フレーム決める"""
    def __init__(s, shirt, hair, apron=None, k=1):
        s.r = empty(); s.b = empty(parent=s.r); s.k = k; m = mat(shirt, .5)
        ball(.5, (0, 0, .62), m, s.b, (1, .85, 1.15)); ball(.47, (0, 0, 1.45), SKIN, s.b, seg=32)
        ball(.5, (0, .07, 1.56), mat(hair, .6), s.b, (1, .97, .92)); s.f = Face(s.b, 0, -.43, 1.42, 1.05)
        s.feet = [ball(.17, (q * .22, -.05, .1), mat("22304F", .5), s.r, (1, 1.4, .7), seg=16) for q in (-1, 1)]
        s.h = [ball(.13, (q * .56, -.12, .7), SKIN, s.b, seg=16) for q in (-1, 1)]
        if apron:
            a = mat(apron, .5); ball(.5, (0, -.035, .56), a, s.b, (.8, .86, 1.0)); box((.66, .34, .16), (0, -.02, 1.98), a, s.b, .06)
    def put(s, t, loc, rz=0, walk=0, cheer=0, sad=False, ph=0, w=1, k=None):
        if loc is None: s.r.location = HIDE; return
        k = s.k if k is None else k; s.r.location = loc; s.r.rotation_euler = (0, 0, rz); s.r.scale = (k * w, k * w, k)
        q = t * 11 + ph * 1.9; s.b.location.z = abs(math.sin(q)) * (.15 * walk + .3 * cheer); s.b.rotation_euler = (0, .07 * math.sin(q) * max(walk, cheer), 0)
        for i, f in enumerate(s.feet): f.location.z = .1 + .16 * max(0, math.sin(q + i * math.pi)) * walk + .3 * abs(math.sin(q)) * cheer
        for i, h in enumerate(s.h): h.location.z = .7 + .95 * cheer; h.location.y = -.12 - .25 * walk
        s.f.set(t, sad, ph)

def onigiri(k=1, face=True):
    r = empty(); prism([(-.42, 0), (.42, 0), (.09, .72), (-.09, .72)], .36, (0, 0, 0), mat("FFFDF6", .5), r, .12)
    box((.34, .4, .3), (0, 0, .13), mat("12241A", .5), r, .03); r.scale = (k,) * 3
    return r, Face(r, 0, -.2, .43, .62) if face else None
def bill(label=None, face=False, k=1):
    """架空のお札（本物の紙幣は再現しない）"""
    r = empty(); box((1.12, .06, .62), (0, 0, 0), mat("3FA75B", .5), r, .04); box((1.0, .075, .5), (0, 0, 0), mat("9BE0A5", .55), r, .03)
    if label: text(label, .24, (0, -.05, -.12 if face else 0), mat("1E6B38", .5), r)
    r.scale = (k,) * 3
    return r, Face(r, 0, -.07, .1, .8) if face else None
def coin(label=None, face=False, col="FFBE1A", r_=.45):
    r = empty(); g = mat(col, .25, .6); d = mat("E89A00" if col == "FFBE1A" else "8E99A8", .3, .6)
    cyl(r_, .14, (0, 0, 0), d, r, rot=(math.pi / 2, 0, 0), bevel=.03); cyl(r_ * .82, .17, (0, 0, 0), g, r, rot=(math.pi / 2, 0, 0), bevel=.02)
    if label: text(label, r_ * .62, (0, -.1, -.13 if face else 0), mat("7A4A00", .5), r)
    return r, Face(r, 0, -.1, .1, r_ * 1.5, cheeks=False) if face else None
def dup(root):
    """同じ形を軽く複製する"""
    n = root.copy(); sc.collection.objects.link(n)
    for c in root.children: dup(c).parent = n
    return n
def puff(n=7):
    """ドロン！の煙"""
    r = empty(); r["p"] = 1; [ball(.3, (math.cos(i * 6.28 / n) * .4, 0, .9 + math.sin(i * 6.28 / n) * .55), mat("FFFFFF", .9, emit=.3), r, seg=12) for i in range(n)]
    return r
def puff_at(r, loc, t, a):
    x = (t - a) / .45
    if 0 <= x < 1: r.location = loc; k = .5 + 1.3 * x; q = math.sin(math.pi * min(1, x + .25)); r.scale = (k, k, k); [setattr(c, "scale", (q,) * 3) for c in r.children]
    else: r.location = HIDE
def signs(labels, size, loc, m, parent=None):
    """差し替わる文字。返り値 show(番号, 大きさ)"""
    o = [text(s, size, loc, m, parent) for s in labels]
    def show(i, k=1):
        for j, x in enumerate(o): x.hide_render = j != i; x.scale = (k,) * 3
    return show
